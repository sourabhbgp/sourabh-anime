"""r14m: Whisper (large-v3-turbo, hi) on every line of the reel, r14l vs r14m (none lost).
Lines = the r14l voice stem (stems-r14k-voice.wav) segmented (50 ms over -40 dBFS, gaps under 0.7 s merged) plus the
lane boy's line in the scene stem (r14l 57.33-60.81). r14m time = r14l time, minus 0.4 s after the s6 cut (57.333).
Each window (+0.25 s each side) is cut from the decoded AAC of both MP4s, transcribed mono, compared (difflib ratio).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14m/whisper_r14m.py"""
import difflib, json, subprocess
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
SR = 48000
v = sf.read("sound/r14/stems-r14k-voice.wav", always_2d=True)[0].mean(1)
h = 2400; n = len(v) // h
lv = 20 * np.log10(np.sqrt(np.mean(v[:n * h].reshape(n, h) ** 2, 1)) + 1e-12)
segs = []
for k in np.nonzero(lv > -40)[0]:
    a, b = k * h / SR, (k + 1) * h / SR
    if segs and a - segs[-1][1] < 0.7: segs[-1][1] = b
    else: segs.append([a, b])
segs = [s for s in segs if s[1] - s[0] >= 0.15]
segs.append([57.334, 60.81]); segs.sort()
def nt(t): return t if t < 56.9333 else (t - 0.4 if t >= 57.3333 else None)
def post(b): return 56.9333 - b if b < 56.9333 < b + .25 else .25   # pad never crosses the s6 cut
def dec(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-map", "0:a", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
def asr(x):
    return mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32), path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                                  language="hi", temperature=0.0, condition_on_previous_text=False)["text"].strip()
L, M = dec("video/r14/darwaza-r14l.mp4"), dec("video/r14m/darwaza-r14m.mp4")
rows = []
for a, b in segs:
    na, nb = nt(a), nt(b)
    if na is None or nb is None:
        rows.append(dict(r14l=[round(a, 2), round(b, 2)], lost=True)); continue
    pb = post(b)
    tl = asr(L[max(0, int((a - .25) * SR)):int((b + pb) * SR)])
    tm = asr(M[max(0, int((na - .25) * SR)):int((nb + pb) * SR)])
    sim = difflib.SequenceMatcher(None, tl, tm).ratio() if (tl or tm) else 1.0
    rows.append(dict(r14l=[round(a, 2), round(b, 2)], r14m=[round(na, 2), round(nb, 2)], text_r14l=tl, text_r14m=tm, sim=round(sim, 3)))
ok = [r for r in rows if not r.get("lost")]
json.dump(dict(n_lines=len(rows), n_lost=sum(1 for r in rows if r.get("lost")), min_sim=min(r["sim"] for r in ok),
               n_below_0_9=sum(r["sim"] < 0.9 for r in ok), rows=rows), open("sound/r14m/whisper-r14m.json", "w"), ensure_ascii=False, indent=1)
for r in rows:
    print(r["r14l"], r.get("r14m"), r.get("sim"), "LOST" if r.get("lost") else "", "len", len(r.get("text_r14l", "")), len(r.get("text_r14m", "")))
