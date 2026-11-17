"""Second-laugh check (ANIM-BRIEF-S5-LAUGH2.md): each voice's laugh envelope on the S5 clock, from the takes as
mix_s5.py places them (segment, onset at 6% of peak, level dB), plus the A reply's last segment; and the mix's voice
stem for reference. Writes envelopes.json and chart.png."""
import json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
TK = PROJ / "audio/S5/takes"
SR = 48000
STEP = 0.02
T_LO, T_HI = 9.0, 12.4


def load(p, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def env(x, t_at):
    n = int(STEP * SR)
    ts = np.arange(T_LO, T_HI, STEP)
    out = np.full(len(ts), -90.0)
    for i, t in enumerate(ts):
        a = int((t - t_at) * SR)
        if a < 0 or a + n > len(x):
            continue
        r = np.sqrt(np.mean(x[a:a + n] ** 2)) + 1e-9
        out[i] = 20 * np.log10(r)
    return ts, out


def onset(m):
    return np.argmax(np.abs(m) > np.abs(m).max() * 0.06) / SR


SRC = {  # name: (take, a, b, onset at, level dB)
    "B (04-b-laugh)": ("blaugh-2.mp3", 0.18, 2.75, 9.87, -6.0),
    "A (05-a-laugh)": ("alaugh2-1.mp3", 0.52, 1.12, 10.12, -9.0),
    "him (06-him-laugh)": ("hislaugh2-2.mp3", 0.24, 0.62, 10.02, -12.0),
}
res = {}
for k, (f, a, b, at, lvl) in SRC.items():
    x = load(TK / f, a, b - a)
    x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) + 1e-9) * 10 ** (lvl / 20)
    ts, e = env(x, at - onset(x))
    res[k] = e
# A's reply, last segment (reply-1 9.04-10.30 placed at 8.92: "bhai, ek chai la de!", laughing)
x = load(TK / "reply-1.mp3", 9.04, 1.26)
x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) + 1e-9) * 10 ** (-8 / 20)
ts, res["A (reply la de)"] = env(x, 8.92)
# the mixed voice stem (file time = t + 0.35)
v = load(PROJ / "audio/S5/stems/voice.wav")
ts, res["voice stem (all)"] = env(v, -0.35)

# bursts: per voice, runs above (its own peak - 14 dB)
bursts = {}
for k, e in res.items():
    thr = e.max() - 14
    on = e > thr
    runs, s = [], None
    for i, o in enumerate(on):
        if o and s is None:
            s = i
        if (not o or i == len(on) - 1) and s is not None:
            if i - s >= 2:
                runs.append([round(ts[s], 2), round(ts[i], 2), round(float(e[s:i].max()), 1)])
            s = None
    bursts[k] = runs
(HERE / "envelopes.json").write_text(json.dumps({"t": [round(t, 2) for t in ts],
                                                  "env_db": {k: [round(float(v), 1) for v in e] for k, e in res.items()},
                                                  "bursts_peak_minus_14db": bursts}, indent=0))
for k, r in bursts.items():
    print(k, r)

# chart
Wd, rowh = 1400, 120
cols = {"B (04-b-laugh)": (230, 90, 60), "A (05-a-laugh)": (60, 140, 230), "A (reply la de)": (120, 180, 240),
        "him (06-him-laugh)": (60, 180, 90), "voice stem (all)": (120, 120, 120)}
img = Image.new("RGB", (Wd, rowh * len(res) + 60), "white")
d = ImageDraw.Draw(img)
X = lambda t: 150 + (t - T_LO) / (T_HI - T_LO) * (Wd - 170)
for t in np.arange(9.0, 12.41, 0.5):
    d.line([(X(t), 0), (X(t), img.height - 30)], fill=(220, 220, 220))
    d.text((X(t) - 10, img.height - 25), f"{t:.1f}", fill="black")
for t, lab in [(10.0, "cut S5-04"), (11.17, "2nd burst"), (12.0, "dissolve ctr")]:
    d.line([(X(t), 0), (X(t), img.height - 30)], fill=(0, 0, 0))
    d.text((X(t) + 3, 2), lab, fill="black")
for r, (k, e) in enumerate(res.items()):
    y0 = 20 + r * rowh
    d.text((5, y0 + 40), k, fill="black")
    pts = [(X(t), y0 + rowh - 10 - max(0, (v + 60)) / 60 * (rowh - 20)) for t, v in zip(ts, e)]
    d.line(pts, fill=cols[k], width=2)
img.save(HERE / "chart.png")
