"""Writes V3-TIMING.md and watch.html from shots-v3.json (run after build_v3.py)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
d = json.load(open(HERE / "shots-v3.json"))
SC = {"H": "Hook", "S1": "Scene 1", "S2": "Scene 2", "S3-A": "Scene 3a", "S3-B": "Scene 3b", "S3-0": "Scene 3b / floor",
      "E1": "E1 the call", "E2": "E2 the days", "E3": "E3 the sweater and the zoom out"}


def jtxt(j):
    return "hard" if j[0] == "hard" else (f"soft {j[1]} fr" if j[0] == "soft" else f"dissolve {j[1]:.1f} s")


rows = []
for s in d["shots"]:
    fades = "; ".join(f"{f['frm']} to {f['to']} {f['start']:.2f} ({f['frames']} fr)" for f in s["fades"]) or "none"
    rows.append(f"| {s['id']} | {s['cut']:.2f} | {jtxt(s['join'])} | {s['visible'][0]:.2f} to {s['visible'][1]:.2f} | "
                f"{s['camera']} | {fades} | {s['note']} |")
md = f"""# Darwaza v3, video step 1: timing

Render: `anim/V3/darwaza-v3-step1.mp4`, 1080x1920, 30 fps, {d['frames']} frames, the approved v3b mix
(`audio/V3/darwaza-v3b-mix.wav`, 125.31 s) muxed as AAC 320k, nothing re-timed. Build: `anim/V3/build_v3.py`
(frames read from `board/frames/` at render time: a redrawn frame is picked up by running it again).
Clock: reel seconds. Cut = the cut time from `timing-v3b.json` (audio_start, else its konte start; S3-06 is on
bell 6's measured onset 82.53, 2 frames before the listed 82.61). Visible = first to last frame the shot is on
screen, joins included. Camera: box = slow continuous eased push (konte box), box_stop = push easing to a stop at a
scene end, still = locked hold, s107 = S1-07's pull back, s208 = S2-08's push on her face, zoom = E3-03.

Joins: dissolves 1.6 s into Scene 1 and 1.3 s into Scene 2 (timing-v3b), konte's 0.8 / 0.6 / 1.0 s at the other
time jumps; hard cuts where konte says (the Hook's cuts on action, the knock, the bells, the floor thud, the rings,
the ring cut, 'beta', black); soft 6 to 8 frame cuts elsewhere. Black from {d['black']:.2f} (bell 8) to the end.

E3-03, the zoom out: E3-03a inside E3-03b inside E3-03c, registered with SIFT (`register_e3.py`,
`e3-register.json`: a in b scale 0.450 rot -0.76 deg, b in c scale 0.461 rot -1.10 deg, so about 5.1x to 1x with a
small start inside a). One camera in E3-03c pixels, log-space eased (slow, a little faster, slowest at the end), her
face sliding from its spot in a to its spot in c, the slight roll of the layers undone gradually. The outpaints
redrew the room around her, so the rooms do not match: her figure (rembg mattes, `e3_masks.py`) stays sharp from the
inner drawing, its room hands over to the outer room early while the camera is slowest, then the figure fades as it
shrinks (a by about 116.4, b by about 119.6, before bell 7). Pose plates: a2 laugh 114.71, b2 plate pushed 117.15, c2
hand out 120.10.

QA (reel-qa): `reviews/qa-darwaza-v3-step1.md`, PASS for step 1. Open: E3-03c/c2 were outpainted from b, not b2,
so the plate she pushes (117.3) slides back as b fades into c (about 119.5): redraw c/c2 with the plate moved, rerun.

Not in step 1 (motion step): lip flap, in-betweens (SLOW 1 to 4 are plain holds and pose fades), the sweater
parallax and the shiver in E3-03, the bell-box tremble, dust and hair life.

| Shot | Cut | Join in | Visible | Camera | Pose fades | Note |
|---|---|---|---|---|---|---|
""" + "\n".join(rows) + "\n"
(HERE / "V3-TIMING.md").write_text(md)

btns = [[s["cut"], s["id"], s["note"][:110]] for s in d["shots"]]
step2 = (HERE / "darwaza-v3-step2.mp4").exists()
first = "darwaza-v3-step2.mp4" if step2 else "darwaza-v3-step1.mp4"
tabs = ('<div class="tabs"><button id="t2" class="on">Step 2 (alive)</button><button id="t1">Step 1 (slideshow)</button></div>'
        if step2 else "")
html = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Darwaza v3</title>
<style>
:root{--bg:#141210;--fg:#eee6dc;--mut:#a89c8e;--acc:#e0a050}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;display:flex;gap:28px;padding:20px 16px;flex-wrap:wrap;justify-content:center}
video{height:86vh;max-width:100%;border-radius:8px;background:#000}
.side{max-width:460px;max-height:90vh;overflow:auto}h1{font-size:20px;margin:0 0 4px}p{color:var(--mut);margin:4px 0 12px}
.tabs{display:flex;gap:8px;margin:0 0 12px}.tabs button{text-align:center;margin:0}
button{display:block;width:100%;text-align:left;background:#221e1a;color:var(--fg);border:1px solid #3a332c;border-radius:8px;padding:8px 12px;margin:0 0 6px;cursor:pointer;font:inherit}
button.on{border-color:var(--acc)}button:hover{border-color:var(--acc)}button b{color:var(--acc)}small{color:var(--mut)}
@media (max-width:700px){video{height:auto;width:100%}.side{max-height:none}}
</style></head><body>
<video id="v" src="""" + first + """" controls playsinline></video>
<div class="side"><h1>Darwaza v3</h1>
<p>The whole reel (2:05.3) on the approved v3b audio. Step 2: lip sync, in-betweens, the SLOW beats drawn. Step 1: the slideshow. Click a shot to jump.</p>
""" + tabs + """<div id="list"></div></div>
<script>
const v=document.getElementById('v');
const shots=""" + json.dumps(btns) + """;
document.getElementById('list').innerHTML=shots.map(s=>`<button data-t="${s[0]}"><b>${s[0].toFixed(2)}</b> ${s[1]}<br><small>${s[2]}</small></button>`).join('');
document.querySelectorAll('#list button').forEach(b=>b.onclick=()=>{v.currentTime=Math.max(0,+b.dataset.t-0.5);v.play()});
function tab(n){const t=v.currentTime;v.src=n==2?"darwaza-v3-step2.mp4":"darwaza-v3-step1.mp4";v.currentTime=t;
document.getElementById('t2').className=n==2?'on':'';document.getElementById('t1').className=n==1?'on':'';}
if(document.getElementById('t2')){document.getElementById('t2').onclick=()=>tab(2);document.getElementById('t1').onclick=()=>tab(1);}
</script></body></html>
"""
(HERE / "watch.html").write_text(html)
print("ok")
