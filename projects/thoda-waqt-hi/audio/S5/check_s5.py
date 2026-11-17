"""Scene 5 audio gates (as Scene 3's check_s3_music.py): loudness, true peak, short-term max, the join with Scene 4,
his line and A's reply over the music (phone band), music vs the bed (300 Hz to 4 kHz), clicks, mono fold-down.
Run: .venv-voice/bin/python projects/thoda-waqt-hi/audio/S5/check_s5.py"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
SR = 48000
T = json.loads((HERE / "timing.json").read_text())
T0 = T["file"]["starts_at_t"]


def load(p, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)


def ebu(p, extra=""):
    o = subprocess.run(["ffmpeg", "-i", str(p), "-af", "ebur128=peak=true" + extra, "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    tp = float(o.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
    st = [float(l.split(" S:")[1].split()[0]) for l in o.splitlines() if " S:" in l and "TARGET" in l]
    return I, tp, max(v for v in st if v > -120)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-12)


def band(x, lo, hi):
    return signal.sosfiltfilt(signal.butter(4, [lo, hi], "bandpass", fs=SR, output="sos"), x, axis=0)


def sl(x, a, b):
    return x[int(round((a - T0) * SR)):int(round((b - T0) * SR))]


out = HERE / "S5-FINAL-music.wav"
I, tp, stmax = ebu(out)
print(f"master: integrated {I:.1f} LUFS, true peak {tp:.1f} dBTP, max short-term {stmax:.1f}")
mp4 = HERE / "_chk.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "aac", "-b:a", "192k", str(mp4)], check=True)
I2, tp2, _ = ebu(mp4)
mp4.unlink()
print(f"after AAC: {I2:.1f} LUFS, true peak {tp2:.1f} dBTP")

# the join: this file's first 0.2 s against Scene 4's file at its t 6.90 (both masters)
s4 = load(AU / "S4" / "S4-v3-FINAL-music.wav", start=7.25, dur=0.2)
s5 = load(out, dur=0.2)
n = min(len(s4), len(s5))
print(f"join: residual {rms_db(s4[:n] - s5[:n]) - rms_db(s4[:n]):.1f} dB re Scene 4's signal under the 0.2 s crossfade;"
      f" level S4 {rms_db(s4[:n]):.1f} / S5 {rms_db(s5[:n]):.1f} dBFS")
x = load(out)
w = int(0.1 * SR)
lv = [rms_db(x[i:i + w]) for i in range(0, int(1.2 * SR), w)]
print("first 1.2 s RMS per 0.1 s:", " ".join(f"{v:.0f}" for v in lv))

# stems: voice over music and over music + bed, phone band (300 Hz to 4 kHz)
st = {k: load(HERE / "stems" / f"{k}.wav") for k in ["voice", "bed", "fx", "s4tail", "music"]}
V = band(st["voice"], 300, 4000)
M = band(st["music"], 300, 4000)
Bd = band(st["bed"] + st["fx"] + st["s4tail"], 300, 4000)
for L in T["lines"]:
    a, b = L["voice_on"], L["end"]
    v, m, bb = sl(V, a, b), sl(M, a, b), sl(Bd, a, b)
    print(f"{L['id']:14} {a:5.2f}-{b:5.2f}: voice {rms_db(v):6.1f}  over music {rms_db(v) - rms_db(m):5.1f} dB, "
          f"over music+bed {rms_db(v) - rms_db(m + bb):5.1f} dB")
print("music vs bed (300 Hz-4 kHz) per second:", " ".join(
    f"{s:.0f}:{rms_db(sl(M, s, s + 1)) - rms_db(sl(Bd, s, s + 1)):+.0f}" for s in np.arange(0, 12.0, 1.0)))
print("music level per second (dBFS, pre-master):", " ".join(
    f"{s:.0f}:{rms_db(sl(st['music'], s, s + 1)):.0f}" for s in np.arange(0, 12.0, 1.0)))

# clicks (Scene 3's test on the mono mix): second difference far above the local RMS; dropouts: 50 ms under -60 dBFS
m = x.mean(1)
d2 = np.abs(np.diff(m, 2))
loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc)
print("clicks:", len(clk), np.unique(np.round(clk / SR + T0, 2))[:12])
e = np.array([rms_db(x[i:i + int(0.05 * SR)]) for i in range(0, len(x) - int(0.05 * SR), int(0.05 * SR))])
print(f"dropouts (50 ms < -60 dBFS): {int(np.sum(e < -60))}")
mono = x.mean(1)
print(f"mono fold-down loss {rms_db(x) - rms_db(np.stack([mono, mono], 1)):.2f} dB")
