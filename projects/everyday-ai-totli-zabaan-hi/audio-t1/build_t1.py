#!/usr/bin/env python3
"""T1 audio for Scenes 1, 2, 4 (2026-11-09). J2 files are only read.
Base: audio-t1/j2-echofix-joined.wav = audio-s4-old/joined-S1S2S4.wav with the 1:19 echo fixed (audio-t1/build_s4_echofix.py:
the old peak removed with the exact voices stem, and the 1.1333 s bed insertion made by a pitch-kept time-stretch of the music and
room under the cry instead of a 1.13 s replay, which was the echo).
Edits (build/s4redo/T1-edl.json): a 2.7 s cold open (night room, press 1 click and release from Scene 4, nothing, one small breath,
then 0.2 s near silence into J2 0.0); seven cuts, each moved by at most +-0.30 s (both ends together, so the length stays the EDL's)
to the point where the music on both sides matches best (chroma + waveform), never where a voice or foley layer sounds, joined by an
equal-power crossfade (0.25 s, longer where the music match is weaker); a quiet plastic plug pop at J2 30.9; gain to -16 LUFS with a
4x true-peak limiter at -1.2 dBTP.
Run: .venv-parler/bin/python -I audio-t1/build_t1.py"""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
from scipy import signal
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(HERE)
rd = lambda f: sf.read(f, dtype="float64", always_2d=True)[0]
J = rd(f"{HERE}/j2-echofix-joined.wav"); NJ = len(J)
EDL = json.load(open(f"{P}/build/s4redo/T1-edl.json")); CUTS = [(c["id"], *c["j2"]) for c in EDL["cuts"]]
ST = f"{P}/audio-s4-s5/stems-S4S5v9"; MK = 10 ** (3.6 / 20)
s4t = json.load(open(f"{HERE}/s4-echofix-timing.json")); mp = s4t["mapping"]
PRE = mp[0]["u"][1]; XU = mp[1]["u"][1]; U0 = mp[1]["final3_minus_u"]; L = s4t["insertion"]["length_s"]; OFF = 44.6333

# ---- voice + foley activity on the J2 timeline (Scene 4 from the v9 stems through the mapping; the new peak from its file)
act_src = rd(f"{ST}/voices.wav") + rd(f"{ST}/foley.wav")
env = 20 * np.log10(np.sqrt(np.convolve((act_src ** 2).sum(1), np.ones(480) / 480, "same")) + 1e-12)   # 10 ms
def f3_to_stem(f3):
    f2 = f3 + 4.23 if f3 < 46.47 else (f3 + 4.73 if f3 < 71.30 else f3 + 5.2667)
    return f2 - 49.9
def active_j2(t):
    u = t - 42.1
    if u < PRE: return -120.0
    f3 = u + U0 if u < XU else u + U0 - L
    s = f3_to_stem(f3); i = int(s * SR)
    if 33.90 <= s <= 42.60: return -120.0          # old peak window: replaced by the new take, checked below
    return float(env[i]) if 0 <= i < len(env) else -120.0
newpk, srp = sf.read(f"{P}/media/voice/s4/v3-fix2/peak-slower.wav"); newpk = newpk if newpk.ndim == 1 else newpk.mean(1)
pk_j2 = 42.1 + next(e["u"] for e in s4t["events"] if "new peak" in e["what"] and "cry 1" in e["what"]) - 0.15
pk_env = 20 * np.log10(np.sqrt(np.convolve(newpk ** 2, np.ones(441) / 441, "same")) + 1e-12)
def active(t):
    a = active_j2(t); i = int((t - pk_j2) * srp)
    if 0 <= i < len(pk_env): a = max(a, pk_env[i] - 20)
    return a
def busy(t0, t1, thr=-58):
    return max(active(t) for t in np.arange(t0, t1, 0.01)) > thr

# ---- music match at a join: chroma of 1.0 s before the cut start vs 1.0 s after the cut end, plus waveform correlation
m = J.mean(1); y22 = librosa.resample(m, orig_sr=SR, target_sr=22050)
CH = librosa.feature.chroma_cqt(y=y22, sr=22050, hop_length=220)     # 10 ms frames
def match(a, b):
    i, j = int(a * 100), int(b * 100)
    c1 = CH[:, i - 100:i].mean(1); c2 = CH[:, j:j + 100].mean(1); chs = float(np.dot(c1, c2) / (np.linalg.norm(c1) * np.linalg.norm(c2) + 1e-9))
    x = m[int(a * SR) - 2400:int(a * SR) + 2400]; z = m[int(b * SR) - 2400:int(b * SR) + 2400]
    wc = float(np.dot(x, z) / (np.linalg.norm(x) * np.linalg.norm(z) + 1e-12))
    lv = abs(20 * np.log10(np.std(x) + 1e-9) - 20 * np.log10(np.std(z) + 1e-9))
    return chs + 0.3 * wc - 0.05 * lv, chs, wc, lv
