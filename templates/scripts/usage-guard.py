#!/usr/bin/python3
"""usage-guard - keep the weekly Claude limit under a ceiling, for every project on this machine.
Giữ hạn mức Weekly dưới trần, cho mọi dự án trên máy này.

  usage-guard.py status      weekly use, pace, split by project, role and model
  usage-guard.py deferred    agent calls that were blocked, to compare with the backlog
  usage-guard.py hook        PreToolUse hook (reads the call on stdin)
  usage-guard.py calibrate PERCENT [--resets "YYYY-MM-DD HH:MM"]   by hand, only if the real figure cannot be read

The real figure comes from `claude -p "/usage"` (no tokens), at most every 10 minutes. In between, and when that command
fails, use is estimated from this machine's transcripts. Each account has its own figure, reset time and ceiling.
The app and the claude command can be signed in to different accounts; the guard compares them and says so.
From 75% no work is handed out, neither to a new agent nor by message to an old one, except to finish work in progress.
From 80% nothing is handed out, and running agents get a few more calls to commit and write a handoff, then stop.
The main session itself is never stopped.
Only the user reopens after the ceiling: create the file "allow-until" with a local time, "YYYY-MM-DD HH:MM".
"""
import collections, datetime as dt, fcntl, glob, json, os, re, shutil, subprocess, sys, time

HOME = os.environ.get("USAGE_GUARD_HOME", os.path.expanduser("~/.claude/usage-guard"))
LOGS = os.environ.get("USAGE_GUARD_LOGS", os.path.expanduser("~/.claude/projects"))
CONFIG = os.environ.get("USAGE_GUARD_CONFIG", os.path.expanduser("~/.claude.json"))
CLAUDE = os.environ.get("USAGE_GUARD_CLAUDE") or shutil.which("claude") or os.path.expanduser("~/.local/bin/claude")
CEILING, SOFT = 80.0, 75.0      # percent of the weekly limit
GRACE = 15                      # calls a running agent has left to wrap up once the ceiling is reached
WEEK = 7 * 86400
REFRESH, REFRESH_NEAR = 600, 120  # seconds between real readings; the second one from 70%
P = lambda name: os.path.join(HOME, name)


def load(name, default):
    try:
        with open(P(name)) as f: return json.load(f)
    except (OSError, ValueError): return default


def save(name, value):
    tmp = P(name + ".tmp%d" % os.getpid())
    with open(tmp, "w") as f: json.dump(value, f)
    os.replace(tmp, P(name))


def append(name, value):
    with open(P(name), "a") as f: f.write(json.dumps(value, ensure_ascii=False) + "\n")


def lines(name):
    try:
        with open(P(name)) as f: return f.readlines()
    except OSError: return []


def fmt(t): return dt.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M")


def weight(u):
    """Tokens weighted by relative price: cache write 1.25 or 2, cache read 0.1, output 5."""
    cw = u.get("cache_creation_input_tokens") or 0
    h1 = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
    return ((u.get("input_tokens") or 0) + (cw - h1) * 1.25 + h1 * 2
            + (u.get("cache_read_input_tokens") or 0) * .1 + (u.get("output_tokens") or 0) * 5)


