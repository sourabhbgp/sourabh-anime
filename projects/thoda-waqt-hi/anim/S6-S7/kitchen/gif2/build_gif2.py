"""S7-01 kitchen, GIF approach v2 (worker kgif2, 2026-11-17). Refines gif/ (kgif): same drawings, mattes, room.
Modules: lips.py (syllable lip charts), shoulder.py (arm follows the tracked shoulder, if present).
  PY build_gif2.py frames      -> frames24/NNNN.png (9.0-12.6)
  PY build_gif2.py strips      -> strip-dho.png, strip-chal.png (every frame's mouth + the voice envelope under it)
PY = cv venv (numpy scipy pillow opencv)."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile

HERE = Path(__file__).resolve().parent
GIF = HERE.parent / "gif"
sys.path.insert(0, str(GIF)); sys.path.insert(0, str(HERE))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import build_gif as BG          # noqa: E402
sys.argv = _argv
import lips                     # noqa: E402
lips.install(BG, BG.KC)
import faces2                   # noqa: E402  (mouth-only pastes, sharp, jaw kept)
faces2.install(BG, BG.KC)
try:
    if 'shoulder' not in sys.argv: raise ImportError      # approved gif2 = no shoulder fit (variants stopped)
    import shoulder             # noqa: E402  (step 2: arm drawings follow the tracked shoulder)
    shoulder.install(BG)
except ImportError:
    shoulder = None

ROOT = HERE.parents[3]          # projects/thoda-waqt-hi
VOICE = ROOT / "audio" / "S6-S7" / "stems-v5-E1" / "voice.wav"
F0, F1 = BG.F0, BG.F1
S = BG.S
MOUTH_HIM = ((275 + 106) * S, (700 + 122) * S)
MOUTH_MUM = BG.MOUTH_MUM

def save(a, p):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)

def frames():
    d = HERE / next((a[4:] for a in sys.argv if a.startswith("out=")), "frames24"); d.mkdir(exist_ok=True)
    for f in range(F0, F1):
        save(BG.frame(f)[0], d / f"{f:04d}.png")
    print("frames24 written", F0, F1)

def envelope():
    sr, x = wavfile.read(VOICE)
    sc = float(np.iinfo(x.dtype).max) if np.issubdtype(x.dtype, np.integer) else 1.0
    x = x.astype(np.float64) / sc
    if x.ndim > 1: x = x.mean(1)
    w = int(sr * 0.015); h = int(sr * 0.0025)
    t = np.arange(0, len(x) - w, h)
    db = np.array([20 * np.log10(np.sqrt((x[i:i + w] ** 2).mean()) + 1e-9) for i in t])
    return (t + w / 2) / sr - 0.35, db

def strip(name, f_a, f_b, mouth, chart, label):
    T, DB = envelope()
    tw, th, sc = 128, 104, 2.0
    cw, ch = tw / sc, th / sc
    n = f_b - f_a
    W, H = tw * n, th + 150
    im = Image.new("RGB", (W, H), (250, 250, 248)); dr = ImageDraw.Draw(im)
    mx, my = mouth
    src = HERE / "frames24"
    for i, f in enumerate(range(f_a, f_b)):
        fr = Image.open(src / f"{f:04d}.png").convert("RGB")
        c = fr.crop((int(mx - cw / 2), int(my - ch / 2 + 6), int(mx + cw / 2), int(my + ch / 2 + 6))).resize((tw, th), Image.LANCZOS)
        im.paste(c, (i * tw, 0))
        dr.line([(i * tw, 0), (i * tw, H)], fill=(200, 200, 200))
        dr.text((i * tw + 4, th + 4), f"{f} {f / 24:.3f}", fill=(60, 60, 60))
        dr.text((i * tw + 4, th + 18), str(chart(f / 24) or "P1"), fill=(170, 30, 30))
    # envelope: x = time across the tiles, y = dB (-60..-10)
    y0, y1 = th + 40, H - 6
    sel = (T >= f_a / 24) & (T < f_b / 24)
    pts = [((t - f_a / 24) * 24 * tw, y1 - (min(max(d, -60), -10) + 60) / 50 * (y1 - y0)) for t, d in zip(T[sel], DB[sel])]
    for db in (-50, -40, -30, -20):
        y = y1 - (db + 60) / 50 * (y1 - y0); dr.line([(0, y), (W, y)], fill=(225, 225, 225)); dr.text((2, y - 10), f"{db}", fill=(150, 150, 150))
    dr.line(pts, fill=(20, 80, 200), width=2)
    dr.text((W - 420, H - 18), label, fill=(0, 0, 0))
    im.save(HERE / f"strip-{name}.png")
    print("strip", name)

def chart():
    """frames24/chart.json for the builder hook: the distinct frames (each held until the next), window 9.0-12.6."""
    import hashlib
    fr, dr, last = HERE / "frames24", [], None
    for f in range(F0, F1):
        p = fr / f"{f:04d}.png"
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h != last:
            dr.append({"frame24": f, "time": round(f / 24, 4), "plate": p.name}); last = h
    (fr / "chart.json").write_text(json.dumps({"move": "kitchen", "method": "gif2 (kgif2): GIF drawings (gif/), syllable "
        "lip charts (lips.py), mouth-only native pastes (faces2.py); builder faces off in the window",
        "clock": "scene t (S6S7 E1 timing)", "window": [9.0, 12.6], "size": [941, 1672], "fps": 24, "drawings": dr}, indent=1))
    print("chart", len(dr), "distinct frames")

if __name__ == "__main__":
    what = [a for a in sys.argv[1:] if "=" not in a] or ["frames", "strips"]
    if "frames" in what:
        frames()
        if shoulder is not None and shoulder.FITS:
            (HERE / "fits.json").write_text(json.dumps(shoulder.FITS, indent=1))
    if "chart" in what or "frames" in what:
        chart()
    if "strips" in what:
        strip("dho", 222, 248, MOUTH_HIM, lips.chart_him, "his 'Dho liye!' 9.25-10.33: mouth per frame, voice dB under it")
        strip("chal", 260, 288, MOUTH_MUM, lambda t: lips.at(lips.MUM, t), "her 'Chal hat!' 10.83-12.0: mouth per frame, voice dB")
