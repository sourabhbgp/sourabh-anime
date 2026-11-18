"""Check the Edits export "TIME HEALS TRIAL" (worker, 2026-11-18, BUILD-BRIEF-HOOK1-TRIM.md step 3).

Copy of ../edits-hook1/check_hook1.py (itself a copy of ../edits-final/check_post.py), pointed at the TRIAL master
(HOOK1 master with Trim A + Trim C, DIRECTOR-HOOK1-TRIM.md) and the TRIAL export. Times: POST time -> HOOK1 (minus 197/30)
-> TRIAL (HOOK1 < 19.9 same; 22.9 to 32.233 minus 2.7; from 33.733 minus 4.2). Windows that crossed a removed stretch are
re-set by hand (gap, join, repeat, gone).
music = export - master (aligned + gain-matched on 0.3 to 7.6 s, no licensed music there; P1 enters at 7.733).
Extra: the export's music layer null-tested against the HOOK1 export's music layer, piece by piece at the new offsets.
Run: .venv-voice/bin/python projects/thoda-waqt-hi/audio/edits-trial/check_trial.py
Out: check-trial.json, envelope-trial.json.
"""
import json, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
SR = 48000
S = 197 / 30                                          # POST -> HOOK1
SF = 197
EXPORT = HERE / "TIME-HEALS-TRIAL-export.mp4"
MASTER = PROJ / "anim/JOIN/thoda-waqt-TRIAL-30fps.mp4"
H1_EXPORT = PROJ / "audio/edits-hook1/TIME-HEALS-HOOK1-export.mp4"
H1_MASTER = PROJ / "anim/JOIN/thoda-waqt-HOOK1-30fps.mp4"
PLAN = json.load(open(PROJ / "anim/JOIN/plan-s7-30.json"))


def TM(h):
    """HOOK1 time -> TRIAL time"""
    if h < 19.9 + 1e-9:
        return h
    if 22.9 - 1e-9 <= h < 967 / 30 + 1e-9:
        return h - 2.7
    if h >= 1012 / 30 - 1e-9:
        return h - 4.2
    raise ValueError(f"HOOK1 {h} is in a removed stretch")


def FM(f):
    """HOOK1 frame -> TRIAL frame"""
    return f if f < 597 else (f - 81 if 687 <= f < 967 else (f - 126 if f >= 1012 else None))


CUT = TM(PLAN["reel_starts"]["s2"] - S)               # 29.533
S3C = TM(PLAN["reel_starts"]["s3"] - S)               # S2 > S3 dissolve centre
DUET_IN = S3C + 13.2                                  # Simple Duet's first cue
TOTAL = PLAN["total_frames"] - SF - 126               # 4197
EDGES = json.load(open(HERE / "trial-elements.json"))  # clip list read back from Edits before export


def T(t):
    return TM(t - S)


def decode(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-af",
                          "aresample=filter_size=64:cutoff=0.97", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def frac_shift(x, d):
    n = len(x)
    N = 1 << int(np.ceil(np.log2(n + 4096)))
    f = np.fft.rfftfreq(N)
    X = np.fft.rfft(x, N, axis=0) * np.exp(-2j * np.pi * f * d)[:, None]
    return np.fft.irfft(X, N, axis=0)[:n]


def db(v):
    return float(20 * np.log10(max(v, 1e-9)))


def rms(x):
    return float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0


def seg(x, a, b):
    return x[max(0, int(a * SR)):int(b * SR)]


def band(x, lo=300, hi=3400):
    m = x.mean(1) if x.ndim == 2 else x
    F = np.fft.rfft(m)
    f = np.fft.rfftfreq(len(m), 1 / SR)
    F[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(F, len(m))


def probe(p):
    return json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries",
                                      "stream=codec_name,width,height,r_frame_rate,nb_read_packets,sample_rate,channels,bit_rate:format=duration",
                                      "-of", "json", str(p)], capture_output=True, text=True).stdout)


def lufs(p):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary:"):]
    return dict(I=float(s.split("I:")[1].split("LUFS")[0]), LRA=float(s.split("LRA:")[1].split("LU")[0]),
                TP=float(s.split("Peak:")[1].split("dBFS")[0]))


