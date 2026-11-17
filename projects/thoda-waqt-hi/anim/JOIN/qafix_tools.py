"""QA fix B1-B6 helpers (worker qafix, 2026-11-17): decode frames, contact sheets, and the GOP splice that writes a new
scene version from the old file with only the fixed frames changed.

splice(old, new_frames, out): new_frames = {frame index: rgb uint8}. Every GOP of the old file that holds a changed
frame is re-encoded (its other frames from the old file's own decode, x264 slow crf 16 as the builders); every other
GOP is the old H.264 bitstream copied byte for byte; the audio stream is copied byte for byte.
"""
import json
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

W, H = 1080, 1920


def keyframes(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "frame=key_frame", "-of", "csv=p=0", str(path)]).decode().split()
    return [i for i, k in enumerate(out) if k.strip().startswith("1")], len(out)


def fps_of(path):
    r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=r_frame_rate", "-of", "csv=p=0", str(path)]).decode().strip()
    a, b = r.split("/")
    return int(a) // int(b)


def decode(path, n0, n1):
    """Frames n0..n1 inclusive as (N, H, W, 3) uint8."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select='between(n\\,{n0}\\,{n1})'",
                          "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True,
                         check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, H, W, 3)


def sheet(rows, out, sc=0.22, labels=None):
    """rows: list of (title, n0, frames). One row per entry."""
    w, h = int(W * sc), int(H * sc)
    cols = max(len(f) for _, _, f in rows)
    im = Image.new("RGB", (cols * w + 90, len(rows) * h), "black")
    d = ImageDraw.Draw(im)
    for r, (title, n0, frames) in enumerate(rows):
        d.text((4, r * h + 6), title, fill="white")
        for i, f in enumerate(frames):
            x, y = 90 + i * w, r * h
            im.paste(Image.fromarray(f).resize((w, h), Image.LANCZOS), (x, y))
            d.text((x + 4, y + 4), f"f{n0 + i}", fill="yellow")
    im.save(out, quality=90)
    return out


YUV = W * H * 3 // 2


def decode_yuv(path, n0, n1):
    """Frames n0..n1 inclusive as raw yuv420p bytes (no colour conversion)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select='between(n\\,{n0}\\,{n1})'",
                          "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True,
                         check=True).stdout
    return [out[k * YUV:(k + 1) * YUV] for k in range(len(out) // YUV)]


def rgb_to_yuv(rgb):
    """An RGB frame to yuv420p by the same ffmpeg conversion the builders' encoders use (rgb24 in, yuv420p out)."""
    return subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i",
                           "-", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], input=np.ascontiguousarray(rgb).tobytes(),
                          capture_output=True, check=True).stdout


def splice(old, new_frames, out, log=None, crf=8):
    old, out = Path(old), Path(out)
    kf, n = keyframes(old)
    fps = fps_of(old)
    gops = [(kf[i], kf[i + 1] if i + 1 < len(kf) else n) for i in range(len(kf))]
    dirty = sorted({g for g in gops for f in new_frames if g[0] <= f < g[1]})
    tmp = Path(tempfile.mkdtemp(prefix="qafix_"))
    # the old video cut into its GOPs without decoding (each segment starts on its IDR; pts kept)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(old), "-map", "0:v", "-c", "copy", "-f", "segment",
                    "-segment_frames", ",".join(str(k) for k in kf[1:]), "-reset_timestamps", "1",
                    str(tmp / "seg%03d.mp4")], check=True)
    segs = sorted(tmp.glob("seg*.mp4"))
    assert len(segs) == len(gops), (len(segs), len(gops))
    for g, (a, b) in enumerate(gops):
        assert keyframes(segs[g])[1] == b - a, (a, b)
        if (a, b) not in dirty:
            continue
        fr = decode_yuv(old, a, b - 1)
        assert len(fr) == b - a, (a, b, len(fr))
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s",
                                f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow",
                                "-crf", str(crf), "-pix_fmt", "yuv420p", str(segs[g])], stdin=subprocess.PIPE)
        for i in range(a, b):
            enc.stdin.write(rgb_to_yuv(new_frames[i]) if i in new_frames else fr[i - a])
        enc.stdin.close()
        assert enc.wait() == 0
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in segs))
    vid = tmp / "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(vid)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(old), "-map", "0:v", "-map", "1:a",
                    "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir():
        p.unlink()
    tmp.rmdir()
    info = dict(old=str(old), out=str(out), fps=fps, frames=n, dirty_gops=dirty, changed=sorted(new_frames))
    if log:
        Path(log).write_text(json.dumps(info, indent=1))
    return info


def compare(old, new, chunk=60):
    """Per-frame max/mean abs diff of the decoded pictures, and the audio packets' bytes (md5 of each stream)."""
    import hashlib
    _, n = keyframes(old)
    _, n2 = keyframes(new)
    assert n == n2, (n, n2)
    p = [subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(f), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                          stdout=subprocess.PIPE) for f in (old, new)]
    rows = []
    for i in range(n):
        a = np.frombuffer(p[0].stdout.read(W * H * 3), np.uint8).astype(np.int16)
        b = np.frombuffer(p[1].stdout.read(W * H * 3), np.uint8).astype(np.int16)
        d = np.abs(a - b)
        rows.append((i, int(d.max()), float(d.mean())))
    for q in p:
        q.wait()
    md5 = [hashlib.md5(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a", "-c", "copy",
                                                "-f", "data", "-"])).hexdigest() for f in (old, new)]
    pcm = [hashlib.md5(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(f), "-map", "0:a", "-f", "s16le",
                                                "-"])).hexdigest() for f in (old, new)]
    return rows, md5, pcm
