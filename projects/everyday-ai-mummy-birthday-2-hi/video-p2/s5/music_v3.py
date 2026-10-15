# S5 v3 music (DOCTOR.md cue sheet): the same bed S4 ends on (strings "Unraveling", Scott Buckley; piano "Sad Trio", Kevin
# MacLeod; both CC BY 4.0), continued from the PINNED position (bedpos.s5_start: S4's approved start + S4 23.30, whatever
# S2/S3 lengths are), S1's own gains, starting at S4's end level (-3 dB): no step at the cut.
# Level = per-layer EASE (sine-shaped) + a slow RIDER: the 1.5 s RMS of the eased bed is pulled toward the cue sheet's
# targets (max 4 dB of correction, smoothed 0.5 s), so the source's own bars (they swing 10 to 16 dB) cannot dip the
# music on "wahi is card ki jaan" or surge it after. Targets are DELTAS from S4's measured end level (the bed's last
# 1.5 s before the cut), so the correction is 0 at the cut by construction:
#   0.00-1.00 hold | 1.00-1.57 -5 (the duck lands as the whisper starts) | flat to 7.76 | -4 by 8.40 (ChatGPT, warmer)
#   | flat to 13.78 | 13.78-16.80 up to +1 (3 s sine: the turn to hope, ON "wahi is card ki jaan") | flat to 22.00.
# Writes music-v3.wav (JOIN=1: music-join-v3.wav, no fades) and s5-end-v3.json (the END level per layer: s6/music.py
# starts there, so S5 to S6 has no step). Standalone: 0.5 s fade in and out, so a scene reviewed alone never switches on.
import json, os, subprocess, sys, wave, numpy as np
sys.path.insert(0, "video-p2"); import bedpos
W = "video-p2/s5"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else bedpos.s5_dur()
JOIN = os.environ.get("JOIN") == "1"
WIN, MAXC, PADS = 1.5, float(os.environ.get("RIDER_MAX", "4.0")), 1.5                       # rider window (s), max correction (dB), context decoded either side (s)
# v3b (2026-10-07): "wahi is card ki jaan hogi" is gone, so the turn to hope starts as "Perfect nahi chahiye..." ends
# (13.50) and rises over 2.4 s into the making (15.90, the old 16.80 minus the 0.90 s the scene lost)
TURN0, TURN1 = 13.50, 15.90
# FILLER (version five, FILLER-CUT.md #8/#9): the voice and everything to the montage 0.40 earlier; the rise keeps its 2.40 s
_FS = 0.40 if os.environ.get("FILLER") == "1" and os.environ.get("S5_TIGHT", "1") == "1" else 0.0
if _FS and os.environ.get("V3D") == "1" and os.environ.get("V3B") == "1": _FS = round(_FS + 26 / 30, 4)   # V3D: the headphones shot gone
TURN0, TURN1 = round(TURN0 - _FS, 2), round(TURN0 - _FS + 2.40, 2)
if _FS and os.environ.get("V3") == "1" and os.environ.get("V3B") == "1": TURN0, TURN1 = round(TURN0 - 1.20, 2), round(TURN1 - 1.20, 2)   # V3: "Perfect nahi chahiye..." and cam3 gone: the turn starts on the cut after "...banao."
_sh = lambda t: max(0.01, round(t - _FS, 2))   # (V3D: the first points land at the start)
EASE = {"unraveling.mp3": [(0.0, -3.0), (_sh(1.00), -3.0), (_sh(1.57), -8.0), (_sh(7.76), -8.0), (_sh(8.40), -7.0), (TURN0, -7.0), (TURN1, 0.0), (DUR, 0.0)],
        "sad-trio.mp3":   [(0.0, -3.0), (_sh(1.00), -3.0), (_sh(1.57), -8.0), (_sh(7.76), -8.0), (_sh(8.40), -7.0), (TURN0, -7.0), (TURN1, 2.0), (DUR, 2.0)]}   # the end sits +1 dB over the doctor's -1/+1: the source is quiet at 19 to 21 s
TARGET = [(0.0, 0.0), (_sh(1.00), 0.0), (_sh(1.57), -5.0), (_sh(7.76), -5.0), (_sh(8.40), -4.0), (TURN0, -4.0), (TURN1, 1.0), (DUR, 1.0)]
# PINNED handoff: S5 spans bedpos.S5_SPAN (22.00) file seconds, so S6 starts at the same file point as before. The scene is
# shorter (v3b 21.10), so the bed SKIPS the difference once, on the cut to the scissors (a story beat), with an equal-power
# crossfade XS long, at the quietest point of both streams within SKIP_WIN (measured below)
SKIP = round(bedpos.S5_SPAN - DUR, 3); SKIP_WIN, XS = (14.45, 15.15), 0.50
PRE = 0.05

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

def curve(pts, t):
    out = np.full_like(t, pts[-1][1]); out[t < pts[0][0]] = pts[0][1]
    for (a, da), (b, db) in zip(pts[:-1], pts[1:]):
        m = (t >= a) & (t <= b); u = (t[m] - a) / max(b - a, 1e-9); out[m] = da + (db - da) * (1 - np.cos(np.pi * u)) / 2
    return out

