"""Level check of SOUND-PLAN.md cue sheet (NOT the real mixer; mix_hook.py is). One version, local clock. Usage: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/sound_plan_check.py /tmp-path/mockA.wav A   (or B). Then measure phone-band levels over time."""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile

SR = 48000
P = Path("/Users/sourabh/Desktop/sourabh-anime-reel07/projects/everyday-ai-nani-ghost-hi")
V2 = P / "media/sfx/hook-v2"
out = Path(sys.argv[1])
ver = sys.argv[2] if len(sys.argv) > 2 else "A"


def load(p):
    sr, x = wavfile.read(p)
    assert sr == SR, p
    dt = x.dtype
    x = x.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(dt, 1.0)
    return x.mean(1) if x.ndim > 1 else x


def db(g): return 10 ** (g / 20)


c = dict(flash0=0.5, flash1=1.3, flash2=2.1, flash3=2.8, push=3.667, push_end=4.967, B1=5.167, B3=6.067, B4=6.567,
         line=6.567, line_end=10.1 if ver == "A" else 10.5)
c["rush"] = c["line_end"] + 0.6
c["rewind"] = c["rush"] + 0.833
c["din"] = c["rewind"] + 0.6
c["end"] = c["din"] + 1.3
voice = load(P / ("media/voice/hook/ghost-aajao.wav" if ver == "A" else "media/voice/hook/ghost-diwali.wav"))
N = int(c["end"] * SR)
buf = np.zeros(N)


def put(x, t, g=0.0, until=None, fade_out=0.0):
    i = int(round(t * SR))
    x = x.copy() * db(g)
    if until is not None:
        x = x[: max(0, int((until - t) * SR))]
    if fade_out and len(x):
        nr = min(len(x), int(fade_out * SR)); x[-nr:] *= np.linspace(1, 0, nr)
    x = x[: N - i]
    buf[i:i + len(x)] += x


def ramp(n, pts):
    """dB envelope through (t, dB) points, t local to the clip"""
    t = np.arange(n) / SR
    return db(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))


S = {k: load(V2 / f"{k}.wav") for k in ["room_tone", "rain_window", "thunder1", "thunder2", "thunder3", "thunder4",
                                         "dread_bed", "hit_rush"]}
G = dict(room=-22, rain=-10, t1=-12, t2=-10, t3=-8, t4=-5, bed=-14, voice=-6, hit=0)
# room tone: whole version, steady
put(S["room_tone"][:N], 0, G["room"])
# rain: 0 -> line_end, drops 6 dB over the push (it goes into the phone), hard cut (30 ms) at line_end
r = S["rain_window"][int(2 * SR): int(2 * SR) + int(c["line_end"] * SR)].copy()
r *= ramp(len(r), [(0, 0), (c["push"], 0), (c["push_end"], -6), (99, -6)])
put(r, 0, G["rain"], fade_out=0.03)
# thunder: each tail is cut (0.12 s) under the next crack; thunder4's tail fades out by B1
put(S["thunder1"], c["flash0"], G["t1"], until=c["flash1"] + 0.03, fade_out=0.15)
put(S["thunder2"], c["flash1"], G["t2"], until=c["flash2"] + 0.03, fade_out=0.15)
put(S["thunder3"], c["flash2"], G["t3"], until=c["flash3"] + 0.03, fade_out=0.15)
t4 = S["thunder4"][: int((c["B1"] - 0.05 - c["flash3"]) * SR)].copy()
t4 *= ramp(len(t4), [(0, 0), (c["push"] - c["flash3"], 0), (c["B1"] - 0.05 - c["flash3"], -40)])
put(t4, c["flash3"], G["t4"])
# dread bed: from the push, rising in dB-linear steps to B4, held low under the line, hard cut at line_end
L = int((c["line_end"] - c["push"]) * SR)
b = S["dread_bed"][:L].copy()
k = lambda t: t - c["push"]
b *= ramp(L, [(0, -30), (k(c["push_end"]), -18), (k(c["B1"]), -12), (k(c["B4"]), 0), (k(c["line"]) + 0.6, -4), (99, -4)])
put(b, c["push"], G["bed"], fade_out=0.03)
# voice
put(voice, c["line"], G["voice"])
# hit: trimmed to the rewind
put(S["hit_rush"], c["rush"], G["hit"], until=c["rewind"], fade_out=0.05)
# rewind: this version's own audio (pre-line), reversed, 2x, lowpassed, quiet
pre = buf[int(1.0 * SR): int(4.6 * SR)][::-1]
from scipy.signal import resample, butter, sosfilt
rev = resample(pre, int(0.6 * SR))
rev = sosfilt(butter(2, 3000, "lowpass", fs=SR, output="sos"), rev)
put(rev / (np.abs(rev).max() + 1e-9) * db(-14), c["rewind"], 0, fade_out=0.05)

# master: NO loudness normalisation; a fixed trim, then a true-peak-safe limiter only
wavfile.write(out.with_suffix(".pre.wav"), SR, buf.astype(np.float32))
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(out.with_suffix(".pre.wav")), "-af",
                "aresample=192000,alimiter=limit=0.84:level=disabled:attack=1:release=60,aresample=48000",
                "-c:a", "pcm_s24le", str(out)], check=True)
o = subprocess.run(["ffmpeg", "-nostats", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
print(o[o.rfind("Summary"):])
print({k: round(v, 3) for k, v in c.items()})
