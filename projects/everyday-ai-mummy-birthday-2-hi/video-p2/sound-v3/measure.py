# Numbers for NOTES.md: v2 vs v3. Run by join_full_v3.sh (args: X LIM), from the P2 root, .venv-voice python.
# Writes out/join-tmp-v3/measure.json and prints a readable summary.
import sys, os, json, subprocess, re, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
X3, LIM3 = float(sys.argv[1]), float(sys.argv[2]); G1 = float(os.environ.get("G1", "14.9"))
T2, T3 = "out/join-tmp-v2/", os.environ.get("JT", "out/join-tmp-v3") + "/"; OUTB = os.environ.get("OUT", "out/p2-full-v3"); J = json.load(open(T3 + "lines.json")); OFF = J["offsets"]
R = {}

def ebu(f):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = o[o.rfind("Summary:"):]; g = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", s).group(1))
    return dict(I=g("I"), LRA=g("LRA"), TP=g("Peak"))
R["loudness"] = {"v2 mp4": ebu("out/p2-full-v2.mp4"), "v3 wav": ebu(T3 + "mix.wav"), "v3 mp4": ebu(OUTB + ".mp4")}

# ---- bus limiter: pre-limiter vs output (v2 rebuilt with its X 1.5 and ceiling -2.3)
def lim_stats(pre, out, ceil_db, lag=0):
    out = out[lag:]; n = min(len(pre), len(out)); pre, out = pre[:n], out[:n]; res = {"prelimiter_peak_dBFS": round(dbfs(np.abs(pre).max()), 2)}
    res["excess_over_ceiling_dB"] = round(res["prelimiter_peak_dBFS"] - ceil_db, 2)
    for w in (0.01, 0.05):
        h = int(w * SR); m = n // h
        pi = np.abs(pre[:m * h]).max(axis=1).reshape(m, h).max(axis=1); po = np.abs(out[:m * h]).max(axis=1).reshape(m, h).max(axis=1)
        gr = 20 * np.log10(np.maximum(pi, 1e-9) / np.maximum(po, 1e-9)); gr[pi < 10 ** (ceil_db / 20)] = 0
        res[f"{int(w * 1000)}ms_windows"] = {"GR>1": int((gr > 1).sum()), "GR>3": int((gr > 3).sum()), "GR>6": int((gr > 6).sum()),
                                            "max_dB": round(float(gr.max()), 1), "max_at_s": round(float(gr.argmax() * w), 2)}
        if w == 0.01: grs = gr
    return res, grs
pre2 = rd(T2 + "pre.wav") * 10 ** (G1 / 20) + rd(T2 + "music.wav"); pre2 *= 10 ** (1.5 / 20)
out2 = rd(T2 + "mix.wav"); R["limiter v2 BASELINE (old p2-full-v2 mix, not this build)"], gr2 = lim_stats(pre2, out2, -2.3, lag=96)   # v2 output ran 96 samples (its 2 ms lookahead) late
pre3 = rd(T3 + "prelim.wav"); out3 = rd(T3 + "mix.wav"); R["limiter v3 (THIS build)"], gr3 = lim_stats(pre3, out3, LIM3)
top = np.argsort(gr3)[::-1][:5]; R["limiter v3 (THIS build)"]["top_windows_s"] = [(round(i * 0.01, 2), round(float(gr3[i]), 1)) for i in top]

# ---- dialogue: per line, final scale = stem LUFS + G1 (+X common to both: left out so v2/v3 compare)
lines = J["lines"]; groups = {}
for l in lines:
    i0, i1 = int((OFF[l["si"]] + l["t0"]) * 100), int((OFF[l["si"]] + l["t1"]) * 100)
    l["bus_gr_v2"] = round(float(gr2[i0:i1].max()), 1) if len(gr2[i0:i1]) else None; l["bus_gr_v3"] = round(float(gr3[i0:i1].max()), 1) if len(gr3[i0:i1]) else None   # (the v2 baseline can be shorter than this build)
    if l["lufs_v2"] is not None and l["t1"] - l["t0"] >= 0.3 and not l["persp"].endswith("noride") and l["persp"] != "keep":
        groups.setdefault(l["group"], []).append(l)
for g in list(groups):     # spread is over spoken phrases: drop breaths / tails more than 8 LU under the group (as the ride does)
    med = np.median([x["lufs_v2"] for x in groups[g]]); groups[g] = [x for x in groups[g] if x["lufs_v2"] > med - 8]
