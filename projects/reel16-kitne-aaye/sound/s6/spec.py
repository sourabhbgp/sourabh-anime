"""Spectrograms of takes, stacked. run.sh with matplotlib: spec.py out.png file[:a:b] ..."""
import sys, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A = sys.argv[2:]; fig, ax = plt.subplots(len(A), 1, figsize=(10, 1.9 * len(A)))
for a, q in zip(np.atleast_1d(ax), A):
    p, *r = q.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32); a.specgram(x + 1e-7, 512, 16000, noverlap=384, vmin=-140, vmax=-50); a.set_ylim(0, 6000); a.set_title(p.split("/")[-1], fontsize=8)
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=75)
