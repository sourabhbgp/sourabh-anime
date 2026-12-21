"""Clips of the three takes per line (same loudness) and listen.html. Run from sound/s3, packages as build_s3.py"""
import os, html; from lib345 import *
os.chdir(HERE); os.makedirs("clips", exist_ok=True); m = pl.Meter(SR, block_size=.2)
J = {"s3": 6.0, "s4": 19.6, "s5": 37.1}
# scene, time in the scene, key, words, what they mean, who, [(take, from, to, note)] the pick first
R = [("s3", 1.50, "jao", "Ab so jao, beta.", "Go to sleep now, son. Papa, sleepy, from the door", [("papa-jao-5", .1, 1.75, "slow and fond, full voice"), ("papa-jao-4", .05, 1.65, "a little quicker, higher"), ("papa-jao-3", 0, 1.8, "sleepiest, but half a whisper")]),
 ("s3", 3.61, "yawn", "(Papa's small yawn)", "", [("papa-yawn-1", .08, .98, "short"), ("papa-yawn-2", .08, 1.12, "bigger, higher"), ("papa-yawn-3", 1.1, 2.1, "lower, nearly a sigh")]),
 ("s3", 4.35, "agar", "Papa... agar nahi hua toh?", "Papa... and if it does not happen?", [("beta-agar-1", .15, 3.45, "the real wait after Papa, stays open at the end"), ("beta-agar-2", .05, 3.3, "lower, more tired"), ("beta-agar-3", 2.25, 5.2, "brighter, more like a plain question")]),
 ("s3", 7.84, "aisa", "Aisa sochte bhi nahi.", "Don't even think like that", [("papa-aisa-4", .2, 2.1, "softest, a smile in it"), ("papa-aisa-2", 0, 1.75, "quicker, a bit firm"), ("papa-aisa-5", .2, 2.55, "slowest")]),
 ("s3", 9.95, "tum", "Tum kar loge.", "You will do it", [("papa-tum-2", .12, 1.45, "falls gently"), ("papa-tum-1", .12, 1.5, "more lift on tum"), ("papa-tum-3", 0, 1.5, "sleepier, thinner voice")]),
 ("s4", .35, "ask", "Mummy... thodi der aapke paas baith jaaun?", "Can I sit with you for a while?", [("beta-ask-5", 0, 3.42, "plain and low, every word clear"), ("beta-ask-4", 0, 3.75, "longer wait after Mummy"), ("beta-ask-3", .05, 3.35, "more tired, rough voice")]),
 ("s4", 3.88, "aao", "Aao na, beta.", "Come, son. Mummy, glad at once", [("mum-aao-3", 3.44, 4.7, "said straight after his line, quick and glad"), ("mum-aao-1", .1, 1.65, "calmer"), ("mum-aao-2", .1, 1.55, "higher, happier")]),
 ("s4", 8.06, "test", "Test ka result aaya?", "Did the test result come?", [("mum-test-3", .05, 1.4, "least weight on result"), ("mum-test-4", 0, 1.35, "about the same, lifts more at the end"), ("mum-test-5", 0, 1.35, "lightest, a bit higher")]),
 ("s4", 10.11, "abhi", "Abhi nahi aaya.", "Not yet. The lie", [("beta-abhi-1", .02, 1.45, "flat, quiet"), ("beta-abhi-2", 0, 1.2, "quicker, lower"), ("beta-abhi-3", 1.62, 3.05, "a bit heavier")]),
 ("s4", 11.57, "tension", "Aa jayega. Aap tension mat lo.", "It will come. Don't you worry", [("beta-tension-2", 0, 2.25, "calm and low, the clearest Aa jayega; not the lightest"), ("beta-tension-3", 2.84, 4.95, "the one in the mix before; brightest, but can be heard as Aaj aayega"), ("beta-tension-1", .03, 2.2, "in between, same risk"), ("beta-tension-5", 0, 2.3, "new, light and warm, same risk")]),
 ("s5", .10, "over", "Bhaiya, ek over?", "Brother, one over? The little sister", [("sis-over-4", 0, 1.5, "hopeful, quick"), ("sis-over-5", 0, 1.35, "quickest, higher"), ("sis-over-1", 0, 1.85, "slower")]),
 ("s5", 1.55, "snap", "Dikhta nahi? Padh raha hoon!", "Can't you see? I'm studying!", [("beta-snap-4", .02, 1.85, "already falling on the second half"), ("beta-snap-5", 0, 1.75, "angrier to the end"), ("beta-snap-3", 1.95, 4.1, "longest gap, heavier")]),
 ("s5", 8.26, "bola", "Aapne bola tha, kisi ko nahi.", "You said: to nobody", [("sis-bola-2", 0, 2.6, "smallest and most serious"), ("sis-bola-1", 0, 2.55, "a little firmer"), ("sis-bola-3", 0, 2.5, "a little brighter")]),
 ("s5", 10.95, "kisi", "Tum 'kisi' thodi ho.", "You are not 'nobody'", [("beta-kisi-1", .02, 1.6, "low, a small smile on thodi"), ("beta-kisi-2", .1, 1.7, "about the same, slower"), ("beta-kisi-3", 2.76, 4.5, "brighter")]),
 ("s5", 12.96, "mann", "Ab khelne ka mann nahi karta.", "I don't feel like playing any more", [("beta-mann-2", 0, 2.05, "flattest, as if it were nothing"), ("beta-mann-1", 0, 2.1, "a little more feeling"), ("beta-mann-3", .35, 2.6, "slow and tired")])]
