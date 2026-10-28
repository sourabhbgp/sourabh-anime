"""Path C test: the S1-02n look-back turn from 8 ChatGPT in-between panels over ONE fixed background plate.

Run (needs cv2, which .venv-parler lacks):
  /Users/sourabh/Desktop/blender-experiments/.venv/bin/python tools/turnC_build.py [stage ...]
Stages: upscale register matte plate grade frames render check (default: all, cached in art/wip/inbetween-gpt/tmp/).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import cv2

FINAL = Path(__file__).resolve().parents[1]
D = FINAL / "art/wip/inbetween-gpt"
T = D / "tmp"
KEYS = FINAL / "art/graded3/S1-02n-turn"
ESR = Path.home() / "tools/realesrgan"
W, H = 1920, 1080
FPS = 24
CROP = 3          # gutter crop on each 585x327 panel
T.mkdir(exist_ok=True)


def rd(p):
    a = cv2.imread(str(p), cv2.IMREAD_COLOR)
    assert a is not None, p
    return a


def key(n):
    return rd(KEYS / {1: "01-K1.png", 2: "02-K2.png", 3: "03-K3.png"}[n])


# ---------------------------------------------------------------- 1 upscale
def upscale():
    for i in range(1, 9):
        o = T / f"up_{i}.png"
        if o.exists():
            continue
        a = rd(D / f"turn_r2_0{i}.png")[CROP:-CROP, CROP:-CROP]
        c = T / f"crop_{i}.png"
        cv2.imwrite(str(c), a)
        subprocess.run([str(ESR / "realesrgan-ncnn-vulkan"), "-i", str(c), "-o", str(o), "-m", str(ESR / "models"),
                        "-n", "realesrgan-x4plus-anime", "-s", "4"], check=True, capture_output=True)
        print("up", i, flush=True)


# ---------------------------------------------------------------- 2 register
# Background-only mask in K1 coords: everything outside a generous hero box (the union of every pose).
def bg_mask_k1():
    m = np.full((H, W), 255, np.uint8)
    cv2.rectangle(m, (360, 40), (1300, H), 0, -1)
    m[:30] = 0; m[-30:] = 0; m[:, :30] = 0; m[:, -30:] = 0
    return m


def grey(a):
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    return cv2.GaussianBlur(g, (0, 0), 1.5)


def ecc(src, ref, mask, init):
    """Affine A (2x3) mapping ref coords -> src coords (cv2 ECC convention), at half then full res."""
    src = cv2.warpAffine(src, init.astype(np.float32), (W, H), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    A = np.float32([[1, 0, 0], [0, 1, 0]])
    for s in (0.25, 0.5, 1.0):
        r = cv2.resize(grey(ref), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        sm = cv2.resize(src, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        m = cv2.resize(mask, None, fx=s, fy=s, interpolation=cv2.INTER_NEAREST)
        As = A.copy(); As[:, 2] *= s
        _, As = cv2.findTransformECC(r, grey(sm), As, cv2.MOTION_AFFINE,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
        A = As.copy(); A[:, 2] /= s
    M = np.vstack([init, [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]])
    return M[:2].astype(np.float32)


def residual(warped, ref, mask, n=24):
    """Median local shift (px) between warped image and ref on background patches (phase correlation)."""
    g1, g2 = grey(warped), grey(ref)
    ys, xs = np.where(cv2.erode(mask, np.ones((129, 129), np.uint8)) > 0)
    rng = np.random.default_rng(0)
    sh = []
    win = np.outer(np.hanning(128), np.hanning(128)).astype(np.float32)
    for k in rng.choice(len(ys), min(n * 4, len(ys)), replace=False):
        y, x = ys[k] - 64, xs[k] - 64
        a, b = g1[y:y + 128, x:x + 128], g2[y:y + 128, x:x + 128]
        if a.shape != (128, 128) or b.std() < 12:
            continue
        (dx, dy), resp = cv2.phaseCorrelate(a, b, win)
        if resp > 0.15:
            sh.append(np.hypot(dx, dy))
        if len(sh) >= n:
            break
    return float(np.median(sh)) if sh else -1.0, len(sh)


def register():
    out = T / "reg.json"
    if out.exists():
        return json.loads(out.read_text())
    K1 = key(1)
    mask = bg_mask_k1()
    s0 = W / (585 * 4)                         # panel (4x) px -> key px, first guess
    init = np.float32([[1 / s0, 0, -CROP * 4], [0, 1 / s0, -CROP * 4]])  # key -> up coords (approx)
    res = {}
    for name, img in [*[(f"p{i}", rd(T / f"up_{i}.png")) for i in range(1, 9)], ("K2", key(2)), ("K3", key(3))]:
        ini = init if name.startswith("p") else np.float32([[1, 0, 0], [0, 1, 0]])
        A = ecc(img, K1, mask, ini)
        wa = cv2.warpAffine(img, A, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        r0 = residual(wa, K1, mask)
        res[name] = dict(A=A.tolist(), resid=r0)
        cv2.imwrite(str(T / f"reg_{name}.png"), wa)
        print("reg", name, "scale %.4f %.4f" % (A[0, 0], A[1, 1]), "t %.1f %.1f" % (A[0, 2], A[1, 2]), "resid px", r0, flush=True)
    out.write_text(json.dumps(res, indent=1))
    return res


# ---------------------------------------------------------------- 3 matte
HERO_X = 1300     # hero column: the frozen boy (x > 1380) and the door never join the matte
DRAW = ["K1", "p1", "p2", "p3", "p4", "K2", "p5", "p6", "p7", "p8", "K3", "p1"][:11]   # every drawing that may be shown


def src(name):
    """A drawing in K1 key space (registered on the background)."""
    return key(1) if name == "K1" else rd(T / f"reg_{name}.png")


def mt(name):
    return rd(T / f"matte_{name}.png")[..., 0]


def fill_holes(m):
    f = m.copy()
    pad = np.zeros((H + 2, W + 2), np.uint8)
    cv2.floodFill(f, pad, (W - 1, 0), 255)
    return m | cv2.bitwise_not(f)


def room_dark():
    """Dark room lines (door frame, window, rod) as K1 shows them outside his matte, widened 6 px for redraw drift.
    In K1 key space the door frame's top bar is as dark as his hair (V ~41), so it would chain the room to him."""
    k1 = key(1)
    v = cv2.cvtColor(k1, cv2.COLOR_BGR2HSV)[..., 2]
    m1 = hero_matte(k1, None)
    r = ((v < 90) & (cv2.dilate(m1, np.ones((7, 7), np.uint8)) == 0)).astype(np.uint8) * 255
    return cv2.dilate(r, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))


