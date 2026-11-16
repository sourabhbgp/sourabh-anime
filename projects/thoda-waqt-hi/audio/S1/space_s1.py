"""Thoda Waqt S1: voice DIRECTION and distance (Sourabh 2026-11-17, AUDIO-BRIEF-S1-SPACE.md).

His note: "When the scene starts it sounds like the girl is speaking from the back. Her voice should come from the girl:
she is far away, we hear her, but from her direction."

Only where each voice sits in space changes. Rain, fx, music, timing, takes and the master are the approved trimmed
final's (stems-music-06-ref-snehithane-PRIVATE-trim/, gain 11.42 dB, the same 4x-oversampled limiter at -1.9 dBFS).

How: the five lines are rebuilt from their takes with mix_s1.py's exact chain (high-pass 80, each line to -18 LUFS +
its trim, the 0.9 s pause in his line), placed sample-exact on the approved voice stem (checked: rebuilt with the OLD
placement, the residual against the approved stem must be > 40 dB down). Then each line gets a time curve of
(pan, distance, facing) read off the picture (S1-motion-v7, anim/S1/S1-TIMING-vA.md):

  shot 1  0.00-2.00  wide, she is tiny, left of centre (x 0.27): FAR, pan -0.32
  shot 2  2.00-3.80  over her shoulder, she is close, frame right (x 0.67), back to us: CLOSE, pan +0.30, a touch darker
  shot 3  3.80-6.35  his face; she is just off the right edge (her shoulder at x 0.9): CLOSE, off screen, pan +0.45
  shot 4/5 6.35-11.1 his face x 0.37, then his hanging hand (left): HIM, close, pan -0.15
  shot 6/7 11.1-17.1 his face / his eyes; she is off screen right (her shoulder and umbrella at the right edge): +0.45

FAR = -7 dB, high-pass 200 Hz (less low end), low-pass 5.5 kHz, and a short outdoor reflection off the houses
(30 ms pre-delay, 0.5 s, wide, 9 dB under the far voice by measured energy) in place of the close slap. Changes glide over each dissolve (no jumps).
Pans are about 0.6 of the literal screen position (phone-subtle, clear on headphones); equal-power, mono-safe.
His cry (30.4 on) stays exactly as approved (he is centred on the hands and the bowed head).

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/space_s1.py
Out:  S1-FINAL-space.wav/.mp3, S1-FINAL-space-nomusic.wav, stems-S1-FINAL-space/ (voice, rain, fx, music)
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
SR = 48000
TRIM = HERE / "stems-music-06-ref-snehithane-PRIVATE-trim"
GAIN_DB = 11.42
SPEECH_LUFS = -18.0
HIM_PAUSE = 0.9
TJ = json.loads((HERE / "timing.json").read_text())
OLD = {"01-girl": (0.18, 0.0), "02-girl": (0.18, 0.0), "03-him": (-0.10, 0.0), "04-girl": (0.30, -1.0),
       "05-girl": (0.30, -1.0)}  # mix_s1.py LINES: pan, trim dB

# ---- placement keyframes per line: (time s, pan, far 0..1, behind 0..1); linear between keys, held outside
PLACE = {
    "01-girl": [(0.0, -0.32, 1.0, 0.0), (1.75, -0.32, 1.0, 0.0), (2.25, 0.30, 0.0, 1.0)],
    "02-girl": [(3.60, 0.30, 0.0, 1.0), (3.95, 0.45, 0.0, 0.0)],
    "03-him": [(0.0, -0.15, 0.0, 0.0)],
    "04-girl": [(0.0, 0.45, 0.0, 0.0)],
    "05-girl": [(0.0, 0.45, 0.0, 0.0)],
}
FAR_DB = -7.0
FAR_WET = -9.0  # the far reflection, dB under the far dry voice (by energy)


def load(p, ch=2, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x.reshape(-1, ch) if ch > 1 else x


def write(p, x, codec="pcm_f32le"):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", codec,
                    str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def db(x):
    return 10 ** (np.asarray(x) / 20)


def filt(x, kind, f, order=2):
    return signal.sosfiltfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0).astype(np.float32)


def lufs_gain(x, target):
    tmp = HERE / "_lvl_space.wav"
    write(tmp, np.stack([x, x], 1), "pcm_s24le")
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return target - float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def stretch_pause(m):  # mix_s1.py, unchanged
    h = int(0.02 * SR)
    r = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h) / h, "same")) + 1e-9)
    q = r < r.max() - 30
    lo, hi = int(0.8 * SR), min(len(m), int(2.4 * SR))
    best, cur = (0, 0), None
    for i in range(lo, hi, 48):
        if q[i]:
            cur = i if cur is None else cur
            if i - cur > best[1] - best[0]:
                best = (cur, i)
        else:
            cur = None
    a, b = best
    if b - a < int(0.15 * SR):
        return m
    extra = max(0, int(HIM_PAUSE * SR) - (b - a))
    return np.r_[m[:(a + b) // 2], np.zeros(extra, np.float32), m[(a + b) // 2:]]


def small_ir(rt60=0.35, pre=0.008, seed=3):  # mix_s1.py, unchanged: the close slap off the wall and gate
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    ir = rng.standard_normal(n) * np.exp(-6.91 * np.arange(n) / n)
    ir = filt(ir, "lowpass", 3500)
    ir = np.r_[np.zeros(int(pre * SR)), ir]
    for d, g in [(0.011, 0.5), (0.019, 0.35), (0.031, 0.25)]:
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))


def far_ir(seed, rt60=0.5, pre=0.030):
    """Outdoor reflection heard from far up the lane: the house fronts across the road, sparse early hits, dark."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    ir = rng.standard_normal(n) * np.exp(-6.91 * np.arange(n) / n) * 0.6
    ir = filt(ir, "lowpass", 2500)
    ir = np.r_[np.zeros(int(pre * SR)), ir]
    for d, g in rng.uniform([0.035, 0.3], [0.090, 0.6], (5, 2)):
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))


