#!/usr/bin/env python3
"""Job 1 step 7: the checks on audio/dub-te-v1.wav. Writes audio/check-v1.json + a table."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
ME = Path(__file__).resolve().parent; SR = 48000; VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
rd = lambda p: sf.read(p, always_2d=True)[0]
D = rd(ME / f"audio/dub-te-{VER}.wav"); B = rd(ME / "bed/bed-full.wav"); K = rd(ME / "audio/kept-voice.wav"); TE = rd(ME / "audio/te-voice.wav"); HV = rd(ME.parent / "reel14-darwaza/sound/r14n/stems-r14n-voice.wav")
J = json.load(open(ME / "lines.json")); R = {r["id"]: r for r in json.load(open(ME / f"audio/dub-te-{VER}.json"))["lines"]}
CUTS = [float(x) for x in "0.567 1.033 1.267 1.567 3.167 6.167 9.7 10.6 11.2 13.2 17.5 20.2 21.833 23.567 29.3 30.3 32.9 37.933 41.033 45.467 50.7 51.567 52.9 53.333 53.867 54.133 55.333 57.9 58.867 61.933 65.033 67.633 68.633 70.067 72.067 74.467 78.6 83.567 84.567 86.033 88.533 89.467 90.467 91.967 94.933 95.733 98.633 102.1 107.3 108.333 109.733 110.533 112.0 116.933 118.133 121.533 126.567 128.967".split()]
db = lambda x: round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)), 1)
out = {}
# 1. what is in the dub beyond the bed, outside the Telugu lines and the kept wordless windows
d = D - B; h = 480; n = len(d) // h; e = 20 * np.log10(np.sqrt(np.mean(d[:n * h].reshape(n, h * 2) ** 2, 1)) + 1e-9)
ok = np.zeros(n, bool)
for r in R.values(): ok[int((r["start"] - .12) * 100):int((r["end"] + .9) * 100)] = True           # the line + its room tail
for _, a, b in J["keep"]: ok[int((a - .1) * 100):int((b + .35) * 100)] = True
out["worst residual outside the allowed windows (dB)"] = round(float(e[~ok].max()), 1); bad = [round(k / 100, 2) for k in np.nonzero((~ok) & (e > -50))[0]]; out["10 ms frames over -50 dB there"] = len(bad); out["where"] = bad[:40]
# 2. kept Hindi voice: muted windows silent, rest bit identical
m = np.ones(len(HV), bool)
for l in J["lines"]:
    if l["mute"]: m[int(l["mute"][0] * SR):int(l["mute"][1] * SR)] = False; out.setdefault("mute_db", {})[l["id"]] = db(K[int((l["mute"][0] + .03) * SR):int((l["mute"][1] - .03) * SR)])
ms = sorted(l["mute"] for l in J["lines"] if l["mute"])
for p_, q_ in zip(ms, ms[1:]):                                   # mutes that touch were joined in the build
    if q_[0] - p_[1] < .15: m[int(p_[1] * SR):int(q_[0] * SR)] = False
out["kept voice identical outside mutes"] = bool(np.array_equal(K[m], HV[m])); out["kept voice outside keep list, loudest 10 ms (dB)"] = None
kk = K.copy()
for _, a, b in J["keep"]: kk[int((a - .1) * SR):int((b + .35) * SR)] = 0
q = np.sqrt(np.mean(kk[:n * h].reshape(n, h * 2) ** 2, 1)); out["kept voice outside keep list, loudest 10 ms (dB)"] = round(float(20 * np.log10(q.max() + 1e-9)), 1); out["  at"] = round(float(q.argmax() / 100), 2)
# 3. cut crossings
for l in J["lines"]:
    r = R[l["id"]]; hc = [c for c in CUTS if l["start"] + .05 < c < l["end"] - .05]; tc = [c for c in CUTS if any(a + .08 < c < b - .08 for a, b in r["spans"])]
    if set(tc) - set(hc): out.setdefault("cut crossed that the Hindi did not cross", []).append([l["id"], sorted(set(tc) - set(hc))])
    if r["end"] > r["room_end"]: out.setdefault("over its room", []).append(l["id"])
# 4. Whisper per line, dub (te) and the Telugu voice alone (te, translate), starts and ends
def w(x, **k):
    z = resample_poly(np.pad(x.mean(1), 24000), 1, 3).astype(np.float32); return mlx_whisper.transcribe(z, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", temperature=0.0, condition_on_previous_text=False, **k)["text"].strip()[:100]
rows = []
for l in J["lines"]:
    r = R[l["id"]]; a, b = int(max(0, r["start"] - .15) * SR), int((r["end"] + .3) * SR); t = TE[a:b].mean(1)
    pk = np.abs(t).max(); st, en = float(np.abs(t[int(.1 * SR):int(.12 * SR)]).max() / pk), float(np.abs(t[-int(.05 * SR):]).max() / pk)
    rows.append(dict(id=l["id"], script=l["te"], dub_te=w(D[a:b], language="te"), voice_te=w(TE[a:b], language="te"), dub_hi=w(D[a:b], language="hi")))
    print(rows[-1], flush=True)
out["lines"] = rows
json.dump(out, open(ME / f"audio/check-{VER}.json", "w"), ensure_ascii=False, indent=1)
print({k: v for k, v in out.items() if k != "lines"})
