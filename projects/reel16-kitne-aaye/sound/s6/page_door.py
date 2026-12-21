"""door.html: Papa's 8 door lines. bash run.sh page_door.py"""
import sys, html; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("clips-door", exist_ok=True); e = html.escape
R = [("Beta?", "Small and unsure, the smile going", -21, [("door-ask-2", .52, 1.38, "quiet, lifts only at the very end"), ("door-ask-3", .92, 1.68, "smallest, hardly lifts"), ("door-ask-1", .64, 1.42, "clearer question, a little stronger")]),
 ("Beta...", "One broken word as his knees give", -18, [("door-fall-1", .22, 1.40, "breaks, falls, and the air goes out of him"), ("door-fall-3", .54, 1.60, "lowest and weakest, almost no voice left"), ("door-fall-4", 1.22, 2.30, "cracks up high, nearest to crying"), ("door-fall-2", 1.52, 2.45, "low start, then cracks"), ("door-fall-5", .04, .76, "deep and short, but plain, hardly broken")])]
def clip(t, a, b, lev):
    x = fade(filt(load(f"takes/{t}.mp3", a, b), 85, "high"), .01, .08); x = np.pad(x, int(.25 * SR)); x = tame(x * db(lev - pl.Meter(SR, block_size=.2).integrated_loudness(x)), -2); n = f"clips-door/{t}.wav"; sf.write(n, x, SR, subtype="PCM_16"); print(t, "%.2f s" % (b - a)); return n
row = lambda w, en, l, T: f"<h2>{e(w)}</h2><p>{e(en)}</p>" + "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{"My pick" if i == 0 else "Take " + "ABCDE"[i]}</b><span>{e(n)}</span><audio controls preload="none" src="{clip(t, a, b, l)}"></audio></div>' for i, (t, a, b, n) in enumerate(T))
css = open("listen.html").read().split("<style>")[1].split("</style>")[0]
h = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Papa at the door</title><style>{css}</style></head><body><main><h1>Papa at the door</h1><p>Voice only. Green is my pick.</p>{"".join(row(*r) for r in R)}<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>'
open("door.html", "w").write(h); print("em-dashes", h.count("\u2014"))
