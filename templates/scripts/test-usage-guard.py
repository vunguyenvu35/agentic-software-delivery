#!/usr/bin/python3
"""Checks usage-guard.py on made-up transcripts. Run: templates/scripts/test-usage-guard.py"""
import datetime as dt, json, os, subprocess, sys, tempfile, time
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "usage-guard.py")
T = tempfile.TemporaryDirectory(); L = T.name + "/logs/proj-a"; H = T.name + "/home"; os.makedirs(L)
ENV = dict(os.environ, USAGE_GUARD_HOME=H, USAGE_GUARD_LOGS=T.name + "/logs"); bad = 0; n = 0

def run(*a, stdin=""): return subprocess.run(["/usr/bin/python3", G, *a], input=stdin, capture_output=True, text=True, env=ENV)
def use(tokens, mid=None, ago=60):
    global n; n += 1
    at = dt.datetime.fromtimestamp(time.time() - ago, dt.timezone.utc).isoformat().replace("+00:00", "Z")
    with open(L + "/s.jsonl", "a") as f:
        f.write(json.dumps({"type": "assistant", "timestamp": at, "message": {"id": mid or "m%d" % n, "model": "x", "usage": {"input_tokens": tokens}}}) + "\n")
def fresh():
    p = H + "/scan.json"; s = json.load(open(p)); s["at"] = 0; json.dump(s, open(p, "w"))
def call(prompt="do it"):
    fresh(); o = json.loads(run("hook", stdin=json.dumps({"tool_name": "Agent", "cwd": "/x", "tool_input": {"prompt": prompt, "description": "task", "subagent_type": "engineer"}})).stdout)
    return "deny" if o.get("hookSpecificOutput", {}).get("permissionDecision") == "deny" else "allow"
def ok(name, want, got):
    global bad; print("ok  " if want == got else "FAIL", name, "" if want == got else (want, got)); bad += want != got

ok("Without calibration nothing is blocked", "{", run("hook", stdin='{"tool_input":{}}').stdout[:1])
use(6000); use(99999, ago=8 * 86400)            # the old one belongs to last week
ends = dt.datetime.fromtimestamp(time.time() + 3 * 86400).strftime("%Y-%m-%d %H:%M")
ok("Calibrates", 0, run("calibrate", "60", "--resets", ends).returncode)
ok("60% passes", "allow", call())
use(1400); use(1400, "m3"); ok("A repeated log line counts once: 74% passes", "allow", call())
use(200); ok("76% blocks new work", "deny", call())
ok("76% lets work in progress finish", "allow", call("[finish E3-07] test it"))
use(500); ok("81% blocks everything", "deny", call("[finish E3-07] test it"))
ok("Blocked calls are listed", 2, len(run("deferred").stdout.splitlines()))
open(H + "/allow-until", "w").write("2000-01-01 00:00"); ok("An expired permission does not count", "deny", call())
open(H + "/allow-until", "w").write(ends); ok("The user can reopen", "allow", call()); os.remove(H + "/allow-until")
c = json.load(open(H + "/calibration.json")); c["resets_at"] = time.time() - 30; json.dump(c, open(H + "/calibration.json", "w"))
ok("After the reset work passes again", "allow", call())
ok("Bad input does not block and says so", True, "failed" in run("hook", stdin="junk").stdout)
sys.exit("%d failed" % bad if bad else print("all passed"))
