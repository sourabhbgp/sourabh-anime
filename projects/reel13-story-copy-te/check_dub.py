#!/usr/bin/env python3
"""Job A step 6: checks on audio/dub-te-<v>.wav. Writes audio/check-<v>.json."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
ME = Path(__file__).resolve().parent; SR = 48000; VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
rd = lambda p: sf.read(p, always_2d=True)[0]
D = rd(ME / f"audio/dub-te-{VER}.wav"); B = rd(ME / "bed/bed-full.wav"); K = rd(ME / "audio/kept-voice.wav"); TE = rd(ME / "audio/te-voice.wav")
J = json.load(open(ME / "lines.json")); R = {r["id"]: r for r in json.load(open(ME / f"audio/dub-te-{VER}.json"))["lines"]}
CUTS = [1.7, 5.53, 11.77, 15.47, 19.93, 22.83, 28, 29, 31.2, 33.93, 36.2, 44.27, 48.53, 55.5, 59.2, 62.25, 68.6, 72.75, 74.55, 78, 81, 89.2, 91.3, 96.37, 102.43, 104.77, 107.47, 111.5, 123.57, 125.7]
out = dict(samples=[len(D), len(B)])
h = 480; n = len(D) // h; e = lambda x: 20 * np.log10(np.sqrt(np.mean(x[:n * h].reshape(n, h * 2) ** 2, 1)) + 1e-9)
d = e(D - B); ok = np.zeros(n, bool)
for r in R.values(): ok[int((r["start"] - .12) * 100):int((r["end"] + .9) * 100)] = True
kk = e(K); ok |= np.convolve(kk > -70, np.ones(21), "same") > 0
out["worst difference from the bed outside Telugu lines and kept sounds (dB)"] = round(float(d[~ok].max()), 1)
out["frames over -50 dB there (s)"] = [round(k / 100, 2) for k in np.nonzero(~ok & (d > -50))[0]][:30]
out["kept Hindi sounds (s)"] = [[round(a / 100, 2), round(b / 100, 2)] for a, b in (lambda i: [(g[0], g[-1]) for g in np.split(i, np.where(np.diff(i) > 10)[0] + 1)])(np.nonzero(kk > -55)[0])]
for l in J["lines"]:
    r = R[l["id"]]; new = [c for c in CUTS if any(a + .06 < c < b - .06 for a, b in r["spans"]) and not l["start"] + .05 < c < l["end"] - .05]
    if new: out.setdefault("cut crossed that the Hindi did not cross", []).append([l["id"], new])
    if r["end"] > r["room_end"]: out.setdefault("over its room", []).append(l["id"])
    i0, i1 = int(r["start"] * SR), int(r["end"] * SR); t = np.abs(TE.mean(1)); pk = t[i0:i1].max()
    out.setdefault("level just before / after the words vs the line peak (dB): a clipped word would be loud here", {})[l["id"]] = [round(float(20 * np.log10(t[i0 - 1440:i0 - 480].max() / pk + 1e-6))), round(float(20 * np.log10(t[i1 + 1440:i1 + 4800].max() / pk + 1e-6)))]
def w(x, **k): return mlx_whisper.transcribe(resample_poly(np.pad(x.mean(1), 24000), 1, 3).astype(np.float32), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", temperature=0.0, condition_on_previous_text=False, **k)["text"].strip()[:100]
rows = []
for l in J["lines"]:
    r = R[l["id"]]; a, b = int(max(0, r["start"] - .15) * SR), int((r["end"] + .3) * SR)
    rows.append(dict(id=l["id"], script=l["te"], dub_te=w(D[a:b], language="te"), voice_te=w(TE[a:b], language="te"), voice_en=w(TE[a:b], language="te", task="translate"), dub_hi=w(D[a:b], language="hi"))); print(rows[-1], flush=True)
for nm, a, b in [("S1", 1.5, 18), ("S2", 30.5, 39), ("S3", 59, 77), ("S4", 81, 103), ("S6", 112.5, 124)]:
    print(nm, w(D[int(a * SR):int(b * SR)], language="te"), "| auto:", mlx_whisper.transcribe(resample_poly(D[int(a * SR):int(b * SR)].mean(1), 1, 3).astype(np.float32), path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["language"], flush=True)
out["lines"] = rows; json.dump(out, open(ME / f"audio/check-{VER}.json", "w"), ensure_ascii=False, indent=1); print({k: v for k, v in out.items() if k != "lines"})