def scan(max_age):
    """Read only what was added to the transcripts since the last scan; keep eight days, by hour."""
    with open(P("scan.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        st = load("scan.json", {}); now = time.time(); oldest = now - 8 * 86400
        if st.get("version") != 2: st = {"version": 2, "at": 0, "total": 0, "files": {}, "ids": {}, "use": {}}
        if now - st["at"] < max_age: return st
        ids, use = st["ids"], st["use"]
        for path in glob.glob(LOGS + "/**/*.jsonl", recursive=True):
            try: info = os.stat(path)
            except OSError: continue
            pos = st["files"].get(path, 0)
            if info.st_mtime < oldest or info.st_size == pos: continue
            if info.st_size < pos: pos = 0
            role = "main"
            if "subagents" in path:
                role = "agent"
                try:
                    with open(path[:-6] + ".meta.json") as f: role = str(json.load(f).get("agentType") or role)
                except (OSError, ValueError): pass
            with open(path, "rb") as f:
                f.seek(pos)
                for line in f:
                    if not line.endswith(b"\n"): break      # still being written
                    pos += len(line)
                    if b'"usage"' not in line: continue
                    try:
                        d = json.loads(line); m = d["message"]; u = m["usage"]
                        t = dt.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).timestamp()
                    except (ValueError, KeyError, TypeError): continue
                    if d.get("type") != "assistant" or not u or t < oldest: continue
                    # one reply is logged several times; the last copy has the final figures
                    key, w = str(m.get("id")), weight(u)
                    if key in ids:
                        name, before = ids[key]
                        if w <= before: continue
                    else:
                        folder = os.path.relpath(path, LOGS).split(os.sep)[0]
                        name, before = "|".join([str(int(t // 3600)), folder, role, str(m.get("model"))]), 0
                    ids[key] = [name, w]; use[name] = use.get(name, 0) + w - before; st["total"] += w - before
            st["files"][path] = pos
        hour = int(oldest // 3600)
        st["use"] = {k: v for k, v in use.items() if int(k.split("|")[0]) >= hour}
        st["ids"] = {k: v for k, v in ids.items() if int(v[0].split("|")[0]) >= hour}
        st["at"] = now; save("scan.json", st)
        return st


def since(st, start):
    """Weighted tokens in the window, split by project, role and model."""
    c = collections.Counter()
    for k, v in st["use"].items():
        hour, rest = k.split("|", 1)
        if int(hour) >= int(start // 3600): c[rest] += v
    return c


def accounts():
    """(account of this session, account of the claude command), each as "account:organization"."""
    try:
        with open(CONFIG) as f: a = json.load(f).get("oauthAccount") or {}
    except (OSError, ValueError): a = {}
    cli = "%s:%s" % (a.get("accountUuid"), a.get("organizationUuid")) if a.get("accountUuid") else None
    env = os.environ
    here = "%s:%s" % (env["CLAUDE_CODE_ACCOUNT_UUID"], env.get("CLAUDE_CODE_ORGANIZATION_UUID")) if env.get("CLAUDE_CODE_ACCOUNT_UUID") else cli
    return here, cli


def reading():
    """The weekly figure the claude command last stored: account, time read, percent, reset time."""
    try:
        with open(CONFIG) as f: d = json.load(f)
        c = d["cachedUsageUtilization"]; w = c["utilization"]["seven_day"]
        if c["accountUuid"] != d["oauthAccount"]["accountUuid"]: return None
        pct = w.get("utilization_precise"); pct = w["utilization"] if pct is None else pct
        end = dt.datetime.fromisoformat(w["resets_at"].replace("Z", "+00:00")).timestamp() if w.get("resets_at") else None
        return {"at": c["fetchedAtMs"] / 1000, "percent": float(pct), "end": end}
    except (OSError, ValueError, KeyError, TypeError, AttributeError): return None


def record(book, who, st, percent, end, at, source):
    """Store a figure for one account and learn how many tokens make one percent."""
    old = book["accounts"].get(who) or {}; now = time.time()
    end = end or now + WEEK
    same = old and abs(old["end"] - end) < 3600 and book.get("last") == who and percent >= old["percent"]
    anchor = old["anchor"] if same else [percent, st["total"]]
    rate = old.get("rate")
    if percent - anchor[0] >= 3 and st["total"] > anchor[1]: rate = (st["total"] - anchor[1]) / (percent - anchor[0])
    if not rate and percent >= 5: rate = sum(since(st, end - WEEK).values()) / percent
    if not rate: rate = next((a["rate"] for a in book["accounts"].values() if a.get("rate")), None)
    book["accounts"][who] = {"percent": percent, "end": end, "at": at, "total": st["total"], "rate": rate, "anchor": anchor, "source": source}
    book["last"] = who


def refresh(force=False):
    """Bring the figure of the claude command's account up to date."""
    with open(P("refresh.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        book = load("accounts.json", {"accounts": {}}); now = time.time(); here, cli = accounts()
        if not cli or here != cli: return book       # its figure would belong to somebody else
        rec = book["accounts"].get(cli) or {}
        due = REFRESH_NEAR if rec.get("percent", 0) >= 70 else REFRESH
        if not force and now - max(rec.get("at", 0), book.get("tried", 0)) < due: return book
        got = reading()
        if force or not got or now - got["at"] >= due:
            book["tried"] = now; keep = ("HOME", "USER", "LOGNAME", "TMPDIR", "LANG", "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY", "NODE_EXTRA_CA_CERTS")
            env = {k: os.environ[k] for k in keep if k in os.environ}
            env["PATH"] = os.path.dirname(CLAUDE) + ":/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
            try:
                subprocess.run([CLAUDE, "-p", "/usage", "--no-session-persistence"], env=env, cwd=HOME, timeout=20,
                               stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except (OSError, subprocess.SubprocessError): pass
            got = reading()
        if got and got["at"] > rec.get("at", 0) and now - got["at"] < REFRESH:
            record(book, cli, scan(0), got["percent"], got["end"], got["at"], "real")
        save("accounts.json", book)
        return book


def estimate(max_age=60, force=False):
    os.makedirs(HOME, exist_ok=True)
    here, cli = accounts(); book = refresh(force); rec = book["accounts"].get(here); now = time.time()
    if not rec: return {"percent": None, "here": here, "cli": cli}
    st = scan(max_age); end = rec["end"]; rate = rec.get("rate")
    if end > now: pct = rec["percent"] + (max(0, st["total"] - rec["total"]) / rate if rate else 0)
    else:
        while end <= now: end += WEEK
        pct = sum(since(st, end - WEEK).values()) / rate if rate else 0
    return {"percent": pct, "start": end - WEEK, "end": end, "use": since(st, end - WEEK), "rec": rec, "here": here, "cli": cli,
            "pace": CEILING * (now - end + WEEK) / WEEK}


def trouble(e):
    """What the user has to know about the figure itself, or an empty string."""
    if e["here"] != e["cli"]:
        return ("this session and the claude command use different accounts, so the real figure cannot be read; run "
                "`claude auth login` with this account, or calibrate from inside this session")
    if not e.get("rec"): return "no weekly figure yet; check `claude -p /usage`"
    if time.time() - e["rec"]["at"] > 6 * 3600:
        return "no real figure since %s, estimating; run `claude auth login` or calibrate" % fmt(e["rec"]["at"])
    return ""


def allowed_by_user():
    try:
        with open(P("allow-until")) as f:
            return time.time() < dt.datetime.strptime(f.read().strip(), "%Y-%m-%d %H:%M").timestamp()
    except (OSError, ValueError): return False


def level():
    """The weekly percentage for a running agent's call: cheap, worked out at most once a minute."""
    here = accounts()[0]; seen = load("level.json", {})
    if seen.get("here") == here and time.time() - seen.get("at", 0) < 60: return seen["percent"], seen["end"]
    e = estimate(); save("level.json", {"here": here, "at": time.time(), "percent": e["percent"], "end": e.get("end")})
    return e["percent"], e.get("end")


def deny(reason):
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}


def running(call):
    """A call made by an agent that is already at work."""
    if call.get("tool_name") == "SubagentHandback": return {}
    pct, end = level()
    if pct is None or pct < CEILING or allowed_by_user(): return {}
    with open(P("stopping.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        st = load("stopping.json", {}); st = st if st.get("end") == end else {"end": end, "calls": {}}
        n = st["calls"].get(call["agent_id"], 0); st["calls"][call["agent_id"]] = n + 1; save("stopping.json", st)
    if n == 0:
        return deny("usage-guard: weekly use is about %.0f%%, the ceiling is reached. Stop the task now. You have %d more tool "
                    "calls: commit your work on its branch, write a short handoff (done, remaining, next step), then report "
                    "back. Do not work around this." % (pct, GRACE))
    if n > GRACE: return deny("usage-guard: the ceiling is reached and your last calls are used up. Report back now with what is left.")
    return {}


def handout(call):
    """Work given to an agent: (role, text, short name), or None for any other call."""
    arg, tool = call.get("tool_input") or {}, call.get("tool_name")
    if tool in ("Agent", "Task", "Workflow"):
        return arg.get("subagent_type"), str(arg.get("prompt", "")), arg.get("description") or arg.get("name")
    if tool != "SendMessage": return None
    to = str(arg.get("to", ""))
    if not (arg.get("recipient_kind") == "agent" or re.match(r"a[0-9a-f]{16}$", to)) or to == "main": return None
    try:
        with open("%s/subagents/agent-%s.meta.json" % (call["transcript_path"][:-6], to)) as f: role = json.load(f).get("agentType")
    except (OSError, ValueError, KeyError): role = None
    return role, str(arg.get("message", "")), arg.get("summary")


def hook():
    call = json.load(sys.stdin); work = handout(call)
    if call.get("agent_id"):
        stop = running(call)
        if stop or not work: return stop
    if not work: return {}
    e = estimate(); role, text, name = work
    note = trouble(e)
    if e["percent"] is None: return {"systemMessage": "usage-guard: nothing is blocked: " + note}
    pct, until = e["percent"], fmt(e["end"])
    entry = {"at": fmt(time.time()), "percent": round(pct, 1), "cwd": call.get("cwd"), "tool": call.get("tool_name"),
             "role": role, "task": str(name or text)[:200]}
    if pct >= SOFT and not allowed_by_user() and (pct >= CEILING or "[finish " not in text):
        append("deferred.jsonl", entry)
        reason = ("usage-guard: weekly use is about %.0f%%, no work is handed out until %s, neither to new agents nor by "
                  "message to old ones. Record this item in the backlog as deferred until the reset, bring running work to "
                  "a safe stop with a short handoff, and tell the user. " % (pct, until))
        reason += ("Only the user can reopen; do not work around this." if pct >= CEILING else
                   "Only work already in progress may continue: put [finish <ID>] in the prompt or message.")
        return deny(reason)
    append("allowed.jsonl", entry)
    if (pct > e["pace"] or note) and time.time() - load("warned.json", 0) > 3600:
        save("warned.json", time.time())
        return {"systemMessage": "usage-guard: weekly use is about %.0f%%, the even pace for now is %.0f%%. Handing out work "
                                 "stops at %.0f%%.%s" % (pct, e["pace"], SOFT, " Note: " + note if note else "")}
    return {}


def calibrate(args):
    percent = float(args[0]); now = time.time(); here = accounts()[0] or "unknown"
    book = load("accounts.json", {"accounts": {}}); end = (book["accounts"].get(here) or {}).get("end")
    if "--resets" in args: end = dt.datetime.strptime(args[args.index("--resets") + 1], "%Y-%m-%d %H:%M").timestamp()
    elif not end: sys.exit("the first time for this account needs --resets \"YYYY-MM-DD HH:MM\"")
    while end <= now and "--resets" not in args: end += WEEK
    if not (0 <= percent <= 100 and now < end <= now + WEEK + 3600): sys.exit("percent or reset time is not valid")
    record(book, here, scan(0), percent, end, now, "by hand"); save("accounts.json", book)


def status():
    e = estimate(0, True); note = trouble(e)
    if note: print("NOTE:", note)
    if e["percent"] is None: return
    left = max(0, CEILING - e["percent"]); days = (e["end"] - time.time()) / 86400
    print("Weekly about %.1f%% (even pace %.1f%%), resets %s" % (e["percent"], e["pace"], fmt(e["end"])))
    print("Left to the %.0f%% ceiling: %.1f%%, or %.1f%% a day" % (CEILING, left, left / max(days, 1)))
    print("Work handed out today: %d, blocked: %d" % tuple(sum(fmt(time.time())[:10] in l[:30] for l in lines(f)) for f in ("allowed.jsonl", "deferred.jsonl")))
    print("Account %s, last figure %.1f%% (%s) at %s" % (str(e["here"])[:6], e["rec"]["percent"], e["rec"]["source"], fmt(e["rec"]["at"])))
    if allowed_by_user(): print("REOPENED by the user until", open(P("allow-until")).read().strip())
    total = sum(e["use"].values())
    for i, title in enumerate(("project", "role", "model")):
        c = collections.Counter()
        for k, v in e["use"].items(): c[k.split("|")[i]] += v
        print("By %s (this machine, all accounts):" % title, ", ".join("%s %.0f%%" % (k, 100 * v / max(total, 1)) for k, v in c.most_common(6)))


if __name__ == "__main__":
    os.makedirs(HOME, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "hook":
        try: out = hook()
        except Exception as err:        # a broken guard must not stop all work, but it must say so
            out = {"systemMessage": "usage-guard failed, nothing is blocked: %r" % err}
        print(json.dumps(out))
    elif cmd == "calibrate" and len(sys.argv) > 2: calibrate(sys.argv[2:])
    elif cmd == "status": status()
    elif cmd == "deferred":
        try: print(open(P("deferred.jsonl")).read(), end="")
        except OSError: print("nothing deferred")
    else: sys.exit(__doc__)
