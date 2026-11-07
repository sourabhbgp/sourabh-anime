"""Draft 10: Papa's approved K6 head on the K4 body (every pose that shows his face: base, palm, namaste, tilt).
Body: K4c-<pose>.png (draft 9 composites: room = K4-base in every pose, shirt shifted to F-v1's lavender) with the old
K4 head, hair and ears removed above the neck (K4 head mask grown 6 px, y < NECK_Y) and the room rebuilt there
(diffusion fill from the surrounding room; beside the jaw the nearest room pixel is extended sideways). K4's own
neck and collar stay: the K6 head (k6_matte.py: cut at the jaw line) sits on them, jaw corners on the neck sides.
Head: K6-rgba.png, skin mapped to the K4 hands' levels (one person), mouth / blink patches (k6_faces.py) pasted in
K6 px, then scaled (S, about F-v1's head to shoulder proportion) and placed chin CHIN_SRC -> CHIN_PLATE; the tilt
rotates the whole head about PIVOT (on the neck under the chin), so the mouth turns with it.
Writes video/build/k6/body-<pose>.png (plate px) and place.json; head_layer() / composite() are used by build_v10."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
from k4_compose import diffuse_fill

PROJ = Path(__file__).resolve().parents[2]
K4 = PROJ / "video/build/k4"
OUT = PROJ / "video/build/k6"
S = 0.252                                  # K6 px -> plate px: neck at the jaw corners ~100 px = K4's neck between the collars
CHIN_SRC = np.array([660.0, 1090.0])       # K6 chin bottom (jaw line, k6_matte)
CHIN_PLATE = np.array([460.0, 553.0])      # jaw corners land at y ~529 on the neck sides; K4's chin line is painted out
PIVOT = np.array([460.0, 440.0])           # tilt: the head turns about its centre (as in draft 9), the neck bends
NECK_Y = 532                               # old head removed above this row; K4 neck and collar kept below
# skin levels (10th, 50th percentile per channel): K6 face -> K4 hands
SKIN_K6 = np.array([[214, 100, 30], [253, 140, 50]], np.float32)
SKIN_K4 = np.array([[200, 113, 57], [238, 147, 76]], np.float32)

TILT_MAX = 10.0

def seen_mask(shape):
    """plate px the head layer ever leaves uncovered inside the old head area (any tilt 0..TILT_MAX)."""
    cov = np.ones(shape, np.float32)
    for ang in np.linspace(0, TILT_MAX, 7):
        lay, (x0, y0) = head_layer(0, False, float(ang), sc=1)
        A = np.zeros(shape, np.float32); h, w = lay.shape[:2]
        A[y0:y0 + h, x0:x0 + w] = lay[..., 3]
        cov = np.minimum(cov, A)
    return cov < 0.97

# paper pose (K4-paperup registered on the legs, k4_compose): only the newspaper and Papa are pasted on the base room.
# Paper top edge measured on K4-paperup-reg (brightness step, plate px); sides and bottom from the paper outline.
PAPER_TOP = np.array([(133, 357), (170, 360), (230, 368), (300, 371), (345, 376), (420, 378), (450, 383), (465, 389),
                      (480, 384), (500, 381), (540, 379), (600, 378), (645, 372), (690, 364), (735, 356), (765, 351), (790, 358)], float)
PAPER_POLY = [(128, 352), (795, 352), (750, 885), (455, 925), (150, 875)]
PAPER_PARTS = [(105, 545, 220, 705), (695, 545, 805, 705), (100, 680, 175, 855), (735, 670, 810, 855), (250, 860, 730, 1070)]

def room2legs(pts, shape):
    """points measured on K4-paperup-reg.png (room fit, reg.json) -> the legs-fit frame used for the composite."""
    from k4_compose import fwd, LEGS_FIT
    r = json.loads((K4 / "reg.json").read_text())["paperup"]
    tx, ty, s_, rot = r["tx"], r["ty"], r["scale"], r["rot"]
    H, W = shape; c = np.array([W / 2, H / 2]); a = -np.deg2rad(rot)
    Ri = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    raw = (Ri @ (np.asarray(pts, float) - c - np.array([tx, ty])).T).T / s_ + c
    return fwd(LEGS_FIT["paperup"], raw, H, W)

def paper_mask(shape, base, reg):
    from matplotlib.path import Path as MPath
    sys.path.insert(0, str(Path(__file__).parent))
    from k4_compose import changed_area
    H, W = shape; yy, xx = np.mgrid[0:H, 0:W]
    pt = room2legs(PAPER_TOP, shape); pt = pt[np.argsort(pt[:, 0])]
    top = np.interp(xx, pt[:, 0], pt[:, 1])
    poly = MPath(room2legs(PAPER_POLY, shape)).contains_points(np.c_[xx.ravel(), yy.ravel()]).reshape(H, W)
    poly = ndimage.binary_dilation(poly, iterations=6)
    m = poly & (yy >= top - 1)
    ch = changed_area(base, reg, (95, 330, 840, 1070), thr=20)
    for b in PAPER_PARTS:
        (x0, y0), (x1, y1) = np.round(room2legs([b[:2], b[2:]], shape)).astype(int)
        box = np.zeros((H, W), bool); box[y0:y1, x0:x1] = True
        m |= ch & box & (yy >= top + 4)
    return m

def body_plates():
    from exemplar_fill import fill
    head_b = np.load(K4 / "base-headmask.npy")
    base = np.asarray(Image.open(K4 / "K4c-base.png").convert("RGB")).astype(np.float32)
    H, W = base.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    work = base.copy()
    # K4's chin line and chin shading on the neck (y 536-557): the neck skin below, extended up (under the K6 jaw)
    # repainted as smooth skin (normalised blur of the neck's skin pixels) with a soft shadow under the jaw
    win = (slice(520, 580), slice(400, 516)); sub = work[win]
    Rr, Bb, Ll = sub[..., 0], sub[..., 2], sub.mean(2)
    sk = ((Rr - Bb > 110) & (Ll > 105)).astype(np.float32); sk[:16] = 0      # rows < 536: old chin, not neck
    wsum = ndimage.gaussian_filter(sk, 6)
    sm = np.stack([ndimage.gaussian_filter(sub[..., k] * sk, 6) / np.maximum(wsum, 1e-3) for k in range(3)], -1)
    shade = 1 - 0.10 * np.clip((556 - np.arange(520, 580)) / 20.0, 0, 1)[:, None, None]
    sm = sm * shade
    work[536:558, 416:501] = sm[16:38, 16:101]
    hole = ndimage.binary_dilation(head_b, iterations=6); hole[NECK_Y:] = False
    Rr, Gg, Bb = base[..., 0], base[..., 1], base[..., 2]; Ll = base.mean(2)
    headpx = ((Rr - Bb > 110) & (Gg < 160) & (Ll > 90)) | (Ll < 95)                 # K4 skin and line art
    side = np.zeros((H, W), bool); side[495:NECK_Y] = True
    hole &= ~(side & ~headpx)
    for y in range(495, NECK_Y):                                                     # beside the jaw: sideways
        xs = np.nonzero(hole[y])[0]
        if not len(xs): continue
        L_, R_ = xs.min(), xs.max()
        for x in range(L_, R_ + 1):
            if not hole[y, x]: continue
            if x < 460:
                k = x
                while k > 0 and hole[y, k]: k -= 1
                work[y, x] = work[y, k]
            else:
                k = x
                while k < W - 1 and hole[y, k]: k += 1
                work[y, x] = work[y, k]
    sidefill = hole & side
    hole &= ~side
    filled = diffuse_fill(work, hole)                       # never seen (always under the K6 face); fallback only
    pt = room2legs(PAPER_TOP, (H, W)); pt = pt[np.argsort(pt[:, 0])]
    top = np.interp(xx, pt[:, 0], pt[:, 1])
    seen = hole & (ndimage.binary_dilation(seen_mask((H, W)), iterations=6) | (yy < top + 8))   # + above the paper
    src = np.zeros((H, W), bool); src[170:515, 230:700] = True
    src &= ~ndimage.binary_dilation(hole, iterations=2)
    tmp = filled.copy(); tmp[seen] = 0
    filled = fill(tmp, seen, src, P=9, search=150, xsearch=4)        # vertical: curtain edge and lamp continue
    hole |= sidefill; filled[sidefill] = work[sidefill]
    out_a = ndimage.gaussian_filter(hole.astype(np.float32), 0.6)[..., None]
    chin = np.zeros((H, W), np.float32); chin[536:558, 416:501] = 1
    for ps in ("base", "palm", "namaste"):
        im = np.asarray(Image.open(K4 / f"K4c-{ps}.png").convert("RGB")).astype(np.float32)
        im = im * (1 - chin[..., None]) + work * chin[..., None]
        if ps == "namaste":       # its arms are drawn ~8 levels more saturated than the base hands: to the base levels
            area = np.asarray(Image.open(K4 / "K4c-namaste-area.png")) > 0
            Rr, Bb = im[..., 0], im[..., 2]
            w = (np.clip((Rr - Bb - 90) / 40, 0, 1) * np.clip((Rr - 150) / 40, 0, 1) * ndimage.gaussian_filter(area.astype(np.float32), 2))[..., None]
            lv = np.empty_like(im)
            for k, (xs, ys) in enumerate((([203, 247], [199, 239]), ([110, 146], [111, 145]), ([51, 68], [56, 75]))):
                lv[..., k] = np.interp(im[..., k], np.r_[0, xs, 255], np.r_[0, ys, 255])
            im = im + w * (lv - im)
        out = im * (1 - out_a) + filled * out_a
        Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(OUT / f"body-{ps}.png")
    # paper pose: K4-paperup (registered, shirt shifted like the other poses) pasted on the head-less base room
    from k4_compose import shirt_shift
    from k4_compose import pad, LEGS_FIT
    from k4_register import load, warp
    reg = warp(pad(load("paperup"), H, W), LEGS_FIT["paperup"], (H, W))
    reg, _w = shirt_shift(reg, np.zeros((H, W), bool))
    bb = np.asarray(Image.open(OUT / "body-base.png").convert("RGB")).astype(np.float32)
    pm = paper_mask((H, W), base, reg)
    pa = np.clip(ndimage.gaussian_filter(pm.astype(np.float32), 1.2) * 1.3, 0, 1)[..., None]
    pp = bb * (1 - pa) + reg * pa
    Image.fromarray(np.clip(pp + .5, 0, 255).astype(np.uint8)).save(OUT / "body-paperup.png")
    Image.fromarray(((np.abs(pp - bb).max(2) > 0.5) * 255).astype(np.uint8)).save(OUT / "body-paperup-area.png")
    Image.fromarray((hole * 255).astype(np.uint8)).save(OUT / "body-hole.png")
    Image.fromarray((seen * 255).astype(np.uint8)).save(OUT / "body-seen.png")

_SRC = {}
def _src():
    if not _SRC:
        rgba = np.asarray(Image.open(OUT / "K6-rgba.png")).astype(np.float32)
        _SRC["rgb"], _SRC["a"] = rgba[..., :3], rgba[..., 3] / 255.0
        for nm in ("mouth2", "mouth3", "mouth4", "mouth5", "eyes1"):
            _SRC[nm] = np.asarray(Image.open(OUT / f"{nm}.png")).astype(np.float32)
    return _SRC

def skin_map(rgb):
    R, B = rgb[..., 0], rgb[..., 2]
    w = (np.clip((R - B - 90) / 40, 0, 1) * np.clip((R - 150) / 40, 0, 1))[..., None]
    out = np.empty_like(rgb)
    for k in range(3):
        xs = np.r_[0, SKIN_K6[:, k], 255]; ys = np.r_[0, SKIN_K4[:, k], 250 if k == 0 else 255]
        out[..., k] = np.interp(rgb[..., k], xs, ys)
    out = rgb + w * (out - rgb)
    L = out.mean(2, keepdims=True); out = out + w * 0.05 * (L - out)          # face 5 % less saturated (neck match)
    # golden rim light on the curls: pulled toward warm grey (it read as a halo on the cream wall)
    G = rgb[..., 1]
    yy, xx = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]]
    hair = (((xx - 650) / 300.0) ** 2 + ((yy - 790) / 330.0) ** 2) > 1.0           # outside the face (eyes, teeth kept)
    gold = (np.clip((G - 165) / 30, 0, 1) * np.clip((rgb[..., 0] - 215) / 25, 0, 1) * hair)[..., None]
    return out + 0.7 * gold * (np.array([120.0, 100.0, 86.0]) - out)        # toward warm grey, not olive

JAW_DROP = {2: 3.0, 3: 8.0, 4: 14.0, 5: 6.0}    # K6 px the chin drops with each open mouth (cell)

def src_rgba(cell=0, eyes=False):
    s = _src(); rgb = s["rgb"].copy(); a = s["a"]
    for nm in ([f"mouth{cell}"] if cell else []) + (["eyes1"] if eyes else []):
        p = s[nm]; al = p[..., 3:] / 255.0
        rgb = rgb * (1 - al) + p[..., :3] * al
    d = JAW_DROP.get(cell, 0.0)
    if d:                                   # lower face moves down: 0 above the lips (y 935), full from y 1000
        H, W = a.shape
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        f = np.clip((yy - 935) / 65.0, 0, 1); f = f * f * (3 - 2 * f)
        g = np.clip(1 - (np.abs(xx - 660) - 170) / 140.0, 0, 1)          # whole chin, fading out toward the jaw corners
        sy = yy - d * f * g
        rgb = np.stack([ndimage.map_coordinates(rgb[..., k], [sy, xx], order=1, mode="nearest") for k in range(3)], -1)
        a = ndimage.map_coordinates(a, [sy, xx], order=1, mode="constant", cval=0)
    return skin_map(rgb), a

def head_layer(cell=0, eyes=False, ang=0.0, sc=2):
    """Premultiplied head (rgb*a, a) at sc x plate px, and its top-left (x0, y0) in sc x plate px."""
    rgb, a = src_rgba(cell, eyes)
    k = S * sc
    n = int(round(rgb.shape[0] * k))
    pm = np.dstack([rgb * a[..., None], a])
    small = np.stack([np.asarray(Image.fromarray(pm[..., c].astype(np.float32), "F").resize((n, n), Image.LANCZOS))
                      for c in range(4)], -1)
    kk = n / rgb.shape[0]                                  # actual scale (rounded size)
    # small px q -> plate*sc px: P = R (q/kk*k + (CHIN_PLATE*sc - CHIN_SRC*k) - PIVOT*sc) + PIVOT*sc
    off = CHIN_PLATE * sc - CHIN_SRC * k
    th = np.deg2rad(ang)                                   # positive: crown toward screen right (clockwise on screen)
    Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    corners = np.array([[0, 0], [n, 0], [0, n], [n, n]], float) * (k / kk) + off
    piv = PIVOT * sc
    cw = (Rm @ (corners - piv).T).T + piv
    x0, y0 = np.floor(cw.min(0)).astype(int) - 2; x1, y1 = np.ceil(cw.max(0)).astype(int) + 2
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    v = np.stack([xx - piv[0], yy - piv[1]], -1) @ Rm      # inverse rotation (R^T applied to row vectors via @ R)
    q = (v + piv - off) * (kk / k)
    out = np.stack([ndimage.map_coordinates(small[..., c], [q[..., 1] - 0.5 + 0.5, q[..., 0]], order=1, mode="constant", cval=0)
                    for c in range(4)], -1)
    return np.clip(out, 0, None), (int(x0), int(y0))

def composite(body, layer, xy):
    """body: H x W x 3 float (same scale as the layer); returns a new array."""
    out = body.copy(); x0, y0 = xy; h, w = layer.shape[:2]
    X0, Y0 = max(x0, 0), max(y0, 0); X1, Y1 = min(x0 + w, body.shape[1]), min(y0 + h, body.shape[0])
    L = layer[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    a = np.clip(L[..., 3:], 0, 1)
    out[Y0:Y1, X0:X1] = L[..., :3] + (1 - a) * out[Y0:Y1, X0:X1]
    return out

NECK_BEND = (528.0, 595.0)                 # tilt: the neck turns fully at the jaw corners, not at all at the collar

def bend_neck(body, ang, sc=2):
    """Tilt: the neck (and the collar's top) between the jaw and the collar turns with the head about PIVOT, by
    ang * f(y), f = 1 at NECK_BEND[0], 0 at NECK_BEND[1] (smooth); only in a box around the neck, feathered."""
    if abs(ang) < 1e-3: return body
    x0, x1, y0, y1 = int(385 * sc), int(535 * sc), int(515 * sc), int(590 * sc)
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    f = np.clip((NECK_BEND[1] * sc - yy) / ((NECK_BEND[1] - NECK_BEND[0]) * sc), 0, 1); f = f * f * (3 - 2 * f)
    a = -np.deg2rad(ang) * f
    px, py = PIVOT * sc
    dx, dy = xx - px, yy - py
    sx = px + dx * np.cos(a) - dy * np.sin(a); sy = py + dx * np.sin(a) + dy * np.cos(a)
    out = body.copy()
    warped = np.stack([ndimage.map_coordinates(body[..., k], [sy, sx], order=1, mode="nearest") for k in range(3)], -1)
    m = np.zeros((y1 - y0, x1 - x0), np.float32); b = int(8 * sc); m[b:-b, b:-b] = 1
    m = ndimage.gaussian_filter(m, 3 * sc)[..., None]
    out[y0:y1, x0:x1] = body[y0:y1, x0:x1] * (1 - m) + warped * m
    return out

def compose_variant(body, cell=0, eyes=False, ang=0.0, sc=2):
    lay, xy = head_layer(cell, eyes, ang, sc)
    return composite(bend_neck(body, ang, sc), lay, xy)

if __name__ == "__main__":
    body_plates()
    (OUT / "place.json").write_text(json.dumps({"S": S, "CHIN_SRC": CHIN_SRC.tolist(), "CHIN_PLATE": CHIN_PLATE.tolist(),
                                                 "PIVOT": PIVOT.tolist(), "NECK_Y": NECK_Y}, indent=1))
    for ps in ("base",):
        b = np.asarray(Image.open(OUT / f"body-{ps}.png").convert("RGB")).astype(np.float32)
        lay, xy = head_layer(0, False, 0.0, sc=1)
        Image.fromarray(np.clip(composite(b, lay, xy) + .5, 0, 255).astype(np.uint8)).save(OUT / f"test-{ps}.png")
    print("ok")
