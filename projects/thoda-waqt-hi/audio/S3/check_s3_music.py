"""Scene 3 music gates (run from audio/S3): loudness, true peak, short-term max, clicks, dropouts, mono, mp3; Friend A's
line over music+room in the phone band; the music vs the room+fx bed (300 Hz to 4 kHz) per 1 s, so it is heard."""
import json, re, subprocess, numpy as np
from scipy import signal
SR = 48000
T = json.load(open("timing.json"))
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32).reshape(-1, 2)
def ebu(p):
    o = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return (float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1]),
            [float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", o)])
def band(x, lo=300, hi=4000):
    return signal.sosfilt(signal.butter(4, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def dbr(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
for f in ["S3-FINAL.wav", "S3-FINAL-music.wav", "S3-FINAL-music.mp3"]:
    I, tp, S = ebu(f); print(f"{f:22} integrated {I:.1f} LUFS, true peak {tp:.1f} dBTP, max short-term {max(S):.1f}")
mix = load("S3-FINAL-music.wav"); m = mix.mean(1)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc); print("clicks:", len(clk), np.unique(np.round(clk / SR, 2))[:12])
fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[:len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
drop = [round(i * fr / SR, 2) for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18]
print("dropouts:", len(drop), drop[:12], " digital silence frames:", int(np.sum(e < -90)))
print("mono fold loss: %.2f dB" % (dbr(mix.reshape(-1)) - dbr(m)))
st = {n: load(f"stems/{n}.wav").mean(1) for n in ["voice", "room", "fx"]}
mu = load("stems-music/music.wav").mean(1)
bed = band(st["room"] + st["fx"]); mb = band(mu); vb = band(st["voice"])
for L in T["lines"]:
    a, b = int(L["voice_on"] * SR), int(L["end"] * SR)
    print(f"  {L['id']:12} voice over music {dbr(vb[a:b]) - dbr(mb[a:b]):6.1f} dB, over music+bed {dbr(vb[a:b]) - dbr(mb[a:b] + bed[a:b]):5.1f} (phone band)")
print("per 1 s (phone band, dB): t  music  bed  music-bed")
for s in np.arange(13.0, T["total"], 1.0):
    a, b = int(s * SR), int(min(s + 1, T["total"]) * SR)
    mm, bb = dbr(mb[a:b]), dbr(bed[a:b])
    print(f"  {s:4.0f}  {mm:6.1f} {bb:6.1f} {mm - bb:6.1f}")
for k, x in [("held_breath", T["beats"]["held_breath"]), ("blanket", T["beats"]["blanket"]), ("catch", T["beats"]["catch"])]:
    a = int((x - 0.3) * SR); print(f"  music at {k} {x}: {dbr(mu[a:a + int(1.2 * SR)]):.1f} dBFS (pre-master)")
