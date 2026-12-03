#!/usr/bin/env python3
"""Ep 02 final v3 (short): irritation opening as motion (open/frames, built by open/build_open.py: one locked plate,
snips, hair falling and building on his face, light reactions) -> S1-02 brush insert -> v3: S1-03Wr1 wide (brush front, he stares at it,
barber cuts on) dissolving in, then S1-03r1 close from the brush -> betrayal test v2 frames as
they are -> ending (S1-08r1, S1-08r2). Ending faces in final/frames/ carry the test's clustered hair map.
Run with .venv-parler python. Writes final/render/f%04d.png and final/timing.json."""
import json
import os
import shutil
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
F = HERE / "frames"
BOARD = HERE / "../board/frames"
TEST = HERE / "../betrayal-test/v2"
FPS, OW, OH = 30, 1080, 1920
# v4 (MORE-HAIR-BRIEF, HAIR=v4): denser face hair everywhere: opening open/frames4 (build_open.py), faces in v4/frames
# (v4/regfaces4.py), betrayal v2/frames4 (build2.py). Same shots, same timing.
H5 = os.environ.get("HAIR") == "v5"     # v5 (V5-BRIEF): thinned hatch + loose strands (v5/faces5.py), new opening (open/build_open_v5.py)
V4 = os.environ.get("HAIR") in ("v4", "v5")
if V4:
    F = HERE / ("v5/frames" if H5 else "v4/frames")


def ease(t):
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


# v5 (V5-CUTS-BRIEF Part 1): CUT=v5 reframes 02/03W/03c above Instagram's bottom 420 px (y > 1500), hard-cuts 02 -> 03W
# (no ghost brush) and matches the head across the 03W -> 03c dissolve. Without CUT=v5 the v4 path is untouched.
V5 = os.environ.get("CUT") == "v5"
OUTDIR = Path(os.environ["OUT"]) if os.environ.get("OUT") else None


def padbottom(img, extra, band=60):
    """Extend the counter downward with its own wood (final/v5/wood.py: reflect-tiled clean patch, seam crossfaded)."""
    import sys
    sys.path.insert(0, str(HERE / "v5"))
    from wood import wood_pad
    arr = np.asarray(img, np.float32)
    return Image.fromarray(wood_pad(arr, extra, (0, 330, arr.shape[0] - band)).clip(0, 255).astype(np.uint8))


def cam0(img, x0, y0, z):
    """Camera by window corner: window width W/z, height at 9:16, top-left (x0, y0)."""
    W, H = img.size
    w = W / z; h = w * OH / OW
    return img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


def cam(img, cx, cy, z):
    W, H = img.size
    w = W / z; h = w * OH / OW
    if h > H:
        h = H; w = h * OW / OH
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


# shot list: (id, source image, frames, camera from (cx, cy, z), camera to[, dissolve-in frames])
OPEN5 = V5 and os.environ.get("OPEN5") == "1" and (HERE / "open/timing-open5.json").exists()
OT = json.load(open(HERE / ("open/timing-open5.json" if OPEN5 else "open/timing-open4.json" if V4 else "open/timing-open.json")))   # the opening is pre-rendered with its own push (1.10 -> 1.30)
SHOTS = [("open", None, OT["frames"], None, None)]
SHOTS.append(("02", BOARD / "S1-02.png", 24, (400, 1000, 1.06), (400, 990, 1.16)))
# v3 (Sourabh 2026-11-28, ref-reel 5.5-7.4 s): a held look at the brush from the counter before the pickup.
# Slow push toward the brush and his face; dissolves in from the insert, then a short soft dissolve to the close.
SHOTS.append(("03W", F / "S1-03Wr1.png", 48, (466, 1130, 1.03), (464, 1080, 1.17), 8))
SHOTS.append(("03c", F / "S1-03r1.png", 24, (470, 1030, 1.04), (470, 1010, 1.11), 5))
TEST_N = 219
SHOTS.append(("betrayal", None, TEST_N, None, None))
SHOTS.append(("08r1", F / "S1-08r1.png", 40, (460, 1040, 1.12), (460, 1050, 1.22)))
SHOTS.append(("08r2", F / "S1-08r2.png", 46, (480, 800, 1.0), (470, 820, 1.08)))

out = OUTDIR or (HERE / "render")
if out.exists():
    shutil.rmtree(out)
