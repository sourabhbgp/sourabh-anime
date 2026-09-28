#!/usr/bin/env python3
"""YouTube captions from the narration clock: media/voice/timing.json -> <project>/captions-en.srt.

Word-perfect because it reads the words the voice was made from. Cues break on sentence ends,
pauses over 0.6 s, 84 characters or 6.5 s; two balanced lines of about 42 characters.

Usage: python3 scripts/build_srt.py projects/<reel>
"""
import json, re, sys
from pathlib import Path

proj = Path(sys.argv[1])
t = json.loads((proj / 'media/voice/timing.json').read_text())
W = [(w['w'], b['start'] + w['s'], b['start'] + w['e']) for b in t['beats'] for w in b['words']]
cues, cur = [], []
for w, s, e in W:
    if cur:
        long = len(' '.join(x[0] for x in cur + [(w, s, e)])) > 84
        if s - cur[-1][2] > 0.6 or long or e - cur[0][1] > 6.5:
            cues.append(cur); cur = []
    cur.append((w, s, e))
    if re.search(r'[.?!]$', w) and len(' '.join(x[0] for x in cur)) > 30:
        cues.append(cur); cur = []
if cur: cues.append(cur)

def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def wrap(s):
    if len(s) <= 42: return s
    ws = s.split()
    best = min((max(len(' '.join(ws[:k])), len(' '.join(ws[k:]))), k) for k in range(1, len(ws)))[1]
    return ' '.join(ws[:best]) + '\n' + ' '.join(ws[best:])

out = []
for i, c in enumerate(cues):
    end = c[-1][2] if i + 1 == len(cues) else min(c[-1][2] + 0.4, cues[i + 1][0][1] - 0.02)
    out.append(f'{i + 1}\n{ts(c[0][1])} --> {ts(end)}\n{wrap(" ".join(x[0] for x in c))}\n')
(proj / 'captions-en.srt').write_text('\n'.join(out))
print(f'{len(cues)} cues, ends {ts(cues[-1][-1][2])}')
