"""Walk pilot step 1: the clean plate of S3-06 (him painted out). Codex painted him out of the whole picture; only the
area of his figure (+ his shadow, grown) is taken from it, so every pixel outside that soft mask is the plate's own.
  python clean.py   -> in/S3-06-clean.png, work/him-mask.png, work/clean-check.png, work/clean-checks.json"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
PLATE = HERE.parents[2] / "board" / "frames" / "S3-06.png"
BOX = (150, 780, 400, 1250)          # plate px around him (x0, y0, x1, y1)
LEGS = [(205, 1050), (300, 1050), (372, 1178), (374, 1206), (306, 1224), (250, 1234), (174, 1234), (174, 1188)]


def load(p, size=(941, 1672)):
    im = Image.open(p).convert("RGB")
    if im.size != size:                     # Codex edits come back 1 px short now and then
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32)


def shift_of(a, b, box):
    """Integer shift (dy, dx) that best puts b onto a in box, searched +-6 px (mean abs error)."""
    x0, y0, x1, y1 = box
    best = None
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            e = np.abs(a[y0:y1, x0:x1] - b[y0 + dy:y1 + dy, x0 + dx:x1 + dx]).mean()
            if best is None or e < best[0]:
                best = (e, dy, dx)
    return best


def main():
    plate = load(PLATE)
    res = {}
    out = None
    for tag in sys.argv[1:] or ["a", "b"]:
        c = load(HERE / "in" / f"S3-06-clean-{tag}.png")
        # register on the ring around him (bench, wall, pavement), not on him
        ring_box = (110, 760, 440, 1270)
        e, dy, dx = shift_of(plate, c, ring_box)
        c = np.roll(c, (-dy, -dx), axis=(0, 1))
        x0, y0, x1, y1 = BOX
        d = np.abs(plate - c).max(2)
        him = np.zeros(d.shape, bool)
        him[y0:y1, x0:x1] = d[y0:y1, x0:x1] > 40
        him = nd.binary_opening(him, iterations=1)
        lab, n = nd.label(him)
        sizes = nd.sum(him, lab, range(1, n + 1))
        keep = np.isin(lab, 1 + np.flatnonzero(sizes > 400))
        keep = nd.binary_fill_holes(nd.binary_closing(keep, iterations=6))
        # his legs are close to the pavement in colour: the difference misses the back calf, so a drawn polygon too
        from PIL import ImageDraw
        legs = Image.new("L", (d.shape[1], d.shape[0]), 0)
        ImageDraw.Draw(legs).polygon(LEGS, fill=255)
        keep |= np.asarray(legs) > 0
        grown = nd.binary_dilation(keep, iterations=10)
        m = np.clip(nd.gaussian_filter(grown.astype(np.float32), 3.0) * 1.3, 0, 1)
        comp = plate * (1 - m[..., None]) + c * m[..., None]
        ring = (m > 0.02) & (m < 0.98)
        seam = float(np.abs(comp - plate).mean(2)[ring & ~nd.binary_dilation(keep, iterations=4)].mean())
        outside = float(np.abs(comp - plate).max(2)[m == 0].max())
        res[tag] = dict(shift=[int(dy), int(dx)], ring_err=round(float(e), 2), mask_px=int((m > 0.5).sum()),
                        seam_ring_mean_abs=round(seam, 2), outside_max_abs=outside)
        Image.fromarray(np.clip(comp + 0.5, 0, 255).astype(np.uint8)).save(HERE / "work" / f"clean-{tag}.png")
        Image.fromarray((m * 255).astype(np.uint8)).save(HERE / "work" / f"him-mask-{tag}.png")
    print(json.dumps(res))
    (HERE / "work" / "clean-checks.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()


def finish(tag="a2", hole=None):
    """The chosen clean plate + a clone patch over a faint ghost line Codex left on the pavement (hole, plate px):
    the source is the shift (searched over the pavement) whose pixels best match the hole's surrounding ring."""
    c = load(HERE / "work" / f"clean-{tag}.png")
    if hole is None:
        return _save(c, tag)
    x0, y0, x1, y1 = hole
    pad = 6
    ring = np.ones((y1 - y0 + 2 * pad, x1 - x0 + 2 * pad), bool)
    ring[pad:-pad, pad:-pad] = False
    tgt = c[y0 - pad:y1 + pad, x0 - pad:x1 + pad]
    best = None
    for dy in range(-30, 31, 2):
        for dx in range(20, 140, 2):
            src = c[y0 - pad + dy:y1 + pad + dy, x0 - pad + dx:x1 + pad + dx]
            e = np.abs(src - tgt).mean(2)[ring].mean()
            if best is None or e < best[0]:
                best = (e, dy, dx)
    e, dy, dx = best
    yy, xx = np.mgrid[y0 - pad:y1 + pad, x0 - pad:x1 + pad]
    w = np.clip(np.minimum.reduce([xx - (x0 - pad), (x1 + pad - 1) - xx, yy - (y0 - pad), (y1 + pad - 1) - yy]) / pad,
                0, 1)[..., None]
    c[y0 - pad:y1 + pad, x0 - pad:x1 + pad] = tgt * (1 - w) + c[y0 - pad + dy:y1 + pad + dy,
                                                                 x0 - pad + dx:x1 + pad + dx] * w
    _save(c, tag, [dy, dx], e)


def _save(c, tag, shift=None, e=0.0):
    plate = load(PLATE)
    m = np.asarray(Image.open(HERE / "work" / f"him-mask-{tag}.png"), np.float32) / 255
    c = plate * (1 - m[..., None]) + c * m[..., None]          # outside his mask: the plate, exactly
    Image.fromarray(np.clip(c + 0.5, 0, 255).astype(np.uint8)).save(HERE / "in" / "S3-06-clean.png")
    out = float(np.abs(c - plate).max(2)[m == 0].max())
    print(dict(patch_shift=shift, patch_ring_err=round(float(e), 2), outside_mask_max_abs=out))
