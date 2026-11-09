#!/usr/bin/env python3
"""P5 mixes (Scenes 1 + short 2, 42.1 s), 2026-11-08: one music cue shaped by MOMENTARY loudness targets, after his note on
film-FINAL3 2:26-2:29 (about -18 LUFS momentary, a ~7 dB swell to about -11 for ~2 s on a high phrase, then back).
Bed: the J2 no-music bed cut exactly as build/s1redo/s1s2_audio.py (same as build/s1s2_p4_impromptu.py).
Music: track from T0 at mix 16.00 (0.4 s after the pill box hits), continuous. T0 picked by build/s1s2_p5_find_section.py so
a higher, fuller phrase lands at 16.6-17.6 and on the swells. Target curve (final mix, momentary, music alone in the gaps):
absent before 16.0; 16.0-16.5 low (-25); lift to -15 by 17.0 (the high note); -18 in the stunned hold; 11 dB under his lines;
swells to -11.5 on the finger sliding out (28.3-29.9), him walking out (31.0-32.9), the pats (33.3-35.0) and her close-up
(38.1-40.6), -18 between; light 2 dB dips under her breaths; 41.1-42.1 down to -27, mid-phrase.
Gain = target minus the track's own 1.2 s smoothed momentary loudness (so its phrase shape stays inside each block);
then J2's bus, makeup tuned to -15 LUFS integrated, music target re-solved against the makeup (3 passes).
Run: .venv-parler/bin/python -I build/s1s2_p5_mix.py <A|B>"""
import os, sys, json, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy import signal
SR = 48000; P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f"{P}/audio-s1-test"
OPT = {"A": ("inthismoment", f"{P}/music/previous/in-this-moment.mp3", 17.1),
       "B": ("impromptu", f"{P}/music/v5/tracks/km-string-impromptu-number-1.mp3", 153.1)}
name, TRACK, T0 = OPT[sys.argv[1]]
ENTRY, END = 16.00, 42.1; N = int(END * SR)

x = sf.read(f"{A}/s1s2-bed-J2-nomusic-prebus-full.wav", always_2d=True)[0]
def seg(a, b): return x[int(a * SR):int(b * SR)].copy()
XF = int(0.25 * SR)
def join(Aa, B):
    t = np.linspace(0, np.pi / 2, XF)[:, None]
    return np.concatenate([Aa[:-XF], Aa[-XF:] * np.cos(t) + B[:XF] * np.sin(t), B[XF:]])
bed = join(join(seg(0, 38.225), seg(38.475, 41.225)), seg(42.875, 45.1))[:N]
f = int(0.8 * SR); bed[-f:] *= np.linspace(1, 0, f)[:, None]

with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(T0), "-t", str(END - ENTRY + 0.5), "-i", TRACK, "-vn", "-ac", "2", "-ar", str(SR), f"{d}/m.wav"], check=True)
    m, _ = sf.read(f"{d}/m.wav", always_2d=True)
raw = np.zeros_like(bed); i0 = int(ENTRY * SR); k = min(len(m), N - i0); raw[i0:i0 + k] = m[:k]

B1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585])
B2 = ([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621])
HOP = SR // 20
def momentary(z):                                   # BS.1770 momentary (400 ms), every 50 ms, centred
    kz = signal.lfilter(*B2, signal.lfilter(*B1, z, axis=0), axis=0); p = (kz ** 2).sum(1)
    c = np.convolve(p, np.ones(int(0.4 * SR)) / (0.4 * SR), "same")[::HOP]
    return -0.691 + 10 * np.log10(c + 1e-12)
