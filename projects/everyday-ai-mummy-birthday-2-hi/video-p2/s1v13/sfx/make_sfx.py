# S1 v13 stand-in clang (used ONLY while media/sfx/clang/clang-through-door.wav does not exist; mix.sh picks the real one).
# Kenney CC0 impactMetal_heavy_000 strike + a numpy spinning-lid wobble tail (steel modes, accelerating wobble), heard
# through her door (low-pass 6 kHz, one short reflection). 0.85 s, onset at 0.000, peak -1 dBFS, mono 48 kHz.
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s1v13/sfx/make_sfx.py   (from P2)
import subprocess, wave, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; SR = 48000
K = HERE.parents[3] / "everyday-ai-mummy-birthday-hi/media/sfx/make/kenney/kenney_impact-sounds/Audio"
def dec(f, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", str(f)] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, "<f4").astype(np.float64)
hit = dec(K / "impactMetal_heavy_000.ogg"); hit2 = dec(K / "impactMetal_heavy_002.ogg")
n = int(0.85 * SR); t = np.arange(n) / SR; y = np.zeros(n)
y[:len(hit)] += hit / np.abs(hit).max()
i2 = int(0.33 * SR); y[i2:i2 + len(hit2)] += 0.35 * hit2 / np.abs(hit2).max()          # the rim bounce
rng = np.random.default_rng(7)
wob_f = 9 + 26 * (t / t[-1]) ** 1.6                                                       # the lid spins faster as it settles
wob = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * np.cumsum(wob_f) / SR))
ring = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, a in [(612, .5), (1384, .35), (2207, .28), (3121, .18), (4410, .1)])
y += 0.45 * ring * wob * np.exp(-t / 0.28) * (t > 0.01)
y *= np.minimum(1, (t[-1] - t) / 0.12)                                                     # settle to zero by 0.85
d = int(0.023 * SR); y[d:] += 0.22 * y[:-d]                                                # the hall reflection
tmp = HERE / "_c.f32"; tmp.write_bytes(y.astype("<f4").tobytes())
r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", str(tmp), "-af", "lowpass=f=6000:p=2,lowpass=f=6000:p=2", "-f", "f32le", "-"], capture_output=True, check=True)
tmp.unlink(); y = np.frombuffer(r.stdout, "<f4").astype(np.float64); y *= 10 ** (-1 / 20) / np.abs(y).max()
with wave.open(str(HERE / "clang-placeholder.wav"), "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y * 32767).astype("<i2").tobytes())
print("clang-placeholder.wav", len(y) / SR, "s")