plan = []
for cid, a, b in CUTS:
    best = None
    for d in np.arange(-0.30, 0.301, 0.01):
        a2, b2 = a + d, b + d
        if b2 > NJ / SR - 0.05: continue
        if busy(a2 - 0.20, a2 + 0.05) or busy(b2 - 0.05, b2 + 0.20): continue     # nothing sounding at either seam
        sc = match(a2, b2)
        if best is None or sc[0] > best[0][0]: best = (sc, d)
    if best is None: raise SystemExit(f"cut {cid}: no clean seam within 0.3 s")
    (sc, chs, wc, lv), d = best
    xf = 0.25 if chs > 0.9 else (0.4 if chs > 0.8 else 0.6)
    if lv > 4: xf = max(xf, 1.0)          # a level step: a slow crossfade so the music swells in, not jumps
    plan.append(dict(id=cid, edl=[a, b], used=[round(a + d, 3), round(b + d, 3)], shift=round(float(d), 2), chroma_match=round(chs, 3),
                     wave_corr=round(wc, 3), level_step_db=round(lv, 1), xfade_s=xf))

# ---- the plug pop (J2 30.9): freesound 594300 (CC0), already credited in media/sfx/s2-s3/SOURCES.md
def make_ir(rt, seed):
    n = int(SR * (0.006 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same"); ir = np.zeros(n); p = int(0.006 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
B1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]); B2 = ([1, -2, 1], [1, -1.99004745483398, 0.99007225036621])
def kmax(z):
    p = (signal.lfilter(*B2, signal.lfilter(*B1, z, axis=0), axis=0) ** 2).sum(1); w = int(0.4 * SR)
    return -0.691 + 10 * np.log10(np.convolve(p, np.ones(w) / w, "valid").max() + 1e-30) if len(p) > w else -0.691 + 10 * np.log10(p.mean() + 1e-30)
