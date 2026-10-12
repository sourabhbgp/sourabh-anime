"""Click-like transient scan (sample-step check): flags samples whose first difference jumps far above the local
level of the difference signal (a click is a step much sharper than the sound around it).
Usage: python click_scan.py <audio> [t0 t1] [ratio]"""
import subprocess, sys
import numpy as np
f = sys.argv[1]; t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 4
ratio = float(sys.argv[4]) if len(sys.argv) > 4 else 8
SR = 48000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, "<f4").astype(np.float64)
d = np.abs(np.diff(x)); k = int(0.02 * SR)
loc = np.sqrt(np.convolve(d ** 2, np.ones(k) / k, "same")) + 1e-6       # 20 ms local level of the step signal
lvl = np.sqrt(np.convolve(x ** 2, np.ones(k) / k, "same")[1:]) + 1e-9
hit = (d > ratio * loc) & (d > 0.01) & (20 * np.log10(lvl) > -60)       # sharp AND audible
idx = np.nonzero(hit)[0]
groups = []
for i in idx:
    if not groups or i - groups[-1][-1] > int(0.01 * SR): groups.append([i])
    else: groups[-1].append(i)
print(f"{f.split('/')[-1]}: {len(groups)} click-like events in {t0}-{t1} s (step > {ratio}x local, > 0.01)")
for g in groups[:30]:
    i = g[0]; print(f"  {t0 + i / SR:.3f} s  step {d[i]:.3f}  local {loc[i]:.4f}  level {20*np.log10(lvl[i]):.0f} dBFS")