R["dialogue_spread_LU"] = {g: {"n": len(v), "v2 max-min": round(max(x["lufs_v2"] for x in v) - min(x["lufs_v2"] for x in v), 1),
                              "v3 max-min": round(max(x["lufs_v3"] for x in v) - min(x["lufs_v3"] for x in v), 1),
                              "v2 sd": round(float(np.std([x["lufs_v2"] for x in v])), 2), "v3 sd": round(float(np.std([x["lufs_v3"] for x in v])), 2)}
                          for g, v in groups.items()}
allv = [x for v in groups.values() for x in v if x["group"] not in ("mummy_call",)]
R["dialogue_all_lines_sd_LU"] = {"v2": round(float(np.std([x["lufs_v2"] for x in allv])), 2), "v3": round(float(np.std([x["lufs_v3"] for x in allv])), 2)}

# ---- music joins: RMS 1 s each side and the largest 50 ms-to-50 ms step within 0.25 s of the cut
def env(x, h=int(0.05 * SR)):
    m = len(x) // h; return 20 * np.log10(np.sqrt((x[:m * h] ** 2).mean(axis=1).reshape(m, h).mean(axis=1)) + 1e-9)
mv2, mv3 = rd(T3 + "music-v2.wav"), rd(T3 + "music.wav")
e2, e3 = env(mv2), env(mv3); R["music_joins"] = []
for k, t in enumerate(OFF[1:-1]):
    i = int(t / 0.05); row = {"join": f"S{k + 1}/S{k + 2}", "t": round(t, 2)}
    for nm, e in (("v2", e2), ("v3", e3)):
        b, a = np.maximum(e[i - 20:i], -80).mean(), np.maximum(e[i:i + 20], -80).mean()
        st = np.abs(np.diff(np.maximum(e[i - 5:i + 5], -80))).max()
        row[nm] = f"{b:.1f} -> {a:.1f} dB, max step {st:.1f}"
    R["music_joins"].append(row)
def steps(e, thr=20):          # any 0.2 s change over 20 dB that ends or starts in silence (a hard in/out)
    out = []
    for i in range(4, len(e) - 4):
        a, b = max(e[i - 4], -80), max(e[i + 4], -80)
        if abs(b - a) > thr and min(a, b) < -70 and (not out or i * 0.05 - out[-1][0] > 0.5): out.append((round(i * 0.05, 2), round(a, 1), round(b, 1)))
    return out
R["music_hard_in_out"] = {"v2": steps(e2), "v3": steps(e3)}
R["music_fixes"] = J["music_fix"]

