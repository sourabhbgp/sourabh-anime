#!/usr/bin/env python3
"""r14m s6: encode the clips and the previews from render_s6.py's PNGs.

  clips    : s6-a.mkv (r14l [1635, 1708), 73 frames), s6-b.mkv (r14l [1635, 1720), 85 frames): FFV1, yuv420p, 1080x1920,
             30 fps, the same RGB > yuv420p path as r14l (ffmpeg default, colour tags unset like r14l)
  previews : preview-a.mp4, preview-b.mp4, preview-r14l.mp4: r14l 1590-1634, the clip, r14l from 1720 to 1830,
             with r14l's own sound (reel-r14k.wav, r14l's mix) and for a the audio cut of MANIFEST.md applied
Usage (repo root, inside the heavy lock): .venv-voice/bin/python projects/reel14-darwaza/video/r14m/parts/s6/make_s6.py <pngdir_b>
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[3]
MASTER = PRJ / "video/r14/darwaza-r14l.mp4"
WAV = PRJ / "sound/r14/reel-r14k.wav"           # r14l's mix (r14l kept r14k's audio packets unchanged)
PNG = Path(sys.argv[1])                          # render_s6.py b output (a = its first 73 frames)
SR, FPS, SPF = 48000, 30, 1600
P0, P1 = 1590, 1830                              # preview window, r14l frames
CUT = (1708, 1720)                               # version a: r14l audio [1708, 1720) removed
XF = 1440                                        # 30 ms equal-power crossfade centred on the join
TMP = HERE / "_tmp"


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def clip(ver, n):
    run("ffmpeg", "-v", "error", "-y", "-framerate", FPS, "-start_number", 1635, "-i", PNG / "f%04d.png",
        "-frames:v", n, "-c:v", "ffv1", "-level", "3", "-pix_fmt", "yuv420p", "-r", FPS, HERE / f"s6-{ver}.mkv")


def audio(ver):
    x, sr = sf.read(WAV, always_2d=True)
    assert sr == SR
    if ver == "a":
        a, b = CUT[0] * SPF, CUT[1] * SPF
        t = np.linspace(0, np.pi / 2, XF)[:, None]
        head = x[:a + XF // 2].copy()
        tail = x[b - XF // 2:].copy()
        head[-XF:] = head[-XF:] * np.cos(t) + tail[:XF] * np.sin(t)
        x = np.concatenate([head, tail[XF:]])
        end = P1 - (CUT[1] - CUT[0])
    else:
        end = P1
    seg = x[P0 * SPF:end * SPF]
    out = TMP / f"aud-{ver}.wav"
    sf.write(out, seg, SR, subtype="PCM_24")
    return out


def preview(ver, n):
    pre, post = TMP / "pre", TMP / "post"
    if not (post / "f1829.png").exists():
        for d in (pre, post):
            d.mkdir(parents=True, exist_ok=True)
        run("ffmpeg", "-v", "error", "-y", "-i", MASTER, "-vf", rf"select=between(n\,{P0}\,{P1 - 1})", "-vsync", "0",
            "-start_number", P0, TMP / "post/f%04d.png")
    frames = [TMP / "post" / f"f{f:04d}.png" for f in range(P0, 1635)]
    if ver == "r14l":
        frames += [TMP / "post" / f"f{f:04d}.png" for f in range(1635, 1720)]
    else:
        frames += [PNG / f"f{f:04d}.png" for f in range(1635, 1635 + n)]
    frames += [TMP / "post" / f"f{f:04d}.png" for f in range(1720, P1)]
    seq = TMP / f"seq-{ver}"
    seq.mkdir(exist_ok=True)
    for i, p in enumerate(frames):
        q = seq / f"{i:04d}.png"
        if q.exists() or q.is_symlink():
            q.unlink()
        q.symlink_to(p)
    aud = audio("b" if ver == "r14l" else ver)
    run("ffmpeg", "-v", "error", "-y", "-framerate", FPS, "-i", seq / "%04d.png", "-i", aud, "-map", "0:v", "-map",
        "1:a", "-c:v", "libx264", "-crf", 16, "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
        "-shortest", HERE / f"preview-{ver}.mp4")


if __name__ == "__main__":
    TMP.mkdir(exist_ok=True)
    clip("a", 73)
    clip("b", 85)
    for v, n in (("a", 73), ("b", 85), ("r14l", 0)):
        preview(v, n)
    print("done")
