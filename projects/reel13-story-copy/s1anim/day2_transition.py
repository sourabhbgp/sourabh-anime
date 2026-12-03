#!/usr/bin/env python3
"""Reel 13, the day-two transition between Scene 1 and Scene 2 (plan: director/DAY2-TRANSITION.md, option A).
1.0 s, 30 frames: out of Scene 1's black, the empty classroom (approved place sheet S0-class-desk) in grey morning
light that lifts a little, rain on the window glass on Scene 1's clock, a slow push; then an 8-frame dissolve into
Scene 2's first frame. Audio: media/s2/day2-transition.wav (beds running on + a far school bell), built by
sound/s2/build_s2.py.
Usage (repo root): python3 projects/reel13-story-copy/s1anim/day2_transition.py [scene-2 video for its first frame]
Writes s1anim/out/day2-transition.mp4."""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import build as B   # Scene 1's helpers: ease, view, rain, upscale (same rain layer, same resize)

HERE = Path(__file__).parent
PRJ = HERE.parent
FPS, W, H = B.FPS, B.W, B.H
NF = 30                                   # exactly 1.0 s
T0 = B.TOTAL                              # reel time of frame 0: the rain keeps Scene 1's clock
PLATE = PRJ / "board/frames/S0-class-desk.png"
AUDIO = PRJ / "media/s2/day2-transition.wav"
S2 = Path(sys.argv[1]) if len(sys.argv) > 1 else PRJ / "media/s2/preview/S2-preview.mp4"
OUT = HERE / "out/day2-transition.mp4"

Z0, Z1, FX, FY = 1.000, 1.030, 0.50, 0.42  # slow push held on the far wall, where S1-07a's group sat
FADE_IN, XF = 9, 9                         # frames 0-7 rise out of black, frames 22-29 dissolve (the 9th is the next clip)
B.RAIN["T"] = [(0.0, 0.02, 0.21, 0.52), (0.26, 0.17, 0.34, 0.42)]   # near windows (left), back windows


def first_frame(video):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (W, H), raw)


def grade(im, u):
    """Morning light lifting: -6% brightness to 0, a slight cool lift in the shadows, eased over 0 to 0.75 s."""
    a = np.asarray(im, dtype=np.float32)
    k = B.ease(u)
    lum = a.mean(2, keepdims=True) / 255
    a = a * (0.94 + 0.06 * k)
    a[..., 2:3] += 3 * (1 - lum)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def main():
    plate = B.load(B.upscale(PLATE))
    nxt = first_frame(S2)
    black = Image.new("RGB", (W, H))
    OUT.parent.mkdir(exist_ok=True)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(OUT)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        t = f / FPS
        z = Z0 + (Z1 - Z0) * B.ease(t / (NF / FPS))
        frame = grade(B.view(B.rain("T", plate, T0 + t), z, FX, FY), t / 0.75)
        if f < FADE_IN - 1:
            frame = Image.blend(black, frame, B.ease((f + 1) / FADE_IN))
        if f > NF - XF:
            frame = Image.blend(frame, nxt, B.ease((f - (NF - XF)) / XF))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(OUT)


if __name__ == "__main__":
    main()
