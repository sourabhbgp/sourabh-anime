"""Check the Edits export "TIME HEALS HOOK1" (worker, 2026-11-18, EDITS-BRIEF-HOOK1.md step 5).

Copy of ../edits-final/check_post.py, pointed at the HOOK1 master (FINAL master minus its first 197 frames) and the
HOOK1 export, every time constant shifted by -S (S = 197/30 = 6.566667 s).
music = export - master (aligned + gain-matched on 0.3 to 7.6 s, no licensed music there; P1 now enters at 7.733).
Extra: the export's music layer null-tested against the POST export's music layer shifted by S (the songs moved as a block).
Run: .venv-voice/bin/python projects/thoda-waqt-hi/audio/edits-hook1/check_hook1.py
Out: check-hook1.json, envelope-hook1.json.
"""
import json, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
SR = 48000
S = 197 / 30                                          # 6.566667 s cut from the start
SF = 197                                              # frames
EXPORT = HERE / "TIME-HEALS-HOOK1-export.mp4"
MASTER = PROJ / "anim/JOIN/thoda-waqt-HOOK1-30fps.mp4"
POST_EXPORT = PROJ / "audio/edits-final/THODA-WAQT-POST-export.mp4"
POST_MASTER = PROJ / "anim/JOIN/thoda-waqt-FULL-30fps.mp4"
PLAN = json.load(open(PROJ / "anim/JOIN/plan-s7-30.json"))
CUT = PLAN["reel_starts"]["s2"] - S                   # 33.733
S3C = PLAN["reel_starts"]["s3"] - S                   # S2 > S3 dissolve centre
DUET_IN = S3C + 13.2                                  # Simple Duet's first cue
TOTAL = PLAN["total_frames"] - SF                     # 4323
EDGES = json.load(open(HERE / "hook1-elements.json"))  # clip list read back from Edits before export


def T(t):
    return t - S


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
json.dump(env, open(HERE / "envelope-hook1.json", "w"))


def mx(a_, b_):
    return round(db(np.abs(seg(music, a_, b_)).max()), 1)


def lv(a_, b_):
    return round(db(rms(seg(music, a_, b_))), 1)


# keys keep the POST names (POST times) so the two reports compare line by line; values measured at POST time - S
R = {}
R["no_song_0_14.3 (0.3-7.6 here)"] = dict(rms=lv(0.3, T(14.2)), peak=mx(0.3, T(14.2)))
R["P1_14.3_23.4"] = dict(rms=lv(T(15), T(23)), swell_21_to_21_6=lv(T(21), T(21.6)))
R["gap_23.6_30"] = dict(rms=lv(T(23.6), T(29.95)), peak=mx(T(23.6), T(29.95)))
R["hit_30.0_30.6"] = lv(T(30.0), T(30.3))
R["build_31.1_33.6"] = lv(T(31.1), T(33.6))
R["peak_bar_34_37"] = lv(T(34), T(37))
R["GC_chord_37.9_38.77"] = lv(T(37.9), T(38.77))
R["join_38.3_39.3_windows_under_-40"] = int(sum(db(rms(music[i:i + 480])) < -40 for i in range(int(T(38.3) * SR), int(T(39.3) * SR), 480)))
R["repeat_on_face_39.0_40.3"] = lv(T(39.0), T(40.3))
R["after_cut_40.3_41.0"] = lv(T(40.3), T(41.0))
R["gone_41.9_47.9"] = dict(rms=lv(T(41.9), T(47.9)), peak=mx(T(41.9), T(47.9)))
R["kadhal_lead_47.9_48.6_peak"] = mx(T(47.9), T(48.6))
R["kadhal_entry_48.4_51.4_per_s"] = [lv(T(48.4) + i, T(49.4) + i) for i in range(3)]
R["kadhal_bed_53.9_60.9"] = lv(T(53.9), T(60.9))
R["kadhal_lift_62.9_64.9"] = lv(T(62.9), T(64.9))
R["kadhal_rise_db"] = round(R["kadhal_lift_62.9_64.9"] - R["kadhal_bed_53.9_60.9"], 1)
R["kadhal_out_67.0_68.233"] = [lv(T(67.0) + 0.2 * i, T(67.2) + 0.2 * i) for i in range(6)]
R["after_s2s3_centre_to_duet"] = dict(rms=lv(S3C + 0.05, DUET_IN), peak=mx(S3C + 0.05, DUET_IN))
e10 = np.array([rms(music[i:i + 480]) for i in range(int(T(38.6) * SR), int(T(39.0) * SR), 480)])
R["repeat_strike_s (POST 38.78)"] = round(T(38.6) + int(np.argmax(np.diff(20 * np.log10(e10 + 1e-9)))) * 0.01 + 0.01, 2)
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


