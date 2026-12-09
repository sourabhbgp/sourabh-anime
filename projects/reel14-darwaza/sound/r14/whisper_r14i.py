"""r14i: Whisper (large-v3-turbo, hi) on every kept line of the opening (and the first lines after it) vs r14h.

Each line is cut (+0.25 s each side) from the decoded AAC of r14h at its r14h time and of r14i at its new time
(r14h time minus the frames removed before it), transcribed mono, compared (difflib ratio).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/whisper_r14i.py
"""
import difflib, json, subprocess
import numpy as np, mlx_whisper
from scipy.signal import resample_poly

SR, FPS = 48000, 30
KEEP = [(0, 500), (528, 553), (881, 1235), (1276, 1306), (1327, 1496), (1557, 10 ** 9)]
LINES = [("hook cry", 0.16, 1.09), ("hook cry 2", 2.03, 3.20), ("Ghanti tod doge kya? Ungli hatao!", 7.19, 9.93),
         ("his laugh", 10.62, 12.29), ("Aaoge toh ghanti aaram se bajana! Bilkul nahi! ... hataunga!", 29.37, 36.69),
         ("Mummy! Pahunch gaya!", 44.83, 46.44), ("Aur haan, khaana bhi kha liya!", 47.45, 49.77),
         ("scene 5 first line", 54.05, 56.83), ("scene 5 second line", 57.05, 61.15)]


def new_t(t):
    f = t * FPS; n = 0
    for a, b in KEEP:
        if a <= f < b:
            return (n + f - a) / FPS
        n += b - a
    raise ValueError(t)


def dec(mp4):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-map", "0:a", "-ac", "1", "-ar", str(SR), "-f", "f32le",
                          "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def asr(x):
    r = mlx_whisper.transcribe(resample_poly(x, 1, 3).astype(np.float32),
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", temperature=0.0,
                               condition_on_previous_text=False)
    return r["text"].strip()


Hh, Ii = dec("video/r14/darwaza-r14h.mp4"), dec("video/r14/darwaza-r14i.mp4")
rows = []
for name, a, b in LINES:
    na, nb = new_t(a), new_t(b)
    assert abs((nb - na) - (b - a)) < 1e-6, f"{name}: a cut runs through the line"
    th = asr(Hh[int((a - 0.25) * SR):int((b + 0.25) * SR)])
    ti = asr(Ii[int((na - 0.25) * SR):int((nb + 0.25) * SR)])
    sim = difflib.SequenceMatcher(None, th, ti).ratio() if (th or ti) else 1.0
    rows.append(dict(line=name, r14h=[a, b], r14i=[round(na, 3), round(nb, 3)], text_r14h=th, text_r14i=ti,
                     sim=round(sim, 3)))
json.dump(dict(n_lines=len(rows), min_sim=min(r["sim"] for r in rows), rows=rows),
          open("sound/r14/whisper-r14i.json", "w"), ensure_ascii=False, indent=1)
for r in rows:
    print(f"{r['sim']:.3f}  r14h {r['r14h'][0]:6.2f}  r14i {r['r14i'][0]:6.2f}  {r['line']}")
