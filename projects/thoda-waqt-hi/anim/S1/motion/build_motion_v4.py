"""Thoda Waqt S1 motion v4: motion v3 plus lip sync on his line in shot 4 (S1-03c) and the alive cry face at the
end (anim/S1/cryface/build_cryface.py, shots 14 and 15), 2026-11-16.

Brief: projects/thoda-waqt-hi/ANIM-BRIEF-S1-LIPSYNC.md. Shot 4 is S1-03c alone (no S1-03d, no blend). Only
the mouth changes: four drawn mouths (anim/S1/lipsync/c/mouth0..3.png: closed, slightly parted, small "aa", small
"o"; Codex image off the plate's face crop, aligned with scripts/align_mouths.py) are pasted on the PLATE before the leaves, drips and the camera, so the
mouth rides the push. The chart is anim/S1/lipsync/states.json (make_states.py). Every frame of shot 4 carries a
pasted mouth (closed outside the line), so the mouth always comes from one source. Rain, wind and push are v3, unchanged.
Run with .venv-parler:
  python build_motion_v4.py [--fps 30] [--jobs 4]  -> ../S1-motion-v4.mp4 (or ../S1-motion-v4-30fps.mp4)
  python build_motion_v4.py --test                  -> ../lipsync/S1-shot4-lipsync-test.mp4 (5.9 to 10.2 s) + strip.png
  python build_motion_v4.py --still T               -> work/v4/still_T.png
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v3 as V3             # noqa: E402  (patches v2: final shot, no flutters, distant leaves)

B = V3.B
vA = B.vA
LIP = HERE.parent / "lipsync"
CHART = json.loads((LIP / "states.json").read_text())
MOUTH_FPS, F0, STATES = CHART["fps"], CHART["first_frame"], CHART["states"]
PLATE_DIR = {"S1-03c": LIP / "c"}

# Shot 4 is ONE plate (Sourabh on the lip-sync test, 2026-11-16): S1-03c for the whole shot, no S1-03d and no c to d
# blend (the jaw and head moved up and the two pictures mixed; one frame is steadier, and the double nose is gone).
# The camera (slow push) was set up by version A at import and is the same box for both plates, so it is unchanged.
SHOT4 = vA.SHOTS[3]
SHOT4.update(ids=["S1-03c"], plates=["S1-03c"], fades=[])
_mouths = {}


def mouths(name):
    """[(rgb float, alpha 0..1)] x4 and the face box origin (plate px)."""
    if name not in _mouths:
        d = PLATE_DIR[name]
        x, y, _size = json.loads((d / "box.json").read_text())["box"]
        ms = []
        for i in range(4):
            a = np.asarray(Image.open(d / f"mouth{i}.png").convert("RGBA"), np.float32)
            ms.append((a[..., :3], a[..., 3:] / 255.0))
        _mouths[name] = (ms, x, y)
    return _mouths[name]


def state_at(t):
    i = int(round(t * MOUTH_FPS)) - F0
    return STATES[i] if 0 <= i < len(STATES) else 0


def with_mouth(base, name, t):
    ms, x, y = mouths(name)
    rgb, al = ms[state_at(t)]
    h, w = al.shape[:2]
    out = base.copy()
    reg = out[y:y + h, x:x + w]
    out[y:y + h, x:x + w] = reg * (1 - al) + rgb * al
    return out


_v3_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    if name not in PLATE_DIR:
        return _v3_animated(name, t, weather)
    c = B.cfg(name)
    base = c["plate"]
    c["plate"] = with_mouth(base, name, t)          # the mouth goes on before leaves, drips and the camera
    try:
        B._anim.pop((name, round(t * B.RFPS), weather), None)
        return _v3_animated(name, t, weather)
    finally:
        c["plate"] = base


B.animated_plate = animated_plate                    # B.render_shot looks it up at call time

# The end (shots 14 and 15, 28.5 to 39.67): his held-in cry made alive, a patch of its own (anim/S1/cryface/,
# build_cryface.py: shot 14 29.0 to the 30.98 join, drawn lower-face states and a painted tear on S1-08c4q, the
# shot 15 creep re-timed to land on v3's zoom at the cut). It chains onto B.animated_plate and patches vA's timing;
# it touches only S1-08ga/gb and S1-08c4q, the lip sync only S1-03c.
sys.path.insert(0, str(HERE.parent / "cryface"))
import build_cryface                    # noqa: E402,F401

# Shot 9 (Sourabh, 2026-11-16: "after the splash it looks static", then "too much": keep it LIGHT): after S1-05jb the
# water settles in two DRAWN frames, Codex image edits of jb in fresh chats (anim/S1/settle/jobs-settle2.json): jc2 the
# splash drops settling (fewer, smaller), rings a little wider, his reflection as in jb; jd2 the droplets gone, two or
# three faint rings, his reflection clear with a slight wobble. Only the water is taken from the drawings: above row
# 190 (gate, skirt, leg) is jb's own pixels, blended over 30 rows (anim/S1/settle/S1-05jc2.png, S1-05jd2.png). After
# jb is fully in (19.50): 4-frame holds, 2-frame soft joins, jd2 carries the shot out; the push continues and the code
# rain and rings stay on top (the jb motion settings).
import shots as S                       # noqa: E402
SETTLE = ["S1-05jc2", "S1-05jd2"]
for _n in SETTLE:
    vA.PLATE_PATHS[_n] = HERE.parent / "settle" / f"{_n}.png"
    S.V1[_n] = dict(S.V1["S1-05jb"])
SHOT9 = vA.SHOTS[8]
_JB_IN = 19.50                                       # S1-05ja to jb ends (vA: 19.16 to 19.50)
SETTLE_AT = [_JB_IN + (4 + 6 * i) * vA.FR for i in range(len(SETTLE))]   # 19.667, 19.917: 2-frame joins
SHOT9.update(ids=["S1-05ja", "S1-05jb"] + SETTLE, plates=["S1-05ja", "S1-05jb"] + SETTLE,
             fades=SHOT9["fades"][:1] + [(1 + i, 2 + i, st, 2) for i, st in enumerate(SETTLE_AT)])

# QA-v4 issue 3: the registered dissolve S1-02a to S1-03c at 6.35 showed two faces (two mouths, two jaws) for 4 frames:
# 2 frames now, still on the eye registration (the join's camera ends are unchanged; his line starts 6.71).
J635 = round(6.35, 3)
vA.XDS[J635] = 2 * vA.FR
vA.JOINS[2] = (6.35, 2 * vA.FR, "registered", "two drawings of his face, eyes on eyes: 2 frames (QA-v4)")

VER = "v4"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
RFPS = B.RFPS
OUT = HERE.parent / ("S1-motion-v4.mp4" if RFPS == 24 else f"S1-motion-v4-{RFPS}fps.mp4")
B.OUT = V3.OUT = OUT
frame = B.frame


def mouth_on_screen(t):
    """Screen position of the mouth centre in shot 4 at t (weighted over c and d), or None."""
    pts = []
    for name, k in zip(SHOT4["plates"], vA.weights(SHOT4, t)):
        if k <= 1e-4:
            continue
        _ms, x, y = mouths(name)
        mx, my = json.loads((PLATE_DIR[name] / "box.json").read_text())["mouth"]
        x0, y0, x1, y1 = B.crop_px(name, vA.box_for(SHOT4, t, name))
        pts.append((k, (x + mx - x0) / (x1 - x0) * B.W, (y + my - y0) / (y1 - y0) * B.H))
    if not pts:
        return None
    ks = sum(p[0] for p in pts)
    return sum(p[0] * p[1] for p in pts) / ks, sum(p[0] * p[2] for p in pts) / ks


def render_chunk(job):
    """Defined here (not v3's) so spawned workers import this module and get the mouths."""
    import os
    f0, f1, path = job
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r", str(RFPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", path],
        stdin=subprocess.PIPE)
    for n in range(f0, f1):
        enc.stdin.write(frame(n / RFPS).tobytes())
        if (n - f0) % 48 == 0:
            print(f"  [{os.getpid()}] {n / RFPS:.1f} s", flush=True)
    enc.stdin.close()
    enc.wait()
    return path


