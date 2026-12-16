"""Checks on round 3: identity outside the line, loudness, real times, clicks. Run from sound/s1, same packages as the mix plus praat-parselmouth."""
import subprocess, re, numpy as np, soundfile as sf, parselmouth
I = lambda f: sf.read(f, dtype="int32")[0]
for new, old, t0 in (("s1-r3.wav", "s1-r2.wav", 4.0), ("hook-plus-s1-r3.wav", "hook-plus-s1-r2.wav", 0.0)):
    a, b = I(new), I(old); d = np.where((a != b).any(1))[0]; t = subprocess.run(["ffmpeg", "-hide_banner", "-i", new, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    print(new, "same length", len(a) == len(b), "| differs only from", round(t0 + d[0] / 48000, 3), "to", round(t0 + d[-1] / 48000, 3), "| I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1])
p = sf.read("stems-r2/piano.wav")[0]
for k in "123":
    x = sf.read(f"stems-r3/last-{k}.wav")[0].mean(1); h = 480; e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + h] ** 2)) + 1e-9) for i in range(0, len(x) - h, h)]); on = np.where(e > -42)[0]
    s = np.split(on, np.where(np.diff(on) > 25)[0] + 1); q = parselmouth.Sound(x, 48000).to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); f, t = q.selected_array["frequency"], q.xs()
    print("take", k, [(round(4 + i[0] / 100, 2), round(4 + i[-1] / 100 + .01, 2)) for i in s], "median", round(np.median(f[f > 0])), "| Papa", round(np.median(f[(f > 0) & (t < 22.7)])), "| line", round(np.median(f[(f > 0) & (t > 22.8)])))
    v = t[(f > 0)]; z = (f > 0) & (t > v[-1] - .3); print("    last 0.3 s pitch", f[z].round().astype(int)[::4], "level", [round(e[int(c * 100):int(c * 100) + 5].max()) for c in np.arange(v[-1] - .35, v[-1] + .1, .05)])
    y = sf.read(f"last-r3-{k}.wav")[0].mean(1); D = np.abs(np.diff(y)); w = lambda t: int((t - 20.40) * 48000)
    print("    step at window edges", D[w(25.49):w(25.52)].max().round(4), D[w(28.44):w(28.465)].max().round(4), "largest in line", D[w(25.85):w(28.2)].max().round(3))
