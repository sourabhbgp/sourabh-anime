"""S1 v12 (worker qa1, 2026-11-17): the plates changed for the QA fixes, built from the Codex edits in art/.

Every edit pastes back ONLY the changed region (a diff mask inside a fixed region, dilated and feathered) onto the
original plate, after registering the Codex picture to it (the best whole-pixel shift):
  S1-07t   (B7)  his two hands flat on the thighs (art/07t-flat-crop.png, a 2:3 crop edit)
  S1-06af  (S6)  S1-06a with his right hand a tight fist (art/06a-fist-crop.png)
  S1-06ah  (S6)  S1-06a with the fist loosening (art/06a-half-crop.png)
  S1-08gh  (N1)  the half-curled grip between S1-08ga and S1-08gb (art/S1-08gh-raw.png)
  S1-05jb, S1-05jc2, S1-05jd2 (S4) his bare legs and flip-flops kept beside her boot (art/S1-05jb-feet-raw.png)
  S1-05ta  (S3)  174 px of road outpainted on the right (art/05ta-out-raw.png), so the camera can move right
Output: plates/<name>.png and sheets/<name>-before-after.jpg.  Run: python build_plates.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
FR = PROJ / "board" / "frames"
SETTLE = HERE.parent / "settle"
ART = HERE / "art"
OUT = HERE / "plates"
SHEETS = HERE / "sheets"
OUT.mkdir(exist_ok=True)
SHEETS.mkdir(exist_ok=True)


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def register(orig, new, region, r=10):
    """Whole-pixel (dx, dy) so that new[y, x] ~ orig[y + dy, x + dx] inside region (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = region
    b = new[y0:y1, x0:x1].mean(-1)
    best = None
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            a = orig[y0 + dy:y1 + dy, x0 + dx:x1 + dx].mean(-1)
            e = float(np.abs(a - b).mean())
            if best is None or e < best[0]:
                best = (e, dx, dy)
    return best


def shift(img, dx, dy):
    """img moved by (dx, dy) so that its pixel (x, y) lands on (x + dx, y + dy) (edges repeated)."""
    return nd.shift(img, (dy, dx, 0), order=0, mode="nearest")


def diff_mask(a, b, region, thr=18.0, grow=6, feather=3.0):
    x0, y0, x1, y1 = region
    d = np.abs(a - b).max(-1)
    m = np.zeros(d.shape, bool)
    m[y0:y1, x0:x1] = d[y0:y1, x0:x1] > thr
    m = nd.binary_opening(m, iterations=1)
    m = nd.binary_closing(m, iterations=4)
    m = nd.binary_fill_holes(m)
    lab, n = nd.label(m)
    if n:
        sizes = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 60])
    m = nd.binary_dilation(m, iterations=grow)
    box = np.zeros(d.shape, np.float32)
    box[y0:y1, x0:x1] = 1
    soft = nd.gaussian_filter(m.astype(np.float32), feather)
    return np.clip(soft * nd.gaussian_filter(box, feather), 0, 1)


def paste(orig, new, mask):
    return orig * (1 - mask[..., None]) + new * mask[..., None]


def save(arr, name):
    Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(OUT / f"{name}.png")


def sheet(name, before, after, crop, scale=2.0):
    x0, y0, x1, y1 = crop
    w, h = int((x1 - x0) * scale), int((y1 - y0) * scale)
    im = Image.new("RGB", (2 * w + 10, h + 26), "black")
    for i, (lab, a) in enumerate((("before", before), ("after", after))):
        p = Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).crop(crop).resize((w, h), Image.LANCZOS)
        im.paste(p, (i * (w + 10), 26))
        ImageDraw.Draw(im).text((i * (w + 10) + 6, 6), f"{name} {lab}", fill="yellow")
    im.save(SHEETS / f"{name}-before-after.jpg", quality=90)