def render_full(jobs):
    import os, tempfile
    from multiprocessing import get_context
    N = B.nframes_total()
    tmp = Path(tempfile.mkdtemp(prefix="s1v4_", dir=str(HERE / "work")))
    cuts = [round(N * k / jobs) for k in range(jobs + 1)]
    work = [(cuts[k], cuts[k + 1], str(tmp / f"part{k:02d}.mp4")) for k in range(jobs)]
    with get_context("spawn").Pool(jobs) as pool:
        parts = pool.map(render_chunk, work)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(vA.AUDIO),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", str(OUT)], check=True)
    for p in parts:
        os.remove(p)
    lst.unlink()
    tmp.rmdir()
    print("wrote", OUT, N, "frames")


def test(t0=5.9, t1=10.2):
    out = LIP / "S1-shot4-lipsync-test.mp4"
    n0, n1 = round(t0 * RFPS), round(t1 * RFPS)
    a, b = vA.vis(SHOT4["start"], SHOT4["end"])
    strip, tiles = [], []
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r", str(RFPS),
         "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(vA.AUDIO), "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        t = n / RFPS
        f = frame(t)
        enc.stdin.write(f.tobytes())
        if a <= t < b and (n - round(a * RFPS)) % 2 == 0:
            p = mouth_on_screen(t)
            if p:
                cx, cy = int(p[0]), int(p[1])
                tile = Image.fromarray(f).crop((cx - 170, cy - 150, cx + 170, cy + 110))
                from PIL import ImageDraw
                ImageDraw.Draw(tile).text((6, 4), f"{t:.2f} m{state_at(t)}", fill=(255, 255, 255))
                tiles.append(tile)
        if (n - n0) % 24 == 0:
            print(f"  {t:.2f} s", flush=True)
    enc.stdin.close()
    enc.wait()
    cols = 8
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 340, rows * 260), (0, 0, 0))
    for i, tl in enumerate(tiles):
        sheet.paste(tl, ((i % cols) * 340, (i // cols) * 260))
    sheet.save(LIP / "strip.png")
    print("wrote", out, "and strip.png,", len(tiles), "tiles; shot 4 visible", round(a, 3), "to", round(b, 3))


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    elif "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        CHECK_DIR.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(CHECK_DIR / f"still_{t:.2f}.png")
    else:
        render_full(int(B.arg("--jobs", 4)))
