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
# r2: 9 kHz+ spike test (clicks) and the audio level across the join seam
from scipy.signal import butter, sosfilt
h = sosfilt(butter(4, 9000, "high", fs=48000, output="sos"), a.astype(np.float64))
e = np.abs(h); med = np.median(e) + 1e-9
print("hf spikes (>40x median):", sorted(set(round(x / 48000, 2) for x in np.where(e > 40 * med * 10)[0]))[:20])
r = [20 * np.log10(np.sqrt(np.mean(a[int(t * 48000):int((t + 0.1) * 48000)] ** 2)) + 1e-9) for t in np.arange(0, len(a) / 48000 - 0.1, 0.1)]
if len(r) > 160: print("rms 0.1 s, 14.0-16.5 s:", [round(x, 1) for x in r[140:165]])