def xlag(a, b, maxlag=2000):
    """fractional delay of b relative to a (mono), parabolic peak"""
    N = 1 << int(np.ceil(np.log2(2 * len(a))))
    cc = np.fft.irfft(np.fft.rfft(a, N) * np.conj(np.fft.rfft(b, N)), N)
    lag = int(np.argmax(np.r_[cc[-maxlag:], cc[:maxlag]])) - maxlag
    k = lag % N
    y0, y1, y2 = cc[(k - 1) % N], cc[k], cc[(k + 1) % N]
    return lag + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)


def music_layer(ex, ma, a_s, b_s):
    n = min(len(ex), len(ma))
    ex, ma = ex[:n], ma[:n]
    a, b = int(a_s * SR), int(b_s * SR)
    delay = xlag(ex[a:b].mean(1), ma[a:b].mean(1))
    ma_al = frac_shift(ma, delay)
    gain = float(np.sum(ex[a:b] * ma_al[a:b]) / np.sum(ma_al[a:b] ** 2))
    return ex, ma_al, gain, ex - gain * ma_al, delay


rep = {"export": EXPORT.name, "master": str(MASTER.relative_to(PROJ)), "shift_s": round(S, 6), "cut": round(CUT, 3),
       "s2_s3_centre": round(S3C, 3), "duet_first_cue": round(DUET_IN, 3)}
rep["probe_export"], rep["probe_master"] = probe(EXPORT), probe(MASTER)
ex, ma = decode(EXPORT), decode(MASTER)
rep["audio_len_s"] = dict(export=len(ex) / SR, master=len(ma) / SR)
ex, ma_al, gain, music, delay = music_layer(ex, ma, 0.3, 7.6)
n = len(ex)
rep["align"] = dict(delay_samples=round(float(delay), 2), gain_db=round(db(gain), 3))

hop = SR // 10
env = [dict(t=round(i / SR, 1), music=round(db(rms(music[i:i + hop])), 1), master=round(db(rms(ma_al[i:i + hop])), 1))
       for i in range(0, n - hop, hop)]
json.dump(env, open(HERE / "envelope-trial.json", "w"))


def mx(a_, b_):
    return round(db(np.abs(seg(music, a_, b_)).max()), 1)


def lv(a_, b_):
    return round(db(rms(seg(music, a_, b_))), 1)


