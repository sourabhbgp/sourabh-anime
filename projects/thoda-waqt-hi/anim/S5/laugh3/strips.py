"""Frame-by-frame mouth strips for every line and laugh of Scene 5 v5 S5-04 laughs (ANIM-BRIEF-S5-LAUGH3.md).
Each cell = one 24 fps frame of the FINAL mp4, cropped to one face (mapped from faces2/boxes.json through the camera),
labelled with time, the chart state, and a bar = that character's OWN voice level at that frame (takes as mix_s5.py
places them). Red frame = mouth open (wide/half/aa/o/ee/mid/slight) with own voice under -30 dB; blue = voice over
-20 dB and mouth closed/smile. Bars = own voice from audio/S5/stems/laughs/<speaker>.wav (mix_s5.py v5).
Run: .venv-parler/bin/python laugh3/strips.py [S5-v5.mp4]"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
S5 = HERE.parent
PROJ = S5.parents[1]
sys.argv = [sys.argv[0]] + (sys.argv[1:2] if len(sys.argv) > 1 else [])
MP4 = S5 / (sys.argv[1] if len(sys.argv) > 1 else "S5-v5.mp4")
sys.path.insert(0, str(S5))
import build_s5_v5 as B  # noqa: E402

TK = PROJ / "audio/S5/takes"
SR = 16000
T0 = B.T0
CH = json.loads((S5 / "work/charts-v5.json").read_text())
BOX = B.F2BOX


def load(p, a, d):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a}", "-t", f"{d}", "-i", str(p), "-ac", "1",
                                         "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)


def onset(m):
    return np.argmax(np.abs(m) > np.abs(m).max() * 0.06) / SR


NF = int((B.T1 - T0) * 24) + 2
def track(pieces):
    """pieces: (take, a, b, start time of the first sample, gain dB) -> per 24 fps frame dB (40 ms window)."""
    buf = np.zeros(int((B.T1 - T0 + 1) * SR), np.float32)
    for f, a, b, st, g in pieces:
        x = load(TK / f, a, b - a)
        x = x / (np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)) + 1e-9) * 10 ** (g / 20)
        i = int((st - T0) * SR)
        buf[i:i + len(x)] += x[:len(buf) - i]
    out = {}
    for fr in range(int(T0 * 24), int(B.T1 * 24) + 1):
        c = int(((fr + 0.5) / 24 - T0) * SR)
        s = buf[max(0, c - 320):c + 320]
        out[fr] = 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9) if len(s) else -90
    return out


def placed(f, a, b, at, g):
    x = load(TK / f, a, b - a)
    return (f, a, b, at - onset(x), g)


def stem(who):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(PROJ / "audio/S5/stems/laughs" / f"{who}.wav"),
                                      "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    out = {}
    for fr in range(int(T0 * 24), int(B.T1 * 24) + 1):
        c = int(((fr + 0.5) / 24 - T0) * SR)
        s_ = x[max(0, c - 320):max(0, c + 320)]
        out[fr] = 20 * np.log10(np.sqrt(np.mean(s_ ** 2)) + 1e-9) if len(s_) else -90
    return out


ENV = {"him": stem("BETA"), "B": stem("FRIEND_B"), "A": stem("FRIEND_A")}   # from 10.5 only laughs (A's reply ends 10.3)
for k in ENV:   # relative to the character's own peak
    pk = max(ENV[k].values())
    ENV[k] = {f: v - pk for f, v in ENV[k].items()}

W, H = 1080, 1920


def frames(t0, t1):
    a, b = int(np.ceil((t0 - T0) * 24)), int((t1 - T0) * 24)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(MP4), "-vf", f"select='between(n\\,{a}\\,{b})'", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = a
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        yield n, T0 + n / 24, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        n += 1


def screen_box(face, t):
    plate, x, y, s = BOX[face]
    sh = [z for z in B.SHOTS if z["plate"] == plate][0]
    _, ox, oy, bw, bh = B.base_plate(plate if plate != "S5-03" else "S5-03a")
    bx, by, ww, hh = B.box_at(sh, t)
    x0, y0, k = ox + bw * bx / 100, oy + bh * by / 100, W / (bw * ww / 100)
    return [(x - x0) * k, (y - y0) * k, s * k]


OPEN = {"wide", "half", "aa", "o", "ee", "mid", "slight"}
CELL = 200


def strip(name, face, who, t0, t1):
    cells, flags = [], []
    for n, t, fr in frames(t0, t1):
        x, y, s = screen_box(face, t)
        im = Image.fromarray(fr).crop((int(x), int(y), int(x + s), int(y + s))).resize((CELL, CELL), Image.LANCZOS)
        f24 = B.f24(t + 1e-4)
        st = CH.get(face, {}).get(str(f24), "plate")
        e = ENV[who].get(f24, -90)
        bad = (st in OPEN and e < -30 and st != "slight") or (st in ("closed", "smile") and e > -20)
        if bad:
            flags.append((round(float(t), 3), st, round(float(e), 1)))
        c = Image.new("RGB", (CELL, CELL + 46), "white")
        c.paste(im, (0, 0))
        d = ImageDraw.Draw(c)
        d.rectangle([0, CELL + 2, int(CELL * max(0, (e + 40)) / 40), CELL + 14], fill=(230, 90, 60))
        d.text((3, CELL + 16), f"{t:.3f}  {st}", fill="black")
        d.text((3, CELL + 30), f"own voice {e:.0f} dB", fill="black")
        if bad:
            d.rectangle([0, 0, CELL - 1, CELL + 45], outline=(220, 0, 0), width=4)
        cells.append(c)
    cols = 12
    rows = (len(cells) + cols - 1) // cols
    out = Image.new("RGB", (cols * CELL, rows * (CELL + 46) + 30), "white")
    ImageDraw.Draw(out).text((5, 8), f"{name}: {face} ({who}) {t0}-{t1} from {MP4.name}; flags {len(flags)}", fill="black")
    for i, c in enumerate(cells):
        out.paste(c, ((i % cols) * CELL, 30 + (i // cols) * (CELL + 46)))
    (HERE / "strips").mkdir(exist_ok=True)
    out.save(HERE / "strips" / f"{name}.jpg", quality=88)
    print(name, len(cells), "frames, flags:", flags)
    return flags


JOBS = [
    ("3-laugh-him-S5-04", "him04", "him", 10.5, 12.35),
    ("4-laugh-A-S5-04", "a04", "A", 10.5, 12.35),
    ("5-laugh-B-S5-04", "b04", "B", 10.5, 12.35),
]
if __name__ == "__main__":
    allf = {j[0]: strip(*j) for j in JOBS}
    (HERE / "strips" / "flags.json").write_text(json.dumps(allf, indent=1))