def rms_db(x, win):   # centred moving RMS (dB) of a stereo signal, per sample (computed at 100 Hz, interpolated)
    p = (x ** 2).mean(1); hop = SR // 100; k = len(p) // hop; pm = p[:k * hop].reshape(k, hop).mean(1)
    w = int(win * 100); ker = np.ones(w) / w; sm = np.convolve(pm, ker, "same")
    return np.interp(np.arange(len(p)) / SR, (np.arange(k) + 0.5) / 100, 10 * np.log10(sm + 1e-12))

n = int(round(DUR * SR)); P = int(PADS * SR); N = n + 2 * P
t = (np.arange(N) - P) / SR                            # scene time, with PADS of context before 0 and after DUR
layers, ends, raw = {}, {}, {}
for f, off, t0, target, fin, fout in bedpos.S1_LAYERS:
    seg = dec(f"{M}/{f}", off, bedpos.S1_DUR - t0)
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (bedpos.TAIL_DB / 20)
    pos = bedpos.s5_start(f)
    cont = np.zeros((N, 2)); c = dec(f"{M}/{f}", pos - PADS, DUR + 2 * PADS)[:N]; cont[:len(c)] = c
    if SKIP > 1e-3:
        cB = np.zeros((N, 2)); c = dec(f"{M}/{f}", pos + SKIP - PADS, DUR + 2 * PADS)[:N]; cB[:len(c)] = c
        raw[f] = (cont * g, cB * g)
    else: raw[f] = (cont * g, cont * g)
    layers[f] = cont * g * (10 ** (curve(EASE[f], t) / 20))[:, None]
    print(f"{f}: from file {pos:.3f} s (pinned: S4 start {bedpos.p4(f):.3f} + {bedpos.S4_DUR})")
if SKIP > 1e-3:   # choose the skip point: the quietest 100 ms of (stream A + stream B) inside SKIP_WIN, then crossfade
    A_ = sum(a for a, _ in raw.values()); B_ = sum(b for _, b in raw.values())
    cand = np.arange(SKIP_WIN[0], SKIP_WIN[1], 0.01)
    def e(x, tt): i = P + int(tt * SR); return np.mean(x[i - int(0.05 * SR):i + int(0.05 * SR)] ** 2)
    TS = float(cand[np.argmin([e(A_, tt) + e(B_, tt) for tt in cand])])
    w = np.clip((t - (TS - XS / 2)) / XS, 0, 1); wa, wb = np.cos(w * np.pi / 2), np.sin(w * np.pi / 2)
    for f in layers:
        a, b = raw[f]; layers[f] = (a * wa[:, None] + b * wb[:, None]) * (10 ** (curve(EASE[f], t) / 20))[:, None]
    print(f"skip {SKIP:.2f} s of the bed at {TS:.2f} (crossfade {XS} s): S6 still starts at file {bedpos.p5end('unraveling.mp3'):.3f} (strings)")
bed = sum(layers.values())
L = rms_db(bed, WIN)
i0 = P; L4 = 10 * np.log10(((bed[i0 - int(WIN * SR):i0]) ** 2).mean() + 1e-12)          # S4's end level: the 1.5 s before the cut
T = L4 + curve(TARGET, t)
c = np.clip(T - L, -MAXC, MAXC)
c = np.convolve(c, np.ones(int(0.5 * SR)) / int(0.5 * SR), "same")                       # smooth 0.5 s
c0 = c[i0]; c -= c0 * np.clip(1 - t / 1.0, 0, 1)
ih = i0 + n - int(1.0 * SR); c[ih:] = c[ih]                                               # hold over the last 1.0 s (the window would hear S6's bars): S6 starts at this level                                         # exactly 0 at the cut (rides in over the first 1 s); no forced zero at the end: S6 starts at S5's end level
out = bed * (10 ** (c / 20))[:, None]
out = out[P:P + n]; cs = c[P:P + n]
end = {f: float(curve(EASE[f], np.array([DUR]))[0] + cs[-1]) for f in layers}
L5 = 10 * np.log10((out[-int(WIN * SR):] ** 2).mean() + 1e-12)                             # S5's end level (before any standalone fade)
json.dump({"ease_end_plus_rider_db": end, "rider_end_db": float(cs[-1]), "S4_end_level_db": float(L4), "S5_end_level_db": float(L5)}, open(f"{W}/s5-end-v3.json", "w"), indent=1)
if not JOIN:
    k = int(0.5 * SR); w = np.sin(np.linspace(0, np.pi / 2, k)) ** 2; out[:k] *= w[:, None]; out[-k:] *= w[::-1][:, None]
with wave.open(f"{W}/music-join-v3.wav" if JOIN else f"{W}/music-v3.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print(f"S4 end level {L4:.1f} dBFS; rider range {cs.min():+.1f} to {cs.max():+.1f} dB, end {cs[-1]:+.1f}; S5 end (EASE + rider): {end}")
