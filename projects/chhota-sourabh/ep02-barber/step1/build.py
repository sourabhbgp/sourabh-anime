#!/usr/bin/env python3
"""Step 1 of ep 02 (the barber's brush): the approved board frames, camera moves and transitions only.
No lip sync, no in-betweens. Adapted from ep01-boss/step1/build.py.
Usage: python3 build.py [name]   (writes out/<name>-silent.mp4, then out/<name>.mp4 with step1/mix/<name>.wav if present)
Timing is written to timing.json (shots and SFX cues), which mix.py reads."""
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
EP = HERE.parent
FR = EP / "board/frames"
FPS, W, H = 30, 1080, 1920

# (frame, seconds, camera group, dissolve frames INTO this shot; 0 = hard cut)
# v2: hard cuts at every same-face pose change (opening, 03Wr1>03Wr2 on one plate, 04Wr1>04Wr2, 06r1>06r2, 08r3>08d);
# v3: 08r1>08r2 (24.1) and 08r2>08r3 (26.3) hard cuts too (same face, a dissolve showed four eyes). Pacing per the step 1 QA (03r1 1.5, 03Wr1 1.2, 06r1 1.8, 08r1 2.6, 08r2 2.2).
SHOTS = [
    ("01a", 0.8, "open", 0), ("01b", 0.8, "open", 0), ("01c", 0.7, "open", 0), ("01d", 0.8, "open", 0),
    ("01e", 0.8, "open", 0),
    ("02", 1.4, "brush", 8),
    ("03r1", 1.5, "hope", 8), ("03Wr1", 1.2, "wideA", 8), ("03Wr2", 1.5, "wideA", 0), ("03g1", 1.6, "barber", 8),
    ("04Wr1", 1.2, "wideB", 8),
    ("04Wr2", 1.6, "wideB", 0), ("05r1", 2.8, "arm", 0), ("06r1", 1.8, "stun", 0), ("06r2", 1.4, "stun", 0),
    ("07r1", 1.6, "back", 8),
    ("08r1", 2.6, "end", 10), ("08r2", 2.2, "end", 0), ("08r3", 1.8, "end", 0), ("08d", 0.6, "end", 0),
]
# group: (zoom start, zoom end, focus x, focus y). One continuous move per camera set-up, so a pose change on the
# same camera never jumps. "end" lands on the zoom and focus "open" starts with: the last frame (08d = 01a) loops
# into frame 0. focus y 1.0 = the crop sits on the bottom edge (lifts the brush out of Instagram's caption zone).
CAM = {
    "open": (1.06, 1.10, 0.47, 0.42),
    "brush": (1.00, 1.06, 0.33, 0.60),
    "hope": (1.04, 1.08, 0.50, 1.00),
    "wideA": (1.00, 1.04, 0.42, 1.00),
    "barber": (1.00, 1.04, 0.55, 0.32),
    "wideB": (1.00, 1.04, 0.44, 1.00),
    "arm": (1.00, 1.06, 0.50, 0.45),
    "stun": (1.04, 1.10, 0.40, 1.00),
    "back": (1.00, 1.04, 0.50, 1.00),
    "end": (1.00, 1.06, 0.47, 0.42),
}
# Counter pad: these groups stand the brush on the counter at the very bottom of the board frame, where no crop can
# lift it above the caption zone. Each frame gets PAD (fraction of its height) more counter below, mirrored from its
# own bottom rows; non-wood pixels (the brush base, scissors) in the mirrored band are filled along the row from the
# nearest wood, so the grain (horizontal) runs on and nothing is duplicated.
PAD_GROUPS = {"wideA", "wideB", "back"}
PAD = 0.078
UPW = 1188          # board frames (941 wide) upscaled to 1188x2112 (Lanczos) before framing
# Light foley, anchored to shots: (sound, shot id, seconds from that shot's start). mix.py places them.
# pickup: its click peaks 0.03 s after onset, so it lands on the cut into 04Wr2 (brush already in his hand);
# setdown (v3): the cut starts at the knock (the pre-click 0.4 s before it is trimmed off); the knock is 0.02 s
# into the cut and mix.py places a cue 0.01 s early, so it lands on 07r1's first frame as before.
SFX = [
    ("snip", "01a", 0.10), ("snip", "01b", 0.15), ("blow", "01c", 0.12), ("snip", "01d", 0.15), ("snip", "01e", 0.25),
    ("snip_soft", "03r1", 1.00),
    ("snip", "03Wr1", 0.35), ("snip", "03Wr1", 1.00), ("snip", "03Wr2", 0.40), ("snip", "03Wr2", 1.15),
    ("snip", "03g1", 0.40), ("snip", "03g1", 1.05),
    ("snip_soft", "04Wr1", 0.45),
    ("pickup", "04Wr2", -0.03),
    ("stroke", "05r1", 0.35), ("stroke", "05r1", 1.05), ("stroke", "05r1", 1.75),
    ("setdown", "07r1", -0.01),
    ("snip_soft", "08r1", 0.60), ("snip_soft", "08r1", 1.50), ("snip_soft", "08r2", 0.60), ("snip_soft", "08r3", 1.10),
    ("snip_soft", "08d", 0.15),
]