pop = rd(f"{P}/media/sfx/s2-s3/fx3-plug-out.wav")[:, 0]; pop = signal.sosfilt(signal.butter(2, 150, "high", fs=SR, output="sos"), pop)
th = (-0.15 + 1) * np.pi / 4; popst = np.stack([pop * np.cos(th), pop * np.sin(th)], 1)
ir = make_ir(0.4, 7); wetp = np.stack([signal.fftconvolve(pop, ir)[:len(pop)]] * 2, 1)
popst = np.pad(popst, ((0, len(wetp) - len(popst)), (0, 0))) + wetp * 0.12
popst = np.pad(popst, ((0, SR // 2), (0, 0))); popst *= 10 ** ((-31.0 - kmax(popst)) / 20)     # quiet: about -31 LUFS momentary
on = int(np.nonzero(np.abs(pop) > 0.1 * np.abs(pop).max())[0][0]); ip = int(30.9 * SR) - on
J = J.copy(); J[ip:ip + len(popst)] += popst[:NJ - ip]

# ---- cold open (2.5 s) + 0.2 s near silence: night room from Scene 4's own room stem, press 1 + release, one small breath
CO, CB = 2.5, 0.2; nco = int((CO + CB) * SR)
room = rd(f"{ST}/room.wav")[int(14.0 * SR):int(14.0 * SR) + nco] * MK
lay = lambda n: rd(f"{ST}/layer-{n}.wav") * MK
co = room * np.interp(np.arange(nco) / SR, [0, 0.35, CO - 0.3, CO, CO + CB], [0, 1, 1, 0.18, 0.06])[:, None]
for n, t in (("f1", 0.55), ("f2", 0.80), ("f3", 1.20), ("b1", 1.85)):   # layers start 0.1 s before their event time
    x = lay(n); i = int((t - 0.1) * SR); k = min(len(x), nco - i); co[i:i + k] += x[:k]
cold = dict(fingers=0.55, press_click=0.80, release=1.20, breath=1.85, black=[CO, CO + CB])

# ---- assemble: cold open + J2 with the cuts
segs = []; t0 = 0.0
for c in sorted(plan, key=lambda c: c["used"][0]):
    segs.append((t0, c["used"][0], c)); t0 = c["used"][1]
segs.append((t0, NJ / SR, None))
out = co.copy(); joins = []
for (a, b, c) in segs:
    piece = J[int(round(a * SR)):int(round(b * SR))]
    if len(out) and c is not None or (len(joins) and a > 0):
        pass
    if a == 0.0:
        xs = int(0.03 * SR); pc = piece.copy(); pc[:xs] *= np.sin(np.linspace(0, np.pi / 2, xs))[:, None] ** 2; out = np.concatenate([out, pc])   # J2 0.0 fades in over 30 ms after the near silence
    else:
        prev = joins[-1]; xf = int(prev["xfade_s"] * SR); h = xf // 2
        # equal-power crossfade centred on the seam: the outgoing side runs h past the cut start, the incoming h before the cut end
        tail = J[int(round(prev["used"][0] * SR)):int(round(prev["used"][0] * SR)) + h]; head = J[int(round(a * SR)) - h:int(round(a * SR))]
        tq = (np.arange(xf) + 0.5) / xf * np.pi / 2
        A_ = np.concatenate([out[-h:], tail]); B_ = np.concatenate([head, piece[:h]])
        out = np.concatenate([out[:-h], A_ * np.cos(tq)[:, None] + B_ * np.sin(tq)[:, None], piece[h:]])
    if c is not None: joins.append(c)

# ---- loudness to -16 LUFS, 4x true-peak limiter at -1.2 dBTP
mt = pyln.Meter(SR); g = -16.0 - mt.integrated_loudness(out)
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/i.wav", np.pad(out * 10 ** (g / 20), ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"aresample={SR*4},alimiter=limit={10**(-1.2/20):.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}",
                    "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
    o2 = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0]
lag = int(np.argmax(signal.correlate(o2[:SR * 3, 0], np.pad(out * 10 ** (g / 20), ((0, SR // 10), (0, 0)))[:SR * 3, 0], "full", "fft")) - (SR * 3 - 1))
fin = o2[max(lag, 0):max(lag, 0) + len(out)]
sf.write(f"{HERE}/T1-audio.wav", fin, SR, subtype="PCM_24")
def tp(z): return round(float(20 * np.log10(np.abs(signal.resample_poly(z, 4, 1, axis=0)).max())), 2)

# ---- map and report
pieces = []; t1 = CO + CB
for (a, b, c) in segs:
    pieces.append(dict(j2=[round(a, 3), round(b, 3)], t1_minus_j2=round(t1 - a, 4), t1=[round(t1, 3), round(t1 + b - a, 3)])); t1 += b - a
def j2_to_t1(t):
    for p_ in pieces:
        if p_["j2"][0] <= t < p_["j2"][1] + 1e-9: return round(t + p_["t1_minus_j2"], 3)
    return None
marks = {"scene1 start": 0.0, "plug pop": 30.9, "scene4 start": 42.1, "MED start": 45.1, "insertion (cry hold) start": 42.1 + XU}
for e in s4t["events"]:
    if any(k in e["what"] for k in ("press 1", "press 2", "call", "swallow", "word \"Be\"", "\"...ta\"", "exhausted", "cry 1", "peak take ends")): marks[e["what"][:60]] = e["film"]
rep = dict(audio_seams_note="Each audio seam sits within 0.3 s of its picture cut (cuts[].used vs cuts[].edl), always the same length, so every time outside the seams maps exactly as the EDL says.", note="T1 audio. Measured only; nobody has heard it yet. J2 = audio-s4-old/joined-S1S2S4.wav time (= render/s1s2s4-old-J2.mp4).",
           length_s=round(len(fin) / SR, 3), I_lufs=round(mt.integrated_loudness(fin), 1), true_peak_dbtp=tp(fin), gain_db=round(g, 2),
           cold_open=dict(t1=[0.0, CO + CB], events_t1=cold, note="T1 0.0 to 2.5 night, 2.5 to 2.7 near silence, J2 0.0 at T1 2.7"),
           cuts=plan, map_pieces=pieces, landmarks={k: dict(j2=v, t1=j2_to_t1(v)) for k, v in marks.items()},
           echo_fix="J2 79.3 to 80.4 replayed the last 1.13 s of the music and room (the bed insertion), and a residue of the old cry; now the old peak comes out with the exact voices stem and the 1.13 s is a pitch-kept 16 % stretch of the bed under old peak file 1.0 to 8.0 s.")
json.dump(rep, open(f"{HERE}/T1-timing.json", "w"), indent=1)
print(json.dumps({k: rep[k] for k in ("length_s", "I_lufs", "true_peak_dbtp", "cuts")}, indent=1))
