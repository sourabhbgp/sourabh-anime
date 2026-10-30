"""Our own drawn phone UI for hook v11.2's last shot (PV, his POV on the phone): a recent-calls list, Latin text only.
Row 1: "Mummy", her small round face (brand/characters/mummy-beta-sheet.png), "Missed call", "8:04 AM" (the ordinary
call that woke him). Row 2: "Nani", her small round photo (brand/characters/nani/nani-sheet.png, alive, normal),
"Missed call", "3:12 AM", in red. Fonts: DejaVu Sans (free, bundled with matplotlib). No real app's look or name.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/ui_v112.py   # writes out/frames/v112/ui.png
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import matplotlib

ROOT = Path(__file__).resolve().parents[4]
CH = ROOT / "brand/characters"
FONTS = Path(matplotlib.__file__).parent / "mpl-data/fonts/ttf"
F_REG, F_BOLD = FONTS / "DejaVuSans.ttf", FONTS / "DejaVuSans-Bold.ttf"
FACES = {"Mummy": (CH / "mummy-beta-sheet.png", (80, 40, 250, 210)),
         "Nani": (CH / "nani/nani-sheet.png", (515, 955, 765, 1205))}
RED = (255, 69, 58)
BG = (14, 15, 18)
ROW_Y = {"Mummy": 0.23, "Nani": 0.39}  # row centres as a fraction of the UI height (for the camera push)


def avatar(name, d):
    p, box = FACES[name]
    im = Image.open(p).convert("RGB").crop(box).resize((d, d), Image.LANCZOS)
    m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, d * 4 - 1, d * 4 - 1], fill=255)
    out = Image.new("RGBA", (d, d))
    out.paste(im, (0, 0), m.resize((d, d), Image.LANCZOS))
    return out


def missed_icon(dr, x, y, s, col):
    """a small arrow down-left with a tail: our own simple 'missed' glyph"""
    w = max(2, s // 7)
    dr.line([(x + s, y), (x + s * 0.25, y + s * 0.75)], fill=col, width=w)
    dr.line([(x + s * 0.25, y + s * 0.75), (x + s * 0.25, y + s * 0.3)], fill=col, width=w)
    dr.line([(x + s * 0.25, y + s * 0.75), (x + s * 0.7, y + s * 0.75)], fill=col, width=w)


def call_log(w=720, h=1560, highlight=0.0):
    im = Image.new("RGBA", (w, h), BG + (255,))
    dr = ImageDraw.Draw(im)
    u = w / 720
    f = lambda path, px: ImageFont.truetype(str(path), int(px * u))  # noqa: E731
    dr.text((44 * u, 40 * u), "8:05", font=f(F_BOLD, 32), fill=(235, 235, 240))
    dr.text((44 * u, 110 * u), "Recents", font=f(F_BOLD, 64), fill=(245, 245, 248))
    dr.line([(30 * u, 215 * u), (w - 30 * u, 215 * u)], fill=(48, 50, 56), width=max(1, int(2 * u)))
    if highlight > 0:  # a soft lighter band behind the Nani row
        cy = ROW_Y["Nani"] * h
        band = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(band).rounded_rectangle([14 * u, cy - 118 * u, w - 14 * u, cy + 118 * u], radius=int(26 * u),
                                               fill=(60, 30, 32, int(255 * highlight)))
        im.alpha_composite(band)
    rows = [("Mummy", "8:04 AM", (245, 245, 248), (170, 172, 180)), ("Nani", "3:12 AM", RED, RED)]
    for name, t, name_col, sub_col in rows:
        cy = ROW_Y[name] * h
        d = int(160 * u)
        im.alpha_composite(avatar(name, d), (int(30 * u), int(cy - d / 2)))
        x = 30 * u + d + 26 * u
        dr.text((x, cy - 78 * u), name, font=f(F_BOLD, 66), fill=name_col)
        missed_icon(dr, x, cy + 16 * u, int(38 * u), sub_col)
        dr.text((x + 50 * u, cy + 8 * u), "Missed call", font=f(F_REG, 42), fill=sub_col)
        tf = f(F_REG, 40)
        tw = dr.textlength(t, font=tf)
        dr.text((w - 30 * u - tw, cy + 62 * u), t, font=tf, fill=(170, 172, 180))
        dr.line([(x, cy + 120 * u), (w - 30 * u, cy + 120 * u)], fill=(40, 42, 48), width=max(1, int(2 * u)))
    return im


def find_screen(panel, seed, tol=14):
    """the blank screen in a drawing: the region connected to `seed` (a point on the screen) whose colour stays within
    `tol` of the seed's; returns its four corners (TL, TR, BR, BL)"""
    from scipy import ndimage
    a = np.asarray(panel.convert("RGB")).astype(np.float32)
    sx, sy = seed
    ref = a[sy - 10:sy + 10, sx - 10:sx + 10].reshape(-1, 3).mean(0)
    m = np.abs(a - ref).max(2) < tol
    m = ndimage.binary_opening(m, iterations=2)
    lab, _ = ndimage.label(m)
    reg = lab == lab[sy, sx]
    reg = ndimage.binary_fill_holes(reg)
    ys, xs = np.nonzero(reg)
    s, d = xs + ys, xs - ys
    return [(xs[s.argmin()], ys[s.argmin()]), (xs[d.argmax()], ys[d.argmax()]),
            (xs[s.argmax()], ys[s.argmax()]), (xs[d.argmin()], ys[d.argmin()])]


def _coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def place(panel, ui, quad, inset=0.0):
    """the UI perspective-mapped onto the screen quad of the drawing (RGB in, RGB out), a soft screen glow kept"""
    w, h = ui.size
    q = np.array(quad, float)
    c = q.mean(0)
    q = c + (q - c) * (1 - inset)
    co = _coeffs([tuple(p) for p in q], [(0, 0), (w, 0), (w, h), (0, h)])
    warped = ui.transform(panel.size, Image.PERSPECTIVE, co, resample=Image.BICUBIC)
    m = Image.new("L", panel.size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in q], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.2))
    out = panel.convert("RGB").copy()
    out.paste(warped.convert("RGB"), (0, 0), m)
    return out


if __name__ == "__main__":
    o = ROOT / "projects/everyday-ai-nani-ghost-hi/out/frames/v112"
    o.mkdir(parents=True, exist_ok=True)
    call_log().save(o / "ui.png")
    print(o / "ui.png")