# keys keep the POST names (POST times) so the two reports compare line by line; values measured at POST time - S
R = {}
R["no_song_0_14.3 (0.3-7.6 here)"] = dict(rms=lv(0.3, T(14.2)), peak=mx(0.3, T(14.2)))
R["P1_14.3_23.4"] = dict(rms=lv(T(15), T(23)), swell_21_to_21_6=lv(T(21), T(21.6)))
R["gap_23.6_30 (TRIAL 17.03-20.68, across trim A)"] = dict(rms=lv(23.6 - S, 20.683), peak=mx(23.6 - S, 20.683))
R["hit_30.0_30.6"] = lv(T(30.0), T(30.3))
R["build_31.1_33.6"] = lv(T(31.1), T(33.6))
R["peak_bar_34_37"] = lv(T(34), T(37))
R["GC_chord_37.9_38.77"] = lv(T(37.9), T(38.77))
R["join_38.3_39.3_windows_under_-40 (TRIAL 29.033-30.033)"] = int(sum(db(rms(music[i:i + 480])) < -40 for i in range(int(29.0333 * SR), int(30.0333 * SR), 480)))
R["repeat_full_before_fadeout (TRIAL 29.6-30.33; POST 39.0-40.3 on his face, now on the room)"] = lv(29.6, 30.333)
R["after_cut_40.3_41.0 (TRIAL 29.533-30.233)"] = lv(CUT, CUT + 0.7)
R["repeat_tail_per_100ms_31.0_32.0"] = [lv(31.0 + 0.1 * i, 31.1 + 0.1 * i) for i in range(10)]
R["repeat_gone_by_first_s2_sound_31.85_31.95"] = dict(rms=lv(31.85, 31.95), peak=mx(31.85, 31.95))
R["gone_41.9_47.9 (TRIAL 31.85-37.13)"] = dict(rms=lv(31.85, T(47.9)), peak=mx(31.85, T(47.9)))
R["kadhal_lead_47.9_48.6_peak"] = mx(T(47.9), T(48.6))
R["kadhal_entry_48.4_51.4_per_s"] = [lv(T(48.4) + i, T(49.4) + i) for i in range(3)]
R["kadhal_bed_53.9_60.9"] = lv(T(53.9), T(60.9))
R["kadhal_lift_62.9_64.9"] = lv(T(62.9), T(64.9))
R["kadhal_rise_db"] = round(R["kadhal_lift_62.9_64.9"] - R["kadhal_bed_53.9_60.9"], 1)
R["kadhal_out_67.0_68.233"] = [lv(T(67.0) + 0.2 * i, T(67.2) + 0.2 * i) for i in range(6)]
R["after_s2s3_centre_to_duet"] = dict(rms=lv(S3C + 0.05, DUET_IN), peak=mx(S3C + 0.05, DUET_IN))
e10 = np.array([rms(music[i:i + 480]) for i in range(int(29.3333 * SR), int(29.7333 * SR), 480)])
R["repeat_strike_s (POST 38.78, HOOK1 32.21, expect 29.51)"] = round(29.3333 + int(np.argmax(np.diff(20 * np.log10(e10 + 1e-9)))) * 0.01 + 0.01, 2)
R["K3b_end_vs_cut"] = dict(k3b_end=round(EDGES[5]["end"], 4), cut=round(CUT, 4), k3b_fade_last_300ms=[lv(CUT - 0.3 + 0.1 * i, CUT - 0.2 + 0.1 * i) for i in range(3)])
R["K_hit_onset_s (expect ~20.73-20.77)"] = round(20.6 + int(np.argmax(np.diff(20 * np.log10(np.array([rms(music[i:i + 480]) for i in range(int(20.6 * SR), int(21.0 * SR), 480)]) + 1e-9)))) * 0.01 + 0.01, 2)
# 45 ms burst hunt over the whole Kadhal entry: max 45 ms window rms 0.5 s before to 1 s after C1a start
c1a = T(48.4)
w = int(0.045 * SR)
xs = seg(music, c1a - 0.5, c1a + 1.0).mean(1)
R["kadhal_entry_max_45ms_rms_dbfs"] = round(max(db(rms(xs[i:i + w])) for i in range(0, len(xs) - w, w // 3)), 1)
rep["music_layer_dbfs"] = R

cry = {}
for name, (a_, b_) in {"catch1": (30.45, 30.75), "exhale": (31.3, 31.6), "catch2": (33.6, 34.05)}.items():
    cry[name] = round(db(rms(band(seg(music, T(a_), T(b_))))) - db(rms(band(seg(gain * ma_al, T(a_), T(b_))))), 1)
rep["cry_song_over_cry_db"] = cry

lines = {"girl (0.3-7.6, before P1)": (0.3, T(14.2)), "mummy": (CUT + 5.8, CUT + 7.6)}
rep["voice_over_music_db"] = {k: round(lv(*v) * -1 + db(rms(seg(ma_al, *v))), 1) for k, v in lines.items()}

a_, b_ = S3C + 0.05, n / SR - 0.1
res, ref = seg(music, a_, b_), seg(gain * ma_al, a_, b_)
rep["null_after_s2"] = dict(span=[round(a_, 2), round(b_, 2)], residual_vs_master_db=round(db(rms(res)) - db(rms(ref)), 1),
                            residual_rms_dbfs=round(db(rms(res)), 1), residual_peak_dbfs=round(db(np.abs(res).max()), 1),
                            per_10s=[round(db(rms(seg(music, t, t + 10))) - db(rms(seg(gain * ma_al, t, t + 10))), 1)
                                     for t in np.arange(a_, b_ - 10, 10)])
rep["null_before_songs_0.3_7.6"] = round(db(rms(seg(music, 0.3, 7.6))) - db(rms(seg(gain * ma_al, 0.3, 7.6))), 1)

d2 = np.abs(np.diff(ex.mean(1), 2))
clicks = []
for e in sorted({round(t, 3) for el in EDGES for t in (el["start"], el["end"])}):
    c = int(e * SR)
    if c + SR // 4 >= len(d2) or c - SR // 4 < 0:
        continue
    loc = d2[c - SR // 4:c + SR // 4]
    wv = d2[c - 480:c + 480]
    clicks.append(dict(t=e, ratio=round(float(wv.max() / (np.percentile(loc, 99.5) + 1e-12)), 2)))
rep["clicks"] = clicks
rep["clicks_max_ratio"] = max(c["ratio"] for c in clicks)
rep["loudness_export"] = lufs(EXPORT)
rep["loudness_master"] = lufs(MASTER)


def grab(p, i):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=eq(n\\,{i})", "-vsync", "0", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-s", "270x480", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).astype(np.float32)


cutf = 886                                            # S1 > S2 hard cut (HOOK1 1012)
fr = [0, 403, 596, 597, 601, 605, 606, cutf - 2, cutf - 1, cutf, cutf + 1, FM(2047 - SF), FM(3000 - SF), FM(4000 - SF), TOTAL - 1]
pic = {}
for i in fr:
    x, y = grab(EXPORT, i), grab(MASTER, i)
    pic[i] = round(float(np.abs(x - y).mean()), 2) if len(x) == len(y) and len(x) else None
rep["picture_meanabs_vs_master"] = pic
rep["picture_cut_steps"] = {f"{i}>{i+1}": round(float(np.abs(grab(EXPORT, i + 1) - grab(EXPORT, i)).mean()), 2)
                            for i in (cutf - 2, cutf - 1, cutf)}

# songs moved as a block: TRIAL music layer vs HOOK1 music layer, piece by piece at the new offsets
hex_, hma = decode(H1_EXPORT), decode(H1_MASTER)
hex_, hma_al, hgain, hmusic, hdelay = music_layer(hex_, hma, 0.3, 7.6)
blk = {"hook1_align": dict(delay_samples=round(float(hdelay), 2), gain_db=round(db(hgain), 3))}
pieces = {"before_P1_0.3_7.6": (0.3, 7.6, 0.0), "P1_7.7_19.9": (7.7, 19.9, 0.0), "rain_gap_after_A_20.2_20.7": (20.2, 20.7, 2.7),
          "K_hit_to_K3b_end_20.7_29.5": (20.7, 29.5, 2.7), "repeat_before_its_fade_29.55_30.33": (29.55, 30.33, 2.7),
          "after_C_31.9_37.2 (no song)": (31.9, 37.2, 4.2), "kadhal_37.2_57.5": (37.2, 57.5, 4.2),
          "after_kadhal_to_duet": (57.6, DUET_IN, 4.2), "rest_of_film": (DUET_IN, 139.7, 4.2)}
for nm, (x0, x1, off) in pieces.items():
    h_ = seg(music, x0, x1)
    p_ = seg(hmusic, x0 + off, x1 + off)
    m = min(len(h_), len(p_)); h_, p_ = h_[:m], p_[:m]
    fl = xlag(h_.mean(1), p_.mean(1), 200) if db(rms(p_)) > -45 else 0.0
    p_ = frac_shift(p_, fl)
    g_ = float(np.sum(h_ * p_) / (np.sum(p_ ** 2) + 1e-20))
    r_ = h_ - p_
    blk[nm] = dict(lag_samples=round(float(fl), 2), gain_db=round(db(g_), 2), trial_music_dbfs=round(db(rms(h_)), 1),
                   hook1_music_dbfs=round(db(rms(p_)), 1), residual_dbfs=round(db(rms(r_)), 1),
                   residual_vs_music_db=round(db(rms(r_)) - db(rms(p_)), 1),
                   corr=round(float(np.sum(h_ * p_) / np.sqrt(np.sum(h_ ** 2) * np.sum(p_ ** 2) + 1e-20)), 4))
# HOOK1 check-hook1.json side by side (same code, HOOK1 times)
post = json.load(open(PROJ / "audio/edits-hook1/check-hook1.json"))
rep["hook1_reference"] = {k_: post[k_] for k_ in ("music_layer_dbfs", "cry_song_over_cry_db", "voice_over_music_db", "null_after_s2", "clicks_max_ratio", "loudness_export", "loudness_master", "picture_cut_steps")}
rep["music_vs_hook1_pieces"] = blk

json.dump(rep, open(HERE / "check-trial.json", "w"), indent=1)
print(json.dumps({k_: v for k_, v in rep.items() if not k_.startswith("probe") and k_ != "clicks"}, indent=1))