def clip(sc, t, a, b):
    x = fade(filt(load(f"../{sc}/takes/{t}.mp3", a, b), 85, "high"), .01, .05); x = np.pad(x, int(.1 * SR)); x *= db(-18 - m.integrated_loudness(x)); x = tame(x, -2); n = f"clips/{sc}-{t}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", n], input=x.astype("<f8").tobytes(), check=True); return n
mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"; H = []; e = html.escape
MOM = [(0, "The last 6 seconds of scene 2 as you approved it: the plate pushed away, the far ladle, the quiet room."), (6, "Scene 3, night, his room. A finger along one line of the book. No music in this scene."), (7.5, "Papa from the door, sleepy. At once the book is dragged over the 51."), (9.4, "A chair creaks, Papa yawns."), (10.3, "He asks. Then a short silence."), (13.8, "Papa answers, mends the shawl, shuts the book softly. \"Tum kar loge.\""), (17.0, "He is alone, mouth open: only the night room, 2.6 seconds."),
       (19.6, "Scene 4 starts on a cut: dusk, birds, children far off, Mummy's needles. The needles stop when he says Mummy."), (25.4, "He lies on her arm. The same piano comes back, on the very next note after the one where it stopped in scene 2. His long breath out."), (27.1, "A short breath in, to say it. She asks first."), (29.7, "The lie, then the put-on smile: \"Aap tension mat lo.\""), (34.7, "He gets up and goes, the piano goes with him. Two needle clicks, then nothing."),
       (37.1, "Scene 5 starts on a cut: the little one at his door. He snaps. No music in this scene."), (40.3, "Nothing for over two seconds: only the room."), (43.1, "The bat slides off the almirah. A two-wheeler very far away. The bat's toe touches the tile."), (45.4, "The two of them, close."), (50.1, "\"Ab khelne ka mann nahi karta.\" Then only the room to the end.")]
for sc, t, k, w, en, T in R:
    c = "".join(f'<div class="t{" p" if i == 0 else ""}"><b>{"My pick" if i == 0 else "Take " + "ABCD"[i]}</b><span>{e(n)}</span><audio controls preload="none" src="{clip(sc, f, a, b)}"></audio></div>' for i, (f, a, b, n) in enumerate(T))
    H.append(f'<h3>{e(w)}</h3><p class="s"><button data-t="{J[sc] + t - .4:.1f}">{mm(J[sc] + t)}</button>Scene {sc[1]}. {e(en)}</p><div class="g">{c}</div>')
L = "".join(f'<li><button data-t="{t}">{mm(t)}</button>{e(x)}</li>' for t, x in MOM)
open("listen.html", "w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 16, scenes 3, 4 and 5: sound only</title><style>
body{{margin:0;background:#f6f5f2;color:#22252a;font:17px/1.5 system-ui,sans-serif}}main{{max-width:700px;margin:0 auto;padding:32px 20px 60px}}h1{{font-size:24px;margin:0 0 6px}}h2{{font-size:20px;margin:36px 0 4px}}h3{{font-size:18px;margin:26px 0 2px}}p{{margin:0 0 10px}}
audio{{width:100%;margin:6px 0 10px}}ol{{padding:0;list-style:none;margin:0}}li{{margin:0 0 8px}}button{{font:inherit;font-variant-numeric:tabular-nums;background:#e4e1da;border:0;border-radius:6px;padding:1px 8px;margin-right:8px;cursor:pointer}}
.t{{padding:8px 12px;border-radius:8px;margin:0 0 6px;background:#eceae4}}.t.p{{background:#dfeadb}}.t b{{margin-right:10px}}.t span{{color:#555}}.t audio{{height:34px;margin:4px 0 0}}</style></head><body><main>
<h1>Scenes 3, 4 and 5: sound only</h1><p>There is no picture yet. The end of scene 2 runs into the three new scenes, 53 seconds. Tap a time to jump there.</p>
<audio id="a" controls preload="auto" src="s3-s4-s5-listen.wav"></audio><ol>{L}</ol>
<h2>Every line, its takes</h2><p>Green is the one in the mix. If you like another one better, say the line and the letter. The clips are dry, all at one loudness.</p>{"".join(H)}
<script>const A=[...document.querySelectorAll("audio")];A.forEach(x=>x.onplay=()=>A.forEach(y=>y!==x&&y.pause()));const a=document.getElementById("a");document.querySelectorAll("button").forEach(b=>b.onclick=()=>{{a.currentTime=+b.dataset.t;a.play()}});</script></main></body></html>''')
print("clips", len(os.listdir("clips")), "em-dashes", open("listen.html").read().count("\u2014"))
