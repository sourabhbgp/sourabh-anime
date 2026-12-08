"""r14 v4 scene 9 line, TIRED and distracted, not nice, not rude (his note 2026-12-09 00:05 on v3). Same gate as v3.
Every take AS IS (tempo 1.00, no edit, no pause cut): speech length, and the one-tone gate part 1 ("Mummy, office mein
hoon") vs part 2 ("kaisi ho?"): median f0 within ~10 % (part 2 measured on "kaisi" only, the question's final rise on
"ho" excluded; also reported with it), loudness of voiced frames within 2 dB. The split is the API's character
alignment (the comma after "hoon" / the "k" of "kaisi") snapped to the lowest-energy 5 ms frame between them.
Writes cand-v4/<take>.wav (trimmed 60 ms before the onset, 15 ms fade in) and cands-v4.json.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/s9-line/cands_v4.py"""
import glob, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, "sound/r13")
from r13lib import phrases, rd
from f0_lines import f0_stats

SR = 48000; D = Path("sound/r14/s9-line"); SLOT = round(96.58 - 94.27, 2)
(D / "cand-v4").mkdir(exist_ok=True)
def speech(x):
    ph = phrases(x, rel=-45, gap=0.05); return ph[0][0], ph[-1][1]
def act_db(x, h=480):
    e = np.array([np.mean(x[i:i + h] ** 2) for i in range(0, len(x) - h, h)]) + 1e-12
    e = e[10 * np.log10(e) > 10 * np.log10(e.max()) - 30]          # voiced/active frames only
    return 10 * np.log10(e.mean())
def mp3(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32).astype(float)

out = {}
for f in sorted(glob.glob("voice/beats/r14v4-s09*/09-beta-office.wav")):
    take = f.split("/")[2]; x = rd(f)
    tk = json.load(open(f"voice/takes/{take}.json")); al = tk["alignment"]
    chars = "".join(al["characters"]); t0 = al["character_start_times_seconds"]
    i_k = chars.lower().index("kaisi"); i_n = chars.lower().index("hoon") + 3; i_h = chars.lower().rindex(" ho") + 1
    # where the beat sits inside the take (split.py trims): cross-correlate the beat's first 0.6 s
    T = mp3(f"voice/takes/{take}.mp3"); a = x[:int(0.6 * SR)]
    c = np.correlate(T[:int(3 * SR)], a, "valid"); off = int(np.argmax(c)) / SR
    s0, s1 = speech(x)
    z = x[max(0, int((s0 - 0.06) * SR)):].copy(); k = int(0.015 * SR); z[:k] *= np.linspace(0, 1, k)
    sh = off + max(0, s0 - 0.06)                       # take time of z[0]
    sf.write(D / f"cand-v4/{take}.wav", z.astype(np.float32), SR, subtype="FLOAT")
    a0, a1 = speech(z)
    lo, hi = t0[i_n] - sh, t0[i_k] - sh + 0.08           # search the boundary between "hoo(n)" and "k(aisi)"
    h = int(0.005 * SR); fr = [(np.mean(z[i:i + h] ** 2), i / SR) for i in range(int(lo * SR), int(hi * SR), h)]
    b = min(fr)[1]
    th = t0[i_h] - sh - 0.03                             # onset of "ho?" (approx.)
    P1, P2, K = z[int(a0 * SR):int(b * SR)], z[int(b * SR):int(a1 * SR)], z[int(b * SR):int(th * SR)]
    f1, f2, fk = f0_stats(P1, SR), f0_stats(P2, SR), f0_stats(K, SR)
    m = dict(take=take, tag=tk["inputs"][0]["text"].split("]")[0] + "]", tempo=1.0, len_s=round(a1 - a0, 2),
             fits=bool(a1 - a0 <= SLOT), slot_s=SLOT, split_s=round(b, 2), len_p1_s=round(b - a0, 2),
             len_p2_s=round(a1 - b, 2), f0_all=f0_stats(z[int(a0 * SR):int(a1 * SR)], SR),
             f0_p1=f1, f0_kaisi=fk, f0_p2_with_rise=f2,
             f0_diff_pct=round(100 * (fk[1] / f1[1] - 1), 1), f0_diff_with_rise_pct=round(100 * (f2[1] / f1[1] - 1), 1),
             db_p1=round(act_db(P1), 1), db_p2=round(act_db(P2), 1), db_diff=round(act_db(P2) - act_db(P1), 1),
             tail_after_last_s=round(len(z) / SR - a1, 2))
    fh = f0_stats(z[int(th * SR):int(a1 * SR)], SR)
    m["f0_ho"] = fh; m["ho_rise_pct"] = round(100 * (fh[1] / fk[1] - 1), 1)
    m["fit_tempo"] = round(max(1.0, m["len_s"] / SLOT), 3); m["fits_103"] = bool(m["len_s"] / SLOT <= 1.03)
    m["gate"] = bool(abs(m["f0_diff_pct"]) <= 10 and abs(m["db_diff"]) <= 2)
    out[take] = m; print(json.dumps(m))
json.dump(out, open(D / "cands-v4.json", "w"), indent=1)
