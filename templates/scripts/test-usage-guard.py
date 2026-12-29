#!/usr/bin/python3
"""Checks usage-guard.py on made-up transcripts and a stand-in for the claude command. Run: templates/scripts/test-usage-guard.py"""
import datetime as dt, json, os, subprocess, sys, tempfile, time
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "usage-guard.py")
T = tempfile.TemporaryDirectory(); W = T.name; L = W + "/logs/proj-a"; H = W + "/home"; os.makedirs(L); bad = n = 0
CFG, SRV, FAKE = W + "/claude.json", W + "/server.json", W + "/claude"
ENV = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
ENV.update(USAGE_GUARD_HOME=H, USAGE_GUARD_LOGS=W + "/logs", USAGE_GUARD_CONFIG=CFG, USAGE_GUARD_CLAUDE=FAKE)
# the stand-in does what `claude -p /usage` does: stores the server's figure in the config file
open(FAKE, "w").write("""#!/usr/bin/python3
import json, time
open(%r, "a").write("x"); s = json.load(open(%r)); c = json.load(open(%r))
if s: c["cachedUsageUtilization"] = {"fetchedAtMs": time.time() * 1000, "accountUuid": c["oauthAccount"]["accountUuid"], "utilization": {"seven_day": s}}
json.dump(c, open(%r, "w"))
""" % (W + "/calls", SRV, CFG, CFG)); os.chmod(FAKE, 0o755)

def run(*a, stdin="", **env): return subprocess.run(["/usr/bin/python3", G, *a], input=stdin, capture_output=True, text=True, env=dict(ENV, **env))
def server(pct, days=3): json.dump(None if pct is None else {"utilization": int(pct), "utilization_precise": pct, "resets_at": (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=days)).isoformat()}, open(SRV, "w"))
def login(a): json.dump({"oauthAccount": {"accountUuid": a, "organizationUuid": "o"}}, open(CFG, "w"))
def use(tokens, mid=None, ago=7200):
    global n; n += 1
    at = dt.datetime.fromtimestamp(time.time() - ago, dt.timezone.utc).isoformat().replace("+00:00", "Z")
    with open(L + "/s.jsonl", "a") as f:
        f.write(json.dumps({"type": "assistant", "timestamp": at, "message": {"id": mid or "m%d" % n, "model": "x", "usage": {"input_tokens": tokens}}}) + "\n")
def edit(name, change):
    p = H + "/" + name
    if os.path.exists(p):
        d = json.load(open(p)); change(d); json.dump(d, open(p, "w"))
def age(seconds):       # pretend the last real reading is this old
    def book(d):
        d["tried"] = d.get("tried", 0) - seconds
        for a in d["accounts"].values(): a["at"] -= seconds
    edit("accounts.json", book)
    c = json.load(open(CFG)); u = c.get("cachedUsageUtilization")
    if u: u["fetchedAtMs"] -= seconds * 1000; json.dump(c, open(CFG, "w"))
def call(prompt="do it", **env):
    edit("scan.json", lambda d: d.update(at=0))
    o = json.loads(run("hook", stdin=json.dumps({"tool_name": "Agent", "cwd": "/x", "tool_input": {"prompt": prompt, "description": "task", "subagent_type": "engineer"}}), **env).stdout)
    return verdict(o)
def verdict(o): return "deny" if o.get("hookSpecificOutput", {}).get("permissionDecision") == "deny" else "allow" + (" note" if "different accounts" in o.get("systemMessage", "") else "")
def tool(name, **more):  # any other tool call
    edit("scan.json", lambda d: d.update(at=0)); edit("level.json", lambda d: d.update(at=0)); arg = more.pop("arg", {})
    return verdict(json.loads(run("hook", stdin=json.dumps(dict({"tool_name": name, "cwd": "/x", "transcript_path": W + "/t.jsonl", "tool_input": arg}, **more))).stdout))
