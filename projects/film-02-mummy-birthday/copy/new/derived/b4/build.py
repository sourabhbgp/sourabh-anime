#!/usr/bin/env python3
"""b4: screen quads, masks, glow polygons for b-s7 and s8 on the NEW art. Writes masks to this folder and
patch_data.json (read by patch.py, which edits video/wide/<sid>.html after tools/to_wide.py)."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__)); COPY = os.path.abspath(os.path.join(HERE, "../../.."))
K = max(1920 / 1672, 1080 / 941); CY = (941 * K - 1080) / 2
def fr(p): return (p[0] * K, p[1] * K - CY)

def homography(src, dst):
    A = []; b = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return np.append(h, 1).reshape(3, 3)

def matrix3d(M, s, tx, ty):
    """M: local -> NEW frame px. Express in hd px of an .hdsp whose own transform is translate(tx,ty) scale(s)."""
    Ainv = np.array([[1 / s, 0, -tx / s], [0, 1 / s, -ty / s], [0, 0, 1]])
    N = Ainv @ M; N = N / N[2, 2]
    v = [N[0, 0], N[1, 0], 0, N[2, 0], N[0, 1], N[1, 1], 0, N[2, 1], 0, 0, 1, 0, N[0, 2], N[1, 2], 0, 1]
    return "matrix3d(" + ",".join(f"{x:.9g}" for x in v) + ")"

def to_hd(pt_art, s, tx, ty):
    f = fr(pt_art); return ((f[0] - tx) / s, (f[1] - ty) / s)

def mask(art, quad, out, hdw, hdh, s, tx, ty, kind):
    a = np.array(Image.open(f"{COPY}/new/w/{art}.png").convert("RGB")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > 200) & (g > 140) & (b - r > 50)
    lab, n = ndi.label(m)
    cx = int(np.mean([p[0] for p in quad])); cy = int(np.mean([p[1] for p in quad]))
    l = lab[cy, cx]
    assert l > 0, (art, "centre not on the screen")
    m = ndi.binary_fill_holes(ndi.binary_closing(lab == l, iterations=3))
    m = ndi.binary_dilation(m, iterations=1)
    im = Image.fromarray((m * 255).astype("uint8")).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(0.7))
    im = im.transform((hdw, hdh), Image.AFFINE, (s / K, 0, tx / K, 0, s / K, (ty + CY) / K), Image.BILINEAR)
    rgba = Image.merge("RGBA", (im, im, im, im)); rgba.save(f"{HERE}/{out}")

MON = [(1016, 333), (1186, 302), (1175, 527), (1010, 494)]       # s7a-game-b and s7a-freeze (same room, same monitor)
MON_F = [(1387, 214), (1628, 155), (1600, 552), (1371, 498)]    # s7a-freeze (redrawn closer 00:10, quad re-measured by finisher)
MON_G = [(1490, 264), (1710, 221), (1710, 509), (1490, 482)]      # s7b-guilt2 (redrawn closer 02:09; monitor runs off the right edge, far corners extrapolated)
PHONE = [(350, 514), (496, 477), (644, 671), (491, 708)]          # s7a-phone
DESKPH = [(958, 647), (1020, 643), (1064, 668), (998, 675)]       # lit phone on the desk (s7a-game-b)
DESKPH_F = [(934, 780), (1020, 771), (1108, 822), (1010, 833)]   # lit phone on the desk (s7a-freeze, redrawn)
W, H = 2133, 1200
D = {}
# shot -> (hd transform s,tx,ty), hd size
HD = {"a": (0.751762, -1.27, 0, 1440, 2554), "b": (0.751762, -1.27, 0, 1440, 2554),
      "c": (0.75, 0, -14.25, 1440, 2598), "h": (0.75, 0, -14.25, 1440, 2598), "gu": (0.75, 0, -14.25, 1440, 2598)}
PW = 1920 / (1440 * 0.75)   # wrapper scale: the hdsp (1440 hd wide) must cover the whole 16:9 frame
def quadf(q): return [fr(p) for p in q]
for sh, art, quad, out, w, h in [("a", "s7a-game-b", MON, "s7a-game-scr.png", W, H), ("c", "s7a-freeze", MON_F, "s7a-freeze-scr.png", W, H),
                                 ("h", "s7b-guilt2", MON_G, "s7b-guilt2-scr.png", W, H), ("b", "s7a-phone", PHONE, "s7a-phone-scr.png", 600, 1000)]:
    s, tx, ty, hw, hh = HD[sh]; s, tx, ty = s * PW, tx * PW, ty * PW
    Hm = homography([(0, 0), (w, 0), (w, h), (0, h)], quadf(quad))
    D[sh] = {"matrix": matrix3d(Hm, s, tx, ty), "w": w}
    mask(art, quad, out, hw, hh, s, tx, ty, sh)
    if sh == "h": D["gu"] = {"matrix": D["h"]["matrix"], "w": w}
# lit phone on the desk: polygon + glow ellipse in hd px (viewBox 1440x3000 of the svg)
for sh in ("a", "c"):
    s, tx, ty, _, _ = HD[sh]; s, tx, ty = s * PW, tx * PW, ty * PW
    pts = [to_hd(p, s, tx, ty) for p in (DESKPH_F if sh == "c" else DESKPH)]
    cxh = sum(p[0] for p in pts) / 4; cyh = sum(p[1] for p in pts) / 4
    D[sh]["poly"] = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts); D[sh]["ell"] = (round(cxh), round(cyh), 150, 95)
json.dump(D, open(f"{HERE}/patch_data.json", "w"), indent=1)
print(PW)
