#!/usr/bin/env python3
"""listen.html: the full mix, each scene as its own clip, and the posted reel's same scene beside it (the floor).
Posted scene times = 13.90 + the posted voice-track scene times (video-v9b/voice/assembly-b.json)."""
import json, os, subprocess, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import AUDIO, OLD

TL = json.load(open(os.path.join(AUDIO, "timeline.json")))
CL = os.path.join(AUDIO, "clips/")
REF = os.path.join(OLD, "out/final-instagram-c.mp4")
B = {"HOOK": (0.0, 13.90), "S1": (13.90, 33.07), "S3": (47.31, 56.18), "S4": (56.18, 68.18), "S5": (68.18, 89.24),
     "S6": (89.24, 103.24), "S7": (103.24, 120.10), "S8": (120.10, 128.0)}   # posted reel C (S8 without the CTA)
for k, (a, b) in B.items():
    out = CL + f"posted-{k.lower()}.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-to", str(b), "-i", REF, "-vn", "-c:a", "libmp3lame", "-b:a",
                    "192k", out], check=True)

WHAT = {
    "HOOK": "The posted hook audio, unchanged (cut at 13.90 s as posted).",
    "S1": "Morning hall: the narrator as posted, her door, the twirl, his 'Haan haan', 'Beta,' clean, then 'mujhe mandir tak le...' from inside his earbud under the game. Mummy's theme (Touching Moments Two) enters under the narrator.",
    "S2": "The silent door beat, then the way to the temple and back: the lane (a far cooker, a far horn) as the theme thins, the auto that does not stop, the road in the heat, the temple steps and far bells, one bell ring, and at her own front door her tired breath, the pallu, the bangles, and the theme back softly on her smile.",
    "S3": "The sweets: the bell's tail, the front door, his laugh on the call, her line, his 'Rakh do wahin' and the 2.8 s crossfade into the sad bed (Sad Trio). The box tap stays dry. His far laugh as the shot opens out.",
    "S4": "The wishes, silent: fan, clock, his far laugh as she looks up, the screen-off click, the bed carries it.",
    "S5": "The scold from both sides: 'gajar ka' on her, 'halwa? Aaj toh...' far through his door, his shout close, the rest through the doorway as in the hook, the hook's swell, clang and ring, the post-clang quiet, the beep, the cover, the plate, her 'Khaana rakh diya hai'.",
    "S6": "Her room at night: switch, a far dog and scooter, then her morning theme returns slowed inside the bed at S6-04. Nothing on the tear. The long hold.",
    "S7": "The loud game, the buzz, Neha's voice note through the phone, headphones off, the grey echoes, the clang alone, the cover lifted, his hands on his head. Sad Trio comes back up as the headphones come off.",
    "S8": "The clock, the narrator, the first phrase of her theme under him, the night wide, 2 s tail.",
}
POSTED = {"S2": "The posted S2 was the Ask Maps scene (cut from the film): no comparison clip.",
          "S8": "The posted S8 clip stops before the follow ask (the film has no ask)."}
sc = TL["scenes"]; names = list(sc)
rows = []
for i, s in enumerate(names):
    a = sc[s]; b = sc[names[i + 1]] if i + 1 < len(names) else TL["total"]
    posted = (f'<div class="ref"><span>Posted reel, same scene</span><audio controls preload="none" src="clips/posted-{s.lower()}.mp3"></audio></div>'
              if s in B else "") + (f'<p class="note">{html.escape(POSTED[s])}</p>' if s in POSTED else "")
    rows.append(f'''<section><h2>{s} <small>{a:.2f} to {b:.2f} s ({b - a:.1f} s)</small></h2><p>{html.escape(WHAT[s])}</p>
<div class="ours"><span>Film audio v5</span><audio controls preload="none" src="clips/{s.lower()}.mp3"></audio></div>{posted}<div class="v1"><span>v4 (before the QA trims)</span><audio controls preload="none" src="clips/v4/{s.lower()}.mp3"></audio></div></section>''')
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Film 02 audio v5</title><style>
:root{{--bg:#f7f5f2;--fg:#1d1b19;--mut:#6b655e;--card:#fff;--line:#e2ddd6;--acc:#9a3b2f}}
@media (prefers-color-scheme:dark){{:root{{--bg:#161412;--fg:#ece7e1;--mut:#a39b92;--card:#211e1b;--line:#38332e;--acc:#e08a7a}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 system-ui,sans-serif}}
main{{max-width:860px;margin:0 auto;padding:24px 16px 64px}}h1{{font-size:26px;margin:0 0 4px}}
.lead{{color:var(--mut);margin:0 0 20px}}section,.full{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:14px 0}}
h2{{font-size:19px;margin:0 0 6px}}h2 small{{color:var(--mut);font-weight:400;font-size:14px}}p{{margin:0 0 10px}}
audio{{width:100%;margin-top:4px}}.ours span,.ref span{{font-size:13px;color:var(--mut);display:block;margin-top:6px}}
.ref span{{color:var(--acc)}}.v1{{opacity:.75}}.v1 span{{font-size:13px;color:var(--mut);display:block;margin-top:6px}}.note{{font-size:14px;color:var(--mut)}}</style></head><body><main>
<h1>Mummy ka Birthday, part 1: film audio v5</h1>
<p class="lead">v5: the QA trims (189.7 s, was 233.2), and the sad bed back in the kitchen: deep under the call and the shout, a true 1 s hole after the scold, back over the fall, out only where his game is heard. The temple trip of v4 stays, tightened. It fades out smoothly where an action has its own sound (never with his game, and the kitchen scold plays as the hook did) and comes back where the feeling needs it. Same reel four score, about -14 LUFS, his laugh on the call. The complete audio for approval: voices (the posted reel's approved takes), room sound, foley, music.
{TL["total"]:.1f} s; the picture ends at {TL["picture_end"]:.1f} s and the bed tails out 2 s. Each scene has the posted reel's same scene beside it.</p>
<div class="full"><h2>Full mix, v5</h2><audio controls preload="none" src="clips/film-audio-v5.mp3"></audio></div>
<div class="full v1"><h2>Full mix, v4</h2><audio controls preload="none" src="clips/v4/film-audio-v4.mp3"></audio></div>
<div class="full v1"><h2>Full mix, v3</h2><audio controls preload="none" src="clips/v3/film-audio-v3.mp3"></audio></div>
<div class="full v1"><h2>Full mix, v2 (music continuous)</h2><audio controls preload="none" src="clips/v2/film-audio-v2.mp3"></audio></div>
<div class="full v1"><h2>Full mix, v1 (kept for comparison)</h2><audio controls preload="none" src="clips/v1/film-audio-v1.mp3"></audio></div>
{"".join(rows)}
</main></body></html>'''
open(os.path.join(AUDIO, "listen.html"), "w").write(page)
print("listen.html written")
