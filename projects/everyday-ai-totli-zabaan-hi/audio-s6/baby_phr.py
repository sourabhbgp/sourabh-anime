"""Babble phrases: syllables = energy peaks (prominence 6 dB, >= 0.12 s apart, within 24 dB of the file's p97), grouped when the
gap < 0.45 s. Each phrase of 2..7 syllables and 0.6..3.2 s: syllable onsets, Whisper (hi, no prompt) on the padded phrase.
Usage: baby_phr.py f.wav [a b]"""
import sys, subprocess, numpy as np, mlx_whisper
from scipy import signal
from indic_transliteration import sanscript as S
p = sys.argv[1]; a0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b0 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9; SR = 16000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
x = signal.sosfilt(signal.butter(2, 150, "high", fs=SR, output="sos"), x)
e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same"))[::80] + 1e-9)   # 200 Hz frames
ref = np.percentile(e, 97); pk, _ = signal.find_peaks(e, height=ref - 24, distance=24, prominence=6)
on = []
for k in pk:   # onset: walk back to 12 dB under the peak
    j = k
    while j > 0 and e[j] > e[k] - 12: j -= 1
    on.append((j / 200, k / 200, e[k] - ref))
groups, cur = [], [on[0]] if on else []
for o in on[1:]:
    if o[0] - cur[-1][1] < 0.45: cur.append(o)
    else: groups.append(cur); cur = [o]
if cur: groups.append(cur)
for g in groups:
    s, en = g[0][0], g[-1][1] + 0.25
    if not (2 <= len(g) <= 7 and 0.6 <= en - s <= 3.2 and a0 <= s <= b0): continue
    y = x[int(max(0, s - 0.1) * SR):int(en * SR)]; y = np.concatenate([np.zeros(4800), y / (np.abs(y).max() + 1e-9) * 0.5, np.zeros(4800)]).astype(np.float32)
    r = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0)
    print(f"{s:6.2f}-{en:5.2f} n={len(g)} ons={[round(o[0]-s,2) for o in g]} lv={max(o[2] for o in g):+.0f} | {S.transliterate(r['text'].strip(), S.DEVANAGARI, S.ITRANS)[:60]}")