def pan_g(p):
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.cos(a), np.sin(a)


def curve(keys, t, i):
    ts = [k[0] for k in keys]
    return np.interp(t, ts, [k[i] for k in keys])


# ---- the approved stems
S = {k: load(TRIM / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
N = len(S["music"])
old_v = S["voice"]
CRY_FROM = 29.0
assert np.abs(old_v[int(15.0 * SR):int(CRY_FROM * SR)]).max() < 1e-6, "voice stem not silent between lines and cry"

IR = small_ir()
IRF = [far_ir(51), far_ir(52)]  # decorrelated L and R


def line_mono(fid):
    """mix_s1.py chain: take -> (pause stretch) -> high-pass 80 -> -18 LUFS + trim. Returns (mono, lead s)."""
    src = HERE / (TJ["line"] if fid == "03-him" else f"voice/{fid}.wav")
    m = load(src, 1)
    lead = np.argmax(np.abs(m) > 0.01) / SR
    if fid == "03-him":
        m = stretch_pause(m)
    m = filt(m, "highpass", 80)
    return m * db(lufs_gain(m, SPEECH_LUFS) + OLD[fid][1]), lead


def old_place(m, p):
    wet = signal.fftconvolve(m, IR)[: len(m)] * db(-19)
    L1, R1 = pan_g(p)
    L2, R2 = pan_g(-p * 0.5)
    return np.stack([m * L1 + wet * L2, m * R1 + wet * R2], 1)


def new_place(m, t0, fid):
    """Time-varying placement. t0 = scene time of the first sample of m."""
    t = t0 + np.arange(len(m)) / SR
    keys = PLACE[fid]
    p, far, beh = curve(keys, t, 1), curve(keys, t, 2), curve(keys, t, 3)
    m_far = filt(filt(m, "highpass", 200), "lowpass", 5500)
    m_beh = m - (1 - db(-3.5)) * filt(m, "highpass", 3500)  # back to us: -3.5 dB shelf above 3.5 kHz
    near = (1 - beh) * m + beh * m_beh
    dry = ((1 - far) * near + far * m_far) * db(FAR_DB * far)
    L, R = pan_g(p)
    out = np.stack([dry * L, dry * R], 1)
    # close slap (as before, opposite side, -19) fading out as she goes far; far reflection fading in
    wet_c = signal.fftconvolve(dry, IR)[: len(dry)] * db(-19) * (1 - far)
    Lw, Rw = pan_g(-p * 0.5)
    out += np.stack([wet_c * Lw, wet_c * Rw], 1)
    # far: measured, not assumed (speech through the sparse early hits came out ~10 dB over the IR's unit energy), so the
    # reflection is set FAR_WET dB under the far dry by energy; wide, leaning a little to her side so she stays placed
    df = dry * far
    if np.any(far > 0):
        wf = [signal.fftconvolve(df, ir)[: len(dry)] for ir in IRF]
        k = db(FAR_WET) * np.sqrt(np.sum(df ** 2) / (0.5 * sum(np.sum(w ** 2) for w in wf)))
        wl, wr = pan_g(p * 0.5)
        out += np.stack([(0.75 * wf[0] + 0.25 * wf[1]) * wl, (0.25 * wf[0] + 0.75 * wf[1]) * wr], 1) * k * np.sqrt(2)
    return out


def add(buf, x, i):
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]


def compress(x, thr):
    tmp = HERE / "_vc_space.wav"
    write(tmp, x)
    y = np.frombuffer(subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(tmp), "-af", f"acompressor=threshold={thr:.1f}dB:ratio=3:attack=4:release=90:knee=4",
         "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
    tmp.unlink()
    return y


def peak_ctl(x, ceil, att=0.002, rel=0.06):  # mix_s1.py, unchanged
    from scipy.ndimage import maximum_filter1d
    a = np.abs(x).max(1)
    pk = maximum_filter1d(a, int(att * SR) * 2 + 1)
    g = np.minimum(1.0, ceil / (pk + 1e-9))
    k = np.exp(-1 / (rel * SR))
    out = np.empty_like(g)
    cur = 1.0
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * k
        out[i] = cur
    return (x.T * out).T


# ---- 1. rebuild with the OLD placement and lock each line's sample offset to the approved stem
lines, ref = {}, np.zeros((N, 2), np.float32)
for l in TJ["lines"]:
    fid = l["id"]
    m, lead = line_mono(fid)
    i0 = int(round((l["voice_on"] - lead) * SR))
    st = old_place(m, OLD[fid][0])
    seg = old_v[i0 - 200:i0 + len(st) + 200, 0]
    best = max(range(-150, 151), key=lambda d: np.dot(seg[200 + d:200 + d + len(st)], st[:, 0]))
    i0 += best
    lines[fid] = (m, i0)
    add(ref, st, i0)
# the approved stem went through: light compression (threshold from the whole stem incl. the quiet cry) + peak control.
# Find that threshold from the stem itself as mix_s1.py did (voice RMS over |x| > 0.003), on the pre-compression ref
# with the cry included at its pre-trim level (the trim's +6/+9 dB came after).
pre_cry = old_v[int(CRY_FROM * SR):].copy()
cry_up = np.ones(len(pre_cry))  # undo trim_end_s1.py's cry gain on the first catch and exhale, for the RMS only
tt = CRY_FROM + np.arange(len(pre_cry)) / SR
cry_up[(tt > 30.40) & (tt < 32.20)] = db(-6.0)
cry_up[(tt > 31.30) & (tt < 32.20)] = db(-9.0)
full = ref.copy()
full[int(CRY_FROM * SR):] += pre_cry * cry_up[:, None]
vr = np.sqrt(np.mean(full[np.abs(full.mean(1)) > 0.003] ** 2))
THR = 20 * np.log10(vr) + 2.0
ref_c = peak_ctl(compress(ref, THR), vr * db(13.0))
a, b = 0, int(15.0 * SR)
res = 10 * np.log10(np.sum((ref_c[a:b] - old_v[a:b]) ** 2) / np.sum(old_v[a:b] ** 2))
print(f"rebuild vs approved stem 0-15 s: residual {res:.1f} dB (THR {THR:.1f})")
assert res < -40, "rebuild does not match the approved voice stem"

# ---- 2. the new placement, through the same compressor and peak control
newv = np.zeros((N, 2), np.float32)
for fid, (m, i0) in lines.items():
    add(newv, new_place(m, i0 / SR, fid), i0)
newv = peak_ctl(compress(newv, THR), vr * db(13.0))
voice = old_v.copy()
cut = int(CRY_FROM * SR)
voice[:cut] = newv[:cut]  # the cry and everything after stays the approved stem

out = {"voice": voice, "rain": S["rain"], "fx": S["fx"], "music": S["music"]}
sdir = HERE / "stems-S1-FINAL-space"  # gates.py convention
for k, x in out.items():
    write(sdir / f"{k}.wav", x)


def master(x, dst):
    x = x.copy()
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    pre = sdir / "_premix.wav"
    write(pre, x)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                    f"aresample=48000", "-c:a", "pcm_s24le", str(dst)], check=True)
    pre.unlink()


