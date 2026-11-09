#!/usr/bin/env python3
"""Scenes 1 + 2 (P4 picture, 42.1 s) with "String Impromptu Number 1" (Kevin MacLeod, CC BY 4.0), 2026-11-08.
Bed: audio-s1-test/s1s2-bed-J2-nomusic-prebus-full.wav (J2 with no music, pre-bus; build/s1_bed_j2_nomusic.py), cut exactly
as build/s1redo/s1s2_audio.py cuts J2: 0-38.1, 38.6-41.1, 43.0-44.5 (J2 times), 0.25 s equal-power crossfades, bed fade 41.3-42.1.
Music: ONE continuous cue, not cut with the picture. Track 0:02.0 (its first note) enters at 16.00 (0.4 s after the pill box hits
at 15.60), 1.2 s fade in; Scene 1 as the v5 Scene 1 mixes (11 dB under his lines, 6 dB in the short gap between them, back up
after 28.0, +2 dB into the door and pats); Scene 2 +3.5 dB (her reach and close-up), only 3 dB down under her breaths
(br1 36.65-37.65, br2 37.92-38.1, br3 39.68-40.56); at 41.1 to 42.1 it falls 12 dB, mid-phrase, no resolution (continues later).
Gap level = J2's In This Moment level in 28.5-35.0 + 2 dB. J2's bus (limiter -2.4 dBFS 4x, makeup, limiter 0.75 4x), makeup tuned
to -15 LUFS. Out: audio-s1-test/mix-S1S2-P4-impromptu.wav, render/s1s2-polish-P4-impromptu.mp4 (P4 video copied).
Run: .venv-parler/bin/python -I build/s1s2_p4_impromptu.py"""
import os, json, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
SR = 48000; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f"{P}/audio-s1-test"
TRACK = f"{P}/music/v5/tracks/km-string-impromptu-number-1.mp3"
T0, ENTRY, END = 2.0, 16.00, 42.1; N = int(END * SR)

x = sf.read(f"{A}/s1s2-bed-J2-nomusic-prebus-full.wav", always_2d=True)[0]
def seg(a, b): return x[int(a * SR):int(b * SR)].copy()
XF = int(0.25 * SR)
def join(Aa, B):
    t = np.linspace(0, np.pi / 2, XF)[:, None]
    return np.concatenate([Aa[:-XF], Aa[-XF:] * np.cos(t) + B[:XF] * np.sin(t), B[XF:]])
bed = seg(0, 38.1 + 0.125)
bed = join(bed, seg(38.6 - 0.125, 41.1 + 0.125))
bed = join(bed, seg(43.0 - 0.125, 44.5 + 0.6))[:N]
f = int(0.8 * SR); bed[-f:] *= np.linspace(1, 0, f)[:, None]

with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(T0), "-t", str(END - ENTRY + 0.5), "-i", TRACK, "-vn", "-ac", "2", "-ar", str(SR), f"{d}/m.wav"], check=True)
    m, _ = sf.read(f"{d}/m.wav", always_2d=True)
mus = np.zeros_like(bed); i0 = int(ENTRY * SR); k = min(len(m), N - i0); mus[i0:i0 + k] = m[:k]

K = [(0, -100), (ENTRY, -100), (ENTRY + 0.01, -40), (ENTRY + 1.2, 0),
     (20.30, 0), (20.6, -11), (23.15, -11), (24.35, -6), (25.16, -6), (25.46, -11), (27.98, -11), (29.2, 0), (32.5, 2), (36.3, 2),
     (36.45, 3.5), (36.55, 0.5), (37.65, 0.5), (37.9, 0.5), (38.1, 0.5), (38.6, 3.5), (39.5, 3.5), (39.68, 0.5), (40.56, 0.5), (41.0, 3.5),
     (41.1, 3.5), (42.1, -8.5)]
def env(knots, n):
    y = np.full(n, float(knots[0][1]))
    for (a0, d0), (a1, d1) in zip(knots, knots[1:]):
        a, b = int(a0 * SR), int(a1 * SR)
        if b > a: y[a:min(b, n)] = (d0 + (d1 - d0) * (1 - np.cos(np.pi * np.linspace(0, 1, b - a, endpoint=False))) / 2)[:min(b, n) - a]
    y[min(int(knots[-1][0] * SR), n):] = knots[-1][1]; return y
e = env(K, N)
mt = pyln.Meter(SR)
j2m = sf.read(f"{A}/s1-music-J2-prebus.wav", always_2d=True)[0]
w = slice(int(28.5 * SR), int(35.0 * SR))
g = mt.integrated_loudness(j2m[w]) + 2.0 - mt.integrated_loudness(mus[w] * 10 ** (e[w, None] / 20))
mus = mus * 10 ** ((e[:, None] + g) / 20)
pre = bed + mus

lim = 10 ** (-2.4 / 20)
def bus(pre, mk):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af",
                        f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR},"
                        f"volume={mk:.2f}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample={SR}",
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", always_2d=True)[0][:len(pre)]
mk = 2.0
for _ in range(3): mk += -15.0 - mt.integrated_loudness(bus(pre, mk))
out = bus(pre, mk)
wav = f"{A}/mix-S1S2-P4-impromptu.wav"; sf.write(wav, out, SR, subtype="PCM_24")
mp4 = f"{P}/render/s1s2-polish-P4-impromptu.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{P}/render/s1s2-polish-P4.mp4", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", mp4], check=True)
r = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = r[r.rfind("Summary"):]
I = [l for l in summ.splitlines() if "I:" in l][0].split()[1]; TP = [l for l in summ.splitlines() if "Peak:" in l][-1].split()[1]
def lev(z, a, b): return round(float(mt.integrated_loudness(z[int(a * SR):int(b * SR)])), 1)
print(json.dumps(dict(gain_db=round(g, 1), makeup_db=round(mk, 2), mp4_I_lufs=I, mp4_truepeak_dbtp=TP,
    voice_over_music_lu={f"{s[0]}-{s[1]}": round(lev(bed, *s) - lev(mus, *s), 1) for s in ((20.6, 23.15), (25.46, 27.98))},
    music_s1_gap=lev(mus, 28.5, 35.0), music_s2=lev(mus, 36.6, 41.0), bed_s2=lev(bed, 36.6, 41.0),
    track_pos_at_end_s=round(T0 + END - ENTRY, 2), len_s=len(out) / SR)))
