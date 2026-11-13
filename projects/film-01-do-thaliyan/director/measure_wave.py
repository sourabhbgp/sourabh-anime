"""Token cost of a production wave, from Claude Code session logs.

Counts each assistant message ONCE (the logs repeat one message's usage on every content block).
Units = M input-equivalent tokens: cache read x 0.1, cache write x 1.25, output x 5, fresh input x 1.

  python3 measure_wave.py --since 2026-11-13T10:36 [--until ...]            # every session in the window (IST times)
  python3 measure_wave.py --since ... --sessions director/wave2/sessions.tsv  # only listed sessions (id <tab> role)
"""
import argparse, glob, json, os, datetime as dt
from collections import defaultdict

ROOT = os.path.expanduser("~/.claude/projects")
DIRS = ["-Users-sourabh-Desktop-sourabh-anime", "-Users-sourabh-Desktop-sourabh-anime-projects-film-01-do-thaliyan"]
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))

def t(s):
    d = dt.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=IST)

ap = argparse.ArgumentParser()
ap.add_argument("--since", required=True); ap.add_argument("--until")
ap.add_argument("--sessions", help="tsv: session_id <tab> role; others ignored")
a = ap.parse_args()
since, until = t(a.since), t(a.until) if a.until else None
roles = None
if a.sessions:
    roles = dict(l.rstrip("\n").split("\t", 1) for l in open(a.sessions) if l.strip() and not l.startswith("#"))

rows = defaultdict(lambda: dict(turns=0, inp=0, cr=0, cw=0, out=0, ctx=0))
models = defaultdict(set)
for d in DIRS:
    for f in glob.glob(os.path.join(ROOT, d, "*.jsonl")):
        sid = os.path.basename(f)[:-6]
        if roles is not None and sid not in roles:
            continue
        seen = set()
        for line in open(f, errors="ignore"):
            try: e = json.loads(line)
            except Exception: continue
            m = e.get("message") or {}
            u = m.get("usage"); mid = m.get("id")
            if e.get("type") != "assistant" or not u or not mid or mid in seen: continue
            ts = e.get("timestamp")
            if not ts: continue
            ts = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
            if ts < since or (until and ts > until): continue
            seen.add(mid)
            models[sid].add((m.get("model") or "?").replace("claude-", ""))
            r = rows[sid]
            r["turns"] += 1; r["inp"] += u.get("input_tokens", 0); r["cr"] += u.get("cache_read_input_tokens", 0)
            r["cw"] += u.get("cache_creation_input_tokens", 0); r["out"] += u.get("output_tokens", 0)
            r["ctx"] += u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)

def units(r): return (r["inp"] + r["cr"] * 0.1 + r["cw"] * 1.25 + r["out"] * 5) / 1e6
tot = defaultdict(int)
print(f"{'session':38} {'role':18} {'model':14} {'turns':>5} {'cacheR M':>9} {'cacheW M':>9} {'out M':>7} {'avg ctx k':>9} {'units':>6}")
for sid, r in sorted(rows.items(), key=lambda kv: -units(kv[1])):
    print(f"{sid:38} {(roles or {}).get(sid, ''):18} {','.join(sorted(models[sid]))[:14]:14} {r['turns']:5} {r['cr']/1e6:9.1f} {r['cw']/1e6:9.2f} {r['out']/1e6:7.3f} "
          f"{r['ctx']/max(r['turns'],1)/1e3:9.0f} {units(r):6.2f}")
    for k in r: tot[k] += r[k]
print(f"{'TOTAL':38} {'':18} {'':14} {tot['turns']:5} {tot['cr']/1e6:9.1f} {tot['cw']/1e6:9.2f} {tot['out']/1e6:7.3f} {'':9} {units(tot):6.2f}")
