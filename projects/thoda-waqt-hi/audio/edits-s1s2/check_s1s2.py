"""Check the Edits export of Scenes 1+2 (worker edits12, 2026-11-18).

music = export - master (aligned, gain-matched on the music-free 0 to 13 s). Then: music envelope, voice margins,
clicks at every clip edge, the cue points, loudness. Writes check.json + music-only.wav + plot data for listen.html.
Run: .venv-voice/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/check_s1s2.py [--export F] [--master F] [--cut S]
     [--tag T] [--dip]
hold57 (2026-11-18): arguments for the +0.567 s hold (cut 37.0, Scene 2 songs +0.567), the cry margins (phone band, the
AUDIO-QA row 2 windows), the chord on the cut (chroma), the tail before 39.25. Defaults = the v2 (hold, dips) check;
v1 = --export S1S2-edits-export.mp4 --master S1S2-master-cut-30fps.mp4 --cut 36.433 --tag v1.
end3 auditions: --export end-B.mp4 --master S1S2-master-cut-endB-30fps.mp4 --cut 37.6 --tag endB --dip --edges 37.6,39.1
Out: check-<tag>.json, envelope-<tag>.json, music-only-<tag>.wav (mp3 for the page).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
SR = 48000

def arg(k, d):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d


EXPORT = HERE / arg("--export", "S1S2-edits-export-v2.mp4")
MASTER = HERE / arg("--master", "S1S2-master-cut-v2-30fps.mp4")
S1_CUT = float(arg("--cut", 37.0))  # S1 > S2 match cut (master time); v1 36.433
TAG = arg("--tag", "v2")
DIP = "--dip" in sys.argv
SH = S1_CUT - 36.433            # Scene 2 times (and its songs) move with the cut


def decode(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-af", "aresample=filter_size=64:cutoff=0.97",
                          "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def frac_shift(x, d):
    """delay x (n,2) by d samples (fractional) via FFT phase."""
    n = len(x)
    N = 1 << int(np.ceil(np.log2(n + 4096)))
    f = np.fft.rfftfreq(N)
    X = np.fft.rfft(x, N, axis=0)
    X *= np.exp(-2j * np.pi * f * d)[:, None]
    return np.fft.irfft(X, N, axis=0)[:n]


def db(v):
    return 20 * np.log10(max(v, 1e-9))


def rms(x):
    return float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0


ex, ma = decode(EXPORT), decode(MASTER)
n = min(len(ex), len(ma))
ex, ma = ex[:n], ma[:n]

# --- align on 1 to 13 s (no licensed music there) ---
a, b = int(1 * SR), int(13 * SR)
em, mm = ex[a:b].mean(1), ma[a:b].mean(1)
N = 1 << int(np.ceil(np.log2(2 * len(em))))
cc = np.fft.irfft(np.fft.rfft(em, N) * np.conj(np.fft.rfft(mm, N)), N)
lag = int(np.argmax(np.r_[cc[-2000:], cc[:2000]])) - 2000
k = lag % N
y0, y1, y2 = cc[(k - 1) % N], cc[k], cc[(k + 1) % N]
frac = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
delay = lag + frac
ma_al = frac_shift(ma, delay)
seg_e, seg_m = ex[a:b], ma_al[a:b]
gain = float(np.sum(seg_e * seg_m) / np.sum(seg_m * seg_m))
music = ex - gain * ma_al
sf.write(HERE / f"music-only-{TAG}.wav", music.astype(np.float32), SR)  # page uses music-only.mp3 (ffmpeg -q:a 2), wav removed

# residual floor (no music) vs master level
floor = {}
for lo, hi in [(1, 13), (25, 27), (41, 44)]:
    s = slice(int(lo * SR), int(hi * SR))
    floor[f"{lo}-{hi}"] = {"residual_db": round(db(rms(music[s])), 1), "master_db": round(db(rms(ma_al[s] * gain)), 1)}

# --- music envelope (100 ms RMS, mono sum) ---
hop = int(0.05 * SR)
win = int(0.1 * SR)
mono = music.mean(1)
mastermono = (gain * ma_al).mean(1)
times, env, menv = [], [], []
for i in range(0, n - win, hop):
    times.append(round((i + win / 2) / SR, 3))
    env.append(round(db(rms(mono[i:i + win])), 2))
    menv.append(round(db(rms(mastermono[i:i + win])), 2))


def env_at(t):
    return env[int(np.argmin(np.abs(np.array(times) - t)))]


def win_db(sig, lo, hi):
    return db(rms(sig[int(lo * SR):int(hi * SR)]))


# --- voices: stems placed by cross-correlation against the master ---
def place(stem_path, guess, search=2.0):
    v, sr = sf.read(stem_path, always_2d=True)
    assert sr == SR, sr
    v = v.mean(1)
    lo = max(0, int((guess - search) * SR))
    hi = min(n, int((guess + search) * SR + len(v)))
    tgt = mastermono[lo:hi]
    N = 1 << int(np.ceil(np.log2(len(tgt) + len(v))))
    c = np.fft.irfft(np.fft.rfft(tgt, N) * np.conj(np.fft.rfft(v, N)), N)
    off = int(np.argmax(c[:len(tgt)]))
    start = lo + off
    vv = v[: max(0, min(len(v), n - start))]
    proj = float(np.dot(mastermono[start:start + len(vv)], vv) / np.dot(vv, vv))
    full = np.zeros(n)
    full[start:start + len(vv)] = vv * proj
    return start / SR, proj, full


s1_start, s1_g, voice1 = place(PROJ / "audio/S1/stems-S1-FINAL-space-v12/voice.wav", 0.0)
s2_start, s2_g, voice2 = place(PROJ / "audio/S2/stems-v12/voice.wav", S1_CUT)
voice = voice1.copy()
voice[int(S1_CUT * SR):] = voice2[int(S1_CUT * SR):]

# voice segments: 50 ms RMS above (peak - 30 dB), merged across gaps < 0.35 s, longer than 0.2 s
vh = int(0.05 * SR)
vr = np.array([rms(voice[i:i + vh]) for i in range(0, n - vh, vh)])
thr = vr.max() * 10 ** (-30 / 20)
on = vr > thr
segs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + 7 < len(on) and on[j:j + 7].any())):
            j += 1
        segs.append((i * vh / SR, j * vh / SR))
        i = j
    else:
        i += 1
segs = [(round(a_, 2), round(b_, 2)) for a_, b_ in segs if b_ - a_ > 0.2]
voice_rows = []
for lo, hi in segs:
    vdb = win_db(voice, lo, hi)
    mdb = win_db(mono, lo, hi)
    # music level vs the codec floor: below floor+3 dB = no music there
    voice_rows.append({"from": lo, "to": hi, "voice_db": round(vdb, 1), "music_db": round(mdb, 1),
                       "margin_db": round(vdb - mdb, 1)})

# --- clicks: 1 ms RMS steps and 2nd-difference spikes of the music signal around each clip edge ---
if SH < 0.01:   # v1 clip edges
    edges = [14.3, 15.3, 21.9, 23.4, 30.0, 30.05, 30.3, 30.6, 31.1, 31.8, 36.433, 36.5, 37.0, 37.5, 37.8, 38.1, 38.6,
             38.8, 39.1, 44.533, 47.533, 57.233, 58.233, 61.367, 64.367]
else:           # v2: K3 to 37.5, K4 37.0 to 38.0, K5 from 37.7, Kadhal Rojave +SH; the dips' K3top edges 33.55 / 33.65
    edges = [14.3, 15.3, 21.9, 23.4, 30.0, 30.05, 30.3, 30.6, 31.1, 31.8] + ([33.25, 33.55, 33.65, 33.95] if DIP else []) + \
            [S1_CUT, 37.0, 37.5, 37.7, 38.0, 38.1, 38.6, 39.1] + [round(t + SH, 3) for t in (44.533, 47.533, 57.233, 58.233,
                                                                                         61.367, 64.367)]
    if "--edges" in sys.argv:   # end3: the audition tails (one K3b clip, fade out from its own point)
        edges = [14.3, 15.3, 21.9, 23.4, 30.0, 30.05, 30.3, 30.6, 31.1, 31.8, 33.55, 33.65, 33.95] + \
                [float(v) for v in arg("--edges", "").split(",")] + [round(t + SH, 3) for t in (44.533, 47.533,
                                                                                               57.233, 58.233, 61.367, 64.367)]
    edges = sorted(set(edges))
d2 = np.abs(np.diff(mono, 2))
clicks = []
for t in edges:
    c = int(t * SR)
    near = d2[c - int(0.01 * SR): c + int(0.01 * SR)]
    ctx = d2[c - int(0.25 * SR): c + int(0.25 * SR)]
    ratio = float(near.max() / (np.percentile(ctx, 99.5) + 1e-12))
    steps = [db(rms(mono[c + k * 48: c + (k + 1) * 48])) for k in range(-10, 10)]
    jumps = float(np.max(np.abs(np.diff(steps))))
    clicks.append({"t": t, "spike_vs_p99.5": round(ratio, 2), "max_1ms_step_db": round(jumps, 1),
                   "music_db_here": round(env_at(t), 1)})


def loud(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    out = {}
    for key, lab in [("I", "I:"), ("LRA", "LRA:"), ("TP", "Peak:")]:
        j = tail.find(lab)
        out[key] = float(tail[j + len(lab):].split()[0])
    return out


cues = {
    "s1_entry_14.3_to_16": [round(env_at(t), 1) for t in (14.0, 14.5, 15.0, 15.5, 16.0, 17.0)],
    "s1_her_leaving_20_to_24.5": [round(env_at(t), 1) for t in (20.0, 21.0, 21.5, 22.0, 23.0, 24.0, 24.5)],
    "pause_24.5_to_29.9_max_db": round(max(e for t, e in zip(times, env) if 24.6 < t < 29.9), 1),
    "s1_return_30.0_to_31.8": [round(env_at(t), 1) for t in (30.0, 30.1, 30.3, 30.5, 30.8, 31.2, 31.8)],
    "s1_peak_window_30_39": None,
    "tail_after_cut": [round(env_at(S1_CUT + k * 0.2) - env_at(S1_CUT), 1) for k in range(0, 15)],
    "s2_entry_44.0_to_48 (+SH)": [round(env_at(t + SH), 1) for t in (44.0, 44.5, 45.0, 45.5, 46.5, 47.5, 48.0)],
    "s2_bed_50_to_57 (+SH)": round(win_db(mono, 50 + SH, 57 + SH), 1),
    "s2_lift_59_to_61 (+SH)": round(win_db(mono, 59 + SH, 61 + SH), 1),
    "s2_fade_61.37_to_64.6 (+SH)": [round(env_at(t + SH), 1) for t in (61.4, 62.0, 62.5, 63.0, 63.5, 64.0, 64.3, 64.5)],
    "after_64.4_max_db (+SH)": round(max(e for t, e in zip(times, env) if t > 64.45 + SH), 1),
    "s1_tail_gone_39.15_to_44.4_max_db": round(max(e for t, e in zip(times, env) if 39.15 < t < 44.4), 1),
}
w = [(t, e) for t, e in zip(times, env) if 30.0 < t < 39.2]
pk = max(w, key=lambda x: x[1])
cues["s1_peak_window_30_39"] = {"loudest_100ms_at": pk[0], "db": pk[1], "at_cut": round(env_at(S1_CUT), 1),
                                "mean_35.9_36.5": round(win_db(mono, 35.9, 36.5), 1),
                                "mean_33_35": round(win_db(mono, 33, 35), 1)}


# --- the cry under the song, phone band 300 to 3400 Hz (AUDIO-QA row 2: song over cry at 30.55 / 31.45 / 33.6;
#     windows as audio/S1/cry_check.py: catch 1 30.52-30.95, exhale 31.40-32.10, catch 2 33.60-34.05) ---
def band(x, lo=300, hi=3400):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


cry = {}
for name, lo, hi in [("catch1_30.55", 30.52, 30.95), ("exhale_31.45", 31.40, 32.10), ("catch2_33.6", 33.60, 34.05)]:
    s_ = slice(int((lo - 1) * SR), int((hi + 1) * SR))
    k0, k1 = int(1 * SR), int(1 * SR) + int((hi - lo) * SR)
    vb, mb = band(voice1[s_])[k0:k1], band(mono[s_])[k0:k1]
    cry[name] = {"cry_db": round(db(rms(vb)), 1), "song_db": round(db(rms(mb)), 1),
                 "song_over_cry_db": round(db(rms(mb)) - db(rms(vb)), 1)}


# --- the chord on the cut: chroma of the song layer (music = export - master), strongest pitch class per 0.1 s ---
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def chroma(t, w=0.2):
    a_ = int(round(t * SR)); x = mono[a_:a_ + int(w * SR)] * np.hanning(int(w * SR))
    X = np.abs(np.fft.rfft(x, 1 << 15))
    f = np.fft.rfftfreq(1 << 15, 1 / SR)
    ok = (f > 90) & (f < 2000)
    pc = np.mod(np.round(12 * np.log2(f[ok] / 261.63)), 12).astype(int)
    c = np.bincount(pc, X[ok] ** 2, 12)
    c = c / c.sum()
    top = np.argsort(c)[::-1][:3]
    return {"t": round(t, 2), "top": [NOTES[i] for i in top], "share": [round(float(c[i]), 2) for i in top]}


def triad(t, w=0.4):
    """best major/minor triad over a 0.4 s window from t (chroma energy in its three pitch classes)"""
    a_ = int(round(t * SR))
    x = mono[a_:a_ + int(w * SR)] * np.hanning(int(w * SR))
    X = np.abs(np.fft.rfft(x, 1 << 16))
    f = np.fft.rfftfreq(1 << 16, 1 / SR)
    ok = (f > 60) & (f < 1500)
    c = np.bincount(np.mod(np.round(12 * np.log2(f[ok] / 261.63)), 12).astype(int), X[ok] ** 2, 12)
    c = c / c.sum()
    best = max(((c[r] + c[(r + q) % 12] + c[(r + 7) % 12], NOTES[r] + ("" if q == 4 else "m"))
                for r in range(12) for q in (3, 4)))
    return {"t": round(t, 2), "triad": best[1], "fit": round(float(best[0]), 2)}


chords = [chroma(t) for t in np.round(np.arange(S1_CUT - 1.2, S1_CUT + 1.3, 0.1), 2)]
triads = [triad(t) for t in np.round(np.arange(S1_CUT - 1.6, S1_CUT + 1.3, 0.2), 2)]

out = {
    "align": {"delay_samples_48k": round(delay, 3), "gain": round(gain, 4), "gain_db": round(db(gain), 2)},
    "residual_floor": floor,
    "voice_stems": {"s1_start": s1_start, "s1_proj_gain": round(s1_g, 3), "s2_start": round(s2_start, 3),
                    "s2_proj_gain": round(s2_g, 3)},
    "voice_segments": voice_rows,
    "clicks": clicks,
    "cues": cues,
    "cry_phone_band": cry,
    "chroma_around_cut": chords,
    "triads_around_cut": triads,
    "cut": S1_CUT, "tag": TAG, "dip": DIP,
    "peaks": {"export_sample_peak_db": round(db(np.abs(ex).max()), 2),
              "master_sample_peak_db": round(db(np.abs(ma).max()), 2),
              "music_sample_peak_db": round(db(np.abs(music).max()), 2)},
    "loudness": {"export": loud(EXPORT), "master": loud(MASTER)},
}
(HERE / f"check-{TAG}.json").write_text(json.dumps(out, indent=1))
(HERE / f"envelope-{TAG}.json").write_text(json.dumps({"t": times, "music_db": env, "master_db": menv,
                                                "voice": segs}))
print(json.dumps({k: v for k, v in out.items() if k != "voice_segments"}, indent=1))
for r in voice_rows:
    print(r)
