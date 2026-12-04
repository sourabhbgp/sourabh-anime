"""Join hook-plus-s2-r3.mp4 (frames 0-438 unchanged) + scene3-r2.mp4 (its frames 0-29 = the S2-04 > S3-00 dissolve,
replacing hook-plus-s2-r3's 439-468) > hook-s2-s3-r1.mp4. Audio: hook-plus-s2-r3's audio through 469 frames, faded out
(equal power) over the dissolve, plus scene3-r2.wav from frame 439."""
import subprocess, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parents[1]
A, B, DST = H.parent / "s2/hook-plus-s2-r3.mp4", H / "scene3-r2.mp4", H / "hook-s2-s3-r1.mp4"
B_WAV = H.parents[1] / "sound/s3/scene3-r2.wav"
SR, FPS, CUT, NA = 48000, 30, 439, 469
if DST.exists(): raise SystemExit(f"{DST} exists")
def pcm(src):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).reshape(-1, 2).astype(np.float64)
a, b = pcm(A), pcm(B_WAV)
i0, i1 = CUT * SR // FPS, NA * SR // FPS
a = a[:i1].copy()
u = np.linspace(0, 1, i1 - i0)[:, None]
a[i0:] *= np.cos(u * np.pi / 2)                       # scene 2 fades under the dissolve
n = i0 + len(b)
out = np.zeros((n, 2)); out[:i1] += a; out[i0:] += b
wav = H / "work/hook-s2-s3-r1.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le",
                str(wav)], input=out.tobytes(), check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A), "-i", str(B), "-i", str(wav), "-filter_complex",
                f"[0:v]trim=end_frame={CUT},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]",
                "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-r", "30", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{(CUT + 480) / FPS:.3f}", str(DST)],
               check=True)
print(DST)