def hero_matte(a, room):
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    S, V = hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    colour = ((S > 70) & (V > 60)).astype(np.uint8) * 255
    dark = (V < 66).astype(np.uint8) * 255
    col = np.zeros((H, W), np.uint8); col[:, :HERO_X] = 255
    colour &= col; dark &= col
    dark[780:, :295] = 0          # the dark bed headboard touches his tee at the bottom left
    dark_full = dark.copy()
    if room is not None:
        # on K1's room lines only hair-dark counts: hair fill V 27-35, the door bar's fill 46-62 (its thin black
        # outlines go in the opening below), so strands over the bar stay his and the bar never chains to him
        # a vertical 1x9 opening drops the bar's thin horizontal outlines (V 26-35 too) but keeps strands crossing it
        on_room = cv2.morphologyEx(((V < 40) & (room > 0)).astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((9, 1), np.uint8))
        dark &= cv2.bitwise_not(room)
        dark |= on_room & col
    colour = cv2.morphologyEx(colour, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    dark_o = cv2.morphologyEx(dark, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    cand = colour | dark_o
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand, 8)
    seeds = set(np.unique(lab[colour > 0])) - {0}
    seeds = {k for k in seeds if st[k, cv2.CC_STAT_AREA] > 2000}
    m = np.isin(lab, list(seeds)).astype(np.uint8) * 255
    # hair chunks the room-line cut separated from him: dark blobs (room lines removed) touching him within 15 px
    nd, labd = cv2.connectedComponents(dark_o, connectivity=8)
    for _ in range(2):
        near = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        ids = set(np.unique(labd[near > 0])) - {0}
        m |= np.isin(labd, list(ids)).astype(np.uint8) * 255
    # thin dark detail next to him (outlines, hair tips, hair over a room line) comes back, up to ~20 px out.
    # Over a room line this may take a few px of the panel's own line: the plate has the same dark line there.
    # (on K1's room lines only one step: further growth there picks up the panel's own door-bar outline, which sits
    # a few px off the plate's bar and shows as a stub)
    k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    for _ in range(5):
        m |= dark & cv2.dilate(m, k9)
    m |= dark_full & cv2.dilate(m, k9)
    # the far eye's white can sit on his silhouette (p7): small bright blobs touching his face, right half only
    bright = ((V > 215) & (S < 60)).astype(np.uint8) * 255
    bright[:, :850] = 0; bright[:, HERO_X:] = 0
    nb, labb, stb, _ = cv2.connectedComponentsWithStats(bright, 8)
    near = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    for k in set(np.unique(labb[(near > 0) & (bright > 0)])) - {0}:
        if stb[k, cv2.CC_STAT_AREA] < 3000:
            m[labb == k] = 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    return fill_holes(m)


def matte():
    room = room_dark()
    cv2.imwrite(str(T / "room_dark.png"), room)
    for n in DRAW:
        o = T / f"matte_{n}.png"
        if o.exists():
            continue
        cv2.imwrite(str(o), hero_matte(src(n), None if n == "K1" else room))
        print("matte", n, flush=True)
    sheet = []
    for n in DRAW:
        a = src(n).astype(np.float32); m = rd(T / f"matte_{n}.png")[..., 0] > 127
        ov = a.copy(); ov[m] = ov[m] * 0.45 + np.float32([255, 0, 255]) * 0.55
        edge = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
        ov[edge] = (0, 255, 0)
        t = cv2.resize(ov.astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA)
        cv2.putText(t, n, (12, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
        sheet.append(t)
    sheet += [np.zeros_like(sheet[0])] * (-len(sheet) % 4)
    rows = [np.hstack(sheet[i:i + 4]) for i in range(0, len(sheet), 4)]
    cv2.imwrite(str(D / "turn_C_mattes.png"), np.vstack(rows))


# ---------------------------------------------------------------- 3b hero fit
# The panels' room registers to the keys, but ChatGPT drew the keys' hero up to ~10% wider (K3 vs p8). Each panel's
# hero gets a small extra affine: fitted p1->K1 and p8->K3 on the hero alone, interpolated linearly by panel index.
# K2 is not an anchor: it is a different pose (torso turned further, head ~10% lower), a fit squashes p4/p5 by 17%.
def flat(a, m):
    b = a.copy(); b[m < 128] = 128
    return cv2.GaussianBlur(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)


def hero_ecc(p, k):
    """Affine (key coords -> panel's registered coords) that lays panel p's hero onto key k's hero."""
    r0, i0 = flat(src(k), mt(k)), flat(src(p), mt(p))
    A = np.float32([[1, 0, 0], [0, 1, 0]])
    for s in (0.25, 0.5):
        r = cv2.resize(r0, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        i = cv2.resize(i0, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        As = A.copy(); As[:, 2] *= s
        cc, As = cv2.findTransformECC(r, i, As, cv2.MOTION_AFFINE, (3, 500, 1e-7), None, 5)
        A = As.copy(); A[:, 2] /= s
    return A, cc


def iou(a, b):
    a, b = a > 127, b > 127
    return float((a & b).sum() / max((a | b).sum(), 1))


def herofit():
    out = T / "herofit.json"
    if out.exists():
        return json.loads(out.read_text())
    fits = {}
    for p, k in [("p1", "K1"), ("p8", "K3")]:
        A, cc = hero_ecc(p, k)
        wm = cv2.warpAffine(mt(p), A, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        fits[f"{p}>{k}"] = dict(A=A.tolist(), cc=float(cc), iou_before=iou(mt(p), mt(k)), iou_after=iou(wm, mt(k)),
                               sx=float(np.hypot(*A[:, 0])), sy=float(np.hypot(*A[:, 1])))
        print("herofit", p, k, {a: round(b, 4) for a, b in fits[f"{p}>{k}"].items() if a != "A"}, flush=True)
    anchors = {1: np.float32(fits["p1>K1"]["A"]), 8: np.float32(fits["p8>K3"]["A"])}
    idx = sorted(anchors)
    per = {}
    for i in range(1, 9):
        lo = max(j for j in idx if j <= i); hi = min(j for j in idx if j >= i)
        t = 0 if hi == lo else (i - lo) / (hi - lo)
        per[f"p{i}"] = ((1 - t) * anchors[lo] + t * anchors[hi]).tolist()
    res = dict(fits=fits, per=per)
    out.write_text(json.dumps(res, indent=1))
    return res


def compose(reg, hero):
    """key -> up coords: hero affine (key -> registered key) then registration (registered key -> up)."""
    R = np.vstack([np.float32(reg), [0, 0, 1]]); Hm = np.vstack([np.float32(hero), [0, 0, 1]])
    return (R @ Hm)[:2].astype(np.float32)


def hero_layer(name):
    """(image, matte) of drawing `name` in key space, hero-fitted; panels resampled once from the 4x master."""
    if name == "K1":
        return key(1), mt("K1")
    if name in ("K2", "K3"):
        return src(name), mt(name)
    reg = json.loads((T / "reg.json").read_text())[name]["A"]
    hf = json.loads((T / "herofit.json").read_text())["per"][name]
    M = compose(reg, hf)
    up = rd(T / f"up_{name[1]}.png")
    img = cv2.warpAffine(up, M, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(mt(name), np.float32(hf), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                       borderMode=cv2.BORDER_REPLICATE)        # the tee runs off the frame bottom
    return img, m


# ---------------------------------------------------------------- 4 plate
PANELS = [f"p{i}" for i in range(1, 9)]


def tone_lut(a, ref, mask):
    """Per-channel monotone LUT mapping a's grey world onto ref's (binned medians on shared background)."""
    lut = np.zeros((3, 256), np.float32)
    for c in range(3):
        x, y = a[..., c][mask], ref[..., c][mask].astype(np.float32)
        xs, ys = [], []
        for b in range(0, 256, 8):
            sel = (x >= b) & (x < b + 8)
            if sel.sum() > 200:
                xs.append(x[sel].mean()); ys.append(np.median(y[sel]))
        lut[c] = np.interp(np.arange(256), xs, np.maximum.accumulate(ys))
    return lut


def apply_lut(a, lut):
    return np.stack([lut[c][a[..., c]] for c in range(3)], -1)


def plate():
    o = T / "plate.png"
    if o.exists():
        return
    K1, K3 = key(1).astype(np.float32), src("K3").astype(np.float32)
    dil = lambda m, r: cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    need = dil(mt("K1"), 5) > 0
    # K1's faint hair tips the matte missed would stay in the plate as specks: small darkish blobs near him go too
    v1 = cv2.cvtColor(key(1), cv2.COLOR_BGR2HSV)[..., 2]
    nb, lb, sb, _ = cv2.connectedComponentsWithStats(((v1 < 135) & ~need).astype(np.uint8), 8)
    near = dil(mt("K1"), 30) > 0
    for k in set(np.unique(lb[near & (lb > 0)])):
        if sb[k, cv2.CC_STAT_AREA] < 400:
            need |= dil((lb == k).astype(np.uint8), 2) > 0
    k3ok = dil(mt("K3"), 5) == 0
    w3 = (need & k3ok).astype(np.float32)
    w3 = cv2.GaussianBlur(w3, (0, 0), 2) * need          # feathered, never outside K1's hero zone
    pl = K1 * (1 - w3[..., None]) + K3 * w3[..., None]
    left = need & ~k3ok
    # What neither key shows is a thin band around K1's hair and shoulder. The room behind it is axis-aligned, so it
    # is rebuilt by extension from what K1/K3 show: above the door's top bar (y < BAR_Y) every row continues from the
    # right (wall, bar); below it every column continues from below (door jamb, door opening). Panels' own rooms were
    # tried first and ghosted (hair tips, a broken bar): they only fill what extension cannot reach.
    BAR_Y = 335
    known = cv2.erode((~left).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0     # skip a 3 px fringe
    rows = np.repeat(np.arange(H)[:, None], W, 1); cols = np.repeat(np.arange(W)[None], H, 0)
    below = np.minimum.accumulate(np.where(known, rows, 10 ** 6)[::-1], 0)[::-1]
    right = np.minimum.accumulate(np.where(known, cols, 10 ** 6)[:, ::-1], 1)[:, ::-1]
    use_b = left & (below < H) & (below - rows <= 500) & (rows >= BAR_Y)
    use_r = left & ~use_b & (right < W) & (right - cols <= 300)
    src_pl = pl.copy()
    pl[use_b] = src_pl[below[use_b], cols[use_b]]
    pl[use_r] = src_pl[rows[use_r], right[use_r]]
    ext = use_b | use_r
    left2 = left & ~ext
    bgm = bg_mask_k1() > 0
    vals = pl[left2]; got = np.zeros(len(vals), bool)
    for p in ["p2", "p3", "p4", "p5", "p6", "p7", "p1", "p8"]:
        a = src(p)
        t = apply_lut(a, tone_lut(a, K1.astype(np.uint8), bgm))[left2]
        ok = (dil(mt(p), 3) == 0)[left2] & ~got
        vals[ok] = t[ok]; got |= ok
    pl[left2] = vals
    left = left2
    hole = np.zeros((H, W), np.uint8); idx = np.where(left)
    hole[idx[0][~got], idx[1][~got]] = 255
    pl = cv2.inpaint(np.clip(pl, 0, 255).astype(np.uint8), hole, 5, cv2.INPAINT_TELEA)
    cv2.imwrite(str(o), pl)
    src_map = np.zeros((H, W, 3), np.uint8); src_map[need & k3ok] = (0, 200, 0); src_map[ext] = (0, 200, 200); src_map[left] = (200, 0, 0)
    src_map[hole > 0] = (0, 0, 255)
    cv2.imwrite(str(T / "plate_sources.png"), cv2.resize(src_map, (960, 540)))
    print("plate: K1 px", int((~need).sum()), "K3 px", int((need & k3ok).sum()), "extended px", int(ext.sum()), "panels px", int(got.sum()),
          "inpaint px", int((hole > 0).sum()), flush=True)


# ---------------------------------------------------------------- 5 grade
def classes(a, m):
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int)
    h, s_, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    core = cv2.erode(m, np.ones((7, 7), np.uint8)) > 127
    return {"skin": core & (h >= 5) & (h <= 17) & (s_ > 70) & (v > 150),
            "mustard": core & (h >= 18) & (h <= 32) & (s_ > 150) & (v > 170),
            "navy": core & (h >= 105) & (h <= 128) & (s_ > 100) & (v > 50),
            "hair": core & (v < 45)}


def grade():
    o = T / "grade.json"
    if o.exists():
        return json.loads(o.read_text())
    pairs, rep = [], {}
    for p, k in [("p1", "K1"), ("p8", "K3")]:
        a, ma = hero_layer(p); b, mb = hero_layer(k)
        ca, cb = classes(a, ma), classes(b, mb)
        for c in ca:
            if ca[c].sum() > 500 and cb[c].sum() > 500:
                x, y = np.median(a[ca[c]], 0), np.median(b[cb[c]], 0)
                pairs.append((x, y)); rep[f"{p}>{k} {c}"] = dict(panel=x.tolist(), key=y.tolist())
    X = np.array([np.r_[x, 1] for x, _ in pairs]); Y = np.array([y for _, y in pairs])
    M, *_ = np.linalg.lstsq(X, Y, rcond=None)                       # 4x3: one global colour matrix, no class seams
    err = np.abs(X @ M - Y).max(1)
    rep = dict(classes=rep, matrix=M.tolist(), fit_err=err.tolist(),
               before_err=[float(np.abs(x - y).max()) for x, y in pairs])
    o.write_text(json.dumps(rep, indent=1))
    print("grade before max err", np.round(rep["before_err"], 1), "after", np.round(err, 1), flush=True)
    return rep


# ---------------------------------------------------------------- 6 frames
SEQ_C = [("K1", 12)] + [(f"p{i}", 2) for i in range(2, 8)] + [("K3", 24)]
SEQ_C2 = [("K1", 12), ("p2", 3), ("p3", 3), ("p4", 2), ("p5", 2), ("p6", 2), ("p7", 3), ("K3", 24)]
SEQ_V7 = [("K1", 12), ("K2", 4), ("K3", 32)]       # PLAY.txt at 30 fps (K2 5 frames) -> 24 fps (4)


def alpha(m):
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)


def drawing(name):
    o = T / f"comp_{name}.png"
    if o.exists():
        return rd(o)
    pl = rd(T / "plate.png").astype(np.float32)
    img, m = hero_layer(name)
    img = img.astype(np.float32)
    if name.startswith("p"):
        M = np.float32(json.loads((T / "grade.json").read_text())["matrix"])
        img = np.clip(np.concatenate([img, np.ones_like(img[..., :1])], -1) @ M, 0, 255)
    a = alpha(m)[..., None]
    a[a < 1 / 255] = 0
    out = np.round(pl * (1 - a) + img * a).astype(np.uint8)
    cv2.imwrite(str(o), out); cv2.imwrite(str(T / f"alpha_{name}.png"), (a[..., 0] * 255).round().astype(np.uint8))
    return out


def frames():
    for n in ["K1", "K3"] + [f"p{i}" for i in range(2, 8)]:
        drawing(n)
        print("comp", n, flush=True)


def ff(seq, out, getter):
    fd = T / ("f_" + out.stem); fd.mkdir(exist_ok=True)
    for f in fd.glob("*.png"):
        f.unlink()
    k = 0
    for n, d in seq:
        im = getter(n)
        for _ in range(d):
            cv2.imwrite(str(fd / f"{k:04d}.png"), im); k += 1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fd / "%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", "-r", str(FPS), str(out)], check=True)
    print("render", out.name, k, "frames", flush=True)


def render():
    ff(SEQ_C, D / "turn_C.mp4", drawing)
    ff(SEQ_C2, D / "turn_C2.mp4", drawing)
    raw = {"K1": key(1), "K2": key(2), "K3": key(3)}
    # side by side: left = current 3 keys (raw, room redrawn per key), right = C; 48 frames each
    seqv = [n for n, d in SEQ_V7 for _ in range(d)]; seqc = [n for n, d in SEQ_C for _ in range(d)]
    fd = T / "f_vs"; fd.mkdir(exist_ok=True)
    for f in fd.glob("*.png"):
        f.unlink()
    for k, (a, b) in enumerate(zip(seqv, seqc)):
        L = cv2.resize(raw[a], (960, 540), interpolation=cv2.INTER_AREA)
        R = cv2.resize(drawing(b), (960, 540), interpolation=cv2.INTER_AREA)
        for im, t in ((L, "v7: 3 keys"), (R, "C: 8 drawings, fixed room")):
            cv2.putText(im, t, (16, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2)
        cv2.imwrite(str(fd / f"{k:04d}.png"), np.vstack([np.hstack([L, R]), np.zeros((60, 1920, 3), np.uint8)]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fd / "%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(D / "turn_C_vs_v7.mp4")], check=True)
    # strip: every distinct drawing, hero region
    tiles = []
    for n, _ in SEQ_C:
        t = cv2.resize(drawing(n)[0:1080, 280:1400], (373, 360), interpolation=cv2.INTER_AREA)
        cv2.putText(t, n, (10, 32), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2)
        tiles.append(t)
    cv2.imwrite(str(D / "turn_C_strip.png"), np.hstack(tiles))
    print("render vs + strip", flush=True)


# ---------------------------------------------------------------- 7 check
def check():
    rep = {}
    pl = rd(T / "plate.png").astype(int)
    names = [n for n, _ in SEQ_C]
    # background: outside a drawing's alpha the frame must equal the plate exactly
    for n in names:
        c = drawing(n).astype(int); a = rd(T / f"alpha_{n}.png")[..., 0]
        out = a == 0
        rep.setdefault("bg_maxdiff_outside_alpha", {})[n] = int(np.abs(c - pl)[out].max())
    # frame to frame: outside both alphas
    for x, y in zip(names, names[1:]):
        ax, ay = rd(T / f"alpha_{x}.png")[..., 0], rd(T / f"alpha_{y}.png")[..., 0]
        out = (ax == 0) & (ay == 0)
        rep.setdefault("frame_to_frame_maxdiff_bg", {})[f"{x}>{y}"] = int(np.abs(drawing(x).astype(int) - drawing(y).astype(int))[out].max())
    # head size per drawing: hair bbox width and widest hair row (y 200-500), plus hair top
    for n in names:
        c = drawing(n); a = rd(T / f"alpha_{n}.png")[..., 0] > 127
        v = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)[..., 2]
        hair = a & (v < 70); hair[700:] = False
        ys, xs = np.where(hair)
        row = max(np.ptp(np.where(r)[0]) if r.any() else 0 for r in hair[200:500])
        rep.setdefault("head", {})[n] = dict(w=int(xs.max() - xs.min()), maxrow=int(row), top=int(ys.min()), cx=int(xs.mean()))
    # gold eye: gold iris pixels in the face zone (y 250-650, x 600-1150), and their mean x
    for n in names:
        c = drawing(n); a = rd(T / f"alpha_{n}.png")[..., 0] > 127
        hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV).astype(int)
        g = a & (hsv[..., 0] >= 15) & (hsv[..., 0] <= 30) & (hsv[..., 1] > 120) & (hsv[..., 2] > 120)
        g[:250] = False; g[650:] = False; g[:, :600] = False; g[:, 1150:] = False
        ys, xs = np.where(g)
        rep.setdefault("gold_eye", {})[n] = dict(px=int(g.sum()), x=int(xs.mean()) if len(xs) else None)
    # halo: luminance of the 2 px just inside the alpha edge vs the plate just outside (light fringe > +15)
    for n in names:
        c = cv2.cvtColor(drawing(n), cv2.COLOR_BGR2GRAY).astype(int); a = rd(T / f"alpha_{n}.png")[..., 0]
        hairz = (a > 0) & (a < 255)
        p = cv2.cvtColor(pl.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(int)
        rep.setdefault("halo_edge_lighter_than_plate_pct", {})[n] = round(float(((c - p)[hairz] > 15).mean() * 100), 2)
    (D / "turn_C_check.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))
    # zooms of the hair edge on the door side and the face, for eyes
    z = [cv2.resize(drawing(n)[150:650, 850:1350], (300, 300), interpolation=cv2.INTER_AREA) for n in names]
    cv2.imwrite(str(T / "check_zoom.png"), np.hstack(z))


if __name__ == "__main__":
    stages = sys.argv[1:] or ["upscale", "register", "matte", "herofit", "plate", "grade", "frames", "render", "check"]
    for s in stages:
        globals()[s]()
