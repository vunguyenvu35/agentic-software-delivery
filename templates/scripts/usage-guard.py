#!/usr/bin/python3
"""usage-guard - keep the weekly Claude limit under a ceiling, for every project on this machine.
Giữ hạn mức Weekly dưới trần, cho mọi dự án trên máy này.

  usage-guard.py calibrate PERCENT [--resets "YYYY-MM-DD HH:MM"]   enter the real Weekly figure from the app
  usage-guard.py status      estimate, pace, split by project, role and model
  usage-guard.py deferred    agent calls that were blocked, to compare with the backlog
  usage-guard.py hook        PreToolUse hook (reads the call on stdin)

The percentage is an ESTIMATE from this machine's transcripts, scaled to the last calibration. Use on claude.ai or
another machine shows up only at the next calibration. The hook stops new agents, never running ones.
Only the user reopens after the ceiling: create the file "allow-until" with a local time, "YYYY-MM-DD HH:MM".
"""
import collections, datetime as dt, fcntl, glob, json, os, sys, time

HOME = os.environ.get("USAGE_GUARD_HOME", os.path.expanduser("~/.claude/usage-guard"))
LOGS = os.environ.get("USAGE_GUARD_LOGS", os.path.expanduser("~/.claude/projects"))
CEILING, SOFT = 80.0, 75.0      # percent of the weekly limit
WEEK = 7 * 86400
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


def fmt(t): return dt.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M")


def weight(u):
    """Tokens weighted by relative price: cache write 1.25 or 2, cache read 0.1, output 5."""
    cw = u.get("cache_creation_input_tokens") or 0
    h1 = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
    return ((u.get("input_tokens") or 0) + (cw - h1) * 1.25 + h1 * 2
            + (u.get("cache_read_input_tokens") or 0) * .1 + (u.get("output_tokens") or 0) * 5)


def window(cal, now):
    """Start and end of the current weekly window; it rolls on by itself after a reset."""
    end = cal["resets_at"]
    while end <= now: end += WEEK
    return end - WEEK, end


def scan(start, max_age):
    """Read only what was added to the transcripts since the last scan."""
    os.makedirs(HOME, exist_ok=True)
    with open(P("scan.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        st = load("scan.json", {})
        if st.get("start") != start: st = {"start": start, "at": 0, "files": {}, "ids": {}, "use": {}}
        if time.time() - st["at"] < max_age: return st
        ids, use = st["ids"], st["use"]
        for path in glob.glob(LOGS + "/**/*.jsonl", recursive=True):
            try: info = os.stat(path)
            except OSError: continue
            pos = st["files"].get(path, 0)
            if info.st_mtime < start or info.st_size == pos: continue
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
                    if d.get("type") != "assistant" or not u or t < start: continue
                    # one reply is logged several times; the last copy has the final figures
                    key, w = str(m.get("id")), weight(u)
                    old = ids.get(key)
                    if old:
                        name, before = old
                        if w <= before: continue
                    else:
                        folder = os.path.relpath(path, LOGS).split(os.sep)[0]
                        name, before = "|".join([folder, role, str(m.get("model"))]), 0
                    ids[key] = [name, w]; use[name] = use.get(name, 0) + w - before
            st["files"][path] = pos
        st["at"] = time.time(); save("scan.json", st)
        return st


def estimate(max_age=60):
    cal = load("calibration.json", None)
    if not cal: return None
    now = time.time(); start, end = window(cal, now)
    st = scan(start, max_age); used = sum(st["use"].values())
    base, seen = (cal["percent"], cal["used"]) if start == cal["resets_at"] - WEEK else (0, 0)
    pct = base + max(0, used - seen) / cal["per_percent"]
    return {"percent": pct, "start": start, "end": end, "use": st["use"], "used": used, "cal": cal,
            "pace": CEILING * (now - start) / WEEK}


def allowed_by_user():
    try:
        with open(P("allow-until")) as f:
            return time.time() < dt.datetime.strptime(f.read().strip(), "%Y-%m-%d %H:%M").timestamp()
    except (OSError, ValueError): return False


def hook():
    call = json.load(sys.stdin); arg = call.get("tool_input") or {}
    e = estimate()
    if not e: return {"systemMessage": "usage-guard: not calibrated, nothing is blocked."}
    pct, until = e["percent"], fmt(e["end"])
    finishing = "[finish " in str(arg.get("prompt", ""))
    entry = {"at": fmt(time.time()), "percent": round(pct, 1), "cwd": call.get("cwd"), "tool": call.get("tool_name"),
             "role": arg.get("subagent_type"), "task": str(arg.get("description") or arg.get("name") or "")[:200]}
    if pct >= SOFT and not allowed_by_user() and (pct >= CEILING or not finishing):
        append("deferred.jsonl", entry)
        reason = ("usage-guard: weekly use is about %.0f%%, new agents are blocked until %s. Record this item in the "
                  "backlog as deferred until the reset, bring running work to a safe stop with a short handoff, and "
                  "tell the user. " % (pct, until))
        reason += ("Only the user can reopen; do not work around this." if pct >= CEILING else
                   "Only work already in progress may continue: put [finish <ID>] in the prompt.")
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                       "permissionDecisionReason": reason}}
    append("allowed.jsonl", entry)
    if pct > e["pace"] and time.time() - load("warned.json", 0) > 3600:
        save("warned.json", time.time())
        return {"systemMessage": "usage-guard: weekly use is about %.0f%%, the even pace for now is %.0f%%. "
                                 "New agents are blocked from %.0f%%." % (pct, e["pace"], SOFT)}
    return {}


def calibrate(args):
    percent = float(args[0]); old = load("calibration.json", None); now = time.time()
    if "--resets" in args:
        end = dt.datetime.strptime(args[args.index("--resets") + 1], "%Y-%m-%d %H:%M").timestamp()
    elif old: end = window(old, now)[1]
    else: sys.exit("first calibration needs --resets \"YYYY-MM-DD HH:MM\"")
    if not (0 <= percent <= 100 and now < end <= now + WEEK + 3600): sys.exit("percent or reset time is not valid")
    used = sum(scan(end - WEEK, 0)["use"].values())
    # early in the week the figure is too coarse to derive a rate from, so keep the known one
    rate = used / percent if percent >= 5 and used else (old or {}).get("per_percent")
    if not rate: sys.exit("no rate yet: calibrate again once Weekly shows 5% or more")
    save("calibration.json", {"at": now, "percent": percent, "used": used, "per_percent": rate, "resets_at": end})


def status():
    e = estimate(0)
    if not e: return print("not calibrated")
    left = max(0, CEILING - e["percent"]); days = (e["end"] - time.time()) / 86400
    print("Weekly about %.1f%% (even pace %.1f%%), resets %s" % (e["percent"], e["pace"], fmt(e["end"])))
    print("Left to the %.0f%% ceiling: %.1f%%, or %.1f%% a day" % (CEILING, left, left / max(days, 1)))
    print("Calibrated %s at %.0f%%" % (fmt(e["cal"]["at"]), e["cal"]["percent"]))
    if allowed_by_user(): print("REOPENED by the user until", open(P("allow-until")).read().strip())
    for i, title in enumerate(("project", "role", "model")):
        c = collections.Counter()
        for k, v in e["use"].items(): c[k.split("|")[i]] += v
        print("By %s:" % title, ", ".join("%s %.0f%%" % (k, 100 * v / max(e["used"], 1)) for k, v in c.most_common(6)))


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
