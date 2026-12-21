"""Measures hook-push-<tag>: times, loudest things, true peak, sameness with the film after the cut -> cues-<tag>.json. bash ../s6/run.sh check_push.py r1"""
import sys, json, glob, re, subprocess, numpy as np, soundfile as sf
T = sys.argv[1]; SR = 48000; rd = lambda f: sf.read(f, always_2d=True)[0]; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); C = {}
for f in sorted(glob.glob(f"stems-{T}/*.wav")):
    n = f.split("/")[-1][:-4]; x = rd(f)
    if n.startswith("bed-"): print(f"{n:18} {d(x[:SR]):.0f} dB at the start, {d(x[int(3.3*SR):int(4.7*SR)]):.0f} in the silence"); continue
    e = np.array([d(x[i:i + 480]) for i in range(0, len(x) - 480, 240)]); on = np.where(e > e.max() - 28)[0]; m = max(d(x[i:i + 1440]) for i in range(0, len(x) - 1440, 240)); C[n] = [round(float(on[0] / 200), 2), round(float(on[-1] / 200 + .01), 2), round(float(e.argmax() / 200), 2)]; print(f"{n:18} {C[n][0]:.2f} to {C[n][1]:.2f}, loudest {C[n][2]:.2f}, 30 ms max {m:.1f} dB")
z = rd(f"hook-push-{T}-into-film.wav"); print("level every 0.1 s:", " ".join("%.1f:%.0f" % (t, d(z[int(t * SR):int((t + .1) * SR)])) for t in np.arange(0, 6.2, .1)))
for f in (f"hook-push-{T}.wav", f"hook-push-{T}-into-film.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; print(f, "len %.3f" % (len(rd(f)) / SR), "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1])
r = rd("../../video/film/film-r2.wav"); g = len(rd(f"hook-push-{T}.wav")) / SR; a, b = int((g + .4) * SR), int((g + 5.7) * SR); q = r[int(5.0 * SR):][:b - a]; print("after the cut against the film: difference %.1f dB, film %.1f dB" % (d(z[a:b] - q), d(q)))
json.dump({"_": "seconds of the hook, 0.00 = first frame: start, end (28 dB under its loudest), loudest moment. The hook, then 0.20 s of silence, then film 4.60", "sounds": C}, open(f"cues-{T}.json", "w"), indent=1)
