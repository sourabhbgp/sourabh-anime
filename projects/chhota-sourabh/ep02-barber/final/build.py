#!/usr/bin/env python3
"""Ep 02 final v1 (short): irritation (S1-01a..e + S1-02) -> betrayal test v2 frames as they are -> ending
(S1-08r1, S1-08r2). Faces in final/frames/ carry the test's clustered hair map (regfaces.py).
Run with .venv-parler python. Writes final/render/f%04d.png and final/timing.json."""
import json
import shutil
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
F = HERE / "frames"
BOARD = HERE / "../board/frames"
TEST = HERE / "../betrayal-test/v2"
FPS, OW, OH = 30, 1080, 1920


def ease(t):
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def cam(img, cx, cy, z):
    W, H = img.size
    w = W / z; h = w * OH / OW
    if h > H:
        h = H; w = h * OW / OH
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


# shot list: (id, source image, frames, camera from (cx, cy, z), camera to)
OPEN = [("01a", 20), ("01b", 20), ("01c", 22), ("01d", 18), ("01e", 25)]  # one continuous push across hard cuts
SHOTS = []
n_open = sum(n for _, n in OPEN)
k = 0
for sid, n in OPEN:  # the five irritation drawings share one camera, so the push runs on across the cuts
    a, b = k / n_open, (k + n) / n_open
    c0 = (470, lerp(930, 940, a), lerp(1.10, 1.30, a))
    c1 = (470, lerp(930, 940, b), lerp(1.10, 1.30, b))
    SHOTS.append((sid, F / f"S1-{sid}.png", n, c0, c1))
    k += n
SHOTS.append(("02", BOARD / "S1-02.png", 24, (400, 1000, 1.06), (400, 990, 1.16)))
TEST_N = 219
SHOTS.append(("betrayal", None, TEST_N, None, None))
SHOTS.append(("08r1", F / "S1-08r1.png", 40, (460, 1040, 1.12), (460, 1050, 1.22)))
SHOTS.append(("08r2", F / "S1-08r2.png", 46, (480, 800, 1.0), (470, 820, 1.08)))

out = HERE / "render"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
f = 0
tl = []
for sid, src, n, c0, c1 in SHOTS:
    tl.append(dict(id=sid, start_frame=f, end_frame=f + n, start=round(f / FPS, 3), end=round((f + n) / FPS, 3)))
    if sid == "betrayal":
        for i in range(n):
            shutil.copy(TEST / f"frames/f{i:04d}.png", out / f"f{f + i:04d}.png")
        f += n
        continue
    img = Image.open(src).convert("RGB")
    for i in range(n):
        t = ease(i / max(1, n - 1)) if sid not in [s for s, _ in OPEN] else i / max(1, n - 1)  # open: linear, continuous
        cx, cy, z = (lerp(c0[j], c1[j], t) for j in range(3))
        cam(img, cx, cy, z).save(out / f"f{f + i:04d}.png")
    f += n
TOTAL = f

# betrayal sub-shots and contacts, moved to the final timeline
bt = json.load(open(TEST / "timing.json"))
B0 = next(s["start_frame"] for s in tl if s["id"] == "betrayal")
names = {"A": "pickup (S1-04Wr2 wide)", "B": "3 strokes on his own arm (S1-05r1)", "C": "set-down, wide (S1-04Wr2)",
         "D": "looks up at barber (S1-06r1)", "E": "looks back at the brush (S1-07r1)"}
keys = list(bt["shots"])
for i, kk in enumerate(keys):
    s0 = B0 + bt["shots"][kk]
    s1 = B0 + (bt["shots"][keys[i + 1]] if i + 1 < len(keys) else bt["total_frames"])
    tl.append(dict(id=f"betrayal-{kk}", what=names[kk], start_frame=s0, end_frame=s1, start=round(s0 / FPS, 3),
                   end=round(s1 / FPS, 3)))
tl.sort(key=lambda s: (s["start_frame"], s["id"] != "betrayal"))

st = {s["id"]: s["start_frame"] for s in tl}
sfx = []
def cue(sound, frame, **kw):
    sfx.append(dict(sound=sound, frame=int(frame), t=round(frame / FPS, 3), **kw))

cue("snip", st["01a"] + 2, note="tuft falls")
cue("snip", st["01b"] + 4)
cue("blow", st["01c"] + 5, note="puffs at the nose hair")
cue("snip", st["01d"] + 6)
cue("snip_soft", st["01e"] + 8)
cue("pickup", B0 + bt["grab"], note="hand grips the brush")
for i, c in enumerate(bt["stroke_contacts"]):
    cue("stroke", B0 + c, n=i + 1, note="bristles land at the elbow")
cue("setdown", B0 + bt["setdown"], note="brush knocks the counter, frame-0 spot")
cue("setdown_bounce", B0 + bt["bounce"])
cue("snip_soft", st["08r2"] + 22, note="barber cuts on, cold")

music_in = B0 + bt["stroke_contacts"][0]
json.dump(dict(fps=FPS, total_frames=TOTAL, total=round(TOTAL / FPS, 3), music_in=music_in,
               music_in_t=round(music_in / FPS, 3), music_in_note="first brush stroke lands on the barber's arm",
               loop="last frame (S1-08r2) hard-cuts back to S1-01a", shots=tl, sfx=sfx),
          open(HERE / "timing.json", "w"), indent=1)
print("frames", TOTAL, "=", round(TOTAL / FPS, 2), "s; music_in", music_in)
