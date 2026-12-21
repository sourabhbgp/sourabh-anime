"""listen.html + clips/. bash ../s6/run.sh page.py"""
import sys, html; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
os.chdir(D); os.makedirs("clips", exist_ok=True); e = html.escape; P = json.load(open("plan.json"))
def mp3(x, n): x = x * min(1, .85 / abs(x).max()); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-", "-b:a", "192k", f"clips/{n}.mp3"], input=x.astype("<f8").tobytes(), check=True); return f'<audio controls preload="none" src="clips/{n}.mp3"></audio>'
def scene(f): x = sf.read(f)[0]; k = round(.25 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; return x
ALT = {"m1": ("m1-1", [(.22, 1.06, .1), (1.72, 2.10, 1.24)]), "m2": ("m2-2", [(.05, 1.75, .1)]), "m3": ("m3-1", [(0, .70, .1), (1.80, 2.60, .95)]), "m4": ("m4-2", [(2.20, 3.65, .1)]), "m5": ("m5-2", [(1.45, 2.05, .1), (2.50, 3.85, .80)])}
L = [("m1", "Beta", "Mummy... main...", "low, he has begun; cut where she comes in", "higher, more nervous"), ("m2", "Mummy", "Taiyaari ho gayi, beta?", "tender and slow, half in the wool", "quicker, but \"taiyaari\" sounds like \"kaiyaari\""), ("m3", "Beta", "Haan... ho rahi hai.", "plain, said back to her", "lower and heavier"), ("m4", "Mummy", "Kuch bol rahe the?", "light, really asking", "higher, more surprised"), ("m5", "Beta", "Kuch nahi. Aap tension mat lo.", "\"Kuch nahi\" quick, the rest almost light", "brighter, a longer wait between the two")]
def line(k, f, parts): s = Scene("x", max(t + b - a for a, b, t in parts) + .5, 0); s.line("l", f"takes/{f}", [tuple(p) for p in parts], P[k]["gain"], P[k]["pan"], -18, None); return s.lines["l"]
b = ""
for k, who, txt, n1, n2 in L:
    p = P[k]; t0 = p["parts"][0][2] - .1; f = p["file"][:-4]
    b += f'<h2>{who}: {e(txt)}</h2><div class="t p"><b>My pick</b><span>{e(n1)}</span>{mp3(line(k, p["file"], [(a, c, t - t0) for a, c, t in p["parts"]]), f)}</div><div class="t"><b>Take B</b><span>{e(n2)}</span>{mp3(line(k, ALT[k][0] + ".mp3", ALT[k][1]), ALT[k][0])}</div>'
css = open("../s6/door.html").read().split("<style>")[1].split("</style>")[0] + "details{margin:0 0 6px}summary{cursor:pointer;color:#555;padding:4px 0}"
h = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Beta and Mummy, the new middle</title><style>{css}</style></head><body><main><h1>Beta and Mummy, the new middle</h1><p>He starts to tell her. She talks over him, then asks. He takes it back. Sound only, 21 seconds, 4 longer than now.</p><div class="t p"><b>The whole scene</b><span>the new part starts at 0:06</span>{mp3(scene("s4-r6.wav"), "scene-new")}</div><details><summary>The scene in the film now</summary><div class="t">{mp3(scene("../s4/s4-r4.wav"), "scene-now")}</div></details>{b}<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>'
open("listen.html", "w").write(h)
