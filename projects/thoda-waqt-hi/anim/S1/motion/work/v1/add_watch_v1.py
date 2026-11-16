# inserts the "Motion v1" section at the top of watch.html, above the pilot (re-reads the page; idempotent)
import json, html
from pathlib import Path
P = Path(__file__).resolve().parents[3] / "watch.html"
page = P.read_text()
if 'data-key="m1"' in page:
    raise SystemExit("already there")
sh = {s["shot"]: s for s in json.load(open(P.parent / "timing-shots-vA.json"))["shots"]}
ck = json.load(open(Path(__file__).resolve().parent / "checks.json"))
what = {
    1: "Leaves of the big tree at the top, the trees and flowering tree on the right, the house plants and the kerb grass sway left; rain slants left; rings on the road.",
    2: "Her hair tips and skirt hem drift left with the gust (the drawing is already blown left); tree leaves top left, the creeper, the potted plant and the bush behind the wall sway; drips from her umbrella rim land with rings; rain behind them by depth.",
    3: "The creeper at the top, the potted plant on the left and the lit bush behind the gate sway; drops form on her umbrella rim and fall; rain behind him, her umbrella and her jacket.",
    4: "Pilot motion (his wet hair tips barely stir, drips off his hair and chin, rings behind him) plus the creeper at the top and the bush on the right swaying.",
    5: "Her skirt hem sways left (pinned at the waist, legs still); the bushes behind her sway; two drops fall from his fingertips and ring on the road.",
    6: "The creeper at the top, the plant on the left and the bush on the right sway; drops fall from her umbrella rim; rain behind him.",
    7: "Extreme close-up: big soft drops pass in front of the lens (never over his eyes or brows); drops swell at his hair tips and let go, stopping above the brows. No plant or loose hair in frame.",
    8: "The creeper on the house, the flower bed on the wall and the potted plants sway; rings on the road and the pavement (none under her umbrella).",
    9: "Rain and rings across the whole puddle; the reflected plants stay still (the water carries them).",
    10: "Tree leaves at the top, the flowering trees on the left and the bushes on the right sway; a drop lets go from his fingertips at 20.48 (the drip sound) and rings on the road.",
    11: "The creeper at the top, the tree on the right and the flower bushes behind the wall sway; rings on the lane.",
    12: "The tree canopy at the top, the creeper over the porch and the bush on the wall sway through his fall; rings on the road.",
    13: "Pilot motion (rain from above, rings, the knee ripples) plus the creeper, the potted plants and the flower bed on the wall swaying.",
    14: "Rain on the lane behind, more near drops in front of him, rings on the wet road. Nothing here that wind would move (no plant, no loose hair).",
    15: "S1-08b3 to S1-08c3 (the suppressed cry). The potted plant and the flowering bush sway; rings; rain. The camera never stops: the push slows into a 0.75% a second creep and keeps creeping through the cut and the ring-out to the last frame.",
}
rows = ""
for n, s in sh.items():
    c = ck.get(f"shot{n}", {})
    moves = ", ".join(f'{m["layer"]} {m["peak_travel_px"]} px' for m in c.get("moving_layers", []) if m["peak_travel_px"] > 0)
    rows += (f'<tr data-s="{s["start"]}" data-e="{s["end"]}"><td><button>{n}</button></td><td>{", ".join(s["ids"])}</td>'
             f'<td>{s["start"]:.2f}</td><td>{s["length"]:.2f}</td><td>{html.escape(what[n])}'
             f'{" <i>(peak travel: " + html.escape(moves) + ")</i>" if moves else ""}</td></tr>')
sec = f'''<div class="sec" data-key="m1"><h2 style="margin:0 0 10px">Motion v1: rain everywhere, visible breeze</h2>
<div class="top"><video src="S1-motion-v1.mp4?m1" controls preload="auto"></video>
<div><div class="now">-</div><p>Every shot now has the light rain on one clock: it never fades at a join and keeps falling after the cut.<br>
The breeze blows to picture LEFT for the whole scene (her drawn hair and skirt already lean left). Leaves, creepers, potted plants and flowering bushes sway with it as cut-out layers; her hair and hem move on the same gust; his soaked hair and tee barely move.<br>
The ending never holds a still picture: the last push slows into a slow creep that runs to the last frame. The final frames are now S1-08b3 and S1-08c3.<br>
30 fps copy: <a href="S1-motion-v1-30fps.mp4">S1-motion-v1-30fps.mp4</a>. Report: motion/REPORT-v1.md.</p></div></div>
<table><tr><th>shot</th><th>frames</th><th>start</th><th>length</th><th>what moves</th></tr>{rows}</table></div>
'''
i = page.index('<div class="sec" data-key="mp">')
P.write_text(page[:i] + sec + page[i:])
print("added")
