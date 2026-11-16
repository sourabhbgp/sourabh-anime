"""Scene 3 gates: loudness (vs Scenes 1 and 2), true peak, short-term max, clicks, dropouts, digital silence, edges,
mono fold-down, each line vs the room+fx in the phone band (300 Hz to 4 kHz), the mp3. Run from audio/S3."""
import json, re, subprocess, numpy as np
from scipy import signal
SR = 48000
T = json.load(open("timing.json"))
def load(p, ch=2):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x
def ebu(p):
    o = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1])
    S = [float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", o)]
    return I, tp, S
def band(x, lo=300, hi=4000):
    return signal.sosfilt(signal.butter(4, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def dbr(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
f = "S3-FINAL.wav"
I, tp, S = ebu(f); I2, tp2, _ = ebu("S3-FINAL.mp3")
print(f"integrated {I:.1f} LUFS, true peak {tp:.1f} dBTP, max short-term {max(S):.1f} LUFS; mp3 {I2:.1f} / {tp2:.1f}")
mix = load(f); m = mix.mean(1)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc); print("clicks:", len(clk), np.unique(np.round(clk / SR, 2))[:12])
fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[:len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
drop = [round(i * fr / SR, 2) for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18]
print("dropouts:", len(drop), drop[:12], " digital silence frames (< -90 dB):", int(np.sum(e < -90)),
      " quietest 10 ms:", round(float(e[30:-30].min()), 1), "dB at", round(float(np.argmin(e[30:-30]) + 30) * fr / SR, 2))
print("edges rms dB: start %.1f end %.1f" % (dbr(m[:480]), dbr(m[-480:])))
print("mono fold loss: %.2f dB" % (dbr(mix.reshape(-1)) - dbr(m)))
st = {n: load(f"stems/{n}.wav").mean(1) for n in ["voice", "room", "fx"]}
for L in T["lines"]:
    a, b = int(L["voice_on"] * SR), int(L["end"] * SR)
    v, r = dbr(band(st["voice"][a:b])), dbr(band(st["room"][a:b] + st["fx"][a:b]))
    k = min(int((L["end"] + 0.2) * 10), len(S) - 1)
    print(f"  {L['id']:15} voice {v:6.1f}  room+fx {r:6.1f}  => {v - r:5.1f} dB over (phone band); short-term at end {S[k]:.1f}")
for nm, ref in [("S1", "../S1/S1-FINAL-snehithane.wav"), ("S2", "../S2/S2-FINAL-norain.wav")]:
    I0, tp0, _ = ebu(ref); print(f"{nm} final: {I0:.1f} LUFS {tp0:.1f} dBTP")
# speech loudness of each line alone in the mastered voice stem (stem x master gain), vs Scene 2's line
g = 10 ** (T["master_gain_db"] / 20)
def line_lufs(stem, a, b):
    x = load(stem)[int(a * SR):int(b * SR)] * g
    p = "_l.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", p],
                                 input=x.astype(np.float32).tobytes())
    o = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    subprocess.run(["rm", p]); return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
for L in T["lines"]:
    print(f"  {L['id']:15} line loudness {line_lufs('stems/voice.wav', L['voice_on'], L['end']):.1f} LUFS")
T2 = json.load(open("../S2/timing.json"))
l2 = T2["lines"][0]
print(f"  S2 01-mummy      line loudness {line_lufs('../S2/stems-norain/voice.wav', l2['voice_on'], l2['end']):.1f} LUFS")
