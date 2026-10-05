# Bakes S5's text onto the drawn BLANK paper (multiply, paper pixels only: a thumb over the paper keeps its own
# pixels) and copies every S5 panel into video/assets/img/p2/. Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s5/make_art.py
# Deterministic (fixed seeds). Quads are hd panel px [TL, TR, BR, BL] (flood fill of the blank paper, ART-MAP S5).
#  - the card front, in his copy of the child's crayon letters: "HAPPY BIRTHDAY" / "MUMMY" (S4's crayon recipe, red
#    #DE2424, the child's jitter, ONE seed so the tie shot and the close-up carry the same letters)
#  - the card inside, in his GROWN-UP hand, black sketch pen: "MUMY" / "I LUV YOU." / "SOURABH 2-B" (three lines so the ink reads; the child's words and
#    spelling, copied; Patrick Hand, OFL, a little jitter). Two files: the blank page and the written page; make_s5.py
#    reveals the writing line by line (write-on). The line boxes go to video-p2/s5/write-lines.json.
# Reuses S4's helpers (warp, paper, text_canvas ...) from video-p2/s4/make_art.py.
import json, shutil, sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageFont
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "s4"))
import make_art as s4                                     # noqa: E402  (S4's bake helpers)

ROOT = HERE.parents[1]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"
GROWN = str(ROOT / "video/assets/fonts/patrickhand-400.ttf")
PLAIN = ["whisper", "listen", "nod", "cut", "draw"]
HERO_BAND = [(219, 675), (1228, 655), (1248, 903), (210, 918)]
TIE_BAND = [(111, 753), (984, 558), (1046, 783), (159, 982)]
WRITE_Q = [(170, 862), (690, 868), (700, 1330), (182, 1334)]   # inside the left page (142,818 683,825 715,1712 238,1753),
                                                               # above his left thumb; the pen tip rests at about 765,1185
INK = (0x1E, 0x1F, 0x26)

def load(n): return np.asarray(Image.open(ART / f"p2s5-{n}-hd.png").convert("RGB")).astype(float)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"p2s5-{n}.png")

def crayon(a, quad, name, seed=7):
    """S4's crayon() with two lines (the band is about 4:1): his copy of the child's big crooked letters"""
    can, size, _ = s4.text_canvas(["HAPPY BIRTHDAY", "MUMMY"], quad, 0.86, jitter=(6, 0.07, 6), seed=seed, lh=1.0, max_h=0.86)
    m = np.asarray(can, float) / 255
    rng = np.random.default_rng(seed)
    m = ndimage.grey_dilation(m, size=(5, 5)); near = ndimage.gaussian_filter(m, 1.5) > 0.12
    m = np.clip(m + ndimage.gaussian_filter(rng.standard_normal(m.shape), 1.2) * 0.35 - 0.05, 0, 1) * near
    streak = ndimage.rotate(ndimage.gaussian_filter(rng.standard_normal(m.shape), (0.6, 3.0)), 35, reshape=False, mode="reflect")
    tex = np.clip(0.80 + streak * 0.9 + ndimage.gaussian_filter(rng.standard_normal(m.shape), 0.7) * 0.35, 0.15, 1.0)
    m = np.clip(m * tex, 0, 1) * 0.92
    al = np.asarray(s4.warp(Image.fromarray((m * 255).astype(np.uint8)), quad, (a.shape[1], a.shape[0])), float) / 255
    al *= s4.paper(a, 130)
    print(f"{name} card front: cap {s4.cap_px(quad, size):.0f} frame px at scale 1.0")
    L = al[..., None]; shade = np.clip(a.mean(2, keepdims=True) / 235, 0.6, 1.05)
    return a * (1 - L) + (np.array(s4.RED, float)[None, None, :] * shade) * L

def grown_hand(a, seed=31):
    """his grown-up hand: Patrick Hand, a small jitter, black sketch-pen ink (slightly uneven). Returns the written
    panel and the line boxes (panel px) for the write-on."""
    s4.FONT = GROWN
    can, size, _ = s4.text_canvas(["MUMY", "I LUV YOU.", "SOURABH 2-B"], WRITE_Q, 0.94, jitter=(2.5, 0.03, 3), seed=seed, lh=1.12, max_h=0.92)
    s4.FONT = str(ROOT / "video/assets/fonts/gaegu-700.ttf")
    m = ndimage.grey_dilation(np.asarray(can, float) / 255, size=(2, 2))
    rng = np.random.default_rng(seed)
    m = ndimage.gaussian_filter(m * np.clip(0.88 + 0.12 * ndimage.gaussian_filter(rng.standard_normal(m.shape), 1.0), 0.7, 1), 0.5)
    al = np.asarray(s4.warp(Image.fromarray((m * 255).astype(np.uint8)), WRITE_Q, (a.shape[1], a.shape[0])), float) / 255
    al *= s4.paper(a)
    print(f"card inside (grown-up hand): cap {s4.cap_px(WRITE_Q, size):.0f} frame px at scale 1.0")
    # the three line boxes: rows with ink, split at the widest gap
    rows = np.nonzero(al.max(1) > 0.2)[0]; cuts = sorted(np.argsort(np.diff(rows))[-2:])
    lines = [rows[:cuts[0] + 1], rows[cuts[0] + 1:cuts[1] + 1], rows[cuts[1] + 1:]]
    boxes = []
    for r in lines:
        cols = np.nonzero(al[r[0]:r[-1] + 1].max(0) > 0.2)[0]
        boxes.append([int(cols[0]) - 6, int(r[0]) - 8, int(cols[-1]) + 8, int(r[-1]) + 8])
    return s4.ink(a, al, INK, 0.92), boxes

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n in PLAIN: shutil.copy(ART / f"p2s5-{n}-hd.png", OUT / f"p2s5-{n}.png")
    a = load("write"); save(a, "write0"); w, boxes = grown_hand(a); save(w, "write")
    (HERE / "write-lines.json").write_text(json.dumps({"panel_px_boxes": boxes}))
    print("write-on line boxes (panel px):", boxes)
    save(crayon(load("tie"), TIE_BAND, "tie"), "tie")
    save(crayon(load("card-hero"), HERO_BAND, "hero"), "card-hero")
