"""Adds "New: scene 8, real grief" on top of listen.html. bash run.sh page_cry.py (once)"""
import sys, html; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("clips-cry", exist_ok=True); m = pl.Meter(SR, block_size=.2); e = html.escape
R = [("Papa breaks, no words", "", [("papa-cry-12", 0, 8.0, "in the piece. Two broken sobs, then long falling crying in two runs"), ("papa-cry-11", 4.1, 9.3, "deepest and ugliest, his voice cracks high; rougher, less smooth"), ("papa-cry-8", 1.0, 8.5, "several starts, then he cannot stop"), ("papa-cry-10", .1, 7.95, "held in with a closed mouth, then it gets out"), ("papa-cry-7", 0, 5.9, "low, short bursts, nearer to speaking voice")]),
 ("Papa, with \"Beta...\" inside it", "Son...", [("papa-beta-6", .9, 9.55, "held in, a cracked, low Beta, then full crying"), ("papa-beta-4", 0, 9.3, "Beta drawn out, clear; long stops between the sobs"), ("papa-beta-7", .8, 7.6, "Beta early and low; much breath between the sobs")]),
 ("Mummy, no words", "", [("mum-cry-5", 4.35, 10.6, "in the piece. Pressed in with a closed mouth, then it gets out, low"), ("mum-cry-6", .12, 5.3, "the strongest alone; together with Papa it can be mistaken for laughing"), ("mum-cry-8", 0, 6.5, "low, more breath in it"), ("mum-cry-7", .12, 5.0, "higher, quicker sobs")]),
 ("Bhaiya... ek over?", "Brother... one over? To the empty room", [("sis-empty-1", 0, 2.3, "in the piece. Plain, the same rise as in scene 1, lower and slower"), ("sis-empty-5", 0, 1.56, "nearest to scene 1, almost no wait"), ("sis-empty-6", 0, 2.0, "a small wait after Bhaiya"), ("sis-empty-3", .12, 2.1, "flat, hardly a question")])]
def mp3(x, n, ch=1): subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "f64le", "-ar", str(SR), "-ac", str(ch), "-i", "-", "-b:a", "160k", n], input=x.astype("<f8").tobytes(), check=True); return n
def clip(t, a, b, p="takes/", n=None):
    x = fade(filt(load(f"{p}{t}.mp3", a, b), 85, "high"), .01, .06); x = np.pad(x, int(.1 * SR)); x *= db(-18 - m.integrated_loudness(x)); return mp3(tame(x, -2), f"clips-cry/{n or t}.mp3")
au = lambda s: f'<audio controls preload="none" src="{s}"></audio>'
def row(w, en, T): return f"<h3>{e(w)}</h3>" + (f"<p>{e(en)}</p>" if en else "") + "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{"My pick" if i == 0 else "Take " + "ABCDEF"[i]}</b><span>{e(n)}</span>{au(clip(t, a, b))}</div>' for i, (t, a, b, n) in enumerate(T))
piece = mp3(sf.read("grief-rough.wav")[0], "clips-cry/grief-rough-b.mp3", 2); old = clip("chhoti-1", 0, 1.8, "../../voice/s1/takes/", "scene1-ek-over")
H = "".join(row(*r) for r in R) + f'<div class="t"><b>Scene 1</b><span>"Bhaiya, ek over!" as she says it there, to compare</span>{au(old)}</div>'
new = f'''<h2>New: scene 8, real grief</h2><p>A rough piece, 25 seconds: she asks him to eat, silence, Papa breaks, Mummy under him, then the little one at the empty room. The film's own piano under it.</p>
<div class="t p"><b>Rough piece</b><span>please hear this one first</span>{au(piece)}</div>{H}
'''
h = open("listen.html").read(); assert "real grief" not in h and h.count("<h2>1. ") == 1
h = h.replace("except in the first pair.", "except in the rough piece and the scene 4 pair.").replace("<h2>1. ", new + "<h2>1. ")
open("listen.html", "w").write(h); print("em-dashes", h.count("\u2014"), "clips", len(os.listdir("clips-cry")))