def crop_edit(plate, art, box, region, thr=18.0, grow=6):
    """A 2:3 crop edit (box in plate px) put back at the crop's size, registered, pasted in region (plate px)."""
    x0, y0, x1, y1 = box
    small = np.asarray(Image.open(art).convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
    big = plate.copy()
    big[y0:y1, x0:x1] = small
    rx0, ry0, rx1, ry1 = region
    e, dx, dy = register(plate, big, (x0 + 15, y0 + 15, x1 - 15, y1 - 15), r=6)
    big = shift(big, -dx, -dy) if (dx or dy) else big
    big[:y0], big[y1:], big[:, :x0], big[:, x1:] = plate[:y0], plate[y1:], plate[:, :x0], plate[:, x1:]
    m = diff_mask(plate, big, region, thr, grow)
    print(f"  {Path(art).name}: shift {dx},{dy} (err {e:.1f}), mask px {int((m > 0.5).sum())}")
    return paste(plate, big, m), m


def main():
    # B7: S1-07t hands flat
    p = load(FR / "S1-07t.png")
    out, _ = crop_edit(p, ART / "07t-flat-crop.png", (250, 840, 490, 1200), (285, 1040, 445, 1165))
    save(out, "S1-07t")
    sheet("S1-07t", p, out, (250, 940, 490, 1200), 3.0)

    # S6: S1-06a fist and loosening
    p = load(FR / "S1-06a.png")
    for tag, art in (("f", "06a-fist-crop.png"), ("h", "06a-half-crop.png")):
        out, _ = crop_edit(p, ART / art, (100, 1180, 360, 1570), (130, 1300, 330, 1560))
        save(out, f"S1-06a{tag}")
        sheet(f"S1-06a{tag}", p, out, (100, 1180, 360, 1570), 2.0)

    # N1: S1-08gh, the half-curled grip (Codex edit of S1-08ga)
    p = load(FR / "S1-08ga.png")
    raw = load(ART / "S1-08gh-raw.png")
    e, dx, dy = register(p, raw, (60, 200, 880, 1500))
    raw = shift(raw, -dx, -dy) if (dx or dy) else raw
    m = diff_mask(p, raw, (0, 650, 941, 1400), thr=22.0, grow=10, feather=5.0)
    print(f"  S1-08gh: shift {dx},{dy} (err {e:.1f}), mask px {int((m > 0.5).sum())}")
    out = paste(p, raw, m)
    save(out, "S1-08gh")
    sheet("S1-08gh", p, out, (0, 600, 941, 1400), 1.0)

    # S4: his legs and flip-flops kept in S1-05jb and the two settle drawings (their rows above 190 are jb's own)
    jb = load(FR / "S1-05jb.png")
    raw = np.asarray(Image.open(ART / "S1-05jb-feet-raw.png").convert("RGB").resize(jb.shape[1::-1], Image.LANCZOS), np.float32)
    e, dx, dy = register(jb, raw, (12, 330, 929, 1300))
    raw = shift(raw, -dx, -dy) if (dx or dy) else raw
    ja = load(FR / "S1-05ja.png")
    legs_region = (230, 0, 560, 330)
    m = diff_mask(jb, raw, legs_region, thr=30.0, grow=4, feather=2.5)
    print(f"  S1-05jb feet: shift {dx},{dy} (err {e:.1f}), mask px {int((m > 0.5).sum())}")
    for name, src in (("S1-05jb", FR / "S1-05jb.png"), ("S1-05jc2", SETTLE / "S1-05jc2.png"),
                      ("S1-05jd2", SETTLE / "S1-05jd2.png")):
        q = load(src)
        out = paste(q, raw, m)
        save(out, name)
        if name == "S1-05jb":
            sheet(name, q, out, (150, 0, 700, 420), 1.4)
    sheet("S1-05ja-vs-jb", ja, paste(jb, raw, m), (150, 0, 700, 420), 1.4)

    # S3: S1-05ta with road outpainted on the right (the plate is 1115 wide; the builder keeps x offset 0)
    p = load(FR / "S1-05ta.png")
    raw = np.asarray(Image.open(ART / "05ta-out-raw.png").convert("RGB").resize((1115, 1672), Image.LANCZOS),
                     np.float32)
    e, dx, dy = register(np.pad(p, ((0, 0), (0, 174), (0, 0)), mode="edge"), raw, (600, 200, 930, 1600))
    raw = shift(raw, dx, dy)
    wide = raw.copy()
    seam = np.clip((np.arange(1115) - 925) / 16.0, 0, 1)[None, :, None]     # original to x 925, blend to 941
    wide[:, :941] = p * (1 - seam[:, :941]) + raw[:, :941] * seam[:, :941]
    print(f"  S1-05ta outpaint: shift {dx},{dy} (err {e:.1f})")
    save(wide, "S1-05ta")
    sheet("S1-05ta", np.pad(p, ((0, 0), (0, 174), (0, 0))), wide, (560, 300, 1115, 1500), 0.8)


if __name__ == "__main__":
    main()