master(voice + S["rain"] + S["fx"] + S["music"], HERE / "S1-FINAL-space.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "S1-FINAL-space.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / "S1-FINAL-space.mp3")], check=True)
# no music: as trim_end_s1.py (the main no-music rain, no rain_trim), cut at the scene end
e = int(round(TJ["total"] * SR))
master((voice[:e] + load(HERE / "stems/rain.wav")[:e] + load(HERE / "stems/fx.wav")[:e]), HERE / "S1-FINAL-space-nomusic.wav")

# ---- report: per line, where it sits (L/R balance dB, level vs the old placement)
rep = []
for l in TJ["lines"]:
    a, b = int(l["voice_on"] * SR), int(l["end"] * SR)
    for name, x in [("old", old_v), ("new", voice)]:
        s = x[a:b]
        L, R = [10 * np.log10(np.mean(s[:, c] ** 2) + 1e-12) for c in (0, 1)]
        st = 10 * np.log10(np.mean(s ** 2) + 1e-12)
        mo = 10 * np.log10(np.mean(s.mean(1) ** 2) + 1e-12)
        rep.append(f'{l["id"]:8} {name}: level {st:6.1f} dB  R-L {R - L:+5.1f} dB  mono loss {st - mo:4.1f} dB')
print("\n".join(rep))
(sdir / "placement.txt").write_text("\n".join(rep) + "\n")
