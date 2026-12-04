"""Per-beat voice measures (Praat via parselmouth). Usage: <py> measure.py <wav> ... -> JSON lines on stdout.

f0 median and p10..p90 spread (st); voiced share of active frames (whisper check: a whispered word has no pitch);
longest unvoiced run inside the active span (s); HNR (dB, lower = breathier/rougher, older); local jitter (%) and
shimmer (%) (age markers: older voices higher); F1..F3 medians over voiced frames; LUFS (ffmpeg ebur128); dyn = frame
loudness p95 - p30 of active frames (stress, the reel-script rule); edge_in / edge_out = RMS dBFS of the first and
last 30 ms (a clean cut sits far under the speech); syl_rate = voiced-onset count per active second (rough pace).
"""
import json, re, subprocess, sys
import numpy as np
import parselmouth
from parselmouth.praat import call


def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True,
                       text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    return float(m[-1]) if m else None


for p in sys.argv[1:]:
    snd = parselmouth.Sound(p)
    y = snd.values[0]
    sr = snd.sampling_frequency
    hop = int(0.01 * sr)
    n = len(y) // hop
    fr = y[: n * hop].reshape(n, hop)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    act = db > db.max() - 30
    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f0 = pitch.selected_array["frequency"]
    t = pitch.xs()
    idx = np.clip((t * 100).astype(int), 0, n - 1)
    voiced = f0 > 0
    actp = act[idx]
    v = f0[voiced & actp]
    ai = np.where(act)[0]
    a0, a1 = (ai[0], ai[-1]) if len(ai) else (0, n - 1)
    # longest unvoiced run within the active span (pitch frames)
    inside = (idx >= a0) & (idx <= a1)
    run = best = 0
    for vv, ii, aa in zip(voiced, inside, actp):
        if ii and aa and not vv:
            run += 1
            best = max(best, run)
        else:
            run = 0
    hnr = call(snd.to_harmonicity_cc(0.01, 75, 0.1, 1.0), "Get mean", 0, 0)
    pp = call(snd, "To PointProcess (periodic, cc)", 75, 600)
    jit = call(pp, "Get jitter (local)", 0, 0, 0.0001, 0.02, 1.3) * 100
    shim = call([snd, pp], "Get shimmer (local)", 0, 0, 0.0001, 0.02, 1.3, 1.6) * 100
    fm = snd.to_formant_burg(0.01, 5, 5500 if (len(v) and np.median(v) > 165) else 5000, 0.025, 50)
    F = {k: [] for k in (1, 2, 3)}
    for tt, ff in zip(t, f0):
        if ff > 0:
            for k in (1, 2, 3):
                x = fm.get_value_at_time(k, tt)
                if x == x:
                    F[k].append(x)
    onsets = int(np.sum(np.diff(voiced.astype(int)) == 1))
    actsec = act.sum() / 100
    adb = db[act]
    r = {"file": "/".join(p.split("/")[-2:]), "dur": round(len(y) / sr, 2),
         "f0": round(float(np.median(v))) if len(v) else 0,
         "spread": round(float(12 * np.log2(np.percentile(v, 90) / np.percentile(v, 10))), 1) if len(v) > 5 else 0,
         "voiced": round(float(voiced[actp].mean()), 2) if actp.any() else 0,
         "unvoiced_run": round(best / 100, 2), "hnr": round(hnr, 1), "jitter": round(jit, 2), "shimmer": round(shim, 1),
         "F1": round(float(np.median(F[1]))) if F[1] else 0, "F2": round(float(np.median(F[2]))) if F[2] else 0,
         "F3": round(float(np.median(F[3]))) if F[3] else 0,
         "lufs": lufs(p), "dyn": round(float(np.percentile(adb, 95) - np.percentile(adb, 30)), 1) if len(adb) else 0,
         "edge_in": round(float(20 * np.log10(np.sqrt((y[: int(0.03 * sr)] ** 2).mean()) + 1e-9)), 1),
         "edge_out": round(float(20 * np.log10(np.sqrt((y[-int(0.03 * sr):] ** 2).mean()) + 1e-9)), 1),
         "peak_db": round(float(db.max()), 1), "syl_rate": round(onsets / actsec, 1) if actsec else 0}
    print(json.dumps(r))
