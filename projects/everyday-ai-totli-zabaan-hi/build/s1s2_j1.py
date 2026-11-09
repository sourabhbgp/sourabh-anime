#!/usr/bin/env python3
"""J1 (Scene 2 shorter, breaths down): Scenes 1 and 2 only, from C17. Run: .venv-voice/bin/python build/s1s2_j1.py
Picture: old frames 0..1205 + 1243..1496 (37 frames = 1.2333 s removed inside the reach: S2b tail 40.20 to 41.10 and
S2c head 41.10 to 41.433; the existing hard cut S2b to S2c is kept, nothing re-rendered).
Audio from the C17 stems (audio-s1-test/stems-S1S2C17M8): bed (nomusic minus the Scene 2 foley and breath layers) cut at the
picture cut (0.2 s equal power); music cut one bar (the same 59200 samples) at the phrase match, equal power 1.0 s centred
at old 41.68; foley re-laid (kept layers shifted with their pictures), breaths -7 dB; then C17's bus limiter and C17's final
chain (+3.8 dB, limiter 0.75). Scene 1 (to 39.50) and the tail (old 45.50 to 49.90) are copied sample for sample from
mix-S1S2C17M8-final.wav."""
import os, subprocess, sys, tempfile, json
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; FPS = 30
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f"{P}/audio-s1-test"; ST = f"{A}/stems-S1S2C17M8"
F0, F1, FEND = 1206, 1243, 1497            # removed frames [F0, F1); scene 2 ends at frame 1497 = 49.90 s
D = (F1 - F0) * SR // FPS                  # 59200 samples
CUT = F0 * SR // FPS                       # picture cut, old 40.20
MC = int(round(40.00 * SR))                # music crossfade 39.50 to 40.50: one bar of the G chord out, the Ab downbeat (old 41.21) keeps its 0.9 s lead on the moment
BREATH_DB = -7.0
S1, S2 = int(39.5 * SR), int(45.5 * SR)    # copy original before S1 and (old) after S2
NEND = int(round(49.9 * SR))

def rd(n): return sf.read(f"{ST}/{n}.wav", dtype="float64", always_2d=True)[0]
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0]
def splice(x, c, xf):                      # remove D samples at c, equal-power crossfade of xf samples centred on c
    h = xf // 2; out = np.concatenate([x[:c - h], np.zeros((xf, 2)), x[c + D + xf - h:]])
    th = (np.arange(xf) + 0.5) / xf * np.pi / 2
    out[c - h:c - h + xf] = x[c - h:c - h + xf] * np.cos(th)[:, None] + x[c - h + D:c - h + D + xf] * np.sin(th)[:, None]
    return out
def shift(x, s):                           # layer moved earlier by s samples, same length as the new timeline
    return x[s:] if s else x[:len(x) - D]

music, nomusic = rd("music"), rd("nomusic")
L = {k: rd(f"layer-s2-{k}") for k in ("br1", "br1b", "br2", "br3", "rail", "tick", "lie", "chest")}
bed = nomusic - sum(L.values())            # room, fan, street, the lean rustle (cut with the bed)
g = 10 ** (BREATH_DB / 20)
br1 = L["br1"].copy(); e = int(40.65 * SR); fo = int(0.03 * SR)    # her strained breaths: the first two (gap at 40.65)
br1[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; br1[e:] = 0
fol = (g * shift(br1, 0) + g * shift(L["br2"], D) + g * shift(L["br3"], D)
       + shift(L["tick"], D) + shift(L["lie"], D) + shift(L["chest"], D))   # dropped with their pictures: br1 breaths 3-4, br1b, rail
# music: take the drawn envelope off, cut the bare track one bar at MC (equal power, 1.0 s), put the envelope back on the new
# picture timeline (knots before the cut stay, knots after move with their pictures, 0.2 s blend at the cut: 1.85 vs 1.98 dB)
def env(knots, n):                         # as mix_s1test.py env()
    knots = sorted(knots); y = np.full(n, float(knots[0][1]))
    for (t0, d0), (t1, d1) in zip(knots, knots[1:]):
        a, b = int(t0 * SR), int(t1 * SR)
        if b > a:
            seg = d0 + (d1 - d0) * (1 - np.cos(np.pi * np.linspace(0, 1, b - a, endpoint=False))) / 2
            a2, b2 = max(a, 0), min(b, n)
            if b2 > a2: y[a2:b2] = seg[a2 - a:b2 - a]
    if int(knots[-1][0] * SR) < n: y[max(int(knots[-1][0] * SR), 0):] = knots[-1][1]
    return y
eo = env(json.load(open(f"{A}/cues-S1S2C17M8.json"))["music"]["env"], len(music))
W0, W1 = int(38.0 * SR), int(48.0 * SR)    # rebuilt window (old); the envelope is above -4 dB all through it
raw = music[W0:W1] * 10 ** (-eo[W0:W1, None] / 20)
x = int(0.2 * SR); h = x // 2; w = (np.arange(x) + 0.5) / x; e_ = eo[W0:W1]
en = np.concatenate([e_[:CUT - W0 - h], e_[CUT - W0 - h:CUT - W0 - h + x] * (1 - w) + e_[CUT - W0 - h + D:CUT - W0 - h + D + x] * w, e_[CUT - W0 - h + D + x:]])
mw = splice(raw, MC - W0, SR) * 10 ** (en[:, None] / 20)
mus = np.concatenate([music[:W0], mw, music[W1:]])
new_pre = splice(bed, CUT, int(0.2 * SR)) + mus + fol

lim = 10 ** (-2.4 / 20)                    # C17 bus limiter, as mix_s1test.py
pad = np.pad(new_pre, ((0, SR // 10), (0, 0)))
post = ff(pad, f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}")
lag = int(np.argmax(signal.correlate(post[:SR, 0], pad[:SR, 0], "full", "fft")) - (SR - 1))
mix = post[max(lag, 0):max(lag, 0) + len(new_pre)]
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/m.wav", mix.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/m.wav", "-af", "volume=3.8dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000",
                    "-c:a", "pcm_s24le", f"{d}/f.wav"], check=True)
    newf = sf.read(f"{d}/f.wav", dtype="int32", always_2d=True)[0]
orig = sf.read(f"{A}/mix-S1S2C17M8-final.wav", dtype="int32", always_2d=True)[0]
out = np.concatenate([orig[:S1], newf[S1:S2 - D], orig[S2:NEND]])
lsb = lambda a, b: int(np.abs((a.astype(np.int64) - b) // 256).max())
rep = dict(lag=lag, new_len_s=len(out) / SR, join_S1_lsb=lsb(newf[S1 - 4800:S1], orig[S1 - 4800:S1]),
           join_S2_lsb=lsb(newf[S2 - D:S2 - D + 4800], orig[S2:S2 + 4800]))
assert len(out) == NEND - D
sf.write(f"{A}/mix-S1S2-J1-final.wav", out, SR, subtype="PCM_24")
print(json.dumps(rep))