cutf = 1209 - SF                                       # 1012
fr = [0, 403, cutf - 2, cutf - 1, cutf, cutf + 1, 2047 - SF, 3000 - SF, 4000 - SF, TOTAL - 1]
pic = {}
for i in fr:
    x, y = grab(EXPORT, i), grab(MASTER, i)
    pic[i] = round(float(np.abs(x - y).mean()), 2) if len(x) == len(y) and len(x) else None
rep["picture_meanabs_vs_master"] = pic
rep["picture_cut_steps"] = {f"{i}>{i+1}": round(float(np.abs(grab(EXPORT, i + 1) - grab(EXPORT, i)).mean()), 2)
                            for i in (cutf - 2, cutf - 1, cutf)}

# songs moved as a block: HOOK1 music layer vs POST music layer at t + S
pex, pma = decode(POST_EXPORT), decode(POST_MASTER)
pex, pma_al, pgain, pmusic, pdelay = music_layer(pex, pma, 1, 13)
k = int(round(S * SR))
L = min(len(music), len(pmusic) - k)
hm, pm = music[:L], pmusic[k:k + L]
a, b = int(7.0 * SR), int(64 * SR)
fine = xlag(hm[a:b].mean(1), pm[a:b].mean(1), 200)  # residual lag after the nominal S shift
pm_al = frac_shift(pm, fine)
g2 = float(np.sum(hm[a:b] * pm_al[a:b]) / np.sum(pm_al[a:b] ** 2))
blk = {"post_align": dict(delay_samples=round(float(pdelay), 2), gain_db=round(db(pgain), 3)),
       "extra_lag_samples_after_S": round(float(fine), 2), "gain_db": round(db(g2), 3)}
spans = {"before_P1_0.3_7.6": (0.3, 7.6), "P1": (T(14.3), T(23.4)), "K_hit_to_join": (T(30.0), T(38.8)),
         "repeat": (T(38.77), T(41.8)), "gap": (T(41.9), T(47.9)), "kadhal": (T(48.4), T(68.2)),
         "after_kadhal_to_duet": (T(68.3), DUET_IN), "rest_of_film": (DUET_IN, 143.9)}
for nm, (x0, x1) in spans.items():
    h_, p_ = seg(hm, x0, x1), seg(pm_al * g2, x0, x1)
    r_ = h_ - p_
    blk[nm] = dict(hook_music_dbfs=round(db(rms(h_)), 1), post_music_dbfs=round(db(rms(p_)), 1),
                   residual_dbfs=round(db(rms(r_)), 1), residual_vs_music_db=round(db(rms(r_)) - db(rms(p_)), 1),
                   corr=round(float(np.sum(h_ * p_) / np.sqrt(np.sum(h_ ** 2) * np.sum(p_ ** 2) + 1e-20)), 4))
blk["from_7.7_to_s2s3"] = dict(residual_vs_music_db=round(db(rms(seg(hm, 7.7, S3C) - seg(pm_al * g2, 7.7, S3C))) -
                                                          db(rms(seg(pm_al * g2, 7.7, S3C))), 1))
# POST check-post.json side by side (same code, POST times)
post = json.load(open(PROJ / "audio/edits-final/check-post.json"))
rep["post_reference"] = {k_: post[k_] for k_ in ("music_layer_dbfs", "cry_song_over_cry_db", "voice_over_music_db", "null_after_s2", "clicks_max_ratio", "loudness_export", "loudness_master", "picture_cut_steps")}
rep["music_vs_post_shifted"] = blk

json.dump(rep, open(HERE / "check-hook1.json", "w"), indent=1)
print(json.dumps({k_: v for k_, v in rep.items() if not k_.startswith("probe") and k_ != "clicks"}, indent=1))
