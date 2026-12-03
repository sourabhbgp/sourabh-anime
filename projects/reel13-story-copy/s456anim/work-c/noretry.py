"""Kill any codex retry of Agent C jobs (orchestrator throttle 2026-12-02): watch the run logs for '(retry)'."""
import json, re, subprocess, time, glob
J = {}
for f in glob.glob("jobs*.json"):
    for j in json.load(open(f))["jobs"]:
        J[j["id"]] = j["prompt"].split("Change ONLY this: ")[-1][:70]
seen = set()
while True:
    for log in glob.glob("run*.log"):
        for i, line in enumerate(open(log)):
            m = re.match(r"\[(.+?)\] start \(retry\)", line)
            if m and (log, i) not in seen:
                seen.add((log, i)); key = J.get(m.group(1))
                time.sleep(2)
                out = subprocess.run(["pgrep", "-f", "codex exec"], capture_output=True, text=True).stdout.split()
                for p in out:
                    c = subprocess.run(["ps", "-o", "command=", "-p", p], capture_output=True, text=True).stdout
                    if key and key in c and "s456anim/work-c" in c:
                        subprocess.run(["kill", p]); print("killed retry", m.group(1), p, flush=True)
    if not subprocess.run(["pgrep", "-f", "codex_image_long.py"], capture_output=True).stdout:
        break
    time.sleep(5)
