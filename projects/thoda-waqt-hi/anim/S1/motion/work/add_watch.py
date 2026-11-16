# inserts the "Motion pilot" section at the top of watch.html (re-reads the page; idempotent)
import json, html
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "watch.html"
page = P.read_text()
if 'data-key="mp"' in page:
    raise SystemExit("already there")
sh = {s["shot"]: s for s in json.load(open(P.parent / "timing-shots-vA.json"))["shots"]}
what = {2: "Rain in three depths (far fine, mid, near soft) slanting left to right, behind him and her by depth; rain rings and small splashes on the wet road (none on the dry patch under her umbrella); drips form on her umbrella rim, swell, let go and land with a small ring (one lets go at 2.20, right after the shot is in); her hair tips and skirt hem drift a little to the right in the breeze (held drawings, tips up to 7 px, hem up to 5 px); his hair still.",
        4: "Rain behind him (far, mid) and a few soft near streaks in front, never on his face; drips form at his hair tips and chin and fall (the chin drop lets go at 6.62, right after the shot is in; none during the c to d change); only his outer wet hair tips stir (up to 4 px), the fringe on his face does not move; rings on the lane behind him. No blink: the plate has no closed-eye drawing.",
        13: "Rain seen from above, falling away from the camera; rain rings and splashes all over the wet road; on the splash (24.57) ripples spread from both knees, then small ripples keep coming from him (drips off him into the water)."}
rows = ""
for n, s in sh.items():
    tag = "<b>MOTION</b> " + what[n] if n in what else "unchanged (version A)"
    rows += (f'<tr data-s="{s["start"]}" data-e="{s["end"]}"><td><button>{n}</button></td><td>{", ".join(s["ids"])}</td>'
             f'<td>{s["start"]:.2f}</td><td>{s["length"]:.2f}</td><td>{html.escape(tag, quote=False).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")}</td></tr>')
sec = f'''<div class="sec" data-key="mp"><h2 style="margin:0 0 10px">Motion pilot: rain, light wind (shots 2, 4 and 13; everything else is version A unchanged)</h2>
<div class="top"><video src="S1-motion-pilot.mp4?mp1" controls preload="auto"></video>
<div><div class="now">-</div><p>One weather system on one clock: light steady rain, a light breeze from picture left to right with slow gusts. Not a storm.<br>
Shot clips: <a href="S1-motion-pilot-shot02-S1-01.mp4">shot 2 (S1-01)</a>, <a href="S1-motion-pilot-shot04-S1-03cd.mp4">shot 4 (S1-03c/d)</a>, <a href="S1-motion-pilot-shot13-S1-07t.mp4">shot 13 (S1-07t)</a>.<br>
Pilot only: the rain is on these three shots, so it fades in and out with them at their joins. Once you approve the look, every shot gets it and the rain then runs unbroken through every join.<br>
Checks: faces untouched (0 changed pixels on eyes, brows, nose, mouth); rain never on eyes or mouth; hair tips under 1 px per drawing (limit 7); rain positions come from the scene clock only.</p></div></div>
<table><tr><th>shot</th><th>frames</th><th>start</th><th>length</th><th>what moves</th></tr>{rows}</table></div>
'''
i = page.index('<div class="sec" data-key="a">')
P.write_text(page[:i] + sec + page[i:])
print("added")
