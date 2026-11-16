"""Thoda Waqt S1 motion v5 = Scene 1 FINAL: motion v4 plus her hair and skirt from the video model (2026-11-16).

Sourabh approved the cloth-model pilot (anim/S1/clothmodel/REPORT.md): in shot 2 (S1-01) her skirt and hair, in shot 5
(S1-03ha) her skirt, sway from Index-AniSora clips whose first and last frame are the plate. The pilot's composite
(clothmodel/composite.py: Model, colour and sharpness matched to the plate, soft mask, even drawings) goes on the PLATE
before v4's rain rings, drips, rain and camera push, exactly as the approved compare videos were made. Every other shot
is v4 unchanged.
Run with .venv-parler:
  python build_motion_v5.py [--fps 30] [--jobs 4]  -> ../S1-motion-v5.mp4 (or ../S1-motion-v5-30fps.mp4)
  python build_motion_v5.py --still T               -> work/v5/still_T.png
"""
import os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v4 as V4             # noqa: E402  (v3 + lip sync + cry face + shot 9 settle + QA fixes)

CLOTH = HERE.parent / "clothmodel"
sys.path.insert(0, str(CLOTH))
import composite as CM                   # noqa: E402

B, vA = V4.B, V4.vA
# the approved layers (clothmodel/REPORT.md "Rebuild", --tag final): clip, crop, parts, pick, drawings a second
LAYERS = {
    "S1-01": [("raw/r2b-S1-01.mp4", "S1-01", "skirt", "drop4", "12"),
              ("raw/r3b-S1-01-hair.mp4", "S1-01-hair", "hair", "every2", "8")],
    "S1-03ha": [("raw/r2b-S1-03ha.mp4", "S1-03ha", "skirt", "every2", "8")],
}
_models = {}


def model(name):
    """Built on first use, so a render worker that never shows the plate never loads the clips."""
    if name not in _models:
        _models[name] = CM.Model(name, LAYERS[name])
    return _models[name]


_v4_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    if name not in LAYERS:
        return _v4_animated(name, t, weather)
    c = B.cfg(name)
    base = c["plate"]
    c["plate"] = model(name).plate_at(t - CM.SHOT[name]["t0"])   # hair and skirt before rings, drips, camera
    try:
        B._anim.pop((name, round(t * B.RFPS), weather), None)
        return _v4_animated(name, t, weather)
    finally:
        c["plate"] = base
        B._anim.pop((name, round(t * B.RFPS), weather), None)


B.animated_plate = animated_plate

VER = "v5"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
RFPS = B.RFPS
OUT = HERE.parent / ("S1-motion-v5.mp4" if RFPS == 24 else f"S1-motion-v5-{RFPS}fps.mp4")
frame = B.frame


def render_chunk(job):
    """Defined here so spawned workers import this module and get every patch."""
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
    tmp = Path(tempfile.mkdtemp(prefix="s1v5_", dir=str(HERE / "work")))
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
    else:
        render_full(int(B.arg("--jobs", 4)))
