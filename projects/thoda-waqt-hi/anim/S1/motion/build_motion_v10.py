"""Thoda Waqt S1 motion v10 = v9 with the LAST SHOT 1.75 s LONGER (Sourabh 2026-11-17): the cut moves from 34.67 to
36.42; the same start framing (1.00 at 32.50) and the same end framing (1.24 at the cut), so the push is slower
(about 5.5% a second). Tear 1 moves 1.75 s later with it (TEAR1 32.90 -> 34.65: it leaves his chin at 34.58 + 1.75
= 36.33 and is falling at the new cut). The one mouth open-close stays on the catch sound (33.54 to 33.71). Audio:
audio/S1/S1-FINAL-space-cut3642.wav (the space mix with its rain held to the new cut; extend_cut_s1.py).

v9 notes:
Thoda Waqt S1 motion v9 = v8 with a GENTLER zoom (Sourabh 2026-11-17: v8's was "too fast and too much"): about
half the push, Z_CUT 1.65 -> 1.24 (about 9.9% a second instead of 23%). The hands hold is unchanged. Everything else
as v8 (notes below, with 1.24 for 1.65).

v8 notes:
Thoda Waqt S1 motion v8 = v7 with ONLY the last shot changed (Sourabh's new match cut design, 2026-11-17).

Shot 15 (S1-08c4q, his bowed head) was a near-still creep (1.00 to 1.019). Now:
- ONE slow, steady zoom IN toward his hair (the crown of his bowed head, plate point CROWN) through the whole shot:
  zoom 1.00 at its first frame (32.50) to Z_CUT = 1.65 at the cut 34.67, a constant rate in log-zoom (one steady
  speed, no ease). By the cut his hair fills about 86% of the frame width (the plate has no room above his head, so the box sits at the plate top); his mouth (the one catch,
  33.54 to 33.71) and the tear (leaving his chin 34.58, falling at the cut) stay inside the frame.
- After the cut (Scene 1 played alone, the ring-out to 39.67) the zoom keeps going and slows smoothly to a creep
  (never static): the rate decays from the shot's rate to 2% a second (time constant 1 s).
- Sharp at full size: the shot is rendered from Real-ESRGAN (realesrgan-x4plus-anime, x4 then Lanczos to x2) copies
  of the plate with each mouth state pasted (anim/S1/zoom8/x2_S1-08c4q-state1.png = press, -state5.png = catch). Only
  the small moving parts (the tear, drips, rings: the plate-space difference from the state plate) come from the
  941 px composite, scaled with Lanczos and added. Rain stays screen-space as before.
Scene 2 v4 starts on S2-10 registered to this shot's framing at 34.67 (anim/S2/build_slideshow_v4.py).
Audio: audio/S1/S1-FINAL-space.wav (voices placed by direction; timing identical), muxed onto the render.
Everything else is v7 unchanged.

Run with .venv-parler:
  python build_motion_v10.py [--fps 30] [--jobs 4]  -> ../S1-motion-v10.mp4 (or ../S1-motion-v10-30fps.mp4)
  python build_motion_v10.py --still T               -> work/v10/still_T.png
  python build_motion_v10.py --frames T0 T1          -> work/v10/frames-<fps>/f_<t>.png (every frame, full size)
"""
import math, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v7 as V7             # noqa: E402  (v6 + tear 1 falling on the cut)

B, vA, CF = V7.B, V7.vA, V7.CF
FINAL = CF.FINAL                          # S1-08c4q
ZOOM8 = HERE.parent / "zoom8"
vA.AUDIO = HERE.parents[2] / "audio/S1/S1-FINAL-space-cut3642.wav"   # v10: rain held to the new cut 36.42

# ---------------------------------------------------------------- the zoom to his crown
CROWN = (45.0, 27.0)                      # plate %: the centre of his hair across, the crown height (the box clamps at the top)
Z_CUT = 1.24                              # v9: a gentle push (v8: 1.65)
A15 = CF.A15                              # 32.50: shot 15's first frame
CUT = CF.CUT + 1.75                       # v10: 36.42 (was 34.67)
RATE = math.log(Z_CUT) / (CUT - A15)      # log-zoom per second (about 23%)
R_END, TAU = 0.02, 1.0                    # after the cut: slows to a 2%/s creep


def zoom15(t):
    u = t - A15
    if u <= 0:
        return 1.0
    if t <= CUT:
        return math.exp(RATE * u)
    d = t - CUT
    return Z_CUT * math.exp(R_END * d + (RATE - R_END) * TAU * (1 - math.exp(-d / TAU)))


def creep_box(t):
    return vA.at_zoom(zoom15(t), *CROWN)


CF.zoom15 = zoom15
CF.creep_box = creep_box
vA.creep_box = creep_box


# ---------------------------------------------------------------- sharp rendering of shot 15
_state_plate, _state_up, _last = {}, {}, {}


def _state(s):
    if s not in _state_plate:
        _state_plate[s] = np.asarray(Image.open(ZOOM8 / f"S1-08c4q-state{s}.png").convert("RGB"), np.float32)
        _state_up[s] = Image.open(ZOOM8 / f"x2_S1-08c4q-state{s}.png").convert("RGB")
    return _state_plate[s], _state_up[s]


_prev_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    if name == FINAL:
        _last["t"] = t
    return _prev_animated(name, t, weather)


B.animated_plate = animated_plate
_prev_render_arr = B.render_arr


def render_arr(arr, name, box):
    if name != FINAL:
        return _prev_render_arr(arr, name, box)
    base, up = _state(CF.state_at(_last["t"]))
    x0, y0, x1, y1 = B.crop_px(name, box)
    k = up.size[0] / base.shape[1]
    img = np.asarray(up.resize((B.W, B.H), Image.LANCZOS, box=(x0 * k, y0 * k, x1 * k, y1 * k)), np.float32)
    delta = arr.astype(np.float32) - base
    if np.abs(delta).max() > 1.0:          # the tear, drips, rings: only where something moves
        for c in range(3):
            img[..., c] += np.asarray(Image.fromarray(delta[..., c], "F").resize((B.W, B.H), Image.LANCZOS,
                                                                                box=(x0, y0, x1, y1)))
    return np.clip(img, 0, 255) / 255.0   # vA.LIN with MIX = 1.0 is x / 255


B.render_arr = render_arr

VER = "v10"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
RFPS = B.RFPS
OUT = HERE.parent / ("S1-motion-v10.mp4" if RFPS == 24 else f"S1-motion-v10-{RFPS}fps.mp4")
frame = B.frame

# v10: tear 1 moves with the cut (falling off his chin ON the new cut)
V7 = sys.modules["build_motion_v7"]
V7.TEAR1 = round(V7.TEAR1 + 1.75, 3)                 # 34.65
V7.TEAR1_OFF_CHIN = V7.TEAR1_OFF_CHIN + 1.75
CF.BEADS = [V7.TEAR1, V7.TEAR2]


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
    tmp = Path(tempfile.mkdtemp(prefix="s1v10_", dir=str(HERE / "work")))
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
        print(f"tear1 {V7.TEAR1} off chin {V7.TEAR1_OFF_CHIN:.3f}; shot 15 zoom 1.00 at {A15:.3f} to {Z_CUT} at {CUT} ({RATE * 100:.1f}%/s), box at cut "
              f"{[round(v, 2) for v in creep_box(CUT)]}, zoom at the end {zoom15(39.66):.3f}")
        render_full(int(B.arg("--jobs", 4)))
