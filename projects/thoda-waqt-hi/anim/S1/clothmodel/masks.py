"""Cloth-model pilot: the soft mask (plate px, 0..1) of her hair and her skirt per plate, grown so the cloth has room
to move. Everything outside it stays the original plate pixel. Uses the cut-outs the motion build already has
(motion/shots.py). Run with .venv-parler:  python masks.py  -> work/mask-<plate>.png + work/mask-<plate>-view.png"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "motion"))
FRAMES = HERE.parents[2] / "board" / "frames"
# growth in plate px: (at the pinned end, at the free end), and where the free end is (y range, plate px)
GROW = {"S1-01": dict(hair=(10, 22), skirt=(20, 34)), "S1-03ha": dict(skirt=(14, 32))}
# never model pixels (plate px boxes): her hand on the umbrella, his body
PROTECT = {"S1-01": [(780, 590, 941, 760)], "S1-03ha": [(0, 0, 345, 1672), (660, 40, 760, 190)]}


SKIRT_FULL_01 = [(530, 945), (790, 938), (796, 1060), (800, 1200), (792, 1350), (760, 1362), (700, 1374), (640, 1374),
                 (560, 1357), (478, 1312), (403, 1254), (386, 1215), (430, 1180), (480, 1100), (528, 1000)]


def grow(alpha, lo, hi, ramp):
    """Dilate alpha by lo..hi px: `ramp` (H, W) 0..1 says where the free end is."""
    hard = alpha > 0.3
    d = nd.distance_transform_edt(~hard)
    # the reach at each outside pixel = the reach of the nearest cut-out pixel
    _, (iy, ix) = nd.distance_transform_edt(~hard, return_indices=True)
    reach = lo + (hi - lo) * ramp[iy, ix]
    return np.clip((reach - d) / 6.0 + 0.5, 0, 1) * (d < reach + 3) + hard * 1.0


def build(name, only=None):
    """only: None = every part, or a set like {"hair"} / {"skirt"}."""
    import shots as S, layers as L
    plate = np.asarray(Image.open(FRAMES / f"{name}.png").convert("RGB"))
    H, W = plate.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    parts = {}
    if name == "S1-01":
        c = S.build(name, plate)
        hair = c["flutters"][0].alpha
        # the whole skirt from the jacket's waistband down (the motion build's cut-out is the hem only)
        pf = plate.astype(np.float32)
        r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
        lum = 0.3 * r + 0.59 * g + 0.11 * b
        skirt = S.solid((L.poly_mask((W, H), [SKIRT_FULL_01]) > 0.5) & (r - b > 25) & (lum > 60))
        rr = np.hypot(xx - 660, (yy - 335) * 0.9)
        parts["hair"] = grow(hair, *GROW[name]["hair"], L.smoothstep((rr - 110) / 210))
        parts["skirt"] = grow(skirt, *GROW[name]["skirt"], L.smoothstep((yy - 1000) / 280))
    else:
        c = S.build_v1(name, plate)
        skirt = c["flutters"][0].alpha
        parts["skirt"] = grow(skirt, *GROW[name]["skirt"], L.smoothstep((yy - 520) / 380))
    if only:
        parts = {k: v for k, v in parts.items() if k in only}
    m = np.clip(np.max(np.stack(list(parts.values())), 0), 0, 1)
    for x0, y0, x1, y1 in PROTECT.get(name, []):
        m[y0:y1, x0:x1] = 0
    m = np.clip(nd.gaussian_filter(m.astype(np.float32), 3.0) * 1.15, 0, 1)
    return m, plate


if __name__ == "__main__":
    for name in GROW:
        m, plate = build(name)
        Image.fromarray((m * 255).astype(np.uint8)).save(HERE / "work" / f"mask-{name}.png")
        v = plate.astype(np.float32)
        v = v * (0.35 + 0.65 * m[..., None]) + np.array([255, 0, 255]) * 0.0
        edge = (m > 0.45) & (m < 0.55)
        v[edge] = (0, 255, 0)
        Image.fromarray(v.astype(np.uint8)).save(HERE / "work" / f"mask-{name}-view.png")
        print(name, "mask px", int((m > 0.5).sum()))
