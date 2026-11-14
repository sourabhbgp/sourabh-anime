#!/usr/bin/env python3
"""fix2 (Sourabh 2026-11-15, "this frame was already going on"): S3 without the cutaway.
In 16:9 s3h-give already has him in the shot (now on his phone), so shots 2 (s3h-busy) and 3 (s3h-give again) go:
shot 1 runs 0.00 to 5.40 as ONE take, one smooth push 1.00 -> 1.07 (x drift -16 old px) on her and the box
(origin = b1's measured ckb origin [632,436], "her and the box"), her lip flap continuous over both lines from the
full posted states (video-v8/s3/states.json frames 0..161: g1 + the 2.45-3.90 voice-over part + g2). Shot 4 (s3h-wave)
at 5.40 and every later timing unchanged.
Run AFTER tools/to_wide.py s3, before tools/render.sh s3:  python3 new/derived/s3fix/patch.py
Idempotent: a patched file carries the S3FIX marker and is left alone."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(H, "../../.."))
F = os.path.join(COPY, "video/wide/s3.html")
STATES = os.path.join(COPY, "../../everyday-ai-mummy-birthday-hi/video-v8/s3/states.json")
MARK = "<!-- S3FIX patched -->"
src = open(F).read()
if MARK in src:
    print("s3 already patched"); raise SystemExit
st = json.load(open(STATES))["states"][:162]          # 0.00 .. 5.40 at 30 fps

def sub(old, new, s, count=1):
    assert s.count(old) == count, (old, s.count(old))
    return s.replace(old, new)

src = sub('const shots = [["a", 0], ["b", 2.45], ["c", 3.9], ["d", 5.4], ["e", 6.70], ["f", 7.5]];',
          'const shots = [["a", 0], ["d", 5.4], ["e", 6.70], ["f", 7.5]];  // S3FIX: cutaway (b) and return (c) removed', src)
src = sub('set0(P("akb"), { scale: 1.0, x: 0 });\n  tl.to(P("akb"), { scale: 1.04, x: -12, duration: 2.45, ease: "sine.out" }, 0);',
          'set0(P("akb"), { scale: 1.0, x: 0 });\n  tl.to(P("akb"), { scale: 1.07, x: -16, duration: 5.4, ease: "sine.inOut" }, 0);  // S3FIX: one push 0 to 5.40', src)
src = sub('lipflap(tl, mids("g1"), ST.g1, 0);', 'lipflap(tl, mids("g1"), ' + json.dumps(st, separators=(",", ":")) + ', 0);  // S3FIX: both her lines', src)
# shots b and c never show: drop their tweens and the g2 flap
src = re.sub(r'\n  gsap\.set\(P\("bkb"\).*?\n  tl\.to\(P\("bkb"\).*?\n', '\n', src)
src = re.sub(r'\n  gsap\.set\(P\("ckb"\).*?\n  tl\.to\(P\("ckb"\).*?\n  lipflap\(tl, mids\("g2"\), ST\.g2, 3\.9\);\n', '\n', src)
assert 'P("bkb")' not in src and 'P("ckb")' not in src and 'ST.g2' not in src
# the push origin: her and the box (b1's measured ckb origin)
src = sub('"s3-akb":{"p":[1.0193,1.0193,224.4,-481.4],"origin":[632,385]', '"s3-akb":{"p":[1.0193,1.0193,224.4,-481.4],"origin":[632,436]', src)
# remove the two unused shot divs (keeps the DOM lean; they were opacity 0)
src = re.sub(r'<div class="shot" id="s3-b".*?</div></div>\n', '', src, count=1, flags=re.S)
src = re.sub(r'<div class="shot" id="s3-c".*?</div></div>\n', '', src, count=1, flags=re.S)
assert 'id="s3-b"' not in src and 'id="s3-c"' not in src
src = src.replace("<template", MARK + "\n<template", 1) if "<template" in src else MARK + "\n" + src
open(F, "w").write(src)
print("s3 patched: one take 0-5.40, push 1.00->1.07, flap", len(st), "frames")
