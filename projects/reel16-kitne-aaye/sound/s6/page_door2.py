"""door.html: the two rough pieces, then the takes. bash run.sh page_door2.py"""
import sys, html; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("clips-door2", exist_ok=True); assert not os.path.exists("door.html"); e = html.escape
R = [("One long \"Beta...!\"", [("cry-10", "in both pieces. Rises, cracks, and breaks into sobs; the word is clear"), ("cry-3", "the most crying of all, torn in two: \"Be... taaa\"; the word itself is hard to hear"), ("cry-5", "starts near his own voice and climbs; the word is very clear"), ("cry-9", "short, one break"), ("cry-7", "the word, a breath, then a sob"), ("cry-6", "lowest and plainest, nearer to calling")]),
 ("\"Beta...\", nothing, then \"Beta...!\"", [("two-5", "small and unbelieving, then the cry that is in the pieces"), ("two-1", "quiet, then short and broken"), ("two-2", "as the one before, rougher"), ("two-4", "clear, but the second one could be calling")]),
 ("No word", [("none-2", "one long rising cry, then sobs; very high"), ("none-3", "deeper, starts as a groan"), ("none-1", "long, in pieces")])]
def mp3(x, n): subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "f64le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-", "-b:a", "192k", n], input=x.astype("<f8").tobytes(), check=True); return n
def clip(t): x = sf.read(f"cuts-dc2/{t}.wav", always_2d=True)[0]; x = x * db(-16 - pl.Meter(SR, block_size=.2).integrated_loudness(x)); x = x * min(1, .85 / abs(x).max()); return mp3(np.vstack([np.zeros((int(.2 * SR), 1)), x]), f"clips-door2/{t}.mp3")
au = lambda s: f'<audio controls preload="none" src="{s}"></audio>'
row = lambda w, T: f"<h2>{e(w)}</h2>" + "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{"My pick" if i == 0 else "Take " + "ABCDEF"[i]}</b><span>{e(n)}</span>{au(clip(t))}</div>' for i, (t, n) in enumerate(T))
css = open("listen.html").read().split("<style>")[1].split("</style>")[0]; A, B = (mp3(sf.read(f"{n}.wav")[0], f"clips-door2/{n}.mp3") for n in ("door-rough", "door-rough-b"))
h = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The last sound of the film</title><style>{css}</style></head><body><main>
<h1>The last sound of the film</h1><p>Morning. "Beta... subah ho gayi." Every sound stops for 2 seconds. The ball falls. He cries out. Sound only, rough.</p>
<div class="t"><b>Piece 1</b><span>cut dead in the middle of the cry</span>{au(A)}</div><div class="t"><b>Piece 2</b><span>the whole cry, then cut</span>{au(B)}</div>
{"".join(row(*r) for r in R)}<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>'''
open("door.html", "w").write(h); print("em-dashes", h.count("\u2014"))
