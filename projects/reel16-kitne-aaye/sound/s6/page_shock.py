"""shock.html: three pieces, then the 5 takes. bash run.sh page_shock.py"""
import sys, html; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("clips-shock", exist_ok=True); assert not os.path.exists("shock.html"); e = html.escape
def mp3(x, n): subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "f64le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-", "-b:a", "192k", n], input=x.astype("<f8").tobytes(), check=True); return n
au = lambda s: f'<audio controls preload="none" src="{s}"></audio>'
P = [("A", "No voice after his line. Only the ball, then nothing."), ("B", "The same, and at the very end one broken sound comes out of him. Cut."), ("C", "Like A, but one soft piano chord as the ball stops. It rings out over black.")]
K = [("sh-7", "in piece B. Low, falls, then the voice breaks"), ("sh-4", "two short sounds, \"uh... aah\""), ("sh-6", "low and plain, runs out of air"), ("sh-9", "cracks high first, then drops"), ("sh-8", "roughest, short")]
def clip(t): x = sf.read(f"cuts-sh/{t}.wav", always_2d=True)[0]; x = np.vstack([np.zeros((int(.25 * SR), 1)), x, np.zeros((int(.25 * SR), 1))]); x = x * db(-19 - pl.Meter(SR, block_size=.2).integrated_loudness(x)); return mp3(x * min(1, .85 / abs(x).max()), f"clips-shock/{t}.mp3")
css = open("listen.html").read().split("<style>")[1].split("</style>")[0] + ".big{padding:22px 18px;margin:0 0 14px}.big b{display:block;font-size:30px;margin-bottom:4px}.big span{display:block;font-size:19px;margin:0 0 12px}.big audio{height:56px}"
big = "".join(f'<div class="t big"><b>{n}</b><span>{e(s)}</span>{au(mp3(sf.read(f"shock-{n}.wav")[0], f"clips-shock/shock-{n}.mp3"))}</div>' for n, s in P)
tk = "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{"My pick" if i == 0 else "Take " + "ABCDE"[i]}</b><span>{e(s)}</span>{au(clip(t))}</div>' for i, (t, s) in enumerate(K))
h = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The door, shock</title><style>{css}</style></head><body><main><h1>The door, shock</h1><p>Sound only, rough. He opens the door and every sound stops.</p>{big}<h2>The sound at the end of B</h2>{tk}<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>'
open("shock.html", "w").write(h); print("em-dashes", h.count("\u2014"))
