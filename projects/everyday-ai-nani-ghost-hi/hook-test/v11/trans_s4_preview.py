"""Issue 3 (Sourabh: keep S4, the village, but make the way in and out smooth). Preview only, on full-v3d, no new art:
  IN  (S3 -> S4): the last 1.5 s of S3 push slowly into the golden window light (1.00 -> 1.18), then a 0.8 s dissolve
      into S4's sunlit wall (both warm, low sun, dappled light: light matches light).
  OUT (S4 -> S5): the last 1.3 s of S4 push into the lit diya (1.00 -> 1.22), then a 1.2 s dissolve through black into
      S5's dark room; S4's hollow far crickets carry 1.2 s under S5's start, fading out (a sound bridge).
Length unchanged (the outgoing shot holds its last frame under each dissolve), so audio stays in sync.
Audio base: out/music-full/full-music-v3-less.wav (M1 already fades across the S3/S4 cut).
Writes out/s4-trans/new.mp4 and old.mp4 (34.17 to 51.17).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/trans_s4_preview.py
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile

P = Path(__file__).resolve().parents[2]
O = P / "out/s4-trans"
SR, T0, T = 48000, 34.1667, 17.0
C1, C2 = 40.1667 - T0, 45.1667 - T0  # S3/S4 and S4/S5 cuts in clip time
W, H = 720, 1280


def run(a):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error"] + a, check=True)


# audio
_, a = wavfile.read(P / "out/music-full/full-music-v3-less.wav")
a = a.astype(np.float64)
seg = a[int(T0 * SR):int((T0 + T) * SR)].copy()
_, s4 = wavfile.read(P / "out/s4-audio-v2.wav")
s4_kind = s4.dtype.kind
s4 = s4.astype(np.float64)
if s4.ndim == 1:
    s4 = np.stack([s4, s4], 1)
s4 = s4 * (2.0 ** 31 if s4_kind == "f" else 1.0)  # float stem -> the int32 scale of the base mix
tail = s4[int(3.8 * SR):int(5.0 * SR)]
g = np.linspace(1, 0, len(tail)) ** 1.5
i = int(C2 * SR)
seg[i:i + len(tail)] += tail * g[:, None]
wavfile.write(O / "_a_new.wav", SR, np.clip(seg, -2**31, 2**31 - 1).astype(np.int32))
wavfile.write(O / "_a_old.wav", SR, a[int(T0 * SR):int((T0 + T) * SR)].astype(np.int32))

D1, D2 = 0.8, 1.2
P1, P2 = 1.5, 1.3
n1 = int((C1 - P1) * 30)
# camera push as a zoom curve in t (eased in), scaled per frame then cropped to the frame
Z1 = f"(1+0.18*pow(min(max(t-{C1 - P1},0)/{P1},1),2))"
nB = int((C2 - C1 - P2) * 30)
Z2 = f"(1+0.22*pow(min(max(t-{C2 - C1 - P2},0)/{P2},1),2))"
src = ["-ss", str(T0), "-t", str(T), "-i", str(P / "out/full-v3d.mp4")]
enc = ["-an", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-r", "30"]
# each part rendered alone (one filter chain per part), then the dissolves
run(src + ["-vf", f"trim=start_frame=0:end_frame={round(C1 * 30)},setpts=PTS-STARTPTS,scale={W}:{H},"
           f"scale=w='2*trunc({W}*{Z1}/2)':h='2*trunc({H}*{Z1}/2)':eval=frame,crop={W}:{H}:x='(iw-{W})*0.86':y='(ih-{H})*0.30',"
           f"tpad=stop_mode=clone:stop_duration={D1}"] + enc + [str(O / "_A.mp4")])
run(src + ["-vf", f"trim=start_frame={round(C1 * 30)}:end_frame={round(C2 * 30)},setpts=PTS-STARTPTS,scale={W}:{H},"
           f"scale=w='2*trunc({W}*{Z2}/2)':h='2*trunc({H}*{Z2}/2)':eval=frame,crop={W}:{H}:x='(iw-{W})*0.73':y='(ih-{H})*0.60',"
           f"tpad=stop_mode=clone:stop_duration={D2}"] + enc + [str(O / "_B.mp4")])
run(src + ["-vf", f"trim=start_frame={round(C2 * 30)}:end_frame={round(T * 30)},setpts=PTS-STARTPTS,scale={W}:{H}"] + enc + [str(O / "_C.mp4")])
run(["-i", str(O / "_A.mp4"), "-i", str(O / "_B.mp4"), "-i", str(O / "_C.mp4"), "-i", str(O / "_a_new.wav"), "-filter_complex",
     f"[0:v][1:v]xfade=transition=fade:duration={D1}:offset={C1}[ab];[ab][2:v]xfade=transition=fadeblack:duration={D2}:offset={C2}[v]",
     "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k",
     "-shortest", str(O / "new.mp4")])
for f in ("_A.mp4", "_B.mp4", "_C.mp4"):
    (O / f).unlink()
run(["-ss", str(T0), "-t", str(T), "-i", str(P / "out/full-v3d.mp4"), "-i", str(O / "_a_old.wav"), "-map", "0:v", "-map", "1:a",
     "-vf", f"scale={W}:{H}", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k",
     "-shortest", str(O / "old.mp4")])
for f in ("_a_new.wav", "_a_old.wav"):
    (O / f).unlink()
print("ok")