TGT = [(0, -60), (ENTRY, -60), (ENTRY + 0.05, -25), (16.5, -25), (17.0, -15), (17.8, -16), (18.8, -18), (20.3, -18),
       (20.6, -29), (23.15, -29), (23.8, -22), (25.1, -22), (25.46, -29), (27.98, -29), (28.3, -18), (28.6, -11.5), (29.6, -11.5),
       (29.9, -17), (30.6, -18), (31.0, -14), (31.4, -11.5), (32.6, -11.5), (32.9, -15), (33.3, -12), (33.5, -11.5), (34.8, -11.5),
       (35.2, -16), (36.0, -18), (36.65, -20), (37.65, -20), (38.1, -16), (38.4, -11.5), (39.6, -11.5), (39.68, -13.5), (40.4, -13.5),
       (40.6, -15), (41.1, -18), (42.1, -27)]
def curve(knots, n, dt):                            # cosine-eased knots sampled at dt
    t = np.arange(n) * dt; y = np.empty(n); kt = np.array([a for a, _ in knots]); kv = np.array([b for _, b in knots])
    j = np.clip(np.searchsorted(kt, t, side="right") - 1, 0, len(kt) - 2)
    u = np.clip((t - kt[j]) / np.maximum(kt[j + 1] - kt[j], 1e-6), 0, 1)
    return kv[j] + (kv[j + 1] - kv[j]) * (1 - np.cos(np.pi * u)) / 2
nm = len(momentary(np.zeros((N, 2))))
tgt = curve(TGT, nm, HOP / SR)
rm = momentary(raw)[:nm]
w = int(1.2 / (HOP / SR)); rs = 10 * np.log10(np.convolve(10 ** (rm / 10), np.ones(w) / w, "same") + 1e-12)
rs = np.maximum(rs, -45)                           # do not boost near-silence into noise

lim = 10 ** (-2.4 / 20)
def bus(pre, mk):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af",
                        f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR},"
                        f"volume={mk:.2f}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample={SR}",
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", always_2d=True)[0][:len(pre)]
mt = pyln.Meter(SR); mk = 2.0
for _ in range(3):
    gdb = np.clip(tgt - mk - rs, -60, 30); gdb[tgt <= -59] = -100
    gdb = np.convolve(gdb, np.ones(4) / 4, "same")                                     # 200 ms smoothing of the ride
    g = np.interp(np.arange(N), np.arange(nm) * HOP, gdb)
    mus = raw * 10 ** (g[:, None] / 20); pre = bed + mus
    for _ in range(2): mk += -15.0 - mt.integrated_loudness(bus(pre, mk))
out = bus(pre, mk)
wav = f"{A}/mix-S1S2-P5-{sys.argv[1]}-{name}.wav"; sf.write(wav, out, SR, subtype="PCM_24")
mp4 = f"{P}/render/s1s2-polish-P5-{sys.argv[1]}-{name}.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{P}/render/s1s2-polish-P5.mp4", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", mp4], check=True)
r = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = r[r.rfind("Summary"):]
I = [l for l in summ.splitlines() if "I:" in l][0].split()[1]; TP = [l for l in summ.splitlines() if "Peak:" in l][-1].split()[1]
fm = momentary(out)
def win(a, b, fn): return round(float(fn(fm[int(a * 20):int(b * 20)])), 1)
print(json.dumps(dict(name=name, T0=T0, makeup_db=round(mk, 2), mp4_I_lufs=I, mp4_truepeak_dbtp=TP, track_at_end=round(T0 + END - ENTRY, 1),
    entry_16_0_16_4=win(16.0, 16.4, np.mean), lift_16_8_17_6=win(16.8, 17.6, np.max), hold_18_20=win(18.5, 20.3, np.mean),
    swell_finger=win(28.3, 29.9, np.max), between_30=win(30.0, 30.8, np.mean), swell_leave=win(31.0, 32.9, np.max),
    swell_pats=win(33.3, 35.0, np.max), reach_36_38=win(36.0, 37.9, np.mean), swell_close=win(38.1, 40.6, np.max), end_41_9=win(41.8, 42.0, np.mean),
    voice_over_music_lu={f"{a}-{b}": round(mt.integrated_loudness(bed[int(a*SR):int(b*SR)]) - mt.integrated_loudness(mus[int(a*SR):int(b*SR)]), 1) for a, b in ((20.6, 23.15), (25.46, 27.98))})))