# ---- room trial: room stem in final scale vs close speech
room = rd(T3 + "room.wav") * 10 ** (G1 / 20); vo = rd(T3 + "voice.wav") * 10 ** (G1 / 20)
close = float(np.median([l["lufs_v3"] for l in lines if l["persp"].startswith(("hall_close", "bedroom"))]))
R["room"] = {"close_speech_LUFS_preX": round(close, 1)}
for nm, spans in [("her room", [J["room"]["spans_reel_s"]["her room"]]), ("his room", J["room"]["spans_reel_s"]["his room"]), ("hall", J["room"]["spans_reel_s"]["hall"])]:
    seg = np.concatenate([room[int(a * SR):int(b * SR)] for a, b in spans]); lu = gated_lufs(seg)
    h = int(3 * SR); st = [lufs(seg[j:j + h]) for j in range(0, len(seg) - h, h // 2)]
    if not st: st = [lu]   # (2026-10-08) a span under 3 s (her room before the v14b clang, 1.60 s): its integrated level
    R["room"][nm] = {"integrated_LUFS": round(lu, 1), "under_close_speech_LU": round(close - lu, 1), "loudest_3s_LUFS": round(max(st), 1),
                     "loudest_3s_under_speech_LU": round(close - max(st), 1), "quietest_3s_LUFS": round(min(st), 1)}
R["room"]["hum_check_dB"] = J["room"]["hum_check_peak_over_third_octave_median_dB"]
R["room"]["vehicles_reel_s"] = J["room"]["vehicles_reel_s"]

# ---- phone check: mono fold, HP 500, LP 8 k, +4 dB at 6 k. Per line: voice vs everything else in that window.
def phone(x):
    m = 0.5 * (x[:, 0] + x[:, 1]); sos = np.vstack([butter(2, 500, "highpass", fs=SR, output="sos"), butter(2, 8000, "lowpass", fs=SR, output="sos")])
    m = sosfilt(sos, m); w0 = 2 * np.pi * 6000 / SR; A = 10 ** (4 / 40); al = np.sin(w0) / (2 * 1.5)   # RBJ peaking, Q 1.5
    b = [1 + al * A, -2 * np.cos(w0), 1 - al * A]; a = [1 + al / A, -2 * np.cos(w0), 1 - al / A]
    from scipy.signal import lfilter; return lfilter(b, a, m)[:, None]
g3 = 10 ** ((G1 + X3) / 20); x3 = 10 ** (X3 / 20)
v3p = phone(vo * x3); r3p = phone((rd(T3 + "foley.wav") * 10 ** (G1 / 20) + room) * x3 + mv3 * x3)
# v2 voice/rest: rebuild the v2 voice stem from the scene stems as join_full_v2.sh did
V = "video-p2"; Ls = [int(round((OFF[k + 1] - OFF[k]) * SR)) for k in range(9)]
vs = [f"{V}/s1v13/voice.wav", f"{V}/s2/voice-v7.wav", None, f"{V}/s4/voice.wav", f"{V}/s5/voice-v3.wav", f"{V}/s6/voice.wav", f"{V}/s7/voice-v7.wav", None, f"{V}/s9/voice.wav"]
v2v = np.concatenate([rd(f, Ls[k]) if f else np.zeros((Ls[k], 2)) for k, f in enumerate(vs)]) * 10 ** ((G1 + 1.5) / 20)
p2all = rd(T2 + "pre.wav") * 10 ** ((G1 + 1.5) / 20); n2 = min(len(p2all), len(v2v))
v2p = phone(v2v[:n2]); r2p = phone(p2all[:n2] - v2v[:n2] + rd(T2 + "music.wav")[:n2] * 10 ** (1.5 / 20))
ph = []
for l in lines:
    a, b = int((OFF[l["si"]] + l["t0"]) * SR), int((OFF[l["si"]] + l["t1"]) * SR)
    if b - a < int(0.25 * SR): continue
    s3 = lufs(v3p[a:b]) - lufs(r3p[a:b]); s2 = lufs(v2p[a:b]) - lufs(r2p[a:b])
    ph.append(dict(scene=l["scene"], group=l["group"], reel=l["reel"], v2_dB=round(s2, 1), v3_dB=round(s3, 1), phone_LUFS_v3=round(lufs(v3p[a:b]), 1)))
R["phone_lines"] = ph
R["phone_summary"] = {"v2 min voice-over-rest dB": min(p["v2_dB"] for p in ph), "v3 min voice-over-rest dB": min(p["v3_dB"] for p in ph),
                      "v3 lines under 10 dB": [(p["reel"], p["group"], p["v3_dB"]) for p in ph if p["v3_dB"] < 10],
                      "v3 median dB": float(np.median([p["v3_dB"] for p in ph])), "v2 median dB": float(np.median([p["v2_dB"] for p in ph]))}
R["mono_fold"] = {"music L/R correlation (negative = phase cancellation in mono)": round(float(np.corrcoef(mv3[:, 0], mv3[:, 1])[0, 1]), 3),
                  "music mono fold vs a centred source dB (-3 = uncorrelated wide recording, no cancellation)": round(float(lufs(0.5 * (mv3[:, :1] + mv3[:, 1:])) - lufs(mv3) + 3.01), 2)}
fm = rd(OUTB + "-mix.wav"); R["mono_fold"]["full mix mono minus stereo (dB, +3.01 corrected)"] = round(float(lufs(0.5 * (fm[:, :1] + fm[:, 1:])) - lufs(fm) + 3.01), 2)

# ---- durations
pr = lambda f, s: float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
R["durations"] = {"v3 video": pr(OUTB + ".mp4", "v:0"), "v3 audio": pr(OUTB + ".mp4", "a:0"), "v2 video": pr("out/p2-full-v2.mp4", "v:0"), "v2 audio": pr("out/p2-full-v2.mp4", "a:0"),
                  "v3 frames": int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", OUTB + ".mp4"], capture_output=True, text=True).stdout)}
R["lines"] = lines; R["X"] = X3; R["LIM"] = LIM3
json.dump(R, open(T3 + "measure.json", "w"), indent=1, default=float)
for k, v in R.items():
    if k not in ("lines", "phone_lines"): print(k, json.dumps(v, default=float))
