"""Join r2 (BUILD-JOIN-R2-BRIEF.md): hook-plus-s2-r3.mp4 frames 0-438 unchanged, HARD CUT to scene3-r3.mp4 (its frame 0
= the time-lapse's first frame) > hook-s2-s3-r2.mp4. Audio: hook-plus-s2-r3's audio carries 0.6 s past the cut,
faded out (equal power) under the time-lapse's room tone, plus scene3-r3.wav from frame 439."""
import subprocess, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parents[1]
A, B, DST = H.parent / "s2/hook-plus-s2-r3.mp4", H / "scene3-r3.mp4", H / "hook-s2-s3-r2.mp4"
B_WAV = H.parents[1] / "sound/s3/scene3-r3.wav"
SR, FPS, CUT, TAIL = 48000, 30, 439, 0.6
if DST.exists(): raise SystemExit(f"{DST} exists")
def pcm(src):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).reshape(-1, 2).astype(np.float64)
a, b = pcm(A), pcm(B_WAV)
nb = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                               "stream=nb_read_frames", "-of", "csv=p=0", str(B)], capture_output=True, text=True).stdout.strip().strip(","))
i0, i1 = CUT * SR // FPS, CUT * SR // FPS + int(TAIL * SR)
a = a[:i1].copy()
u = np.linspace(0, 1, i1 - i0)[:, None]
a[i0:] *= np.cos(u * np.pi / 2)
n = i0 + len(b)
out = np.zeros((n, 2)); out[:i1] += a; out[i0:] += b
wav = H / "work/hook-s2-s3-r2.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le",
                str(wav)], input=out.tobytes(), check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A), "-i", str(B), "-i", str(wav), "-filter_complex",
                f"[0:v]trim=end_frame={CUT},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]",
                "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-r", "30", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{(CUT + nb) / FPS:.3f}", str(DST)],
               check=True)
print(DST, CUT + nb, "frames")
