#!/usr/bin/env python3
"""J2 (two still shots before the reach shorter): Scenes 1 and 2 only, from C17 (J1's cut kept).
Run: .venv-voice/bin/python build/s1s2_j2.py            (audio)
     .venv-voice/bin/python build/s1s2_j2.py --picture  (audio, then the picture from render/s1-test-C17.mp4)
Picture (old C17 frames): 0..986, L (tray, the pats) retimed 108 -> 63 frames by shortening each panel hold (no panel dropped,
the three pat contacts kept), M (high shot, still) 1117..1161 (head and tail trimmed, 90 -> 45 frames, its push-in and the blink
at native speed), then J1's frames 1185..1205 + 1243..1496. 90 frames (3.0 s) less than J1.
Audio from the C17 stems: bed (nomusic minus the pat and Scene 2 foley and breath layers) cut at the new L/M cut and at J1's cut
(0.2 s equal power each); pats re-laid on their new contact frames; Scene 2 foley and breaths exactly as J1 (-7 dB), 3.0 s earlier;
music: ONE equal-power 1.0 s crossfade (G chord to G chord, the arpeggio notes on the beat) removing all 127 frames
(J1's 37 + these 90) at old 33.88, replacing J1's crossfade; envelope redrawn on the new picture; then C17's bus limiter and final
chain. Scene 1 to 32.50 and the tail (old 45.50 to 49.90) are copied sample for sample from mix-S1S2C17M8-final.wav."""
import os, subprocess, sys, tempfile, json
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; FPS = 30; SPF = SR // FPS
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f"{P}/audio-s1-test"; ST = f"{A}/stems-S1S2C17M8"

# ---- picture map (old C17 frame numbers) ----
LG = [(987, 6), (993, 4), (997, 4), (1001, 4), (1005, 4), (1009, 4), (1013, 5), (1018, 5), (1023, 5), (1028, 5), (1033, 5),
      (1038, 5), (1043, 6), (1049, 6), (1055, 6), (1061, 6), (1067, 6), (1073, 6), (1079, 6), (1085, 10)]  # L panel holds (start, frames)
LK = [3, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 7]       # new holds: pats keep slowing down, the still hand last
LSEL = [s + (j * h) // k for (s, h), k in zip(LG, LK) for j in range(k)]
M0, M1 = 1117, 1162                        # M kept frames [M0, M1): blink 1137..1142 kept, push-in at native speed
KEEP = list(range(0, 987)) + LSEL + list(range(M0, M1)) + list(range(1185, 1206)) + list(range(1243, 1497))
assert len(LSEL) == 63 and len(KEEP) == 1370
F0, F1 = 1206, 1243                        # J1's cut
D = (F1 - F0) * SPF                        # 59200 (J1)
DN = 90 * SPF                              # 144000, this cut
DT = D + DN                                # 203200, total from C17
CUT = F0 * SR // FPS                       # J1 picture cut, old 40.20
LM = 987 + 63                              # new L/M cut frame (35.00), old time 35.00 for the bed (nothing before it moves)
PATS = {"pat3": 1013, "pat4": 1043, "pat5": 1079}   # contact panel (old frame)
MC = int(round(33.88 * SR))                # music crossfade 33.38 to 34.38 (old): G (bar 1) out, G (bar 2, old 37.61 to 38.61) in;
                                           # G1 note 33.87 lands on G2 note 38.10, the F bar and J1's G bar are gone, F downbeat (34.40) outside
BREATH_DB = -7.0
S1, S2 = int(32.5 * SR), int(45.5 * SR)    # copy original before S1 and (old) after S2
NEND = int(round(49.9 * SR))

def rd(n): return sf.read(f"{ST}/{n}.wav", dtype="float64", always_2d=True)[0]
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0]
def splice(x, c, d, xf):                   # remove d samples at c, equal-power crossfade of xf samples centred on c
    h = xf // 2; out = np.concatenate([x[:c - h], np.zeros((xf, 2)), x[c + d + xf - h:]])
    th = (np.arange(xf) + 0.5) / xf * np.pi / 2
    out[c - h:c - h + xf] = x[c - h:c - h + xf] * np.cos(th)[:, None] + x[c - h + d:c - h + d + xf] * np.sin(th)[:, None]
    return out
def shift(x, s, n):                        # layer moved earlier by s samples, n samples long
    return x[s:s + n]

