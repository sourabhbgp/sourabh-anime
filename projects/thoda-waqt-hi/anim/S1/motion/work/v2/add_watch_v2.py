# inserts the "Motion v2" section at the top of watch.html, above motion v1 (re-reads the page; idempotent)
import json, html
from pathlib import Path
P = Path(__file__).resolve().parents[3] / "watch.html"
page = P.read_text()
if 'data-key="m2"' in page:
    raise SystemExit("already there")
sh = {s["shot"]: s for s in json.load(open(P.parent / "timing-shots-vA.json"))["shots"]}
ck = json.load(open(Path(__file__).resolve().parent / "checks.json"))
hv = json.load(open(Path(__file__).resolve().parent / "hair-vis.json"))
what = {
    1: "Wide: the big tree, the trees on the right, the house plants and the kerb grass sway left twice as far; rain slants a bit more.",
    2: "Her hair and skirt hem blow left twice as far; his hair (at the gate) stirs on top; leaves, creeper, potted plant and bush sway.",
    3: "His close-up: the outer strands and tips of his wet hair blow left and settle, the mass a little; the creeper and plants sway.",
    4: "His close-up by the lane: hair strands and tips blow left (new full hair layer); drips from his hair and chin; creeper and bush sway.",
    5: "Her skirt hem sways left twice as far; bushes behind her sway; drops from his fingertips.",
    6: "His close-up under her umbrella: the hair blows left at the sides and top; creeper and plants sway; umbrella-rim drips.",
    7: "Extreme close-up: the wet strands above his brows sway left (eyes and brows untouched); near drops pass the lens.",
    8: "The creeper, flower bed and potted plants sway twice as far; his hair stirs (small, at the gate).",
    9: "The puddle: rain and rings only (the reflection stays still).",
    10: "Tree leaves, flowering trees and bushes sway twice as far; the drip at 20.48.",
    11: "His wide by the gate: his hair blows left; the creeper, the tree and the flower bushes sway.",
    12: "The fall: his bowed head's hair blows left through all three drawings; canopy, creeper and bush sway.",
    13: "The kneel from above: his hair stirs; the creeper, potted plants and flower bed sway; knee ripples.",
    14: "His hands: rain and rings (nothing here that wind would move).",
    15: "NEW final drawings S1-08b4q (push) and S1-08c4q (final frame): the quiet cry. His hair blows left over his bowed head (face untouched); the potted plant and bush sway; the camera creeps to the last frame.",
}
rows = ""
for n, s in sh.items():
    c = ck.get(f"shot{n}", {})
    h = hv.get(f"shot{n}", {})
    moves = ", ".join(f'{m["layer"]} {m["peak_travel_px"]} px' for m in c.get("moving_layers", []) if m["peak_travel_px"] > 0)
    ids = ["S1-08b4q", "S1-08c4q"] if n == 15 else s["ids"]
    hair = f'; his hair changes {h["hair_changed_0p5s"]:,} px in 0.5 s' if h.get("his_hair") else ""
    rows += (f'<tr data-s="{s["start"]}" data-e="{s["end"]}"><td><button>{n}</button></td><td>{", ".join(ids)}</td>'
             f'<td>{s["start"]:.2f}</td><td>{s["length"]:.2f}</td><td>{html.escape(what[n])}'
             f'{" <i>(peak travel: " + html.escape(moves + hair) + ")</i>" if moves else ""}</td></tr>')
sec = f'''<div class="sec" data-key="m2"><h2 style="margin:0 0 10px">Motion v2: stronger wind</h2>
<div class="top"><video src="S1-motion-v2.mp4?m2" controls preload="auto"></video>
<div><div class="now">-</div><p>The wind is twice as strong everywhere: leaves, creepers, plants, her hair and skirt travel twice as far and flutter faster, and the rain slants a bit more. Wind still blows to picture LEFT.<br>
His hair now moves in every shot where it is seen (close-ups, wides, the fall, the kneel, the final shot): wet, so the outer strands and tips move most and the mass a little. His face never moves.<br>
The final shot uses the new quiet-crying drawings S1-08b4q (push) and S1-08c4q (final frame).<br>
30 fps copy: <a href="S1-motion-v2-30fps.mp4">S1-motion-v2-30fps.mp4</a>. Report: motion/REPORT-v2.md.</p></div></div>
<table><tr><th>shot</th><th>frames</th><th>start</th><th>length</th><th>what moves</th></tr>{rows}</table></div>
'''
i = page.index('<div class="sec" data-key="m1">')
P.write_text(page[:i] + sec + page[i:])
print("added")
