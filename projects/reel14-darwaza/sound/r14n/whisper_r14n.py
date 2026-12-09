"""r14n: Whisper (large-v3-turbo, hi) on every line of the reel, r14m vs r14n (none lost but the one cut on purpose).
Lines = the r14m voice stem (stems-r14m-voice.wav) with her "Rakhti hoon, Beta..." (r14m frames [2693, 2875), cut by n9,
Sourabh's approval) zeroed, segmented (50 ms over -40 dBFS, gaps under 0.7 s merged), plus the lane boy's line in the
scene stem (r14m 56.93-60.41). r14n time = r14m time minus the audio cuts before it (r14m s: [51.5667, 53.1667),
[91.0667, 95.8333), [102.1, 102.8)). Each window (+0.25 s each side, never across a cut) is cut from the decoded AAC of
both MP4s, transcribed mono, compared (difflib ratio).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14n/whisper_r14n.py"""
import difflib, json, subprocess
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
SR = 48000
CUTS = [(1547 / 30, 1595 / 30), (2732 / 30, 2875 / 30), (3063 / 30, 3084 / 30)]
v = sf.read("sound/r14m/stems-r14m-voice.wav", always_2d=True)[0].mean(1)
v[int(2693 / 30 * SR):int(2875 / 30 * SR)] = 0
h = 2400; n = len(v) // h
lv = 20 * np.log10(np.sqrt(np.mean(v[:n * h].reshape(n, h) ** 2, 1)) + 1e-12)
segs = []
for k in np.nonzero(lv > -40)[0]:
    a, b = k * h / SR, (k + 1) * h / SR
    if segs and a - segs[-1][1] < 0.7: segs[-1][1] = b
    else: segs.append([a, b])
segs = [s for s in segs if s[1] - s[0] >= 0.15]
segs.append([56.934, 60.41]); segs.sort()
def nt(x):
    for a, b in CUTS:
        if a <= x < b: return None
    return x - sum(b - a for a, b in CUTS if b <= x)
def pads(a, b):
    pre = min([.25] + [a - cb for ca, cb in CUTS if cb <= a < cb + .25] + [a - 56.9333 if 56.9333 <= a < 57.2 else .25])
    post = min([.25] + [ca - b for ca, cb in CUTS if b <= ca < b + .25])
    return max(pre, 0), max(post, 0)
def dec(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-map", "0:a", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
def asr(x):
    return mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32), path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                                  language="hi", temperature=0.0, condition_on_previous_text=False)["text"].strip()
Mv, Nv = dec("video/r14m/darwaza-r14m.mp4"), dec("video/r14n/darwaza-r14n.mp4")
rows = []
for a, b in segs:
    na, nb = nt(a), nt(b)
    if na is None or nb is None:
        rows.append(dict(r14m=[round(a, 2), round(b, 2)], lost=True)); continue
    p0, p1 = pads(a, b)
    tm = asr(Mv[int((a - p0) * SR):int((b + p1) * SR)])
    tn = asr(Nv[int((na - p0) * SR):int((nb + p1) * SR)])
    sim = difflib.SequenceMatcher(None, tm, tn).ratio() if (tm or tn) else 1.0
    rows.append(dict(r14m=[round(a, 2), round(b, 2)], r14n=[round(na, 2), round(nb, 2)], text_r14m=tm, text_r14n=tn, sim=round(sim, 3)))
ok = [r for r in rows if not r.get("lost")]
json.dump(dict(removed_on_purpose="her 'Rakhti hoon, Beta...' r14m 89.77-93.65 (n9, approved)", n_lines=len(rows),
               n_lost=sum(1 for r in rows if r.get("lost")), min_sim=min(r["sim"] for r in ok),
               n_below_0_9=sum(r["sim"] < 0.9 for r in ok), rows=rows), open("sound/r14n/whisper-r14n.json", "w"), ensure_ascii=False, indent=1)
for r in rows:
    print(r["r14m"], r.get("r14n"), r.get("sim"), "LOST" if r.get("lost") else "")