def message(text="go on", to="a" + "0" * 16): return tool("SendMessage", arg={"to": to, "message": text})
def calls(): return os.path.getsize(W + "/calls") if os.path.exists(W + "/calls") else 0
def ok(name, want, got):
    global bad; print("ok  " if want == got else "FAIL", name, "" if want == got else (want, got)); bad += want != got

login("A"); use(6000); use(99999, ago=9 * 86400)
server(None); ok("Without any figure nothing is blocked", "allow", call())
age(700); server(60.0); ok("Reads the real figure by itself: 60% passes", "allow", call())
k = calls(); use(1400); use(1400, "m3"); ok("Estimates in between, a repeated line counts once: 74% passes", "allow", call())
use(200); ok("76% blocks new work", "deny", call()); ok("No new reading within the interval", k, calls())
ok("76% blocks work sent to an old agent", "deny", message()); ok("but not to finish work in progress", "allow", message("[finish E3-07] fix it"))
ok("nor messages to other sessions", "allow", message(to="uds:/tmp/x.sock"))
ok("nor an agent already at work", "allow", tool("Bash", agent_id="a1"))
ok("76% lets work in progress finish", "allow", call("[finish E3-07] test it"))
use(500); ok("81% blocks everything", "deny", call("[finish E3-07] test it"))
ok("81% blocks messages to old agents too", "deny", message("[finish E3-07] fix it"))
ok("A running agent is told to stop", "deny", tool("Bash", agent_id="a1"))
ok("and has 15 calls to wrap up", {"allow"}, {tool("Bash", agent_id="a1") for _ in range(15)})
ok("then it is stopped", "deny", tool("Edit", agent_id="a1")); ok("but can still report back", "allow", tool("SubagentHandback", agent_id="a1"))
ok("The main session is not stopped", "allow", tool("Bash"))
ok("Blocked calls are listed", 4, len(run("deferred").stdout.splitlines()))
age(700); server(50.0); ok("The next real figure corrects the estimate", "allow", call())
age(700); server(82.0); ok("A real 82% blocks", "deny", call())
open(H + "/allow-until", "w").write("2000-01-01 00:00"); ok("An expired permission does not count", "deny", call())
later = dt.datetime.now() + dt.timedelta(days=1); open(H + "/allow-until", "w").write(later.strftime("%Y-%m-%d %H:%M"))
ok("The user can reopen", "allow allow", call() + " " + tool("Bash", agent_id="a1")); os.remove(H + "/allow-until")

login("B"); server(10.0, 5); ok("Another account has its own figure", "allow", call())
ok("status shows that account's reset", True, (dt.datetime.now() + dt.timedelta(days=5)).strftime("%Y-%m-%d") in run("status").stdout)
login("A"); server(83.0); age(700); ok("Back on the first account it is blocked again", "deny", call())
login("B"); server(10.0, 5); age(700); call()
ok("A session on A stays blocked while the command is on B", "deny", call(CLAUDE_CODE_ACCOUNT_UUID="A", CLAUDE_CODE_ORGANIZATION_UUID="o"))
ok("A session on an unknown account passes with a note", "allow note", call(CLAUDE_CODE_ACCOUNT_UUID="C", CLAUDE_CODE_ORGANIZATION_UUID="o"))
r = run("calibrate", "90", "--resets", later.strftime("%Y-%m-%d %H:%M"), CLAUDE_CODE_ACCOUNT_UUID="C", CLAUDE_CODE_ORGANIZATION_UUID="o")
ok("It can be calibrated by hand", "0 deny", "%d %s" % (r.returncode, call(CLAUDE_CODE_ACCOUNT_UUID="C", CLAUDE_CODE_ORGANIZATION_UUID="o")))

login("A"); server(None); edit("accounts.json", lambda d: d["accounts"]["A:o"].update(end=time.time() - 30))
ok("After the reset work passes again, even without a reading", "allow", call())
age(7 * 3600); ok("status says when the real figure is old", True, "NOTE: no real figure since" in run("status").stdout)
ok("Bad input does not block and says so", True, "failed" in run("hook", stdin="junk").stdout)
sys.exit("%d failed" % bad if bad else print("all passed"))
