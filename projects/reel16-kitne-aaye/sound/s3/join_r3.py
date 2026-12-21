"""The listen file: last 6 s of the approved scene 2 (from the r3d video) + scenes 3, 4, 5. Run from sound/s3, packages as build_s3.py"""
import subprocess, numpy as np, soundfile as sf, pyloudnorm as pl
SR = 48000; raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "../../video/s2r3d/hook-s1-s2-r3d.mp4", "-vn", "-ac", "2", "-ar", str(SR), "-f", "f64le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, "<f8").reshape(-1, 2); c = round(48.866667 * SR); a = a[c - 6 * SR:c].copy(); l = sf.read("s3-lead-in.wav")[0]; a[-len(l):] += l          # scene 3's night comes in 0.30 s before the cut
P = [a] + [sf.read(f"../{s}/{s}-{r}.wav")[0] for s, r in (("s3", "r2"), ("s4", "r3"), ("s5", "r3"))]; J = np.vstack(P); sf.write("s3-s4-s5-listen-r3.wav", J, SR, subtype="PCM_24"); t = 0
d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); print("len %.2f" % (len(J) / SR), "LUFS %.1f" % pl.Meter(SR).integrated_loudness(J))
for p, n in zip(P[:-1], ("2 to 3", "3 to 4", "4 to 5")):
    t += len(p); k = np.abs(np.diff(J[t - 2400:t + 2400], axis=0)).max(1); print(f"join {n} at {t / SR:.2f}: step {k[2399]:.5f}, usual {np.percentile(k, 99):.5f} | 0.1 s levels", [round(float(d(J[t + i * 4800:t + (i + 1) * 4800])), 1) for i in range(-4, 5)])
