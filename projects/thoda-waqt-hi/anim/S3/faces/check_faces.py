"""Check the S3 FACES patch on the real builder (build_slideshow_v2.py = v3's picture): every changed frame, face crops
at 3x, the patch next to the unpatched frame; plus short test clips with the scene's music mix.
Run (.venv-parler):  python check_faces.py [--fps 24|30] [--clips]
Writes work/strip-<fps>-<name>.jpg and test/T<n>-<name>.mp4 (24 fps, --clips).
"""
import subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
S3 = HERE.parent
sys.path.insert(0, str(S3))
sys.path.insert(0, str(HERE))
fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24
sys.argv = [sys.argv[0], "--fps", str(fps)] + (["--clips"] if "--clips" in sys.argv else [])
import build_slideshow_v2 as B      # noqa: E402
import s3_faces                     # noqa: E402

_orig_render_shot = B.render_shot
s3_faces.install(B.__dict__)
patched = B.render_shot

WIN = {   # name: (t0, t1, plate, face box key or the mouth box)
    "lip": (3.30, 4.75, "S3-01b", "S3-01b|mouth"),
    "cut1000": (9.70, 10.33, "S3-03c", "S3-03c|him"),
    "cut1000-wide": (9.70, 10.20, "S3-03", "S3-03|him"),
    "swap2620": (26.08, 26.38, "S3-07a", "S3-07a|him"),
    "swap3164": (31.52, 31.80, "S3-08a", "S3-08a|him"),
    "tear": (37.70, 39.60, "S3-10", "S3-10|him"),
}


def shot_of(plate, t):
    for s in B.SHOTS:
        if plate in s["plates"]:
            return s


def out_box(plate, key, t):
    """The face box in OUTPUT px at t."""
    s = shot_of(plate, t)
    x, y, w, h = B.box_at(s, t)
    _, ox, oy, bw, bh = B.plate(plate)
    X0, Y0 = ox + bw * x / 100, oy + bh * y / 100
    sx, sy = B.W / (bw * w / 100), B.H / (bh * h / 100)
    fx, fy, fs = s3_faces.BOXES[key]
    return [round((fx - X0) * sx), round((fy - Y0) * sy), round((fx + fs - X0) * sx), round((fy + fs - Y0) * sy)]


def strip(name):
    t0, t1, plate, key = WIN[name]
    rows = []
    for n in range(int(np.ceil(t0 * fps)), int(np.floor(t1 * fps)) + 1):
        t = n / fps
        bx = out_box(plate, key, t)
        on = Image.fromarray(B.frame(t)).crop(bx)
        B.render_shot = _orig_render_shot
        off = Image.fromarray(B.frame(t)).crop(bx)
        B.render_shot = patched
        k = 300 / on.size[0]
        tile = Image.new("RGB", (600, round(on.size[1] * k) + 16), (20, 20, 20))
        tile.paste(off.resize((300, round(on.size[1] * k)), Image.LANCZOS), (0, 16))
        tile.paste(on.resize((300, round(on.size[1] * k)), Image.LANCZOS), (300, 16))
        lab = s3_faces.paint_key(plate, t) if plate != "S3-03c" else (s3_faces.paint_key("S3-03", t),
                                                                       s3_faces.paint_key("S3-03c", t))
        ImageDraw.Draw(tile).text((4, 2), f"{name} {fps}fps n{n} t={t:.3f} f24={s3_faces.f24(t)} {lab}  (left: v3, "
                                          f"right: patched)", fill=(255, 255, 0))
        rows.append(tile)
    cols = 6
    h = max(r.size[1] for r in rows)
    sheet = Image.new("RGB", (600 * cols, h * ((len(rows) + cols - 1) // cols)), (0, 0, 0))
    for i, r in enumerate(rows):
        sheet.paste(r, ((i % cols) * 600, (i // cols) * h))
    sheet.save(HERE / "work" / f"strip-{fps}-{name}.jpg", quality=88)
    print("strip", name, len(rows), "frames")


CLIPS = [("T1-lip", 2.6, 5.6), ("T2-cut1000", 8.6, 11.6), ("T3-swap2620", 25.2, 27.9), ("T4-smile", 30.6, 33.0),
         ("T5-tear", 36.3, 39.9)]


def clip(name, t0, t1):
    (HERE / "test").mkdir(exist_ok=True)
    n0, n1 = round(t0 * fps), round(t1 * fps)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r", str(fps),
         "-i", "-", "-ss", f"{t0:.4f}", "-t", f"{t1 - t0:.4f}", "-i", str(B.PROJ / "audio/S3/S3-FINAL-music.wav"),
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac",
         "-shortest", str(HERE / "test" / f"{name}.mp4")], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        enc.stdin.write(B.frame(n / fps).tobytes())
    enc.stdin.close()
    enc.wait()
    print("clip", name)


if __name__ == "__main__":
    for w in WIN:
        strip(w)
    if "--clips" in sys.argv:
        for c in CLIPS:
            clip(*c)
