"""Sobs pilot: the soft mask (plate px, 0..1) of what may move in S2-16c: his neck, shoulders, back and arms, and her
hand on his far shoulder (it rides the shoulder). His HEAD stays the plate (it is pinned on her shoulder under her
hand; the model lifts it and in one clip even turned his face out), and so do her hand on his head, her forearm, her
face, hair, braid, saree and the room. The static things sit IN FRONT of what moves (hair over the neck, her forearm
over his t-shirt), so the mask edge there is a real overlap edge: his body slides up under them.
Run with .venv-parler:  python masks.py  -> work/mask.png + work/mask-view.png"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parents[2] / "board" / "frames"
PLATE = "S2-16c"

# the moving set, plate px, clockwise from above her hand on his shoulder. On the room side it runs about 20 px
# outside the outline (room for the lift); under his hair and along her forearm it runs ON the overlap edge; beside
# her saree it runs about 18 px into the saree (his body leans up to 12 px toward her).
BODY = [(160, 667), (230, 660), (330, 662), (362, 666),
        (366, 690), (380, 724), (403, 733), (435, 745), (465, 745),            # under his hair
        (473, 763), (479, 792), (481, 808), (500, 858), (527, 957),            # along her hand, bangles, forearm
        (533, 972), (552, 986), (556, 1060), (552, 1125), (562, 1150), (604, 1200), (612, 1285),   # beside her saree
        (40, 1285), (18, 1085), (26, 990), (78, 860), (94, 800), (90, 740), (104, 690)]
BOTTOM = (1200, 1270)             # fades out over these rows: his hips and hands do not move


def poly(size, pts):
    im = Image.new("L", size, 0)
    ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.asarray(im, np.float32) / 255


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def build():
    plate = np.asarray(Image.open(FRAMES / f"{PLATE}.png").convert("RGB"))
    H, W = plate.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = poly((W, H), BODY)
    m = m * (1 - smooth((yy - BOTTOM[0]) / (BOTTOM[1] - BOTTOM[0])))
    m = np.clip(nd.gaussian_filter(m.astype(np.float32), 2.0), 0, 1)
    return m, plate


if __name__ == "__main__":
    m, plate = build()
    Image.fromarray((m * 255).astype(np.uint8)).save(HERE / "work" / "mask.png")
    v = plate.astype(np.float32) * (0.3 + 0.7 * m[..., None])
    v[(m > 0.45) & (m < 0.55)] = (0, 255, 0)
    Image.fromarray(v.astype(np.uint8)).crop((0, 430, 812, 1298)).save(HERE / "work" / "mask-view.png")
    print("mask px", int((m > 0.5).sum()))
