"""Checks on hook-A/B/C.wav: loudness, peaks, tail, stem levels full band and phone band, buzz vs words. Run from sound/hook."""
import subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
ph = lambda x, sr: sosfilt(butter(2, [500, 8000], "band", fs=sr, output="sos"), x)
for k in "ABC":
    t = subprocess.run(["ffmpeg", "-hide_banner", "-t", "4", "-i", f"hook-{k}.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    I, P = re.search(r"I:\s+(\S+) LUFS", t)[1], re.search(r"Peak:\s+(\S+)", t)[1]
    x, sr = sf.read(f"hook-{k}.wav"); c = lambda a, b: slice(int(a * sr), int(b * sr))
    print(k, "len", len(x) / sr, "LUFS", I, "TP", P, "tail max", np.abs(x[4 * sr:]).max(), "last 20 ms before stop", round(d(x[c(3.975, 3.995)]), 1), "clipped", int((np.abs(x) > .999).sum()))
    s = {n: sf.read(f"stems/{k}-{n}.wav")[0].mean(1) for n in ("voice", "buzz", "bed", "clock")}
    for n, f in (("full", lambda y: y), ("phone", lambda y: ph(y, sr))):
        z = {a: f(b) for a, b in s.items()}
        print(f"   {n:5s} voice Papa {d(z['voice'][c(.2,.65)]):.1f} bhaiya ka {d(z['voice'][c(1.2,1.85)]):.1f} result {d(z['voice'][c(1.87,2.25)]):.1f} aa gaya {d(z['voice'][c(2.25,2.75)]):.1f} | buzz1 0-.15 {d(z['buzz'][c(0,.15)]):.1f} .2-.4 {d(z['buzz'][c(.2,.4)]):.1f} buzz2 {d(z['buzz'][c(1.78,2.1)]):.1f} buzz3 {d(z['buzz'][c(3.52,3.98)]):.1f} | bed {d(z['bed'][c(0,4)]):.1f} | ticks {d(z['clock'][c(.95,.99)]):.1f} {d(z['clock'][c(2.95,2.99)]):.1f}")
