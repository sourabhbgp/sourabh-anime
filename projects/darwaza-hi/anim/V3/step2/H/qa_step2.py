"""QA sheets for the joined step 2 reel (reel-qa section 2 and 3). Run: ../../../H/py qa_step2.py <mp4> <outdir>
  cuts_*.jpg   every cut, 6 frames before to 12 after
  sheet_*.jpg  2 fps contact sheets (15 s each)
  lip_*.jpg    every frame of each talking line, a camera-tracked crop on the mouth, with the voice-stem flap value
               (v0 closed, v1 half, v2 open, v3 wide) under each frame
One decode pass: the sheet code runs twice, first recording the crops it needs, then with the crops filled in.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seglib as L  # noqa: E402
B = L.B
mp4, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
W, H, N = 1080, 1920, B.N_FRAMES
FLAP = json.load(open(HERE.parent / "flap-v3b.json"))["states"]
REQ, GOT = {}, {}


def get(n, box, size):
    """crop box (x0, y0, x1, y1) of reel frame n resized to size; blank while planning."""
    n = min(max(n, 0), N - 1)
    key = (n, box, size)
    if key in GOT:
        return GOT[key]
    REQ.setdefault(n, set()).add((box, size))
    return Image.new("RGB", size)


FULLB = (0, 0, W, H)
LINES = [("H Sourabh", "H-00", 0.50, 1.15, (686, 665)), ("H Aayi beta", "H-01", 1.15, 1.65, (708, 483)),
         ("S1b thand", "S1-02", 10.50, 12.85, (440, 636)), ("S1c sweater", "S1-02", 13.35, 16.90, (318, 659)),
         ("S1e mudna", "S1-07", 20.80, 24.90, (260, 815)), ("S2b ghanti", "S2-03", 34.85, 38.95, (665, 510)),
         ("S2e bilkul", "S2-08", 50.90, 54.45, (515, 677)), ("S3b kahin", "S3-03", 76.50, 78.85, (569, 530)),
         ("E1 try", "E1-03", 92.80, 95.55, (337, 880)), ("E2 tumne", "E3-02", 107.85, 111.45, (500, 560))]


def sheets(save):
    ids = [s["id"] for s in B.SHOTS]
    cuts = [(s["id"], s["t"], s["join"]) for s in B.SHOTS[1:]] + [("BLACK", B.BLACK_AT, ("hard",))]
    for g in range(0, len(cuts), 8):
        S = Image.new("RGB", (19 * 96, 8 * 182), "black"); d = ImageDraw.Draw(S)
        for r, (cid, t, j) in enumerate(cuts[g:g + 8]):
            n0 = round(t * 30)
            for k in range(-6, 13):
                S.paste(get(n0 + k, FULLB, (96, 170)), ((k + 6) * 96, r * 182 + 12))
            d.text((2, r * 182), f"{cid} cut {t:.2f} {j}", fill="yellow")
        save and S.save(out / f"cuts_{g // 8}.jpg", quality=85)
    for s0 in range(0, int(N / 30) + 1, 15):
        S = Image.new("RGB", (10 * 180, 3 * 334), "black"); d = ImageDraw.Draw(S)
        for i in range(30):
            n = round((s0 + i * 0.5) * 30)
            if n >= N:
                break
            S.paste(get(n, FULLB, (180, 320)), ((i % 10) * 180, (i // 10) * 334 + 14))
            d.text(((i % 10) * 180 + 2, (i // 10) * 334), f"{n / 30:.1f}", fill="yellow")
        save and S.save(out / f"sheet_{s0:03d}.jpg", quality=85)
    for name, sid, t0, t1, (px, py) in LINES:
        s = B.SHOTS[ids.index(sid)]
        ns = list(range(round(t0 * 30), round(t1 * 30)))
        cols, cw = 15, 160
        S = Image.new("RGB", (cols * cw, ((len(ns) + cols - 1) // cols) * (cw + 14)), "black"); d = ImageDraw.Draw(S)
        for i, n in enumerate(ns):
            bx, by, bw, bh = B.cam_box(s, min(max(n / 30, s["a"]), s["b"] - 1e-6))
            ox = (px / 941 * 100 - bx) / bw * W; oy = (py / 1672 * 100 - by) / bh * H
            half = int(150 * 100 / bw)
            x0 = int(max(0, min(W - 2 * half, ox - half))); y0 = int(max(0, min(H - 2 * half, oy - half)))
            S.paste(get(n, (x0, y0, x0 + 2 * half, y0 + 2 * half), (cw, cw)), ((i % cols) * cw, (i // cols) * (cw + 14)))
            d.text(((i % cols) * cw + 2, (i // cols) * (cw + 14) + cw), f"{n / 30:.2f} v{FLAP[n] if n < len(FLAP) else 0}", fill="yellow")
        save and S.save(out / f"lip_{name.replace(' ', '_')}.jpg", quality=85)


sheets(False)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
for n in range(N):
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    if n in REQ:
        a = Image.fromarray(np.frombuffer(buf, np.uint8).reshape(H, W, 3))
        for box, size in REQ[n]:
            GOT[(n, box, size)] = a.crop(box).resize(size, Image.LANCZOS)
p.kill()
sheets(True)
print("ok")
