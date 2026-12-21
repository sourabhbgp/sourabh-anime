"""Clips (same loudness) and listen.html. bash run.sh page6.py"""
import sys, html; sys.path.insert(0, "../s3")
from lib345 import *
from cutlist import C
os.chdir(f"{HERE}/../s6"); m = pl.Meter(SR, block_size=.2); e = html.escape
C = {**C, "sis-result-hook": (.04, 2.9), "papa-toot-1": (1.80, 5.90), "papa-toot-3": (1.10, 5.45), "papa-toot-2": (1.45, 5.30), "papa-toot-4": (2.60, 7.10), "papa-toot-5": (2.40, 6.65), "papa-toot-6": (1.30, 4.90), "beta-neend-2": (4.35, 6.70), "beta-neend-1": (1.25, 3.80), "beta-neend-3": (1.22, 3.55)}
R = [("Yeh kisne utaara?", "Who took this down? Papa, smiling, low: the little one sleeps beside him", [("papa-kisne-3", "softest, a smile that lifts at the end"), ("papa-kisne-1", "lowest; the last word is a little swallowed"), ("papa-kisne-2", "more play in it, higher")]),
 ("Usne khud de diya.", "He gave it himself. Mummy, plain, a small fond surprise", [("mum-khud-3", "said as an answer to Papa's question, a little slower"), ("mum-khud-1", "plainest, quicker"), ("mum-khud-2", "flattest; khud is less clear")]),
 ("Khud?", "Himself? Papa, one word, the smile is leaving", [("papa-khud-3", "said straight after Mummy's line; short, lifts"), ("papa-khud-2", "about the same, drier"), ("papa-khud-1", "softer and longer, but half a breath")]),
 ("Main baat karta hoon. Exam hi toh hai.", "I'll talk to him. It is only an exam. Papa, warm, sure", [("papa-baat-2", "lowest and steadiest"), ("papa-baat-1", "a little lighter"), ("papa-baat-3", "slower, lifts a lot on exam: nearer to a lesson")]),
 ("So gaya. Subah.", "He's asleep. In the morning. Papa at the door, tender, content", [("papa-sogaya-2", "warm; subah is clearest"), ("papa-sogaya-1", "lower, more tired"), ("papa-sogaya-3", "slowest, half a breath")]),
 ("Beta... subah ho gayi.", "Son... it's morning. Papa, happy, no worry at all", [("papa-subah-2", "bright and brisk, even"), ("papa-subah-1", "about the same, a bit higher"), ("papa-subah-3", "beta lifts a lot, more like a question")]),
 ("Papa... bhaiya ka result aa gaya.", "Papa... brother's result has come. The hook's own take, used again", [("sis-result-hook", "the approved take, nothing new recorded")]),
 ("Papa... thoda sa kha lo.", "Papa... eat a little. The sister, small and careful", [("sis-khalo-1", "every word clear, a long wait after Papa"), ("sis-khalo-2", "smallest and lowest, but thoda sa can be heard as thoda sab"), ("sis-khalo-3", "slowest, same risk")]),
 ("(Papa breaks, no words)", "Breath only: it catches, is held, and comes out in pieces", [("papa-toot-1", "catches twice, held, a long falling breath, held, catches again"), ("papa-toot-3", "five quick short breaths, the most shaking"), ("papa-toot-2", "one big breath in, held, then three small ones out"), ("papa-toot-4", "extra round: longer breaths, nearer to a sigh"), ("papa-toot-5", "extra round: small, with one long held stop"), ("papa-toot-6", "extra round: quick and light")]),
 ("(Beta turns over, asleep)", "One quiet breath in and out. The bed and quilt sounds come in the mix", [("beta-neend-2", "calmest: slow in, slow out"), ("beta-neend-1", "longer breath out"), ("beta-neend-3", "heavier breath in")])]
OPT = ("Paper ka result aaya, beta?", "Has the exam paper's result come, son?", [("mum-paper-2", "the one in the new mix: lowest, clearly a question"), ("mum-paper-1", "about the same"), ("mum-paper-3", "quickest, aaya is a little slurred")])
def mp3(x, n, ch=1): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", str(ch), "-i", "-", "-b:a", "160k", n], input=x.astype("<f8").tobytes(), check=True); return n
def clip(t):
    a, b = C[t]; x = fade(filt(load(f"takes/{t}.mp3", a, b), 85, "high"), .01, .05); x = np.pad(x, int(.1 * SR)); br = "toot" in t or "neend" in t
    x *= db((-26 if "neend" in t else -23 if br else -18) - m.integrated_loudness(x)); return mp3(tame(x, -2), f"clips/{t}.mp3")
def seg(f, n): x = sf.read(f)[0][5 * SR:round(13.1 * SR)].copy(); k = 960; x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]; return mp3(x, n, 2)
def row(w, en, T, first="My pick"): return f'<h3>{e(w)}</h3><p>{e(en)}</p>' + "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{first if i == 0 else "Take " + "ABCDEF"[i]}</b><span>{e(n)}</span><audio controls preload="none" src="{clip(t)}"></audio></div>' for i, (t, n) in enumerate(T))
top = f'''<div class="t"><b>Now</b><span>"Result aaya, beta?" The locked sound</span><audio controls preload="none" src="{seg("../s4/s4-r4.wav", "clips/mix-old.mp3")}"></audio></div>
<div class="t p"><b>New</b><span>"Paper ka result aaya, beta?" Everything else is the same</span><audio controls preload="none" src="{seg("../s4/s4-r5-option.wav", "clips/mix-new.mp3")}"></audio></div>'''
open("listen.html", "w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 16, the ending: voices only</title><style>
body{{margin:0;background:#f6f5f2;color:#22252a;font:17px/1.5 system-ui,sans-serif}}main{{max-width:700px;margin:0 auto;padding:32px 20px 60px}}h1{{font-size:24px;margin:0 0 6px}}h2{{font-size:20px;margin:36px 0 4px}}h3{{font-size:18px;margin:26px 0 2px}}p{{margin:0 0 10px}}
audio{{width:100%}}.t{{padding:8px 12px;border-radius:8px;margin:0 0 6px;background:#eceae4}}.t.p{{background:#dfeadb}}.t b{{margin-right:10px}}.t span{{color:#555}}.t audio{{height:34px;margin:4px 0 0}}</style></head><body><main>
<h1>The ending: voices only</h1><p>No room, music or picture yet, except in the first pair.</p>
<h2>1. Scene 4: which question from Mummy?</h2><p>The same 8 seconds of the finished sound, old words and new words. The locked sound is untouched. Say old or new.</p>{top}
{row(*OPT, first="In the mix")}
<h2>2. Scenes 6 to 8, every line</h2><p>Green is my pick. If you like another one better, say the line and the letter. The clips are dry, spoken lines all at one loudness.</p>{"".join(row(*r) for r in R)}
<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));</script></main></body></html>''')
print("clips", len(os.listdir("clips")), "em-dashes", open("listen.html").read().count("\u2014"))