out.mkdir()
f = 0
tl = []
prev = None   # last rendered frame, for dissolves
for sid, src, n, c0, c1, *dx in SHOTS:
    dx = dx[0] if dx else 0
    tl.append(dict(id=sid, start_frame=f, end_frame=f + n, start=round(f / FPS, 3), end=round((f + n) / FPS, 3)))
    if sid in ("open", "betrayal"):
        src_dir = (HERE / ("open/frames5" if OPEN5 else "open/frames4" if V4 else "open/frames")) if sid == "open" else TEST / ("frames5" if H5 else "frames4" if V4 else "frames")
        for i in range(n):
            sp = src_dir / f"f{i:04d}.png"
            if V5 and sid == "betrayal" and (HERE / f"v5/betrayal-frames/f{i:04d}.png").exists():
                sp = HERE / f"v5/betrayal-frames/f{i:04d}.png"   # pickup (A) and set-down (C) reframed above y 1500
            shutil.copy(sp, out / f"f{f + i:04d}.png")
        f += n
        prev = Image.open(out / f"f{f - 1:04d}.png").convert("RGB")
        continue
    img = Image.open(src).convert("RGB")
    if V5 and sid == "03W":
        # hard cut in from 02 (dx=0: no ghost brush); slow push with the brush head above y 1500, then an accelerating push
        # to the close's head scale and place; the last wide frame (247) is that match, then a hard push-cut into 03c (no dissolve: nothing doubles).
        WIDE = padbottom(img, 260, 60); V5_WIDE = WIDE
        A = (0, 215, 1.00); B = (30, 325, 1.10); C = (191, 435, 1.749)
        V5_FRAMES = []
        for k in range(n):
            # V5-BRIEF: one slow push for the whole shot, then a plain hard cut to the close. (The first v5 pass whip-pushed
            # to the close's framing over the last 7 frames; that took the brush head under y 1500 and out of frame.)
            t = ease(k / (n - 1)); p = [lerp(A[j], B[j], t) for j in range(3)]
            V5_FRAMES.append(cam0(WIDE, *p))
        for i in range(n):
            V5_FRAMES[i].save(out / f"f{f + i:04d}.png")
        f += n; prev = V5_FRAMES[n - 1]
        continue
    if V5 and sid == "03c":
        CLOSE = padbottom(img, 120, 80)
        P0 = (17, 100, 1.04); P1 = (30, 150, 1.09)
        for i in range(n):
            t = ease(i / max(1, n - 1))
            x0, y0, z = (lerp(P0[j], P1[j], t) for j in range(3))
            fr = cam0(CLOSE, x0, y0, z)
            fr.save(out / f"f{f + i:04d}.png")
        f += n; prev = fr
        continue
    for i in range(n):
        t = ease(i / max(1, n - 1))
        cx, cy, z = (lerp(c0[j], c1[j], t) for j in range(3))
        fr = cam(img, cx, cy, z)
        if i < dx and prev is not None:   # dissolve in from the previous shot's last frame (held)
            fr = Image.blend(prev, fr, ease((i + 1) / (dx + 1)))
        fr.save(out / f"f{f + i:04d}.png")
    f += n
    prev = fr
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

for i, fr in enumerate(OT["snips"]):
    cue("snip", st["open"] + fr, n=i + 1, note="blades close, cut hair falls")
for fr in OT["ticks"]:
    cue("tick", st["open"] + fr, note="hair lands on his face")
cue("puff", st["open"] + OT.get("puff", OT.get("blow")), note="small pff at the hair on his nose")
cue("pickup", B0 + bt["grab"], note="hand grips the brush")
for i, c in enumerate(bt["stroke_contacts"]):
    cue("stroke", B0 + c, n=i + 1, note="bristles land at the elbow")
cue("setdown", B0 + bt["setdown"], note="brush knocks the counter, frame-0 spot")
cue("setdown_bounce", B0 + bt["bounce"])
cue("snip_soft", st["03W"] + 14, note="barber cuts on while he stares at the brush")
cue("snip_soft", st["03W"] + 38, note="barber cuts on while he stares at the brush")
cue("snip_soft", st["03c"] + 12, note="scissors at the top of frame close")
cue("snip_soft", st["08r2"] + 22, note="barber cuts on, cold")

music_in = B0 + bt["stroke_contacts"][0]
json.dump(dict(fps=FPS, total_frames=TOTAL, total=round(TOTAL / FPS, 3), music_in=music_in,
               music_in_t=round(music_in / FPS, 3), music_in_note="first brush stroke lands on the barber's arm",
               loop="last frame (S1-08r2) hard-cuts back to the opening's frame 0 (clean face)",
               open_reactions=OT["reactions"], shots=tl, sfx=sfx),
          open(HERE / "timing.json", "w"), indent=1)
print("frames", TOTAL, "=", round(TOTAL / FPS, 2), "s; music_in", music_in)
