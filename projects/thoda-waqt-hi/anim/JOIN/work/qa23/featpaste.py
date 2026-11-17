"""Features-only paste (worker qa23): a Codex edit of a face CROP, scaled back, registered on the target plate by a
shift/scale search on the region around the eyes, colour-matched on a ring, pasted inside one feathered ellipse.
Head locked: nothing outside the ellipse changes."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def load(p, mode="RGB"):
    return np.asarray(Image.open(p).convert(mode), np.float32)


def register(src, tgt, rect, shifts=8, scales=(0.98, 0.99, 1.0, 1.01, 1.02)):
    """src, tgt: float RGB, same size (the crop). Best (scale, dx, dy) of src onto tgt over rect (x0,y0,x1,y1)."""
    x0, y0, x1, y1 = rect
    tg = tgt.mean(2)[y0:y1, x0:x1]
    best = None
    h, w = src.shape[:2]
    for s in scales:
        im = Image.fromarray(np.clip(src, 0, 255).astype(np.uint8)).resize((round(w * s), round(h * s)), Image.LANCZOS)
        a = np.asarray(im, np.float32)
        ox, oy = (a.shape[1] - w) // 2, (a.shape[0] - h) // 2
        for dy in range(-shifts, shifts + 1):
            for dx in range(-shifts, shifts + 1):
                ys, xs = y0 + oy + dy, x0 + ox + dx
                if ys < 0 or xs < 0 or ys + (y1 - y0) > a.shape[0] or xs + (x1 - x0) > a.shape[1]:
                    continue
                e = np.abs(a[ys:ys + y1 - y0, xs:xs + x1 - x0].mean(2) - tg).mean()
                if best is None or e < best[0]:
                    best = (e, s, dx, dy)
    e, s, dx, dy = best
    im = Image.fromarray(np.clip(src, 0, 255).astype(np.uint8)).resize((round(w * s), round(h * s)), Image.LANCZOS)
    a = np.asarray(im, np.float32)
    ox, oy = (a.shape[1] - w) // 2 + dx, (a.shape[0] - h) // 2 + dy
    out = tgt.copy()
    ya, xa = max(0, -oy), max(0, -ox)
    yb, xb = min(h, a.shape[0] - oy), min(w, a.shape[1] - ox)
    out[ya:yb, xa:xb] = a[ya + oy:yb + oy, xa + ox:xb + ox]
    return out, dict(err=round(float(e), 2), scale=s, dx=dx, dy=dy)


def ellipse_mask(size, box, feather):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse(box, fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)), np.float32)[..., None] / 255


def colour_match(src, tgt, m):
    """Per-channel gain/offset so src matches tgt on the ring just inside the mask edge (0.1 < m < 0.6)."""
    ring = (m[..., 0] > 0.1) & (m[..., 0] < 0.6)
    out = src.copy()
    for c in range(3):
        a, b = src[..., c][ring], tgt[..., c][ring]
        out[..., c] = (src[..., c] - a.mean()) * (b.std() / max(a.std(), 1e-3)) + b.mean()
    return out


def paste(plate_path, codex_crop_path, crop, ell, feather, reg_rect, out_path, match=True):
    """crop = (x, y, s) on the plate; ell = ellipse box in crop px; reg_rect in crop px."""
    P = load(plate_path)
    x, y, s = crop
    tgt = P[y:y + s, x:x + s]
    src = np.asarray(Image.open(codex_crop_path).convert("RGB").resize((s, s), Image.LANCZOS), np.float32)
    al, info = register(src, tgt, reg_rect)
    m = ellipse_mask((s, s), ell, feather)
    if match:
        al = colour_match(al, tgt, m)
    P2 = P.copy()
    P2[y:y + s, x:x + s] = tgt * (1 - m) + al * m
    Image.fromarray(np.clip(P2 + 0.5, 0, 255).astype(np.uint8)).save(out_path)
    return info
