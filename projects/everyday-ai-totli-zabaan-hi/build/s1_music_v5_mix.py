#!/usr/bin/env python3
"""Scene 1 music v5 mixes (2026-11-08): the J2 bed with no music (s1-bed-J2-nomusic-prebus.wav) + one new track, J2's bus.
Music: silent under the first lines, enters 0.4 s after the pill box hits (15.60 -> 16.00) from the section start,
1.2 s fade in; ducked 11 dB under his lines (dip 0.3 s before each word, back over 1.2 s), 6 dB under the short
gap between his two last lines, rising after "Nurse didi aa jayengi" (28.0) into the button, her finger, the door and the pats
(+2 dB by 32.5); 1 s fade to 36.5. Gap level G = J2's In This Moment level in 28.5 to 35.0 plus EXTRA dB.
Then J2's bus (limiter -2.4 dBFS 4x, makeup, limiter 0.75 4x), makeup tuned so the mix is -15 LUFS.
Run: .venv-parler/bin/python build/s1_music_v5_mix.py <name> <track file in music/v5/tracks> <track start s>
Writes audio-s1-test/s1-music-v5-<name>.wav and render/music-v5/s1-<name>.mp4 (picture render/s1-redo-R1.mp4, video copied)."""
import os, sys, json, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
SR = 48000; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f"{P}/audio-s1-test"
name, track, t0 = sys.argv[1], sys.argv[2], float(sys.argv[3])
EXTRA = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
E = int(36.5 * SR)
bed = sf.read(f"{A}/s1-bed-J2-nomusic-prebus.wav", always_2d=True)[0][:E]
j2m = sf.read(f"{A}/s1-music-J2-prebus.wav", always_2d=True)[0][:E]
ENTRY = 16.00
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t0), "-t", str(36.5 - ENTRY + 0.5), "-i", f"{P}/music/v5/tracks/{track}",
                    "-vn", "-ac", "2", "-ar", str(SR), f"{d}/m.wav"], check=True)
    m, _ = sf.read(f"{d}/m.wav", always_2d=True)
mus = np.zeros_like(bed); i0 = int(ENTRY * SR); k = min(len(m), E - i0); mus[i0:i0 + k] = m[:k]

SPEECH = [(20.6, 23.15), (25.46, 27.98)]   # his two lines after the fall (voices stem, -45 dB gate)
K = [(0, -100), (ENTRY, -100), (ENTRY + 0.01, -40), (ENTRY + 1.2, 0)]
K += [(20.30, 0), (20.6, -11), (23.15, -11), (24.35, -6), (25.16, -6), (25.46, -11), (27.98, -11), (29.2, 0), (32.5, 2), (35.5, 2), (36.5, -60)]
def env(knots, n):                         # cosine-eased, as mix_s1test.py
    y = np.full(n, float(knots[0][1]))
    for (a0, d0), (a1, d1) in zip(knots, knots[1:]):
        a, b = int(a0 * SR), int(a1 * SR)
        if b > a: y[a:b] = d0 + (d1 - d0) * (1 - np.cos(np.pi * np.linspace(0, 1, b - a, endpoint=False))) / 2
    y[int(knots[-1][0] * SR):] = knots[-1][1]; return y
e = env(K, E)
mt = pyln.Meter(SR)
w = slice(int(28.5 * SR), int(35.0 * SR))
g = mt.integrated_loudness(j2m[w]) + EXTRA - mt.integrated_loudness(mus[w] * 10 ** (env(K, E)[w, None] / 20))
mus = mus * 10 ** ((e[:, None] + g) / 20)
pre = bed + mus

lim = 10 ** (-2.4 / 20)
def bus(pre, makeup):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af",
                        f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR},"
                        f"volume={makeup:.2f}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample={SR}",
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", always_2d=True)[0][:len(pre)]
mk = 3.8
for _ in range(3):
    out = bus(pre, mk); lu = mt.integrated_loudness(out); mk += -15.0 - lu
out = bus(pre, mk)
f = np.ones(E); f[E - SR:] = np.cos(np.linspace(0, np.pi / 2, SR)) ** 2; out *= f[:, None]
wav = f"{A}/s1-music-v5-{name}.wav"; sf.write(wav, out, SR, subtype="PCM_24")
os.makedirs(f"{P}/render/music-v5", exist_ok=True); mp4 = f"{P}/render/music-v5/s1-{name}.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{P}/render/s1-redo-R1.mp4", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", mp4], check=True)
r = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = r[r.rfind("Summary"):]
I = [l for l in summ.splitlines() if "I:" in l][0].split()[1]; TP = [l for l in summ.splitlines() if "Peak:" in l][-1].split()[1]
def lev(x, a, b): return round(float(mt.integrated_loudness(x[int(a * SR):int(b * SR)])), 1) if b - a >= 0.5 else None
duck = {f"{a}-{b}": round(lev(bed, a, b) - lev(mus, a, b), 1) for a, b in SPEECH}
print(json.dumps(dict(name=name, gain_db=round(g, 1), makeup_db=round(mk, 2), mp4_I_lufs=I, mp4_truepeak_dbtp=TP,
                      voice_over_music_lu=duck, music_gap_lufs=lev(mus, 28.5, 35.0), music_entry_lufs=lev(mus, 16.5, 20.3),
                      j2_music_gap_lufs=lev(j2m, 28.5, 35.0), j2_music_entry_lufs=lev(j2m, 16.5, 20.3))))