t = 0.0
TL = []
for name, d, g, x in SHOTS:
    TL.append(dict(id=name, start=round(t, 3), end=round(t + d, 3), group=g, dissolve_in=x))
    t += d
TOTAL = round(t, 3)
START = {x["id"]: x["start"] for x in TL}
SFXT = [(k, round(START[sh] + o, 3)) for k, sh, o in SFX]
SPAN = {}
for s in TL:
    a, b = SPAN.get(s["group"], (s["start"], s["end"]))
    SPAN[s["group"]] = (min(a, s["start"]), max(b, s["end"]))

IMGS = {}


def pad_counter(im, frac):
    """More counter below the frame: the bottom rows mirrored; non-wood pixels filled from the nearest wood in the row."""
    import numpy as np
    a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape
    p = int(round(h * frac))
    band = a[h - p:][::-1].copy()
    # wood = close to the band's typical wood colour (median of brown pixels); everything else (red base, steel,
    # shadows) is replaced along its row, with a margin so no outline of the object is left
    r, g, b = band[..., 0], band[..., 1], band[..., 2]
    brown = (r > g) & (g > b) & (g > 0.35 * r) & (r - b > 30) & (r - b < 140)
    ref = np.median(band[brown], 0)
    dist = np.abs(band - ref).sum(2)
    wood = brown & (dist < 110)
    bad = ~wood
    k = 9
    grown = bad.copy()
    for d in range(1, k + 1):
        grown[:, d:] |= bad[:, :-d]
        grown[:, :-d] |= bad[:, d:]
    wood = ~grown
    for y in range(p):
        ok = np.nonzero(wood[y])[0]
        if len(ok) == 0:
            continue
        idx = ok[np.abs(np.arange(w)[:, None] - ok[None, :]).argmin(1)]
        band[y] = band[y][idx]
    return Image.fromarray(np.concatenate([a, band]).astype(np.uint8))


def img(name, group):
    if name not in IMGS:
        im = Image.open(FR / f"S1-{name}.png").convert("RGB")
        im = im.resize((UPW, round(im.height * UPW / im.width)), Image.LANCZOS)
        if group in PAD_GROUPS:
            im = pad_counter(im, PAD)
        IMGS[name] = im
    return IMGS[name]


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def view(im, z, fx, fy):
    iw, ih = im.size
    cw = iw / z
    ch = min(ih, cw * H / W)
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))


def render(s, t):
    z0, z1, fx, fy = CAM[s["group"]]
    a, b = SPAN[s["group"]]
    u = (t - a) / (b - a)
    # linear inside the group (a steady drift reads as a camera); the loop needs the end speed = the start speed
    z = z0 + (z1 - z0) * min(1.0, max(0.0, u))
    return view(img(s["id"], s["group"]), z, fx, fy)


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "step1-v3"
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    json.dump(dict(fps=FPS, total=TOTAL, shots=TL, cam=CAM, sfx=[dict(sound=k, t=v) for k, v in SFXT]),
              open(HERE / "timing.json", "w"), indent=1)
    silent = out / f"{name}-silent.mp4"
    n = round(TOTAL * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", str(silent)], stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        i = max(j for j, s in enumerate(TL) if s["start"] <= t + 1e-9 or j == 0)
        s = TL[i]
        frame = render(s, t)
        if i + 1 < len(TL):
            nx = TL[i + 1]
            d = nx["dissolve_in"] / FPS
            if d and t > nx["start"] - d / 2:
                frame = Image.blend(frame, render(nx, t), ease((t - (nx["start"] - d / 2)) / d))
        if i > 0:
            d = s["dissolve_in"] / FPS
            if d and t < s["start"] + d / 2:
                frame = Image.blend(render(TL[i - 1], t), frame, ease((t - (s["start"] - d / 2)) / d))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(silent)
    mix = HERE / f"mix/{name}.wav"
    if mix.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v",
                        "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                        "-shortest", "-movflags", "+faststart", str(out / f"{name}.mp4")], check=True)
        print(out / f"{name}.mp4")


if __name__ == "__main__":
    main()
