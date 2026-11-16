"""Thoda Waqt S1 motion v7 = v6 with ONE change (Sourabh 2026-11-17, Scene 2 Round 3): tear 1 starts 0.12 s later
(TEAR1 32.78 -> 32.90), so it leaves his chin at 34.57 and is mid-fall at the cut 34.67 (the Scene 2 match cut lands
on the drop). Same path, same speeds, same phases. Everything else is v6 unchanged.

v6 notes:
Thoda Waqt S1 motion v6: v5 (the approved FINAL) plus two fixes from Sourabh (2026-11-16).

1. The 6.35 angle change (S1-02a frontal to S1-03c three-quarter) happens INSIDE A BLINK, no dissolve any more.
   Four eyelid drawings, each a Codex image edit of the plate's face crop that changes only the upper lids, fresh chat
   per drawing (anim/S1/blink/jobs-blink.json; aligned and masked by anim/S1/blink/align_blink.py; registration came
   out exact: scale 1.000, shift 0). The eye patches go on the PLATE before mouth, drips and camera, so they ride the
   push. 24 fps frames: 150 open, 151 02a half, 152 02a closed | HARD cut at 6.35 | 153 + 154 03c closed, 155 03c
   half, 156 (6.50) open: eyes open 0.21 s before his first word 6.71. The cameras are unchanged (eyes registered).
2. Shot 14 holds the gripped hands (S1-08gb) about 1.75 s after the grip (hard swap 30.75, unchanged): the soft 0.26 s
   join to shot 15 (S1-08c4q) moves from 30.85-31.11 to 32.50-32.76; the time comes out of shot 15. Shot 14's push keeps
   v3's speed through the hold. Shot 15 still reaches v3's zoom 1.0189 at the cut 34.67 (the Scene 2 match) with v3's
   slope there; ONE mouth open-close on the catch stays 33.54-33.71. Tear 1 forms after the face is fully in (32.78)
   from halfway down the old wet tear line (path shortened, not sped up: same slide speed as v5), runs along the jaw
   and leaves the chin at 34.45. Tear 2 (38.3) is unchanged.
Run with .venv-parler:
  python build_motion_v7.py [--fps 30] [--jobs 4]  -> ../S1-motion-v7.mp4 (or ../S1-motion-v7-30fps.mp4)
  python build_motion_v7.py --still T               -> work/v7/still_T.png
  python build_motion_v7.py --frames T0 T1          -> work/v7/frames-<fps>/f_<t>.png (every frame, full size)
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v5 as V5             # noqa: E402  (v4 + cloth model = the approved FINAL)
import build_cryface as CF               # noqa: E402  (already imported and applied by v4; patched again below)

B, vA = V5.B, V5.vA
FR = vA.FR

# ---------------------------------------------------------------- 1. the blink at 6.35
BLINK = HERE.parent / "blink"
BOXES = json.loads((BLINK / "boxes.json").read_text())
J635 = round(6.35, 3)
vA.XDS[J635] = 0.0                                   # a hard cut, hidden inside the blink
vA.JOINS[2] = (6.35, 0.0, "blink", "hard cut while his eyes are shut (02a half, closed | 03c closed x2, half)")
# (plate, state) by 24 fps frame time; [from, to)
LIDS = [("S1-02a", "half", 151 * FR, 152 * FR), ("S1-02a", "closed", 152 * FR, J635),
        ("S1-03c", "closed", J635, 155 * FR), ("S1-03c", "half", 155 * FR, 156 * FR)]
_lids = {}


def lid_state(name, t):
    te = t + 1e-4
    for n, st, a, b in LIDS:
        if n == name and a <= te < b:
            return st
    return None


def lid_patch(name, st):
    if (name, st) not in _lids:
        a = np.asarray(Image.open(BLINK / f"{name}-{st}.png").convert("RGBA"), np.float32)
        _lids[(name, st)] = (a[..., :3], a[..., 3:] / 255.0)
    return _lids[(name, st)]


_v5_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    st = lid_state(name, t) if name in BOXES else None
    if st is None:
        return _v5_animated(name, t, weather)
    c = B.cfg(name)
    base = c["plate"]
    x, y, s = BOXES[name]["box"]
    rgb, al = lid_patch(name, st)
    out = base.copy()
    reg = out[y:y + s, x:x + s]
    out[y:y + s, x:x + s] = reg * (1 - al) + rgb * al
    c["plate"] = out                                  # lids first; v4's mouth, drips and the camera go on top
    try:
        B._anim.pop((name, round(t * B.RFPS), weather), None)
        return _v5_animated(name, t, weather)
    finally:
        c["plate"] = base
        B._anim.pop((name, round(t * B.RFPS), weather), None)


B.animated_plate = animated_plate

# ---------------------------------------------------------------- 2. shot 14 holds the grip, shot 15 shorter
S14, S15 = CF.S14, CF.S15
HOLD_END = 32.50                                     # 1.75 s after the grip swap at 30.75
XD15 = CF.XD15                                       # 0.26 s soft join, as v5
JOIN15 = round(HOLD_END + XD15 / 2, 3)               # 32.63: 32.50 to 32.76
vA.XDS.pop(round(CF.JOIN15, 3), None)
vA.XDS[JOIN15] = XD15
vA.T[-2] = JOIN15
vA.JOINS[-1] = (JOIN15, XD15, "soft", "the gripped hands held 1.75 s after the grip (30.75), then his face")
S14["end"] = S15["start"] = JOIN15
_a14, _b14 = vA.vis(S14["start"], S14["end"])
_z14 = 1.0 + 0.06 * (_b14 - _a14) / (CF._b14_old - CF._a14_old)    # v3's push speed, through the hold
S14["cam"] = (S14["cam"][0], vA.at_zoom(_z14, 50, 58))
# shot 15's creep: the same quadratic rule as v5 on the shorter shot (zoom 1.00 at its first frame, v3's 1.0189 and
# slope at the cut). zoom15 / state_at read these module globals at call time.
CF.JOIN15 = JOIN15
CF.A15 = vA.vis(S15["start"], S15["end"], False, True)[0]           # 32.50
CF._U = CF.CUT - CF.A15
CF._al = 2 * (CF.Z_CUT - 1) / CF._U - vA.CREEP
CF._be = (vA.CREEP - CF._al) / (2 * CF._U)
CF._F0 = round(CF.A15 * 24)
CF.CHART = CF._chart()                                # press, then the catch 33.54-33.71 (absolute), then press
CF._by_frame = [s for s, n in CF.CHART for _ in range(n)]

# tear 1: forms after the face is fully in, from halfway down the old wet line, at v5's slide speed
FACE_IN = JOIN15 + XD15 / 2                          # 32.76
U0 = 0.5
_p0 = CF.polyline_at(CF.LINE, U0)[0]
_seg = np.hypot(*np.diff(np.asarray(CF.LINE, np.float32), axis=0).T)
_cum = np.concatenate([[0], np.cumsum(_seg)]) / _seg.sum()
LINE1 = [tuple(map(float, _p0))] + [p for p, c in zip(CF.LINE, _cum) if c > U0 + 1e-6]
T0_TIMES = dict(CF.TIMES)
T1_TIMES = dict(form=0.30, slide=round(T0_TIMES["slide"] * (1 - U0), 3), pause=0.12, jaw=T0_TIMES["jaw"],
                swell=0.15, fall=T0_TIMES["fall"])
TEAR1 = round(FACE_IN + 0.02 + 0.12, 3)              # 32.90 (v7: +0.12 s, mid-fall at the cut; v6 32.78)
TEAR1_OFF_CHIN = TEAR1 + sum(v for k, v in T1_TIMES.items() if k != "fall")
LINE0, TEAR2 = list(CF.LINE), CF.BEADS[1]
_draw_tear = CF.draw_tear


def draw_tear(reg, t):
    try:
        CF.LINE, CF.TIMES, CF.BEADS = LINE1, T1_TIMES, [TEAR1, 1e9]     # tear 1 (BEADS[0] keeps its 1.4x size)
        reg = _draw_tear(reg, t)
        CF.LINE, CF.TIMES, CF.BEADS = LINE0, T0_TIMES, [1e9, TEAR2]     # tear 2: v5 path and timing
        reg = _draw_tear(reg, t)
    finally:
        CF.LINE, CF.TIMES, CF.BEADS = LINE0, T0_TIMES, [TEAR1, TEAR2]
    return reg


CF.draw_tear = draw_tear
CF.BEADS = [TEAR1, TEAR2]

VER = "v7"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
RFPS = B.RFPS
OUT = HERE.parent / ("S1-motion-v7.mp4" if RFPS == 24 else f"S1-motion-v7-{RFPS}fps.mp4")
frame = B.frame


def render_chunk(job):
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
    from multiprocessing import get_context
    N = B.nframes_total()
    tmp = Path(tempfile.mkdtemp(prefix="s1v7_", dir=str(HERE / "work")))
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


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        CHECK_DIR.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(CHECK_DIR / f"still_{t:.2f}.png")
    elif "--frames" in sys.argv:
        i = sys.argv.index("--frames")
        t0, t1 = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = CHECK_DIR / f"frames-{RFPS}"
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS) + 1):
            Image.fromarray(frame(n / RFPS)).save(d / f"f_{n / RFPS:06.3f}.png")
        print("frames", d)
    else:
        print(f"timing: join15 {JOIN15 - XD15 / 2:.3f}-{FACE_IN:.3f}, shot14 push end zoom {_z14:.4f}, "
              f"tear1 {TEAR1} off chin {TEAR1_OFF_CHIN:.3f}, zoom at cut {CF.zoom15(CF.CUT):.4f}")
        render_full(int(B.arg("--jobs", 4)))
