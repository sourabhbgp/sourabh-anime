"""The FRIENDS' mouth states for Scene 3 (ANIM-BRIEF-S3-FRIENDS.md), made from each friend's OWN drawn mouth pixels
(the method of the lead's S3-01b v5 lips and A's S3-07 mouths: no new drawing, so line weight, colour and style are
the plate's; Codex mouth cells gave "two lips" on S3-01b and were dropped).

S3-08a/b (same friends' pixels on both plates, checked):
  B (light-blue shirt, right, profile, telling): 0 closed (skin + one ink line along his upper lip), 1 slight, 2 aa,
    3 = his drawn mouth. Per column: the upper ink line + teeth stay, the dark inside is squeezed, the lower lip line
    (with its light rim) moves up intact, skin below. His face profile line, rim light and the stall behind: untouched.
  A (olive shirt, middle, laughing, eyes shut): 0 grin (teeth + a thin dark line, a smile), 1 small laugh,
    2 mid laugh, 3 = his drawn laugh (widest). Same per-column squeeze.
S3-06 / S3-12 (wide, mouths about 10 plate px):
  B06, B12: 0 closed (skin + a 1 px ink line where his upper lip is), 1 = his drawn open mouth.
  A06: 0 = his drawn closed smile, 1 open (a small dark opening painted under his smile line, A's own line colour).
Writes mouths/<face>-<state>.png (RGBA at the face box, alpha = feathered changed-pixel mask), boxes.json, and
work/mouths-<face>.png (every state at 6x to 12x, for the check).
Run: .venv-parler/bin/python make_mouths.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parents[2] / "board" / "frames"
OUTD = HERE / "mouths"
WORK = HERE / "work"
LUM = np.array([0.3, 0.59, 0.11])


def load(name):
    return np.asarray(Image.open(FRAMES / f"{name}.png").convert("RGB"), np.float32)


def poly_mask(shape, pts):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m) > 127


def spans(a, poly, skin, thr):
    """per column x: (top, bot) rows of the mouth inside poly (pixels away from the skin colour)."""
    pm = poly_mask(a.shape, poly)
    d = np.abs(a - skin).sum(2)
    out = {}
    xs = np.flatnonzero(pm.any(0))
    for x in xs:
        r = np.flatnonzero(pm[:, x] & (d[:, x] > thr))
        if len(r) >= 2:
            gaps = np.flatnonzero(np.diff(r) > 2)          # the mouth only: stop at the first skin gap (the lip
            end = r[gaps[0]] if len(gaps) else r[-1]        # shadow tick under it is not the mouth)
            out[int(x)] = (int(r[0]), int(end))
    return out


def keep_rows(a, x, top, bot, lt):
    """the upper band kept in every open state: the ink line, plus the teeth if this column has them (a run of WHITE
    rows starting within 4 rows of the top; the cream rim light and the lower lip's light rim are not teeth)."""
    col = a[top:bot + 1, x].min(1)
    i = 0
    while i < min(4, len(col)) and col[i] <= 185:
        i += 1
    if i < len(col) and i < 4 and col[i] > 185:
        while i < len(col) and col[i] > 150:
            i += 1
        return min(i, bot - top - 1)
    return min(lt, bot - top - 1)


def low_rows(a, x, top, bot, lb):
    """the lower lip band (ink + light rim) that moves up intact."""
    return min(lb, max(0, bot - top - 3))


def skin_fill(a, sp, below=2, sigma=2.5):
    xs = sorted(sp)
    f = np.array([a[sp[x][1] + below, x] for x in xs])
    f = nd.gaussian_filter1d(f, sigma, axis=0, mode="nearest")
    return dict(zip(xs, f))


def clean_fringe(a, out, sp, newbot, fill, area, skin, tol=10):
    """the drawn mouth's soft edge pixels (anti-aliasing just outside the detected mouth) that are no longer under
    the new mouth become skin: no ghost of the old outline. Only inside `area` (a polygon that keeps off the profile)."""
    am = poly_mask(a.shape, area)
    d = np.abs(a - skin).sum(2)
    xs = np.array(sorted(sp))
    ys, xx = np.nonzero(am & (d > tol))
    for y, x in zip(ys, xx):
        if x in sp and y < newbot.get(x, -1):
            continue
        if x in sp and y < sp[x][0]:          # above the mouth top: the face, keep
            continue
        if x not in sp and not (xs[0] - 3 <= x <= xs[-1] + 3):
            continue
        if x not in sp:
            near = xs[np.argmin(np.abs(xs - x))]
            if y < sp[near][0]:
                continue
            f = fill[near]
        else:
            f = fill[x]
        out[y, x] = f
    return out


def squeeze(a, sp, s, lt=2.6, lb=3, ss=10, fill=None, area=None, skin=None, smooth=1.2):
    """open state s (0..1 of the drawn opening). Upper band kept, the inside squeezed to s, the lower band moved up."""
    out = a.copy()
    fill = fill or skin_fill(a, sp)
    newbot = {}
    xs = sorted(sp)
    geo = {}
    for x in xs:
        top, bot = sp[x]
        H = bot + 1 - top
        k = keep_rows(a, x, top, bot, lt)
        lo = low_rows(a, x, top, bot, lb)
        geo[x] = (H, k, lo, top + k + s * (H - k - lo) + lo)
    nb = nd.gaussian_filter1d(np.array([geo[x][3] for x in xs]), smooth, mode="nearest") if smooth else None
    # the kept band (ink + teeth) ends on a smooth curve, not in 1 px steps column to column (saw-tooth teeth)
    kend = np.array([sp[x][0] + geo[x][1] for x in xs], np.float64)
    kend_s = nd.gaussian_filter1d(kend, 1.0, mode="nearest") if smooth else kend
    bend = np.array([sp[x][1] + 1.0 for x in xs])
    bend_s = nd.gaussian_filter1d(bend, 0.8, mode="nearest") if smooth else bend
    for i, x in enumerate(xs):
        top, bot = sp[x]
        H, k, lo, _ = geo[x]
        H = float(np.clip(bend_s[i] - top, H - 1.0, H + 1.0))        # sub-pixel drawn bottom (smooth curve)
        k = float(np.clip(kend_s[i] - top, 1.0, H - lo - 0.5))
        mid = H - k - lo
        if mid <= 0:
            newbot[x] = bot + 1
            continue
        hm = s * mid
        if nb is not None:                         # the smoothed lower lip curve, never past the drawn bottom
            hm = float(np.clip(nb[i] - top - k - lo, 0.05 * mid, mid))
        h = k + hm + lo
        newbot[x] = top + int(np.ceil(h))
        for y in range(top, int(np.ceil(top + H))):
            acc = np.zeros(3)
            for j in range(ss):
                yy = y + (j + 0.5) / ss - top          # position in the new column, from top
                if yy < k:
                    sy = top + yy
                elif yy < k + hm:
                    sy = top + k + (yy - k) * (mid / hm)
                elif yy < h:
                    sy = top + k + mid + (yy - k - hm)
                else:
                    acc += fill[x]
                    continue
                y0 = int(np.floor(sy - 0.5))
                f = sy - 0.5 - y0
                y0 = min(max(y0, top), bot + 1)
                y1 = min(y0 + 1, bot + 1)
                acc += a[y0, x] * (1 - f) + a[y1, x] * f
            out[y, x] = acc / ss
    if area is not None:
        out = clean_fringe(a, out, sp, newbot, fill, area, skin)
    return out


def closed_line(a, sp, fill=None, thick=2.0, ink=(62.0, 30.0, 22.0), taper=(4.0, 4.0), lift=1.0, ss=8, cover=0.92,
                area=None, skin=None):
    """skin over the whole mouth, then ONE anti-aliased ink line along the drawn upper-lip edge (smoothed)."""
    out = a.copy()
    fill = fill or skin_fill(a, sp)
    xs = np.array(sorted(sp), np.float64)
    tops = np.array([sp[int(x)][0] for x in xs], np.float64)
    yc = nd.gaussian_filter1d(tops, 1.5, mode="nearest") + lift
    ink = np.array(ink)
    x0, x1 = xs[0], xs[-1]
    for k, x in enumerate(xs):
        xi = int(x)
        top, bot = sp[xi]
        th = thick * np.clip((x1 - x + 1) / taper[1], 0.35, 1.0) * np.clip((x - x0 + 1) / taper[0], 0.35, 1.0)
        for y in range(top - 1, bot + 1):
            cov = 0.0
            for j in range(ss):
                yy = y + (j + 0.5) / ss
                cov += abs(yy - (yc[k] + 0.5)) <= th / 2
            cov /= ss
            out[y, xi] = fill[xi] * (1 - cov * cover) + ink * cov * cover
    if area is not None:
        nb = {int(x): int(np.ceil(yc[k] + 0.5 + thick)) for k, x in enumerate(xs)}
        out = clean_fringe(a, out, sp, nb, fill, area, skin)
    return out


def open_small(a, x0, x1, yline, depth, ink, ss=8):
    """a small dark opening under a smile line: a lens from x0 to x1 just under yline (row centre), depth at its
    middle (px), the colour of the face's own darkest line pixels."""
    out = a.copy()
    y_mid = yline((x0 + x1) / 2) if callable(yline) else yline
    for x in range(int(np.floor(x0)), int(np.ceil(x1)) + 1):
        for y in range(int(y_mid) - 2, int(y_mid + depth) + 3):
            cov = 0.0
            for i in range(ss):
                for j in range(ss):
                    px, py = x + (i + 0.5) / ss, y + (j + 0.5) / ss
                    u = (px - x0) / (x1 - x0)
                    if not 0 <= u <= 1:
                        continue
                    yl = yline(px) if callable(yline) else yline
                    d = depth * np.sin(np.pi * u) ** 0.8
                    cov += yl <= py <= yl + 0.6 + d
            cov /= ss * ss
            out[y, x] = out[y, x] * (1 - cov) + ink * cov
    return out


def close_profile(r, p0, p1, skin, ink, x_skin_to, ss=8):
    """closed lips at a profile: the drawn open mouth notches the silhouette (background shows between the lips).
    Redraw that short stretch of the profile as a straight ink line p0 -> p1 (rows p0.y to p1.y), skin on the face side
    up to x_skin_to; the background side is untouched."""
    out = r.copy()
    (xa, ya), (xb, yb) = p0, p1
    for y in range(int(ya), int(np.ceil(yb)) + 1):
        for x in range(int(min(xa, xb)) - 2, int(x_skin_to) + 1):
            ink_c = face_c = 0.0
            for i in range(ss):
                for j in range(ss):
                    px, py = x + (i + 0.5) / ss, y + (j + 0.5) / ss
                    if not ya <= py <= yb:
                        continue
                    xl = xa + (xb - xa) * (py - ya) / (yb - ya)
                    if abs(px - xl) <= 0.6:
                        ink_c += 1
                    elif px > xl:
                        face_c += 1
            ink_c /= ss * ss
            face_c /= ss * ss
            if ink_c + face_c == 0:
                continue
            out[y, x] = out[y, x] * (1 - ink_c - face_c) + ink * ink_c + skin * face_c
    return out


def as_patch(a, r, box, grow=2, soft=0.8):
    x, y, S = box
    ch = np.abs(r - a).max(2) > 0.5
    m = nd.binary_dilation(ch, iterations=grow).astype(np.float32)
    m = np.clip(nd.gaussian_filter(m, soft) * 1.5, 0, 1)
    m[ch] = 1.0
    reg_r, reg_m = r[y:y + S, x:x + S], m[y:y + S, x:x + S]
    assert not m[:y].any() and not m[y + S:].any() and not m[:, :x].any() and not m[:, x + S:].any(), "mask leaves box"
    return np.dstack([reg_r, reg_m * 255]).clip(0, 255).astype(np.uint8)


def check_tiles(a, patches, box, k):
    x, y, S = box
    tiles = []
    for p in patches:
        if p is None:
            comp = a[y:y + S, x:x + S]
        else:
            al = p[..., 3:] / 255.0
            comp = a[y:y + S, x:x + S] * (1 - al) + p[..., :3] * al
        t = Image.fromarray(comp.clip(0, 255).astype(np.uint8)).resize((S * k, S * k), Image.NEAREST)
        tiles.append(np.asarray(t))
        tiles.append(np.full((S * k, 6, 3), 255, np.uint8))
    return np.concatenate(tiles[:-1], 1)


# ---------------------------------------------------------------------------------------------------- the faces
FACES = {}

# S3-08: B, profile; the mouth's left edge runs along his face profile (rim light + ink), which stays.
B08_POLY = [(751, 998), (784, 986), (790, 989), (787, 1004), (781, 1012), (773, 1020), (766, 1022), (764.4, 1021),
            (763.6, 1020), (760.6, 1015), (757.6, 1010), (753.6, 1005), (752.5, 1003.4), (751, 1002.5)]
B08_AREA = [(750, 996), (785, 983), (793, 987), (790, 1006), (783, 1015), (774, 1023), (766, 1025), (764.4, 1021),
            (763.6, 1020), (760.6, 1015), (757.6, 1010), (753.6, 1005), (752.5, 1003.4), (750, 1002.5)]
A08_POLY = [(500, 1018), (560, 1004), (563, 1010), (561, 1042), (553, 1053), (540, 1056), (522, 1054), (508, 1042),
            (500, 1028)]
A08_AREA = [(497, 1016), (561, 1001), (566, 1008), (564, 1044), (555, 1053.5), (540, 1054.5), (520, 1054.5), (505, 1044),
            (497, 1029)]


def make_08():
    a = load("S3-08a")
    b = load("S3-08b")
    assert np.abs(a[960:1080, 490:900] - b[960:1080, 490:900]).max() < 1, "08a/08b friends differ"
    res = {}
    # ---- B
    skin = a[995, 800]
    sp = spans(a, B08_POLY, skin, 40)
    fill = skin_fill(a, sp, below=2)
    for x in list(fill):                      # left columns: the row under the mouth is the profile rim: use face skin
        if x < 768:
            fill[x] = skin
    box = (744, 980, 52)
    kw = dict(fill=fill, area=B08_AREA, skin=skin)
    states = [closed_line(a, sp, thick=2.2, taper=(3.0, 5.0), lift=1.2, **kw),
              squeeze(a, sp, 0.30, lb=5, smooth=2.2, **kw), squeeze(a, sp, 0.62, lb=5, smooth=2.2, **kw), None]
    res["B08"] = dict(plates=["S3-08a", "S3-08b"], box=box, names=["closed", "slight", "aa", "drawn"],
                      patches=[None if r is None else as_patch(a, r, box) for r in states], k=10, a=a)
    # ---- A (laugh)
    skin = a[1062, 515]
    sp = spans(a, A08_POLY, skin, 45)
    fill = skin_fill(a, sp, below=3, sigma=3.0)
    box = (494, 998, 74)
    kw = dict(fill=fill, area=A08_AREA, skin=skin)
    states = [squeeze(a, sp, 0.16, lb=4, **kw), squeeze(a, sp, 0.40, lb=4, **kw),
              squeeze(a, sp, 0.68, lb=4, **kw), None]
    res["A08"] = dict(plates=["S3-08a", "S3-08b"], box=box, names=["grin", "small", "mid", "drawn"],
                      patches=[None if r is None else as_patch(a, r, box) for r in states], k=7, a=a)
    return res


def make_small():
    res = {}
    # S3-06 B (green shirt, on the stool): open mouth x 585 to 594, rows 899 to 903
    a = load("S3-06")
    skin = a[905, 597]
    # left edge = just right of his profile's ink and rim light (rows 900 to 903: ink 583 to 585, rim 584 to 586)
    poly = [(585.6, 898.4), (595, 896.6), (595.5, 900.5), (592, 903.6), (588.6, 903.6), (587.6, 903.0), (586.6, 901.6),
            (585.6, 900.6)]
    sp = spans(a, poly, skin, 40)
    fill = {x: a[906, 598] * 0 + skin for x in sp}
    box = (578, 890, 24)
    r = closed_line(a, sp, fill=fill, thick=1.3, taper=(2.5, 2.5), lift=1.0, ink=(70.0, 38.0, 28.0), cover=0.85)
    res["B06"] = dict(plates=["S3-06"], box=box, names=["closed", "drawn"], patches=[as_patch(a, r, box, 1), None],
                      k=14, a=a)
    # S3-06 A (red shirt): closed smile line row 928, x 474 to 487 -> a small opening under it
    skin = a[931, 476]
    ink = a[928, 474:476].mean(0) * 0.55
    box = (466, 918, 26)
    line = lambda px: 928.3 - 0.06 * (px - 474)          # noqa: E731  his smile line, a hair higher to the right
    r = open_small(a, 474.6, 485.6, line, 2.0, ink)
    res["A06"] = dict(plates=["S3-06"], box=box, names=["drawn", "open"], patches=[None, as_patch(a, r, box, 1)],
                      k=14, a=a)
    # S3-12 B (green shirt): mouth x 527 to 537, rows 973 to 977
    a = load("S3-12")
    skin = a[979, 536]
    # left edge = just right of his profile's ink (527 at 973, 528 at 975, 529 at 976)
    poly = [(528.6, 973.4), (537.6, 972.5), (537.6, 976.2), (534.6, 977.8), (531.4, 977.8), (529.6, 976.6),
            (528.8, 975.4)]
    sp = spans(a, poly, skin, 40)
    fill = {x: skin for x in sp}
    box = (520, 964, 24)
    r = closed_line(a, sp, fill=fill, thick=1.3, taper=(2.5, 2.5), lift=1.0, ink=(68.0, 40.0, 32.0), cover=0.85)
    r = close_profile(r, (527.4, 973.0), (530.9, 980.0), skin, a[981, 531], 531.5)
    res["B12"] = dict(plates=["S3-12"], box=box, names=["closed", "drawn"], patches=[as_patch(a, r, box, 1), None],
                      k=14, a=a)
    return res


def main():
    OUTD.mkdir(exist_ok=True)
    WORK.mkdir(exist_ok=True)
    allf = {**make_08(), **make_small()}
    meta = {}
    for f, d in allf.items():
        files = []
        for i, p in enumerate(d["patches"]):
            if p is None:
                files.append(None)
                continue
            fn = f"{f}-{i}.png"
            Image.fromarray(p, "RGBA").save(OUTD / fn)
            files.append(fn)
        meta[f] = dict(plates=d["plates"], box=list(d["box"]), states=d["names"], files=files)
        Image.fromarray(check_tiles(d["a"], d["patches"], d["box"], d["k"])).save(WORK / f"mouths-{f}.png")
    (HERE / "boxes.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
