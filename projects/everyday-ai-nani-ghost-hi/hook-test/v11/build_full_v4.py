"""full-v4 (2026-10-29 next session): the final build with everything Sourabh approved this session.
Picture, in one pass (frame-exact, 30 fps, 1080x1920):
  join  hook v12bc 598 + S2 v5 487 + S3 v3 120 + S4 v4 150 + S5 v10 599 + beat v2 105 + S6/7 v7 855 + S8 v7 (Kaun) 483
        + S9 v5 428 + S10 v5 365 + CTA v4 (Bachcho clock) 402 = 4592 frames (153.07 s)
  grade the night grade (grade_night.grade) on S5 to S8 (frames 1355 to 3396), as full-v3d
  S3->S4 the last 1.5 s of S3 push into the window light (1.00 -> 1.18, anchor 0.86/0.30), then S3's last frame held under
        a 0.8 s dissolve into S4 through a warm light veil (QA A#1: no face over a body); pushes ease in and out
  S4->S5 the last 1.3 s of S4 push into the lit diya (1.00 -> 1.22, anchored ON the flame 0.793/0.607 so it does not drift),
        then a 1.2 s fade through black into the GRADED S5 (the grade first, then the dissolve)
Audio: out/full-audio-v4-more.wav and -less.wav (audio_full_v4.py, audio_music_v4.py).
Writes out/full-v4-picture.mp4, out/full-v4-more.mp4, out/full-v4-less.mp4.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_full_v4.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
P = H.parents[1]
OUT = P / "out"
sys.path.insert(0, str(H))
from grade_night import grade  # noqa: E402

W, H_, FPS = 1080, 1920, 30
PARTS = [("hook-test-v12bc", 598), ("s2-v5", 487), ("s3-v3", 120), ("s4-v4", 150), ("s5-v10", 599), ("beat-v2", 105),
         ("s67-v8", 855), ("s8-v8", 483), ("s9-v6", 428), ("s10-v6", 395), ("cta-v4", 429)]
G0, G1 = 1355, 3396          # night grade, inclusive
C1, C2 = 1205, 1355          # S3/S4 and S4/S5 cuts (first frame of the new shot)
P1, D1, Z1, A1 = 45, 24, 0.18, (0.86, 0.30)
P2, D2, Z2, A2 = 39, 36, 0.22, (0.793, 0.607)


def ease2(u):
    """QA full-v4 A#2: ease in AND out (smoothstep): the push comes to rest on the held frame, no stop in one frame"""
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


WARM = np.array([255.0, 214.0, 150.0], np.float32)


def push(f, z, ax, ay):
    if z <= 1.0001:
        return f
    w, h = int(round(W * z)), int(round(H_ * z))
    im = Image.fromarray(f).resize((w, h), Image.LANCZOS)
    x, y = int(round((w - W) * ax)), int(round((h - H_) * ay))
    return np.asarray(im.crop((x, y, x + W, y + H_)))


def frames():
    for name, n in PARTS:
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(OUT / f"{name}-picture.mp4"), "-f", "rawvideo",
                               "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        k = 0
        while k < n:
            b = rd.stdout.read(W * H_ * 3)
            if len(b) < W * H_ * 3:
                raise SystemExit(f"{name}: only {k} of {n} frames")
            yield np.frombuffer(b, np.uint8).reshape(H_, W, 3)
            k += 1
        rd.stdout.close()
        rd.wait()


def main():
    dst = OUT / "full-v4-picture.mp4"
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
                           "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    held1 = held2 = None
    i = 0
    for f in frames():
        if G0 <= i <= G1:
            f = grade(f)
        if C1 - P1 <= i < C1:                       # S3: push into the window light
            f = push(f, 1 + Z1 * ease2((i - (C1 - P1) + 1) / P1), *A1)
            held1 = f
        elif C1 <= i < C1 + D1:                     # dissolve S3 (held) -> S4 THROUGH warm window light
            a = (i - C1 + 1) / (D1 + 1)             # QA full-v4 A#1: a plain dissolve laid her portrait over Beta
            base = (1 - a) * held1.astype(np.float32) + a * f.astype(np.float32)
            veil = ease2(1.5 * np.sin(np.pi * a)) * 0.88  # verify: eased in and out, no abrupt start
            f = np.clip(base * (1 - veil) + WARM * veil, 0, 255).round().astype(np.uint8)
        if C2 - P2 <= i < C2:                       # S4: push into the diya
            f = push(f, 1 + Z2 * ease2((i - (C2 - P2) + 1) / P2), *A2)
            held2 = f
        elif C2 <= i < C2 + D2:                     # fade through black: S4 (held) out, graded S5 in
            u = (i - C2 + 1) / (D2 + 1)
            f = (held2.astype(np.float32) * max(0.0, 1 - 2 * u) if u < 0.5 else f.astype(np.float32) * (2 * u - 1)).round().astype(np.uint8)
        wr.stdin.write(np.ascontiguousarray(f).tobytes())
        i += 1
    wr.stdin.close()
    wr.wait()
    print("picture", i, "frames")
    for v in ("more", "less"):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(dst), "-i", str(OUT / f"full-audio-v4-{v}.wav"), "-map", "0:v",
                        "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{i / FPS:.4f}",
                        str(OUT / f"full-v4-{v}.mp4")], check=True)
        print("wrote", OUT / f"full-v4-{v}.mp4")


if __name__ == "__main__":
    main()
