"""Check the Edits export "THODA WAQT POST" (worker final, 2026-11-18, FINAL-BRIEF-EDITS-FULL.md part C).

music = export - master (aligned + gain-matched on 1 to 13 s, no licensed music there). Whole film: music-layer envelope,
the songs where placed, cry margins, the repeat strike, the S1 > S2 cut, Kadhal entry (45 ms burst) and rise, gone before
Simple Duet in Scene 3, null test after Scene 2 (export vs master), clicks at every clip edge, loudness, picture.
Run: .venv-voice/bin/python projects/thoda-waqt-hi/audio/edits-final/check_post.py
Out: check-post.json, envelope-post.json, music-only-post.mp3, master-30fps.mp3 / export.mp3 (page audio).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
SR = 48000
EXPORT = HERE / "THODA-WAQT-POST-export.mp4"
MASTER = PROJ / "anim/JOIN/thoda-waqt-FULL-30fps.mp4"
PLAN = json.load(open(PROJ / "anim/JOIN/plan-s7-30.json"))
CUT = PLAN["reel_starts"]["s2"]                       # 40.300
S3C = PLAN["reel_starts"]["s3"]                       # S2 > S3 dissolve centre
DUET_IN = S3C + 13.2                                  # Simple Duet's first cue (S3 music.json M1 a = 13.2, -60 dB)
EDGES = json.load(open(HERE / "edits-elements.json"))  # clip list read back from Edits before export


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
    return x[int(a * SR):int(b * SR)]


def band(x, lo=300, hi=3400):
    m = x.mean(1) if x.ndim == 2 else x
    F = np.fft.rfft(m)
    f = np.fft.rfftfreq(len(m), 1 / SR)
    F[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(F, len(m))


def probe(p):
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries",
                                   "stream=codec_name,width,height,r_frame_rate,nb_read_packets,sample_rate,channels,bit_rate:format=duration",
                                   "-of", "json", str(p)], capture_output=True, text=True).stdout)
    return o


def lufs(p):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary:"):]
    return dict(I=float(s.split("I:")[1].split("LUFS")[0]), LRA=float(s.split("LRA:")[1].split("LU")[0]),
                TP=float(s.split("Peak:")[1].split("dBFS")[0]))


rep = {"export": EXPORT.name, "master": str(MASTER.relative_to(PROJ)), "cut": CUT, "s2_s3_centre": S3C,
       "duet_first_cue": round(DUET_IN, 3)}
rep["probe_export"], rep["probe_master"] = probe(EXPORT), probe(MASTER)
ex, ma = decode(EXPORT), decode(MASTER)
n = min(len(ex), len(ma))
rep["audio_len_s"] = dict(export=len(ex) / SR, master=len(ma) / SR)
ex, ma = ex[:n], ma[:n]

a, b = int(1 * SR), int(13 * SR)
em, mm = ex[a:b].mean(1), ma[a:b].mean(1)
N = 1 << int(np.ceil(np.log2(2 * len(em))))
cc = np.fft.irfft(np.fft.rfft(em, N) * np.conj(np.fft.rfft(mm, N)), N)
lag = int(np.argmax(np.r_[cc[-2000:], cc[:2000]])) - 2000
k = lag % N
y0, y1, y2 = cc[(k - 1) % N], cc[k], cc[(k + 1) % N]
delay = lag + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
ma_al = frac_shift(ma, delay)
gain = float(np.sum(ex[a:b] * ma_al[a:b]) / np.sum(ma_al[a:b] ** 2))
music = ex - gain * ma_al
rep["align"] = dict(delay_samples=round(float(delay), 2), gain_db=round(db(gain), 3))

# envelope 100 ms of the music layer and the master
hop = SR // 10
env = [dict(t=round(i / SR, 1), music=round(db(rms(music[i:i + hop])), 1), master=round(db(rms(ma_al[i:i + hop])), 1))
       for i in range(0, n - hop, hop)]
json.dump(env, open(HERE / "envelope-post.json", "w"))

def mx(a_, b_):
    return round(db(np.abs(seg(music, a_, b_)).max()), 1)

def lv(a_, b_):
    return round(db(rms(seg(music, a_, b_))), 1)

R = {}
R["no_song_0_14.3"] = dict(rms=lv(1, 14.2), peak=mx(1, 14.2))
R["P1_14.3_23.4"] = dict(rms=lv(15, 23), swell_21_to_21_6=lv(21, 21.6))
R["gap_23.6_30"] = dict(rms=lv(23.6, 29.95), peak=mx(23.6, 29.95))
R["hit_30.0_30.6"] = lv(30.0, 30.3)
R["build_31.1_33.6"] = lv(31.1, 33.6)
R["peak_bar_34_37"] = lv(34, 37)
R["GC_chord_37.9_38.77"] = lv(37.9, 38.77)
R["join_38.3_39.3_windows_under_-40"] = int(sum(db(rms(music[i:i + 480])) < -40 for i in range(int(38.3 * SR), int(39.3 * SR), 480)))
R["repeat_on_face_39.0_40.3"] = lv(39.0, 40.3)
R["after_cut_40.3_41.0"] = lv(40.3, 41.0)
R["gone_41.9_47.9"] = dict(rms=lv(41.9, 47.9), peak=mx(41.9, 47.9))
R["kadhal_lead_47.9_48.6_peak"] = mx(47.9, 48.6)
R["kadhal_entry_48.4_51.4_per_s"] = [lv(48.4 + i, 49.4 + i) for i in range(3)]
R["kadhal_bed_53.9_60.9"] = lv(53.9, 60.9)
R["kadhal_lift_62.9_64.9"] = lv(62.9, 64.9)
R["kadhal_rise_db"] = round(R["kadhal_lift_62.9_64.9"] - R["kadhal_bed_53.9_60.9"], 1)
R["kadhal_out_67.0_68.233"] = [lv(67.0 + 0.2 * i, 67.2 + 0.2 * i) for i in range(6)]
R["after_s2s3_centre_to_duet"] = dict(rms=lv(S3C + 0.05, DUET_IN), peak=mx(S3C + 0.05, DUET_IN))
# onset of the repeat strike: biggest rise of 10 ms energy in 38.6 to 39.0
e10 = np.array([rms(music[i:i + 480]) for i in range(int(38.6 * SR), int(39.0 * SR), 480)])
R["repeat_strike_s"] = round(38.6 + int(np.argmax(np.diff(20 * np.log10(e10 + 1e-9)))) * 0.01 + 0.01, 2)
rep["music_layer_dbfs"] = R

# cry margins (phone band): song over cry, at the cry windows of AUDIO-QA / CHECK v2
cry = {}
for name, (a_, b_) in {"catch1": (30.45, 30.75), "exhale": (31.3, 31.6), "catch2": (33.6, 34.05)}.items():
    s_ = rms(band(seg(music, a_, b_)))
    c_ = rms(band(seg(gain * ma_al, a_, b_)))
    cry[name] = round(db(s_) - db(c_), 1)
rep["cry_song_over_cry_db"] = cry

# voices: no song under any line (margins master speech over music layer)
lines = {"girl": (0.4, 14.2), "mummy": (PLAN["reel_starts"]["s2"] + 5.8, PLAN["reel_starts"]["s2"] + 7.6)}
rep["voice_over_music_db"] = {k: round(lv(*v) * -1 + db(rms(seg(ma_al, *v))), 1) for k, v in lines.items()}

# null test after Scene 2: export vs master from the dissolve centre to the end (whole and per 10 s)
a_, b_ = S3C + 0.05, n / SR - 0.1
res = seg(music, a_, b_)
ref = seg(gain * ma_al, a_, b_)
rep["null_after_s2"] = dict(span=[round(a_, 2), round(b_, 2)], residual_vs_master_db=round(db(rms(res)) - db(rms(ref)), 1),
                            residual_rms_dbfs=round(db(rms(res)), 1), residual_peak_dbfs=round(db(np.abs(res).max()), 1),
                            per_10s=[round(db(rms(seg(music, t, t + 10))) - db(rms(seg(gain * ma_al, t, t + 10))), 1)
                                     for t in np.arange(a_, b_ - 10, 10)])
rep["null_before_songs_1_14"] = round(db(rms(seg(music, 1, 14))) - db(rms(seg(gain * ma_al, 1, 14))), 1)

# clicks at every clip edge: max 2nd difference within 10 ms of the edge vs the local 99.5th percentile (0.5 s around)
d2 = np.abs(np.diff(ex.mean(1), 2))
clicks = []
for e in sorted({round(t, 3) for el in EDGES for t in (el["start"], el["end"])}):
    c = int(e * SR)
    if c + SR // 4 >= len(d2):
        continue
    loc = d2[c - SR // 4:c + SR // 4]
    w = d2[c - 480:c + 480]
    clicks.append(dict(t=e, ratio=round(float(w.max() / (np.percentile(loc, 99.5) + 1e-12)), 2)))
rep["clicks"] = clicks
rep["clicks_max_ratio"] = max(c["ratio"] for c in clicks)
rep["loudness_export"] = lufs(EXPORT)
rep["loudness_master"] = lufs(MASTER)

# picture: frame diff export vs master at sampled frames (incl. around the cut and the end)
def grab(p, i):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=eq(n\\,{i})", "-vsync", "0", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-s", "270x480", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).astype(np.float32)
fr = [0, 600, 1207, 1208, 1209, 1210, 2047, 3000, 4000, PLAN["total_frames"] - 1]
pic = {}
for i in fr:
    x, y = grab(EXPORT, i), grab(MASTER, i)
    pic[i] = round(float(np.abs(x - y).mean()), 2) if len(x) == len(y) and len(x) else None
rep["picture_meanabs_vs_master"] = pic
rep["picture_cut_steps"] = {f"{i}>{i+1}": round(float(np.abs(grab(EXPORT, i + 1) - grab(EXPORT, i)).mean()), 2) for i in (1207, 1208, 1209)}

json.dump(rep, open(HERE / "check-post.json", "w"), indent=1)
mo = HERE / "_music.wav"
import soundfile as sf
sf.write(mo, music.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mo), "-q:a", "2", str(HERE / "music-only-post.mp3")], check=True)
mo.unlink()
for src, name in ((MASTER, "master-30fps.mp3"), (EXPORT, "export.mp3")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-q:a", "2", str(HERE / name)], check=True)
print(json.dumps({k: v for k, v in rep.items() if not k.startswith("probe") and k != "clicks"}, indent=1))