music, nomusic = rd("music"), rd("nomusic")
NEW = len(music) - DT
L = {k: rd(f"layer-s2-{k}") for k in ("br1", "br1b", "br2", "br3", "rail", "tick", "lie", "chest")}
PL = {k: rd(f"layer-{k}") for k in PATS}
bed = nomusic - sum(L.values()) - sum(PL.values())  # room, fan, street, the lean rustle (cut with the bed)
bed = splice(splice(bed, CUT, D, int(0.2 * SR)), LM * SPF, DN, int(0.2 * SR))
assert len(bed) == NEW
g = 10 ** (BREATH_DB / 20)
br1 = L["br1"].copy(); e = int(40.65 * SR); fo = int(0.03 * SR)    # as J1
br1[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; br1[e:] = 0
fol = (g * shift(br1, DN, NEW) + g * shift(L["br2"], DT, NEW) + g * shift(L["br3"], DT, NEW)
       + shift(L["tick"], DT, NEW) + shift(L["lie"], DT, NEW) + shift(L["chest"], DT, NEW))   # J1's layers, 3.0 s earlier
pat_new = {k: KEEP.index(f) for k, f in PATS.items()}
pats = sum(shift(PL[k], (f - pat_new[k]) * SPF, NEW) for k, f in PATS.items())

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
# J1's envelope on its own timeline (copied from s1s2_j1.py), used from the reach on
J0, J1W = int(38.0 * SR), int(48.0 * SR)
x = int(0.2 * SR); h = x // 2; w = (np.arange(x) + 0.5) / x; e_ = eo[J0:J1W]
enJ1 = np.concatenate([e_[:CUT - J0 - h], e_[CUT - J0 - h:CUT - J0 - h + x] * (1 - w) + e_[CUT - J0 - h + D:CUT - J0 - h + D + x] * w, e_[CUT - J0 - h + D + x:]])
W0, W1 = int(32.0 * SR), int(48.0 * SR)    # rebuilt window (old); envelope -6 dB or above all through it
raw = music[W0:W1] * 10 ** (-eo[W0:W1, None] / 20)
mr = splice(raw, MC - W0, DT, SR)
tn = (W0 + np.arange(len(mr))) / SR        # new time
old = np.where(tn < 32.9, tn, np.where(tn < 35.0, 32.9 + (tn - 32.9) * 3.6 / 2.1, 36.5 + (tn - 35.0) * 2.0))   # L 3.6->2.1 s, M 3.0->1.5 s
en = eo[np.clip(np.round(old * SR).astype(int), 0, len(eo) - 1)]
r = tn >= 36.5
en[r] = enJ1[np.round((tn[r] + DN / SR) * SR).astype(int) - J0]
mus = np.concatenate([music[:W0], mr * 10 ** (en[:, None] / 20), music[W1:]])
new_pre = bed + mus + fol + pats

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
out = np.concatenate([orig[:S1], newf[S1:S2 - DT], orig[S2:NEND]])
lsb = lambda a, b: int(np.abs((a.astype(np.int64) - b) // 256).max())
rep = dict(lag=lag, new_len_s=len(out) / SR, pats_new_s={k: round(v / FPS, 3) for k, v in pat_new.items()},
           join_S1_lsb=lsb(newf[S1 - 4800:S1], orig[S1 - 4800:S1]), join_S2_lsb=lsb(newf[S2 - DT:S2 - DT + 4800], orig[S2:S2 + 4800]))
assert len(out) == NEND - DT == len(KEEP) * SPF
sf.write(f"{A}/mix-S1S2-J2-final.wav", out, SR, subtype="PCM_24")
print(json.dumps(rep))

if "--picture" in sys.argv:
    runs, s = [], KEEP[0]
    for a, b in zip(KEEP, KEEP[1:] + [None]):
        if b != a + 1: runs.append((s, a)); s = b
    sel = "+".join(f"between(n\\,{a}\\,{b})" for a, b in runs)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{P}/render/s1-test-C17.mp4", "-i", f"{A}/mix-S1S2-J2-final.wav",
                    "-filter_complex", f"[0:v]select='{sel}',setpts=N/30/TB[v]", "-map", "[v]", "-map", "1:a", "-r", "30",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    f"{P}/render/s1s2-J2.mp4"], check=True)
    print("picture runs:", runs)
