#!/usr/bin/env python3
"""Split takes on the API's voice segments (each handoff moved to the middle of the nearest pause), trim to the speech,
Whisper (te) each piece. Writes voice/beats/<take>/<id>.wav (48 kHz mono, 60 ms pre, 120 ms post) + prints a table."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import resample_poly
SR = 48000; V = Path(__file__).resolve().parent
sys.path.insert(0, str(V)); from prosody import stats
def load(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def env(x, h=240):
    n = len(x) // h; return 20 * np.log10(np.sqrt(np.mean(x[:n * h].reshape(n, h) ** 2, 1)) + 1e-9)
def speech(x):
    e = env(x); k = np.nonzero(e > e.max() - 38)[0]; return k[0] * 240 / SR, (k[-1] + 1) * 240 / SR
def phr(x, gap=0.10):
    e = env(x); s = []
    for k in np.nonzero(e > e.max() - 33)[0]:
        a, b = k * .005, (k + 1) * .005
        if s and a - s[-1][1] < gap: s[-1][1] = b
        else: s.append([a, b])
    return [(round(a, 2), round(b, 2)) for a, b in s if b - a > .03]
if __name__ == "__main__":
    for t in sys.argv[1:]:
        J = json.loads((V / f"takes/{t}.json").read_text()); x = load(V / f"takes/{t}.mp3"); e = env(x)
        seg = sorted(J["voice_segments"], key=lambda s: s["start_time_seconds"])
        cut = [0.0]
        for s in seg[1:]:
            c = s["start_time_seconds"]; lo, hi = int((c - .35) / .005), min(len(e), int((c + .35) / .005))
            w = np.convolve(e, np.ones(12) / 12, "same")[lo:hi]; cut.append((lo + int(np.argmin(w))) * .005)
        cut.append(len(x) / SR)
        O = V / f"beats/{t}"; O.mkdir(parents=True, exist_ok=True)
        for s, a, b in zip(seg, cut, cut[1:]):
            i = J["rows"][s["dialogue_input_index"]][0]
            if i == "guard": continue
            y = x[int(a * SR):int(b * SR)]; p, q = speech(y)
            y = y[max(0, int((p - .06) * SR)):int((q + .12) * SR)].copy(); k = int(.012 * SR); y[:k] *= np.linspace(0, 1, k); y[-2*k:] *= np.linspace(1, 0, 2*k)
            sf.write(O / f"{i}.wav", y.astype(np.float32), SR, subtype="FLOAT")
            z = resample_poly(np.pad(y, 14400), 1, 3).astype(np.float32)
            h = mlx_whisper.transcribe(z, language="te", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", temperature=0.0, condition_on_previous_text=False)["text"].strip()[:90]
            st = stats(resample_poly(y, 1, 3))
            fr=20*np.log10(np.sqrt(np.mean(y[:len(y)//480*480].reshape(-1,480)**2,1))+1e-9); dyn=np.percentile(fr[fr>fr.max()-40],95)-np.percentile(fr[fr>fr.max()-40],30)
            print(f"{t} {i} dyn {dyn:.1f} {q-p:.2f}s phr {phr(y)} f0 {st['f0_med']:.0f} rng {st['range_st']} end {st['end_vs_start_st']} voiced {st['voiced_ratio']} | {h}", flush=True)
