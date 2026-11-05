"""Per-syllable features of a babble recording (run with .venv-parler, needs librosa): onset/offset, duration, level vs p97,
closure before (dB dip in the 60 ms before onset), onset rise time, F0 median, and an "ai-ness" cue: the change from the first
to the last third of the vowel in F1 (LPC) and in the 2.2-4 kHz / 300-1200 Hz band ratio. Writes JSON next to the input.
Usage: baby_sylfeat.py f.wav"""
import sys, json, numpy as np, librosa
from scipy import signal
p = sys.argv[1]; SR = 16000; x, _ = librosa.load(p, sr=SR, mono=True); x = signal.sosfilt(signal.butter(2, 120, "high", fs=SR, output="sos"), x)
H = 80; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same"))[::H] + 1e-9); ref = np.percentile(e, 97)
pk, _ = signal.find_peaks(e, height=ref - 26, distance=20, prominence=6)
def formants(seg):
    seg = seg * np.hamming(len(seg)); a = librosa.lpc(signal.lfilter([1, -0.9], 1, seg), order=14); r = np.roots(a); r = r[np.imag(r) > 0]
    f = np.sort(np.angle(r) * SR / (2 * np.pi)); bw = -SR / np.pi * np.log(np.abs(r)); return [v for v in f if v > 250]
out = []
for i, k in enumerate(pk):
    lo = pk[i - 1] if i else 0; hi = pk[i + 1] if i + 1 < len(pk) else len(e) - 1
    j = k
    while j > lo and e[j] > e[k] - 15: j -= 1
    m = k
    while m < hi and e[m] > e[k] - 15: m += 1
    s, en = j * H / SR, m * H / SR; y = x[int(s * SR):int(en * SR)]
    if len(y) < 0.06 * SR: continue
    clos = float(e[k] - e[max(0, j - 12):j + 1].min()); rise = (k - j) * H / SR
    f0, v, _ = librosa.pyin(y, fmin=150, fmax=900, sr=SR, frame_length=512, hop_length=80); f0v = f0[v] if v.any() else np.array([np.nan])
    n3 = len(y) // 3; ratio = []
    for part in (y[:n3], y[-n3:]):
        S = np.abs(np.fft.rfft(part * np.hanning(len(part)), 2048)) ** 2; fr = np.fft.rfftfreq(2048, 1 / SR)
        ratio.append(10 * np.log10(S[(fr > 2200) & (fr < 4000)].sum() / (S[(fr > 300) & (fr < 1200)].sum() + 1e-12) + 1e-12))
    try: f1a, f1b = formants(y[:n3])[0], formants(y[-n3:])[0]
    except Exception: f1a = f1b = float("nan")
    out.append(dict(s=round(s, 3), e=round(en, 3), dur=round(en - s, 3), lv=round(float(e[k] - ref), 1), closure_db=round(clos, 1), rise_s=round(rise, 3),
                    f0=round(float(np.nanmedian(f0v)), 0), voiced=round(float(v.mean()), 2), hiband_change_db=round(ratio[1] - ratio[0], 1), f1_start=round(float(f1a)), f1_end=round(float(f1b))))
json.dump(out, open(p.rsplit(".", 1)[0] + ".syl.json", "w"), indent=0); print(len(out), "syllables")
