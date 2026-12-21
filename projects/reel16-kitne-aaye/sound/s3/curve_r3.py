"""The piano's level from its entry in scene 4 to the end of scene 5, against the drawn line and the room. Run from sound/s3 after the builds."""
from lib_r3 import *
def k(x, win=.5):
    y = pl.Meter(SR); z = x.copy()
    for f in y._filters.values(): z = lfilter(f.b, f.a, z, axis=0) * f.passband_gain
    p = (z ** 2).sum(1); n = round(win * SR); return np.array([-.691 + 10 * np.log10(p[i:i + n].mean() + 1e-12) for i in range(0, len(p) - n + 1, n)])
M = np.vstack([sf.read(f"../{s}/stems-r3/music.wav")[0] for s in ("s4", "s5")]); R = np.vstack([sf.read(f"../{s}/stems-r3/room.wav")[0] for s in ("s4", "s5")])
bp = lambda x: sosfiltfilt(butter(4, [300, 4000], "band", fs=SR, output="sos"), x, axis=0); d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
h = k(M) - VS; t = np.arange(len(h)) / 2; w = np.interp(t + .25, *zip(*DRAWN)); PM, PR = bp(M), bp(R)
print("scene-4 s | piano | drawn | diff | over the room on a phone (dB, half seconds)")
for i in range(12, len(h)): 
    a = slice(int(t[i] * SR), int((t[i] + .5) * SR)); print(f"{'s4' if t[i] < 17.5 else 's5'} {t[i] if t[i] < 17.5 else t[i] - 17.5:5.1f} {h[i]:6.1f} {w[i]:6.1f} {h[i] - w[i]:5.1f} {d(PM[a]) - d(PR[a]):5.1f}", end="   " if i % 3 else "\n")
j = round(17.5 * SR); z = np.abs(np.diff(M, axis=0)).max(1); print("\nstep at the scene join", f"{z[j-1]:.6f}", "usual", f"{np.percentile(z[j-SR:j+SR], 99):.6f}"); q = h[12:] - w[12:]; q5 = q[23:]; print("scene 5 over/under drawn: max %.1f min %.1f; all: max %.1f min %.1f" % (q5.max(), q5.min(), q.max(), q.min()))
a, b = (sf.read(f"../s4/{p}/music.wav")[0] for p in ("stems", "stems-r3")); n = round(14.2 * SR); print("scene 4 piano same as round 1 to 14.20:", np.abs(a[:n] - b[:n]).max() < 1e-6)
x = sf.read("../s5/stems-r3/line-snap.wav")[0]; mt = pl.Meter(SR, block_size=.2); print("snap halves LUFS", [round(mt.integrated_loudness(x[int(p * SR):int(q * SR)]), 1) for p, q in ((1.5, 2.13), (2.21, 3.12))])
