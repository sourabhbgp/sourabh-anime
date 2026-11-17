"""Null test S5 v4 against v3 (v4: A's S5-02 flap reads his new in-scene voice, so frames 124-125 and 136-137 may change; audio voice stem changed by design: the non-voice stems were null-tested in audio/S5): the audio (decoded PCM) and every frame before S5-04 becomes visible must be unchanged.
Run: .venv-parler/bin/python null_v4.py [24|30] [join]"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
fps = int(sys.argv[1]) if len(sys.argv) > 1 else 24
join = "join" in sys.argv
if join:
    a, b = HERE / "S4S5-join-v3.mp4", HERE / "S4S5-join-v4.mp4"
else:
    a, b = [HERE / (f"S5-{v}.mp4" if fps == 24 else f"S5-{v}-{fps}fps.mp4") for v in ("v3", "v4")]
J = json.loads((HERE / "timing-s5-v4.json").read_text())
T0 = J["file"][0]
s4_on = [s for s in J["shots"] if s["plate"] == "S5-04"][0]["visible"][0]               # S5-04 first visible (soft cut start)
off = (112 / 24) if join else 0.0                                                  # join: S4 frames 62-173 first
W, H = 1080, 1920


def pcm(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "s16le", "-ac", "2",
                                         "-ar", "48000", "-"], capture_output=True).stdout, np.int16)


def frames(p):
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:v", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                          stdout=subprocess.PIPE)
    while True:
        buf = pr.stdout.read(W * H)
        if len(buf) < W * H:
            return
        yield np.frombuffer(buf, np.uint8).reshape(H, W)


pa, pb = pcm(a), pcm(b)
print(f"audio: {len(pa)} vs {len(pb)} samples, identical={len(pa) == len(pb) and np.array_equal(pa, pb)}, "
      f"max diff {int(np.abs(pa[:min(len(pa), len(pb))].astype(int) - pb[:min(len(pa), len(pb))]).max())}")
before, after, n = [], [], 0
for i, (fa, fb) in enumerate(zip(frames(a), frames(b))):
    t = i / fps - off + T0
    d = np.abs(fa.astype(np.int16) - fb).astype(np.float32)
    (before if t < s4_on - 1 / fps else after).append((round(t, 3), float(d.mean()), int((d > 24).sum())))
    n += 1
mb = max(before, key=lambda r: r[1]) if before else None
print(f"frames compared {n}; before S5-04 ({s4_on:.3f}): {len(before)} frames, worst mean diff {mb[1]:.3f} at t {mb[0]} "
      f"(pixels >24: {max(r[2] for r in before)})")
ch = [r for r in after if r[2] > 0]
print(f"S5-04 frames: {len(after)}, changed {len(ch)} (first t {ch[0][0] if ch else '-'}), worst mean {max(r[1] for r in after):.3f}")
chb = [r for r in before if r[2] > 4]
print("before S5-04, frames with >4 pixels over 24:", chb)
