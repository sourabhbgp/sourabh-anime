#!/usr/bin/env python3
"""Seamless 8-shape mouth for s5k-call (Sourabh 2026-11-15: 'lip is not joined in a good way, ghosting').
Shapes new/mouths/s5k-call/v2/m0..m7.png (m0 transparent = the art's own closed mouth), one shared footprint, HARD swaps only.
States from her voice: new/derived/lips2/states.json (tools/lip_states.py). Run AFTER to_wide and the other patches
(before or after motion/rewind: it only touches the s5k-call mouth wrappers, ST and the mouth id lists). Idempotent.
  python3 new/derived/lips2/patch.py"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(H, "../../.."))
ST = json.load(open(os.path.join(H, "states.json")))
STYLE = 'left:517.5px;top:585.7px;width:202.7px;height:202.7px;opacity:%d'

def imgs(sid, key):
    return "".join('<img class="mouth" id="%s-%s%d" src="assets/new/mouths/s5k-call/v2/m%d.png" style="%s" alt="" />'
                   % (sid, key, k, k, STYLE % (1 if k == 0 else 0)) for k in range(8))

def wrap(s, sid, key):
    pat = re.compile(r'(<div class="wol" data-wol="%s"[^>]*>)(.*?)(</div>)' % key, re.S)
    s, n = pat.subn(lambda m: m.group(1) + imgs(sid, key) + m.group(3), s, count=1)
    assert n == 1, (sid, key); return s

def arr(a): return "[" + ", ".join(str(x) for x in a) + "]"

# ---- hook-c
p = os.path.join(COPY, "video/wide/hook-c.html"); s = open(p).read()
s = wrap(s, "hook-c", "am")
s, n = re.subn(r"const ST = \[[^\]]*\];", "const ST = " + arr(ST["hook"] + [0] * (82 - len(ST["hook"]))) + ";", s, count=1); assert n == 1
s, n = re.subn(r"const mids = \[[0-9, ]*\]\.map", "const mids = [0, 1, 2, 3, 4, 5, 6, 7].map", s, count=1); assert n == 1
open(p, "w").write(s); print("hook-c patched")

# ---- b-s5 (shots a and c use the s5k-call set)
p = os.path.join(COPY, "video/wide/b-s5.html"); s = open(p).read()
s = wrap(s, "b-s5", "am"); s = wrap(s, "b-s5", "cm")
m = re.search(r"const ST = (\[[^\]]*\]);", s); old = json.loads(m.group(1))
new = ST["bs5"] + old[len(ST["bs5"]):]
s = s[:m.start(1)] + arr(new) + s[m.end(1):]
s, n = re.subn(r"const el = \[0, 1, 2, 3\]\.map\(\(k\) => P\(tag \+ \"m\" \+ k\)\);",
               'const el = (tag === "a" || tag === "c" ? [0, 1, 2, 3, 4, 5, 6, 7] : [0, 1, 2, 3]).map((k) => P(tag + "m" + k));', s, count=1)
assert n == 1 or "tag === \"a\"" in s
open(p, "w").write(s); print("b-s5 patched")
