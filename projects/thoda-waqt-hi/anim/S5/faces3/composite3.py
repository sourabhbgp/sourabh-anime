"""S5-04 laugh states with OPEN eyes (QA B8) for him04, a04 and b04, pasted through ONE fixed feathered mask per face.

Every state = the plate crop, with EYES (eyes + brows region, EYE poly) always from the picked eyes-open base
(work/fit/<face>-eo-<pick>.png) so the eyes never flicker between mouth states, and the MOUTH (faces2's lower-face
poly) from that state's mouth edit (work/fit/<face>-<state>.png; for "wide" the eyes base itself). Tone: ring
median + soft shading match as faces2/composite.py. Out: states/<face>-<state>.png (RGBA crop size, place at
faces2/boxes.json xy), work/mask-<face>.png. Run: .venv-parler/bin/python composite3.py <face> <pick> [states...]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "faces2"))
from composite import POLY, shade_match  # noqa: E402  (faces2's lower-face masks)
EYE = {
    "him04": [(68, 108), (95, 96), (128, 92), (140, 82), (172, 82), (182, 100), (174, 124), (152, 128), (132, 142),
              (110, 150), (80, 150), (66, 132)],
    "a04": [(58, 106), (80, 96), (118, 98), (132, 90), (168, 88), (176, 110), (172, 140), (152, 150), (126, 160),
            (90, 165), (66, 158), (56, 136)],
    "b04": [(78, 98), (128, 96), (138, 112), (136, 138), (115, 146), (88, 146), (80, 132)],
}


def poly_mask(pts, s):
    im = Image.new("L", (s, s), 0)
    ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.asarray(im) > 0


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def tone(crop, e, region):
    ring = nd.binary_dilation(region, iterations=10) & ~region
    return e + np.median((crop - e)[ring], 0)[None, None, :]


def build(face, pick, states):
    crop = load(HERE.parent / "faces2/crops" / f"{face}.png")
    s = crop.shape[0]
    me, mm = poly_mask(EYE[face], s), poly_mask(POLY[face], s)
    ae = np.clip(nd.gaussian_filter(me.astype(np.float32), 2.5) * 1.15, 0, 1)
    am = np.clip(nd.gaussian_filter(mm.astype(np.float32), 3.0) * 1.15, 0, 1)
    a = np.maximum(ae, am)
    Image.fromarray((a * 255).astype(np.uint8)).save(HERE / "work" / f"mask-{face}.png")
    eyes = shade_match(crop, tone(crop, load(HERE / "work/fit" / f"{face}-eo-{pick}.png"), me | mm))
    out = {}
    for st in states:
        src = eyes if st == "wide" else shade_match(crop, tone(crop, load(HERE / "work/fit" / f"{face}-{st}.png"), me | mm))
        inner = src * (1 - ae[..., None]) + eyes * ae[..., None]       # eyes always from the picked base
        comp = crop * (1 - a[..., None]) + inner * a[..., None]
        Image.fromarray(np.dstack([comp, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(
            HERE / "states" / f"{face}-{st}.png")
        out[st] = comp
    print(face, pick, list(out))
    return out


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3:] or ["wide"])
