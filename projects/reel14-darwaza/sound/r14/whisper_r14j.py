"""r14j: Whisper (large-v3-turbo, hi) on every line from scene 5 to the end, r14i vs r14j.

Lines: whisper-r14h.json's rows from scene 5 on (r14i = r14h - 479 frames), plus the lane boy's "Aa rahi hai! Bhaag,
bhaag!" (in the scene stem, r14i 58.67-60.81). Each is cut (+0.25 s each side) from the decoded AAC of r14i at its r14i
time and of r14j at its new time, transcribed mono, compared (difflib ratio). Lines inside a cut range are listed as
gone (the brief's: the hook echo's "aa rahi hoon" and cry, scene 7's "Abhi toh daanta bhi nahi... ungli kyun hata li?").
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/whisper_r14j.py
"""
import difflib, json, subprocess
import numpy as np, mlx_whisper
from scipy.signal import resample_poly

SR, FPS = 48000, 30
KEEP = [(0, 1575), (1592, 1652), (1749, 1947), (2060, 2153), (2255, 2538), (2553, 3146), (3197, 3272), (3287, 4093),
        (4105, 10 ** 9)]
SHIFT_H = 479 / FPS


def new_t(t):
    f = t * FPS; n = 0
    for a, b in KEEP:
        if a <= f < b:
            return (n + f - a) / FPS
        n += b - a
    return None


def dec(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-map", "0:a", "-ac", "1", "-ar", str(SR), "-f", "f32le",
                          "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def asr(x):
    r = mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32),
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", temperature=0.0,
                               condition_on_previous_text=False)
    return r["text"].strip()


rows_h = json.load(open("sound/r14/whisper-r14h.json"))["rows"]
lines = [(r["r14h"][0] - SHIFT_H, r["r14h"][1] - SHIFT_H) for r in rows_h if r["r14h"][0] >= 52.7]
lines.append((58.67, 60.81))
lines.sort()
Ii, Jj = dec("video/r14/darwaza-r14i.mp4"), dec("video/r14/darwaza-r14j.mp4")
rows, gone = [], []
for a, b in lines:
    na, nb = new_t(a), new_t(b)
    ti = asr(Ii[int((a - 0.25) * SR):int((b + 0.25) * SR)])
    if na is None or nb is None or abs((nb - na) - (b - a)) > 1e-6:
        gone.append(dict(r14i=[round(a, 2), round(b, 2)], text_r14i=ti)); continue
    tj = asr(Jj[int((na - 0.25) * SR):int((nb + 0.25) * SR)])
    sim = difflib.SequenceMatcher(None, ti, tj).ratio() if (ti or tj) else 1.0
    rows.append(dict(r14i=[round(a, 2), round(b, 2)], r14j=[round(na, 3), round(nb, 3)], text_r14i=ti, text_r14j=tj,
                     sim=round(sim, 3)))
json.dump(dict(n_lines=len(rows), min_sim=min(r["sim"] for r in rows), n_below_0_9=sum(r["sim"] < 0.9 for r in rows),
               rows=rows, gone=gone), open("sound/r14/whisper-r14j.json", "w"), ensure_ascii=False, indent=1)
for r in rows:
    print(f"{r['sim']:.3f}  r14i {r['r14i'][0]:6.2f}  r14j {r['r14j'][0]:6.2f}")
print("gone:", [g["r14i"] for g in gone])
