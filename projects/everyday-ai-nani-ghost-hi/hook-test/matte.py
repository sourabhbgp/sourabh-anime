"""Grade the hook panels and cut the B panels out of their black background.

Run from the repo root:
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/matte.py

Writes (media, not tracked) to media/art/hook/cut/:
  dark.png           the dark room (A4 graded down to nearly black)
  flash-E1..E4.png   flash-lit panels: E1..E4-hd.png graded if they exist, else A1..A4 with a code flash
  B1..B4-cut.png     RGBA cutouts (B1 keeps its whole arm: the renderer splits it at the card edge): graded, un-premultiplied, colour bled under the transparent area
  geometry.json      grip row (hd px) per B panel: the row that sits on the card's top edge

Matte recipe (B panels are lit on flat black):
  above the grip row: background = near-black (L < 9) region CONNECTED to the top/left/right borders
  below the grip row: background = darkish (L < 55) region connected to the bottom border, so the
                      black "lip" strip goes and only the curled fingertips survive
  alpha = 1 on her; in a 4 px band next to the background and inside it, alpha follows a luminance
  ramp (soft hair, no hard black fringe), interior shadows never open. Colours are un-premultiplied
  (source bg is true black). B3/B4 sleeves touch the side borders: a short side falloff hides the cut.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

P = Path(__file__).resolve().parents[1]
ART = P / "media/art/hook"
OUT = ART / "cut"
OUT.mkdir(exist_ok=True)


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def grade(a, lift=(10, 12, 17)):
    """Cold, drained grade; red bangles and maroon border keep their colour; blacks lifted."""
    L = lum(a)[..., None]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = np.clip((r - np.maximum(g, b) - 10) / 25.0, 0, 1)[..., None]
    sat = 0.6 + 0.45 * red  # saturation down 40 %, reds kept (slightly up)
    c = L + (a - L) * sat
    # blue-grey in the shadows, a hint of green in the low mids (sickly skin shadows)
    sh = np.clip(1 - L / 120.0, 0, 1)
    tint = np.stack([1 - 0.07 * sh[..., 0], 1 + 0.01 * sh[..., 0], 1 + 0.08 * sh[..., 0]], -1)
    c = c * tint
    lift = np.array(lift, float)
    c = lift + c * (1 - lift / 255.0)
    return np.clip(c, 0, 255)


def code_flash(a):
    """placeholder firecracker flash: exposure lift, harder contrast, cold-white tint (reds kept)"""
    x = np.clip(a / 255.0 * 3.4, 0, 1)
    x = x ** 1.35  # harder contrast: shadows stay dark, lit areas jump
    L = lum(x)[..., None]
    x = x * 0.55 + L * np.array([0.93, 0.99, 1.08]) * 0.45  # cold white light
    return grade(x * 255.0, lift=(9, 11, 15))


def flash_grade(a):
    """E panels are drawn warm (sunset look): make them a cold firecracker flash. Saturation down about 50 %
    except the saturated reds (bangles, saree border), highlights pushed to cold blue-white, blacks lifted."""
    L = lum(a)[..., None]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx = np.maximum(g, b)
    # saturated reds only (bangles, border): orange and wood (green well above blue) do not count
    red = np.clip((r - mx - 30) / 30.0, 0, 1) * np.clip((r - 70) / 40.0, 0, 1) * np.clip(1 - (g - b) / 20.0, 0, 1)
    red = red[..., None]
    c = L + (a - L) * (0.45 + 0.55 * red)
    hi = np.clip((L - 90) / 140.0, 0, 1)
    lo = 1 - hi
    cold_hi = np.array([0.90, 0.98, 1.10])
    cold_lo = np.array([0.88, 0.96, 1.10])
    tint = hi * cold_hi + lo * cold_lo
    c = c * (tint * (1 - red) + red)
    c = c + hi * np.array([0, 6, 14])  # blue-white highlights
    lift = np.array([9, 11, 15], float)
    return np.clip(lift + c * (1 - lift / 255.0), 0, 255)


def grip_row(L, lo=1900, hi=2060):
    """First row (top down) where the centre band drops from lit hair/saree to the black lip."""
    W = L.shape[1]
    band = L[:, int(W * 0.40):int(W * 0.60)].mean(1)
    for y in range(lo, hi):
        if band[y] > 60 and band[y + 1] < band[y] * 0.5:
            return y + 1
    raise SystemExit("grip row not found")


BG = 3.0  # level of the source's "black" (corners measure 0 to 1, the lip strip and haze up to about 5)


def cut(name, grip, side_falloff):
    a = np.asarray(Image.open(ART / f"{name}-hd.png").convert("RGB")).astype(np.float32)
    H, W, _ = a.shape
    L = lum(a)
    yy = np.arange(H)[:, None]
    if name == "B1":
        grip = H  # B1 has no lip: one zone; its card-edge row (1760) is only used for placement

    # background candidates, two zones
    cand = np.where(yy < grip, L < 9, L < 55)
    lab, n = ndi.label(cand)
    border = set(np.unique(lab[0, :])) | set(np.unique(lab[:grip, 0])) | set(np.unique(lab[:grip, -1]))
    border |= set(np.unique(lab[-1, :])) | set(np.unique(lab[grip:, 0])) | set(np.unique(lab[grip:, -1]))
    border.discard(0)
    bg = np.isin(lab, list(border))
    # the lip zone is background unless it is a lit finger
    near = ndi.binary_dilation(bg, iterations=4)

    ramp_top = np.clip((L - BG) / (30.0 - BG), 0, 1)
    ramp_lip = np.clip((L - 30) / 40.0, 0, 1)
    ramp = np.where(yy < grip, ramp_top, ramp_lip)
    alpha = np.where(near, ramp, 1.0)
    alpha = np.where(bg, np.minimum(alpha, ramp), alpha)
    # remove tiny isolated specks (alpha islands smaller than 40 px)
    solid = alpha > 0.2
    lab2, n2 = ndi.label(solid)
    if n2:
        sizes = ndi.sum(solid, lab2, range(1, n2 + 1))
        small = np.isin(lab2, np.where(sizes < 40)[0] + 1)
        alpha[small] = 0
    if side_falloff:
        x = np.arange(W)[None, :]
        f_narrow = np.clip(x / side_falloff, 0, 1) * np.clip((W - 1 - x) / side_falloff, 0, 1)
        f_narrow = f_narrow * f_narrow * (3 - 2 * f_narrow)
        if name == "B1":
            f = f_narrow
        else:
            # shoulders melt into the dark: the side fade widens going up from the hands, so the panel's
            # straight sides become a sloping, rounded shoulder line; at the hands it stays `side_falloff`
            gy = min(grip, H)
            # v3: 190 panel px (about 110 output px) at the arms, widening going up so the edge slopes in
            # with the shoulder; only the fingertip rows below the hands keep the narrow `side_falloff`
            wy = np.where(yy > gy - 60, side_falloff, 190.0 + np.clip((gy - 60) - yy, 0, 900) * 1.1)
            f = np.clip(x / wy, 0, 1) * np.clip((W - 1 - x) / wy, 0, 1)
        f = f * f * (3 - 2 * f)
        alpha = alpha * f
    # 1 px feather
    alpha = ndi.gaussian_filter(alpha, 0.8)
    if name == "B1":
        # the sleeve runs off the panel bottom: fade the last 170 rows (this part sits inside the card)
        f = np.clip((H - 1 - yy) / 170.0, 0, 1).astype(np.float32)
        alpha = alpha * (f * f * (3 - 2 * f))
    # un-premultiply against the source black (level BG): a = fg*alpha + BG*(1-alpha)
    al = np.maximum(alpha, 0.04)[..., None]
    col = (a - BG * (1 - al)) / al
    col = np.clip(col, 0, 255)
    col = grade(col, lift=(6, 8, 12))
    # bleed colour under the transparent area so scaling never pulls black in
    hole = alpha < 0.05
    idx = ndi.distance_transform_edt(hole, return_distances=False, return_indices=True)
    col = col[idx[0], idx[1]]
    rgba = np.dstack([col, alpha * 255]).round().clip(0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(OUT / f"{name}-cut.png")
    return alpha


def cut_f(name, top_fade=300.0, side=150.0, bottom=220.0, fill_boxes=()):
    """v4 upside-down panels (F2..F4): she hangs from the panel's TOP edge on flat black. Background = near-black
    region connected to the left, right and bottom borders (never the top: her body is attached there). Soft
    luminance edge for the hanging hair, un-premultiplied colour, a fade over the top rows (the body comes out of
    the dark inside the post image) and a soft side fade where the sleeves or hair touch the panel sides."""
    fixed = ART / f"{name}-fix.png"  # fix_art.py copy (small local paint), when it exists
    im = Image.open(fixed if fixed.exists() else ART / f"{name}-hd.png").convert("RGB")
    if im.size[0] != 1440:
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    H, W, _ = a.shape
    L = lum(a)
    yy = np.arange(H)[:, None]
    x = np.arange(W)[None, :]
    cand = L < 9
    lab, _ = ndi.label(cand)
    border = set(np.unique(lab[-1, :])) | set(np.unique(lab[:, 0])) | set(np.unique(lab[:, -1]))
    border.discard(0)
    bg = np.isin(lab, list(border))
    near = ndi.binary_dilation(bg, iterations=4)
    ramp = np.clip((L - BG) / (30.0 - BG), 0, 1)
    alpha = np.where(near, ramp, 1.0)
    alpha = np.where(bg, np.minimum(alpha, ramp), alpha)
    ft = np.clip(yy / top_fade, 0, 1)
    fs = np.clip(x / side, 0, 1) * np.clip((W - 1 - x) / side, 0, 1)
    fb = np.clip((H - 1 - yy) / bottom, 0, 1)  # hair running off the panel bottom melts away (no hard edge)
    alpha = alpha * (ft * ft * (3 - 2 * ft)) * (fs * fs * (3 - 2 * fs)) * (fb * fb * (3 - 2 * fb))
    # v4.1: the dark gaps between her bangles were keyed as background (the post's bookmark showed through her
    # wrist). Inside small wrist boxes only, fill each row between the first and last solid pixel. Never on the
    # hair (its strand gaps must stay see-through).
    for x0, y0, x1, y1 in fill_boxes:
        sub = alpha[y0:y1, x0:x1]
        for r in range(sub.shape[0]):
            xs = np.where(sub[r] > 0.5)[0]
            if len(xs) > 1:
                sub[r, xs[0]:xs[-1] + 1] = np.maximum(sub[r, xs[0]:xs[-1] + 1], 1.0)
    alpha = ndi.gaussian_filter(alpha, 0.8)
    al = np.maximum(alpha, 0.04)[..., None]
    col = np.clip((a - BG * (1 - al)) / al, 0, 255)
    col = grade(col, lift=(6, 8, 12))
    hole = alpha < 0.05
    idx = ndi.distance_transform_edt(hole, return_distances=False, return_indices=True)
    col = col[idx[0], idx[1]]
    Image.fromarray(np.dstack([col, alpha * 255]).round().clip(0, 255).astype(np.uint8), "RGBA").save(OUT / f"{name}-cut.png")
    print(name, "cut (upside down)")


DARK_FLOOR = np.array([9.0, 11.0, 16.0])  # cool near-black the dark frames sit on
DARK_TINT = np.array([0.88, 1.0, 1.18])


def dark_of(lit, target_luma=13.0, glint=None, k=0.048):
    """the dark frame of a position = its own lit picture at about 5% exposure on a cool floor, so her saree
    sits only 6 to 8 levels above the wall (v6) (a shape you find only because you know where she was); mean luma about
    target_luma. glint=(x, y): one faint eye catch-light survives (the close position)."""
    d = DARK_FLOOR + lit * k * DARK_TINT  # v6: k chosen so her saree sits about 6 to 8 levels over the wall
    d = d * (target_luma / max(lum(d).mean(), 1e-3))
    if glint:
        yy, xx = np.mgrid[0:d.shape[0], 0:d.shape[1]]
        g = np.exp(-(((xx - glint[0]) ** 2 + (yy - glint[1]) ** 2) / (2 * 4.0 ** 2)))[..., None]
        d = d + g * np.array([16.0, 18.0, 22.0])
    return np.clip(d, 0, 255)


def load_hd(name):
    """a panel at 1440 wide, preferring the fix_art.py copy"""
    p = ART / f"{name}-fix.png"
    im = Image.open(p if p.exists() else ART / f"{name}-hd.png").convert("RGB")
    if im.size[0] != 1440:
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    return np.asarray(im).astype(np.float32)[:2177]


def j_curve(v, lift=0.9):
    """v8: the dark J plates: the room at the dark-frame level, her fingers and face lifted so they read
    (v8.1: J1..J3 lift 1.25, J4 1.8 so her eye, bindi and hair hold readable after the flicker)"""
    out = DARK_FLOOR + v * 0.15 * DARK_TINT + np.maximum(v - 40.0, 0) * lift * DARK_TINT
    return np.clip(out, 0, 255)


def save(arr, name):
    Image.fromarray(np.clip(arr, 0, 255).round().astype(np.uint8)).save(OUT / name)


def main():
    geo = {}
    # first half: a dark room, and flash-lit panels (E1..E4 when drawn, else code-flashed A panels)
    a4 = np.asarray(Image.open(ART / "A4-hd.png").convert("RGB")).astype(np.float32)[:2177]
    # dark but readable on a phone: shadows about RGB 12 to 18, the bed and door edge faintly there (v3)
    Image.fromarray(grade(a4 * 0.75, lift=(12, 14, 18)).round().astype(np.uint8)).save(OUT / "dark.png")
    for e, a_name in (("E4", "A4"), ("E1", "A1"), ("E2", "A2"), ("E3", "A3")):
        src = ART / f"{e}-fix.png" if (ART / f"{e}-fix.png").exists() else ART / f"{e}-hd.png"  # fix_art.py copies
        h = ART / f"H{e[1]}-hd.png"  # v7.1: H1..H4 (dim cold lightning, no window glare or shafts) replace E1..E4
        lp = ART / f"L{e[1]}-hd.png"  # v8.5: L1..L3 (more ghost: hair over the face, one milky eye) replace H1..H3
        if e != "E4" and lp.exists():
            h = lp
            out = flash_grade(load_hd(f"L{e[1]}"))
        elif h.exists():
            out = flash_grade(load_hd(f"H{e[1]}"))
            print(e, "from", h.name)
        elif src.exists():
            im = Image.open(src).convert("RGB")
            if im.size != (1440, 2177):
                im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
            a = np.asarray(im).astype(np.float32)[:2177]
            out = flash_grade(a)
            if e == "E3":
                # v7: the close flash read flat grey; deeper blacks and more contrast so it threatens
                out = np.clip((out - 70.0) * 1.3 + 62.0, 9, 255)
                out = 255.0 * (out / 255.0) ** 1.15
            print(e, "from", src.name)
        else:
            a = np.asarray(Image.open(ART / f"{a_name}-hd.png").convert("RGB")).astype(np.float32)[:2177]
            out = code_flash(a)
            print(e, "PLACEHOLDER from", a_name)
        Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save(OUT / f"flash-{e}.png")
    # v5 dark frames: each lightning position's own lit picture, nearly dark (never the empty room)
    h_used = (ART / "H3-hd.png").exists()
    if h_used:  # v8: H4's dark frame, the empty room after she leaves the bed (the change happens in the dark)
        lit = np.asarray(Image.open(OUT / "flash-E4.png").convert("RGB")).astype(np.float32)
        save(dark_of(lit, k=0.14), "E4-dark.png")
    # v8: the J panels (her fingers round the LEFT edge of the screen, then her face) as dark plates: the room at about
    # luma 13 like the dark frames, her fingers and face brighter (they are close to the lens), all on one curve. The
    # clean room behind them is A4 (the J panels were drawn from it) on the same curve, matched in level first.
    a4 = load_hd("A4")
    ref = (slice(None), slice(800, None))
    for n in ("J1", "J2", "J3", "J4"):
        j = load_hd(n)
        gain = lum(j)[ref].mean() / max(lum(a4)[ref].mean(), 1e-3)
        out = j_curve(j, 1.8 if n == "J4" else 1.25)
        if n == "J4":
            # v8.1: her face is drawn dark (mostly under the curve's knee): lift it inside a soft mask of what differs
            # from the empty room (her face, hair, hand), so eye, bindi and hair hold readable; the room stays dark
            hh = min(len(j), len(a4))
            diff = np.zeros(j.shape[:2], np.float32)
            diff[:hh] = np.abs(lum(j[:hh]) - lum(a4[:hh] * gain))
            m = ndi.gaussian_filter((diff > 10).astype(np.float32), 6)
            m[:, 700:] = 0
            m = ndi.gaussian_filter(m, 10)[..., None]
            face = DARK_FLOOR + j * 0.55 * DARK_TINT
            out = out * (1 - m) + np.maximum(out, face) * m
        if n in ("J3", "J4"):
            # v8.2: a local lift of the red details (J3's bangles, J4's bindi) so they read at normal brightness
            r_, g_, b_ = j[..., 0], j[..., 1], j[..., 2]
            red = ((r_ - np.maximum(g_, b_) > 8) & (r_ > 20)).astype(np.float32)
            red[:, 300:] = 0
            if n == "J4":
                red[450:] = 0  # the bindi only
            else:
                red[:1380] = 0  # the bangles only
            rm = np.clip(ndi.gaussian_filter(red, 4) * 3, 0, 1)[..., None]
            lifted = DARK_FLOOR + j * np.array([1.6, 0.9, 0.9])
            out = out * (1 - rm) + np.maximum(out, lifted) * rm
        save(out, f"{n}-plate.png")
        if n == "J3":
            j3_out = out
        if n == "J1":
            save(j_curve(a4 * gain), "Jroom.png")
            jroom = j_curve(a4 * gain)
    # v8.2: the finger steps are built from J3 itself (identical fingers): its top finger only, then the top two, then
    # all four with the bangles. The fingers not yet in are masked out with soft edges over the clean room, taken at the
    # matching place (J3 is shown 129 panel px lower, so its row r shows the room's row r + 129).
    dyj = 129
    room = np.empty_like(j3_out)
    room[: len(room) - dyj] = jroom[dyj: len(room)]
    room[len(room) - dyj:] = jroom[-1]
    rows = np.arange(len(j3_out), dtype=np.float32)[:, None, None]
    # v8.3: the hand and the face as soft-masked cutouts (alpha = what differs from the clean room)
    def cutout(plate, name, keep):
        d = np.abs(lum(plate) - lum(room))
        m = (d > 6).astype(np.float32) * keep
        m = ndi.binary_opening(m > 0.5, iterations=2)
        m = ndi.binary_closing(m, iterations=4)
        lab, nl = ndi.label(m)
        if nl:
            sizes = ndi.sum(m, lab, range(1, nl + 1))
            m = np.isin(lab, np.where(sizes > 800)[0] + 1)
        a = ndi.gaussian_filter(m.astype(np.float32), 2.0) * ndi.gaussian_filter(keep, 18)
        Image.fromarray(np.dstack([np.clip(plate, 0, 255), a * 255]).round().astype(np.uint8), "RGBA").save(
            OUT / f"{name}.png")
    hh, ww = j3_out.shape[:2]
    yy_, xx_ = np.mgrid[0:hh, 0:ww]
    cutout(j3_out, "J3hand", (xx_ < 330).astype(np.float32))
    j4p = np.asarray(Image.open(OUT / "J4-plate.png").convert("RGB")).astype(np.float32)[:hh]
    if len(j4p) < hh:
        j4p = np.concatenate([j4p, room[len(j4p):hh]], 0)
    # the face and its hair: everything that differs, except the hand (left of x 230 below the top finger)
    # the face keeps everything but J4's own drawn hand (taken as J3's hand, grown 20 px); the J3 hand is drawn on top
    hand_a = np.asarray(Image.open(OUT / "J3hand.png"))[..., 3] > 76
    hand_zone = ndi.binary_dilation(hand_a, iterations=20)
    cutout(j4p, "J4face", ((xx_ < 700) & (yy_ < 1150) & ~hand_zone).astype(np.float32))
    # v8.4: the hand-drawn grab K1..K8 (square panels, the left border is the screen edge). The room is the same in
    # all eight, so the per-pixel MINIMUM over them is a clean room (the hand is much brighter than anything behind it);
    # each hand = what is brighter than that room, plus its red bangles, filled out to the left border.
    ks = []
    for i in range(1, 9):
        im = Image.open(ART / f"K{i}-hd.png").convert("RGB")
        ks.append(np.asarray(im).astype(np.float32)[:1437, :1440])
    kroom = np.min(np.stack(ks), 0)
    for i, k in enumerate(ks, 1):
        d = (k - kroom).mean(2)
        r_, g_, b_ = k[..., 0], k[..., 1], k[..., 2]
        km = ((d > 18) & (lum(k) > 35)) | ((r_ - np.maximum(g_, b_) > 14) & (r_ > 40))
        km[:, 800:] = False
        km = ndi.binary_opening(km, iterations=2)
        lab, nl = ndi.label(km)
        if nl:
            sizes = ndi.sum(km, lab, range(1, nl + 1))
            km = np.isin(lab, np.where(sizes > 1500)[0] + 1)
        km = ndi.binary_fill_holes(ndi.binary_closing(km, iterations=5))
        krows = np.where(km[:, :60].any(1))[0]  # fill each hand row out to the left border (the screen edge)
        for y in krows:
            xs = np.where(km[y, :60])[0]
            km[y, :xs.min()] = True
        a = ndi.gaussian_filter(km.astype(np.float32), 1.6)
        rgb = j_curve(k, 1.25)
        Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).round().astype(np.uint8), "RGBA").save(
            OUT / f"K{i}hand.png")
    # v8.5: L4, her head peeking round the left edge (no hand), cut out against the clean J room it was drawn from
    if (ART / "L4-hd.png").exists():
        l4 = np.asarray(Image.open(ART / "L4-hd.png").convert("RGB")).astype(np.float32)
        jr = np.asarray(Image.open(OUT / "Jroom.png").convert("RGB").resize((l4.shape[1], l4.shape[0]),
                                                                          Image.LANCZOS)).astype(np.float32)
        d = np.abs(l4 - jr).mean(2)
        xx4 = np.arange(l4.shape[1])[None, :]
        lm = np.where(xx4 < 220, d > 8, d > 14)
        lm[:, 820:] = False
        lm = ndi.binary_opening(lm, iterations=2)
        lab, nl = ndi.label(lm)
        if nl:
            sizes = ndi.sum(lm, lab, range(1, nl + 1))
            lm = np.isin(lab, np.where(sizes > 5000)[0] + 1)
        lm = ndi.binary_fill_holes(ndi.binary_closing(lm, iterations=8))
        la = ndi.gaussian_filter(lm.astype(np.float32), 3.0)
        lrgb = DARK_FLOOR + l4 * 1.6 * DARK_TINT  # drawn dark: lifted so the hair and the white eye read
        Image.fromarray(np.dstack([np.clip(lrgb, 0, 255), la * 255]).round().astype(np.uint8), "RGBA").save(
            OUT / "L4face.png")
    # v8.8: the peek drawn with the hand, P1..P4 (same crop as K). A square panel cannot cover the 9:16 frame at the
    # hand's scale, so it stays a cutout, but the mask now follows the drawn strands: the difference against the
    # clean room (the per-pixel minimum over K1..K8 and P1..P4), no closing into blobs, dilated 6 px and feathered
    # 10 px; the wrist and forearm down to the bangles and beyond come in with a lower threshold in the lower-left.
    pks = []
    for i in range(1, 5):
        if (ART / f"P{i}-hd.png").exists():
            pks.append(np.asarray(Image.open(ART / f"P{i}-hd.png").convert("RGB")).astype(np.float32)[:1437, :1440])
    proom = np.minimum(kroom, np.min(np.stack(pks), 0)) if pks else kroom
    for i, pk in enumerate(pks, 1):
        d = np.abs(pk - proom).mean(2)
        yy5, xx5 = np.mgrid[0:pk.shape[0], 0:pk.shape[1]]
        wrist_box = (xx5 < 330) & (yy5 > 900)
        pm = np.where(wrist_box, d > 4, d > 7)
        pm = ndi.binary_opening(pm, iterations=1)
        lab, nl = ndi.label(pm)
        if nl:
            sizes = ndi.sum(pm, lab, range(1, nl + 1))
            pm = np.isin(lab, np.where(sizes > 400)[0] + 1)
        pm = ndi.binary_closing(pm, iterations=2)
        krows = np.where(pm[:, :60].any(1))[0]  # the hand and wrist reach the left border (the screen edge)
        for y in krows:
            xs = np.where(pm[y, :60])[0]
            pm[y, :xs.min()] = True
        pm = ndi.binary_dilation(pm, iterations=6)
        pa = np.clip(ndi.gaussian_filter(pm.astype(np.float32), 10.0) * 1.25, 0, 1)
        # keep the room's own lit bits (the far candle, the window) out: a soft taper past her hair (x 760 to 880)
        pa = pa * np.clip((880.0 - xx5) / 120.0, 0, 1)
        # the hair runs off the panel's top: feather the first 70 rows (frame y about 145 to 210, under the app's top
        # bar), so there is no edge
        pa = pa * np.clip(yy5 / 70.0, 0, 1)
        # the hand at K8's level (K's curve); only the face and hair lifted (a lower knee), blended by a soft region
        hand_curve = j_curve(pk, 1.25)
        face_curve = DARK_FLOOR + pk * 0.2 * DARK_TINT + np.maximum(pk - 28.0, 0) * 1.2 * DARK_TINT
        handzone = np.zeros(pk.shape[:2], np.float32)
        handzone[380:, :340] = 1.0
        handzone = ndi.gaussian_filter(handzone, 25)[..., None]
        prgb = hand_curve * handzone + face_curve * (1 - handzone)
        Image.fromarray(np.dstack([np.clip(prgb, 0, 255), pa * 255]).round().astype(np.uint8),
                        "RGBA").save(OUT / f"P{i}hand.png")
    # v9.4 (Sourabh 2026-10-27: keep the hand size constant): K1..K8 are redrawn (grid K4) in the P room at about the
    # P hand's size, and all twelve panels play in the P layout (render_hook: P at 70%, its jamb on the old K jamb).
    # Each panel gets a placement [s, tx, ty]: its panel point q -> s * q + (tx, ty) in P1's panel coordinates. The diya
    # in the doorway is removed here, non-destructively (Sourabh: no diya). The old K room (grid K3, K*-hd-v3) only
    # fills the frame above and below the panels. Graded like the J plates.
    import json as _json
    from numpy.fft import fft2, ifft2

    def no_flame(im):
        """paint out the diya: the brightest warm spot in the doorway zone, refilled per row from the dark beside it"""
        g = lum(im)
        warm = (im[..., 0] - im[..., 2]) > 20
        zone = np.where(warm, g, 0)[350:1100, 650:1300]
        y, x = np.unravel_index(zone.argmax(), zone.shape)
        y, x = y + 350, x + 650
        if g[y, x] < 120:
            return im
        x0, x1, y0, y1 = x - 85, x + 85, y - 110, y + 95
        out = im.copy()
        out[y0:y1, x0:x1] = im[y0:y1, x1:x1 + 8].mean(1)[:, None, :]
        m = np.zeros(g.shape, np.float32)
        m[y0 + 12:y1 - 12, x0 + 6:x1 - 6] = 1
        m = ndi.uniform_filter(m, (25, 13))[..., None]
        return im * (1 - m) + out * m

    def jamb_left(im):
        g = np.diff(lum(im)[60:330, :260].mean(0))
        return int(np.argmax(g[20:]) + 20)

    def strip(im):
        g = lum(im)[40:700, 1150:1440]
        return (g - g.mean()) * np.hanning(g.shape[0])[:, None] * np.hanning(g.shape[1])[None, :]

    def room_shift(ref_im, im):
        cp = fft2(strip(ref_im)) * np.conj(fft2(strip(im)))
        r = np.abs(ifft2(cp / (np.abs(cp) + 1e-6)))
        y, x = np.unravel_index(r.argmax(), r.shape)
        return (float(x - r.shape[1] if x > r.shape[1] // 2 else x), float(y - r.shape[0] if y > r.shape[0] // 2 else y))

    names = [f"K{i}" for i in range(1, 9)] + [f"P{i}" for i in range(1, 5)]
    full = {}
    for nm in names:
        im = np.asarray(Image.open(ART / f"{nm}-hd.png").convert("RGB")).astype(np.float32)[:1440, :1440]
        full[nm] = no_flame(im)
        save(j_curve(full[nm], 1.15), f"{nm}full.png")
    old = [np.asarray(Image.open(ART / f"K{i}-hd-v3.png").convert("RGB")).astype(np.float32)[:1440, :1440]
           for i in range(1, 9)]
    k_jamb_old = jamb_left(old[4])  # the old K5 jamb: where the screen edge has been since v9.1
    save(j_curve(np.min(np.stack(old), 0), 1.15), "KProom.png")  # the fill above and below (old room, no hand)
    save(j_curve(np.min(np.stack([full[f"K{i}"] for i in range(1, 9)]), 0), 1.15), "Kroom.png")  # new room, no hand
    # K8 onto P1: a search over scale and shift on the jamb + hand strip (corr 0.745): q_P = 0.86 q_K8 + (-32, -32)
    KS_, KT_ = 0.86, (-32.0, -32.0)
    place = {"_k_jamb_old": float(k_jamb_old)}
    for nm in names:
        if nm[0] == "P":
            place[nm] = [1.0, 0.0, room_shift(full["P1"], full[nm])[1]]
        else:  # each K onto K8 by the room (the jamb finder picks different edges of the new jamb); then K8's placement
            dx, dy = room_shift(full["K8"], full[nm])
            place[nm] = [KS_, KS_ * dx + KT_[0], KS_ * dy + KT_[1]]
    # v9.4 QA: the K4 room is a different drawing on the right (a lit window where P has a lamp), so at K8 -> P1 the
    # window vanished. The right part of every K panel (P1 x > 700, beyond her hand and P1's hair) is taken from P1,
    # warped into the K panel by its placement, with an 80 px soft seam: one room on the right throughout.
    qy, qx = np.mgrid[0:1440, 0:1440].astype(np.float32)
    for nm in names:
        if nm[0] != "K":
            continue
        sc, tx, ty = place[nm]
        px, py = sc * qx + tx, sc * qy + ty  # the P1 point of each K pixel
        p1 = np.dstack([ndi.map_coordinates(full["P1"][..., c], [py, px], order=1, mode="nearest") for c in range(3)])
        m = np.clip((px - 620.0) / 80.0, 0, 1)[..., None]
        full[nm] = full[nm] * (1 - m) + p1 * m
        save(j_curve(full[nm], 1.15), f"{nm}full.png")
    save(j_curve(np.min(np.stack([full[f"K{i}"] for i in range(1, 9)]), 0), 1.15), "Kroom.png")
    (OUT / "KP-place.json").write_text(_json.dumps(place, indent=1))
    print("K/P placements [s, tx, ty] in P1 panel px:", place)
    for name, cut in (("J1s", 940.0), ("J2s", 1098.0)):  # the gaps between J3's fingers (measured row profile)
        m = np.clip((cut - rows) / 14.0, 0, 1)
        save(j3_out * m + room * (1 - m), f"{name}-plate.png")
    for e, glint in (("E1", None), ("E2", None), ("E3", None if h_used else (848, 752))):
        lit = np.asarray(Image.open(OUT / f"flash-{e}.png").convert("RGB")).astype(np.float32)
        # v7.1: the H panels are drawn dim (cold lightning, no glare), so they need a higher k for the same +6 to +8
        k_dark = 0.09 if (ART / f"L{e[1]}-hd.png").exists() else (0.14 if h_used else 0.048)
        save(dark_of(lit, glint=glint, k=k_dark), f"{e}-dark.png")
    # v5 inside the post: lightning on the ceiling. G1 empty ceiling, G2 her spread on it (G4 = its dark frame, drawn),
    # G3 her crawled right above the camera. Until G exists, F1 graded cold stands in for all of them.
    f1raw = load_hd("F1")
    for g in ("G1", "G2", "G3"):
        have = (ART / f"{g}-hd.png").exists()
        lit = flash_grade(load_hd(g) if have else f1raw)
        save(lit, f"{g}-lit.png")
        save(dark_of(lit), f"{g}-dark.png")  # v6: G2 too (G4 darkened twice was an empty field: QA critical)
        print(g, "from", f"{g}-hd.png" if have else "F1 (PLACEHOLDER)")
    # (v1 to v3 used B1..B4, cut by cut(); v4 uses the upside-down F panels below)
    # v4: F1 is the full room inside the post (low angle up at the ceiling, her in the torch circle), graded cold;
    # F2..F4 are cut out
    f1 = Image.open(ART / "F1-hd.png").convert("RGB")
    f1 = np.asarray(f1.resize((1440, round(f1.height * 1440 / f1.width)), Image.LANCZOS)).astype(np.float32)
    Image.fromarray(grade(f1, lift=(12, 14, 18)).round().astype(np.uint8)).save(OUT / "F1-grade.png")
    cut_f("F2")
    cut_f("F3", fill_boxes=((160, 1170, 380, 1350), (1090, 1170, 1300, 1350)))  # the two bangle wrists
    cut_f("F4", top_fade=1.0, side=1.0, bottom=1.0)  # flood-fill matte only: its edges are always off-frame


if __name__ == "__main__":
    main()
