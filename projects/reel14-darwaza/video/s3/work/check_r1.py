import subprocess, numpy as np, json, sys
mp4 = sys.argv[1]; W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
print("frames", len(v))
print("black (mean<12):", [i for i in range(len(v)) if v[i].mean() < 12])
d = np.abs(np.diff(v, axis=0)).mean((1, 2))
print("frozen (diff<0.02):", [i + 1 for i in range(len(d)) if d[i] < 0.02])
print("cuts (diff>8):", [(i + 1, round(float(d[i]), 1)) for i in range(len(d)) if d[i] > 8])
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
j = np.abs(np.diff(a)); k = np.where(j > 0.25)[0]
print("sample jumps >0.25 at s:", sorted(set(round(x / 48000, 2) for x in k))[:20])
print("first/last sample", a[0], a[-1], "abs max", np.abs(a).max())
