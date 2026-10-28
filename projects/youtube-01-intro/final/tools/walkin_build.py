"""S1-02d walk-in: two steps toward camera from 8 ChatGPT in-between panels over ONE fixed plate (our S1-02d, hero
removed). Copies the method of tools/turnC_build.py (look-back turn).

Run (needs cv2, which .venv-parler lacks):
  /Users/sourabh/Desktop/blender-experiments/.venv/bin/python tools/walkin_build.py [stage ...]
Stages: upscale register matte herofit plate grade frames export check (default all; cached in
art/wip/inbetween-gpt/walkin/tmp/, delete a stage's files to redo it).

Panels read (legs strip tmp/legs8.png): p1 = key (picture-left foot planted, right heel up), p2 right heel lifting,
p3 right foot passing, p4 RIGHT HEEL STRIKE (contact), p5 right foot flat (down), p6 left foot lifting behind,
p7 left foot passing, p8 LEFT HEEL STRIKE (contact). So the three footstep sounds of the cut (0.05, 0.55, 1.05 s)
take the key, p4 and p8.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import cv2

FINAL = Path(__file__).resolve().parents[1]
D = FINAL / "art/wip/inbetween-gpt/walkin"
T = D / "tmp"
KEY = FINAL / "art/graded3/S1-02d.png"
KMASK = FINAL / "art/graded3/S1-02d-mask.png"
OUT = FINAL / "art/graded3/S1-02d-anim"
ESR = Path.home() / "tools/realesrgan"
W, H = 1920, 1080
CROP = 3
PANELS = [f"p{i}" for i in range(1, 9)]
T.mkdir(exist_ok=True)

# drawings shown and their holds (30 fps video frames). Cut S1-02d starts 11.267 s; step sounds (timeline.json)
# 11.317 / 11.817 / 12.317 = cut frames 1.5 / 16.5 / 31.5. Contacts: K at frame 0, p4 at 16, p8 at 31.
# The cut is 39 frames plus a 4-frame dissolve into S1-02l: the last drawing holds well past that (else the
# build falls back to the base still inside the dissolve).
SEQ = [("K", 6), ("p2", 5), ("p3", 5), ("p4", 4), ("p5", 4), ("p6", 4), ("p7", 3), ("p8", 30)]


def rd(p):
    a = cv2.imread(str(p), cv2.IMREAD_COLOR)
    assert a is not None, p
    return a


def key():
    return rd(KEY)


def key_matte():
    m = cv2.imread(str(KMASK), 0)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
    return ((m > 100) * 255).astype(np.uint8)


# ---------------------------------------------------------------- 1 upscale
def upscale():
    for i in range(1, 9):
        o = T / f"up_{i}.png"
        if o.exists():
            continue
        a = rd(D / f"walkin_r1_0{i}.png")[CROP:-CROP, CROP:-CROP]
        c = T / f"crop_{i}.png"
        cv2.imwrite(str(c), a)
        subprocess.run([str(ESR / "realesrgan-ncnn-vulkan"), "-i", str(c), "-o", str(o), "-m", str(ESR / "models"),
                        "-n", "realesrgan-x4plus-anime", "-s", "4"], check=True, capture_output=True)
        print("up", i, flush=True)


# ---------------------------------------------------------------- 2 register (room only)
def bg_mask():
    """Key-space mask of the room used for registration: fridge (left) and saree / right cabinets, plus the floor
    strip at the very bottom left. The corridor where any panel's hero or the ladle can be is out."""
    m = np.full((H, W), 255, np.uint8)
    cv2.rectangle(m, (320, 0), (1140, H), 0, -1)
    m[:20] = 0; m[-20:] = 0; m[:, :20] = 0; m[:, -20:] = 0
    return m


def grey(a):
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    return cv2.GaussianBlur(g, (0, 0), 1.5)


def ecc(src, ref, mask, init):
    """Affine (key coords -> src coords, cv2 inverse-map convention)."""
    srcw = cv2.warpAffine(src, init.astype(np.float32), (W, H), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE)
    A = np.float32([[1, 0, 0], [0, 1, 0]])
    cc = 0
    for s in (0.25, 0.5, 1.0):
        r = cv2.resize(grey(ref), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        sm = cv2.resize(srcw, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        m = cv2.resize(mask, None, fx=s, fy=s, interpolation=cv2.INTER_NEAREST)
        As = A.copy(); As[:, 2] *= s
        cc, As = cv2.findTransformECC(r, grey(sm), As, cv2.MOTION_AFFINE,
                                      (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
        A = As.copy(); A[:, 2] /= s
    M = np.vstack([init, [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]])
    return M[:2].astype(np.float32), float(cc)


def residual(warped, ref, mask, n=24):
    g1, g2 = grey(warped), grey(ref)
    ys, xs = np.where(cv2.erode(mask, np.ones((129, 129), np.uint8)) > 0)
    rng = np.random.default_rng(0)
    sh = []
    win = np.outer(np.hanning(128), np.hanning(128)).astype(np.float32)
    for k in rng.choice(len(ys), min(n * 6, len(ys)), replace=False):
        y, x = ys[k] - 64, xs[k] - 64
        a, b = g1[y:y + 128, x:x + 128], g2[y:y + 128, x:x + 128]
        if a.shape != (128, 128) or b.std() < 12:
            continue
        (dx, dy), resp = cv2.phaseCorrelate(a, b, win)
        if resp > 0.15:
            sh.append(np.hypot(dx, dy))
        if len(sh) >= n:
            break
    return float(np.median(sh)) if sh else -1.0


def ecc_plain(ref, src, mask, A0, scales=(0.25, 0.5, 1.0), motion=cv2.MOTION_AFFINE):
    """Affine (ref coords -> src coords) by ECC on grey images of any size."""
    A = A0.astype(np.float32).copy(); cc = 0
    gr, gs = grey(ref), grey(src)
    for s in scales:
        r = cv2.resize(gr, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        i = cv2.resize(gs, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        m = cv2.resize(mask, (r.shape[1], r.shape[0]), interpolation=cv2.INTER_NEAREST)
        As = A.copy(); As[:, 2] *= s
        cc, As = cv2.findTransformECC(r, i, As, motion, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
        A = As.copy(); A[:, 2] /= s
    return A, float(cc)


def register():
    """ChatGPT redrew the room around him (the saree sits further right vs the fridge than in our key), so one
    affine cannot lay a panel's whole room on the key. Two steps instead:
      rel_i: panel i -> panel 1 on the panels' own room (the sheet is self-consistent; hero corridor and ladle out);
      G: key -> panel 1, local to his doorway (door frame, wall, floor around him), seeded by a global fit.
    A panel in key space is rel_i o G. Only his motion between panels and the plate fill near him depend on it."""
    out = T / "reg.json"
    if out.exists():
        return json.loads(out.read_text())
    up1 = rd(T / "up_1.png"); uh, uw = up1.shape[:2]
    pm = np.full((uh, uw), 255, np.uint8)
    pm[:, 440:1420] = 0; pm[:12] = 0; pm[-12:] = 0; pm[:, :12] = 0; pm[:, -12:] = 0
    res = {}
    for i in range(1, 9):
        if i == 1:
            res["rel_p1"] = dict(A=[[1, 0, 0], [0, 1, 0]], cc=1.0); continue
        A, cc = ecc_plain(up1, rd(T / f"up_{i}.png"), pm, np.float32([[1, 0, 0], [0, 1, 0]]))
        res[f"rel_p{i}"] = dict(A=A.tolist(), cc=cc)
        print("rel", i, "cc %.4f" % cc, "A", np.round(A, 4).tolist(), flush=True)
    # global seed: key -> up1 on the whole room
    K = key()
    best = None
    for sc in (1.0, 1.05, 1.1, 1.15):
        s = uw / W / sc
        for dy in (0, 0.5, 1.0):
            init = np.float32([[s, 0, (uw - W * s) / 2], [0, s, (uh - H * s) * dy]])
            try:
                A, cc = ecc(up1, K, bg_mask(), init)
            except cv2.error:
                continue
            if best is None or cc > best[1]:
                best = (A, cc)
    # local: a ring around his doorway (x < 1000 keeps the ladle out), his own pixels out
    km = key_matte()
    ring = dil(km, 260) & ~dil(km, 25)
    ring[:, 1000:] = 0; ring[:, :120] = 0
    G, ccg = ecc(up1, K, ring, best[0])
    wa = cv2.warpAffine(up1, G, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    res["G"] = dict(A=G.tolist(), cc=ccg, resid_ring=residual(wa, K, ring), global_cc=best[1])
    print("G local cc %.4f" % ccg, "global cc %.4f" % best[1], "resid ring px", round(res["G"]["resid_ring"], 2), np.round(G, 4).tolist(), flush=True)
    for i in range(1, 9):
        M = to_key(res, f"p{i}")
        cv2.imwrite(str(T / f"reg_p{i}.png"), cv2.warpAffine(rd(T / f"up_{i}.png"), M, (W, H),
                    flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
    out.write_text(json.dumps(res, indent=1))
    return res


def to_key(res, name):
    """key coords -> panel `name` (4x) coords."""
    G = np.vstack([np.float32(res["G"]["A"]), [0, 0, 1]]); R = np.vstack([np.float32(res[f"rel_{name}"]["A"]), [0, 0, 1]])
    return (R @ G)[:2].astype(np.float32)


def reg(name):
    return rd(T / f"reg_{name}.png")


# ---------------------------------------------------------------- 3 matte (registered key space)
def panel_bg():
    """Per-pixel median of the 8 registered panels: the room wherever he is absent in most panels (his feet move)."""
    o = T / "panel_bg.png"
    if o.exists():
        return rd(o)
    st = np.stack([reg(p) for p in PANELS])
    m = np.median(st, 0).astype(np.uint8)
    cv2.imwrite(str(o), m)
    return m


def hero_matte(a, bgm):
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    S, V = hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    corr = np.zeros((H, W), np.uint8); corr[:, 300:1150] = 255           # his corridor (ladle side tested below)
    colour = ((S > 70) & (V > 60)).astype(np.uint8) * 255 & corr
    colour = cv2.morphologyEx(colour, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    dark = ((V < 50) & (S < 90)).astype(np.uint8) * 255 & corr          # shorts (V 40-44; doorway 60-80)
    diff = (np.abs(a.astype(int) - bgm.astype(int)).max(2) > 38).astype(np.uint8) * 255 & corr
    n, lab, st, _ = cv2.connectedComponentsWithStats(colour, 8)
    seeds = {k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > 1500}
    m = np.isin(lab, list(seeds)).astype(np.uint8) * 255
    # dark blobs touching him (the shorts): only dark components that touch the colour seeds; the dark doorway is a
    # different blob unless the shorts touch it, so dark joins only within the band 0..(shorts hem + 40) and where
    # the room differs (diff) or is close to a seed
    k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    # the dark door panels beside him are as dark as the shorts: dark counts only inside his row span (the seeds'
    # left/right extent over +-70 rows; the hands in the pockets bound the shorts), 12 px slack
    lo = np.full(H, W, np.int32); hi = np.full(H, -1, np.int32)
    ys_, xs_ = np.where(m > 0)
    np.minimum.at(lo, ys_, xs_); np.maximum.at(hi, ys_, xs_)
    k141 = np.ones((301, 1), np.uint8)
    lo = cv2.erode(lo.astype(np.float32)[:, None], k141, borderType=cv2.BORDER_REPLICATE)[:, 0] - 12
    hi = cv2.dilate(hi.astype(np.float32)[:, None], k141, borderType=cv2.BORDER_REPLICATE)[:, 0] + 12
    span = (np.arange(W)[None] >= lo[:, None]) & (np.arange(W)[None] <= hi[:, None])
    dark_s = ((V < 48) & (S < 90)).astype(np.uint8) * 255 & corr       # shorts with folds/highlights
    dd = dark_s & (span.astype(np.uint8) * 255)
    nd, labd = cv2.connectedComponents(cv2.morphologyEx(dd, cv2.MORPH_OPEN, k9), connectivity=8)
    near = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    ids = set(np.unique(labd[near > 0])) - {0}
    m |= np.isin(labd, list(ids)).astype(np.uint8) * 255
    # flip-flop soles and thin lines: pixels that differ from the panels' room and touch him
    for _ in range(6):
        m |= diff & cv2.dilate(m, k9)
    for _ in range(3):
        m |= dark & cv2.dilate(m, k9)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    # fill holes (between straps and toes)
    f = m.copy(); pad = np.zeros((H + 2, W + 2), np.uint8)
    cv2.floodFill(f, pad, (W - 1, H - 1), 255)
    m |= cv2.bitwise_not(f)
    # keep only the biggest component (him)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        keep = st[:, cv2.CC_STAT_AREA] > 0.03 * st[big, cv2.CC_STAT_AREA]
        keep[0] = False
        m = keep[lab].astype(np.uint8) * 255
    return m


def mt(name):
    return rd(T / f"matte_{name}.png")[..., 0]


def matte():
    bgm = panel_bg()
    for p in PANELS:
        o = T / f"matte_{p}.png"
        if o.exists():
            continue
        cv2.imwrite(str(o), hero_matte(reg(p), bgm))
        print("matte", p, flush=True)
    sheet = []
    for p in PANELS:
        a = reg(p).astype(np.float32); m = mt(p) > 127
        ov = a.copy(); ov[m] = ov[m] * 0.45 + np.float32([255, 0, 255]) * 0.55
        edge = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
        ov[edge] = (0, 255, 0)
        t = cv2.resize(ov.astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA)
        cv2.putText(t, p, (12, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
        sheet.append(t)
    cv2.imwrite(str(T / "mattes.png"), np.vstack([np.hstack(sheet[i:i + 4]) for i in (0, 4)]))


# ---------------------------------------------------------------- 3b hero fit (one transform for all panels)
def flat(a, m):
    b = a.copy(); b[m < 128] = 128
    return cv2.GaussianBlur(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)


def iou(a, b):
    a, b = a > 127, b > 127
    return float((a & b).sum() / max((a | b).sum(), 1))


def herofit():
    out = T / "herofit.json"
    if out.exists():
        return json.loads(out.read_text())
    km, pm = key_matte(), mt("p1")
    r0, i0 = flat(key(), km), flat(reg("p1"), pm)
    # seed from the mattes' bounding boxes (top is the frame edge: fit width and feet)
    ky, kx = np.where(km > 0); py, px = np.where(pm > 0)
    s = (np.percentile(px, 98) - np.percentile(px, 2)) / (np.percentile(kx, 98) - np.percentile(kx, 2))
    sy = (py.max() - 0) / (ky.max() - 0)
    s = float(np.sqrt(s * sy))
    A = np.float32([[s, 0, px.mean() - s * kx.mean()], [0, s, py.max() - s * ky.max()]])
    for sc in (0.25, 0.5):
        r = cv2.resize(r0, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        i = cv2.resize(i0, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        As = A.copy(); As[:, 2] *= sc
        cc, As = cv2.findTransformECC(r, i, As, cv2.MOTION_AFFINE, (3, 500, 1e-7), None, 5)
        A = As.copy(); A[:, 2] /= sc
    wm = cv2.warpAffine(pm, A, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    res = dict(A=A.tolist(), cc=float(cc), iou_before=iou(pm, km), iou_after=iou(wm, km),
               sx=float(np.hypot(*A[:, 0])), sy=float(np.hypot(*A[:, 1])))
    print("herofit", {a: (round(b, 4) if isinstance(b, float) else b) for a, b in res.items() if a != "A"}, flush=True)
    out.write_text(json.dumps(res, indent=1))
    return res


# Size ramp. ChatGPT drew p2 about 12% wider than p1 (shorts 209 -> 233 px after the fit) and p1 5% wider than our
# key, then 3 to 6% a drawing: at the key -> p2 change he would lunge. Each panel's hero gets a small extra scale so
# his shorts width grows by one even ratio a drawing from our key (198 px) to p8 (294 px, unchanged), and his hip
# centre moves by one even step (566 -> 617 px). The anchor (y 450, mid-thigh) keeps the planted left foot near the
# key's (818 px) for p2/p3; the tee's cut-off top comes down up to 45 px and is filled by replicating its top row.
SHORTS_W = {"K": 198.0, "p1": 209.0, "p2": 233.0, "p3": 240.0, "p4": 248.0, "p5": 262.5, "p6": 277.0, "p7": 283.0, "p8": 294.0}
SHORTS_CX = {"K": 566.3, "p1": 567.4, "p2": 581.4, "p3": 582.0, "p4": 588.7, "p5": 596.4, "p6": 600.2, "p7": 605.2, "p8": 616.6}
ANCHOR_Y = 450.0


def size_fix(name):
    """Inverse-map affine (output key coords -> fitted key coords) for panel `name` (identity for p1)."""
    i = int(name[1])
    if i == 1:
        return np.float32([[1, 0, 0], [0, 1, 0]])
    t = (i - 1) / 7                                                  # key = drawing 1, p8 = drawing 8
    tw = SHORTS_W["K"] * (SHORTS_W["p8"] / SHORTS_W["K"]) ** t
    tcx = SHORTS_CX["K"] + (SHORTS_CX["p8"] - SHORTS_CX["K"]) * t
    s = tw / SHORTS_W[name]
    cx = SHORTS_CX[name]
    # out = s * (in - (cx, ANCHOR_Y)) + (tcx, ANCHOR_Y)  ->  in = (out - (tcx, ANCHOR_Y)) / s + (cx, ANCHOR_Y)
    return np.float32([[1 / s, 0, cx - tcx / s], [0, 1 / s, ANCHOR_Y - ANCHOR_Y / s]])


def hero_layer(name):
    """(image, matte) of panel `name` in key space after the hero fit; resampled once from the 4x master."""
    R = np.vstack([to_key(json.loads((T / "reg.json").read_text()), name), [0, 0, 1]])
    hf = np.float32(json.loads((T / "herofit.json").read_text())["A"])
    C = np.vstack([size_fix(name), [0, 0, 1]])
    M = (R @ np.vstack([hf, [0, 0, 1]]) @ C)[:2].astype(np.float32)
    hf = (np.vstack([hf, [0, 0, 1]]) @ C)[:2].astype(np.float32)
    up = rd(T / f"up_{name[1]}.png")
    img = cv2.warpAffine(up, M, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(mt(name), hf, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return img, m


# ---------------------------------------------------------------- 4 plate
def tone_lut(a, ref, mask):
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


def dil(m, r):
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))


def plate():
    """Our S1-02d with him removed. The panels cannot fill it: every panel has him over the same doorway (their
    rooms there ghosted his legs and skin). What drawings 2..8 ever show of the hole is a band on his old left edge
    (they stand further right) and the floor where his old feet were. Each row of the hole is filled by a linear
    blend between the key's room just left and just right of it (6 px bands sampled 4 px out), softened along y:
    the dark doorway, the door bottom line and the tile lines continue across."""
    o = T / "plate.png"
    if o.exists():
        return
    K = key().astype(np.float32)
    km = key_matte()
    hole = dil(km, 7)
    fr = np.zeros_like(hole); fr[740:830, 480:660] = 255             # his flip-flops' reflection right under them
    hole |= fr & dil(km, 60)
    need = hole > 0
    pl = K.copy()
    for y in range(H):
        xs = np.where(need[y])[0]
        if not len(xs):
            continue
        # runs of the hole in this row
        br = np.where(np.diff(xs) > 1)[0]
        for a, b in zip(np.r_[xs[0], xs[br + 1]], np.r_[xs[br], xs[-1]]):
            l0, r0 = max(a - 10, 0), min(b + 11, W)
            lc = K[y, l0:max(a - 4, l0 + 1)].mean(0) if a > 4 else K[y, b + 5:r0].mean(0)
            rc = K[y, min(b + 5, W - 1):r0].mean(0) if b + 5 < W else lc
            t = np.linspace(0, 1, b - a + 1)[:, None]
            pl[y, a:b + 1] = lc * (1 - t) + rc * t
    sm = cv2.GaussianBlur(pl, (0, 0), sigmaX=0.1, sigmaY=4)              # soften row-to-row streaks only
    pl[need] = sm[need]
    a_ = cv2.GaussianBlur(need.astype(np.float32), (0, 0), 1.5)[..., None]   # feather into the key
    pl = K * (1 - a_) + pl * a_
    pl[~(dil(hole, 6) > 0)] = K[~(dil(hole, 6) > 0)]
    cv2.imwrite(str(o), np.clip(np.round(pl), 0, 255).astype(np.uint8))
    cv2.imwrite(str(T / "plate_hole.png"), dil(hole, 6))
    print("plate: hole px", int(need.sum()), flush=True)


# ---------------------------------------------------------------- 5 grade (p1 hero vs key hero)
def classes(a, m):
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int)
    h, s_, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    core = cv2.erode(m, np.ones((7, 7), np.uint8)) > 127
    return {"skin": core & (h >= 5) & (h <= 17) & (s_ > 70) & (v > 150),
            "skin_dark": core & (h >= 5) & (h <= 17) & (s_ > 70) & (v > 90) & (v <= 150),
            "mustard": core & (h >= 18) & (h <= 32) & (s_ > 150) & (v > 170),
            "navy": core & (h >= 105) & (h <= 128) & (s_ > 100) & (v > 50),
            "black": core & (v < 45)}


def grade():
    o = T / "grade.json"
    if o.exists():
        return json.loads(o.read_text())
    a, ma = hero_layer("p1"); b, mb = key(), key_matte()
    ca, cb = classes(a, ma), classes(b, mb)
    pairs, rep = [], {}
    for c in ca:
        if ca[c].sum() > 500 and cb[c].sum() > 500:
            x, y = np.median(a[ca[c]], 0), np.median(b[cb[c]], 0)
            pairs.append((x, y)); rep[c] = dict(panel=x.tolist(), key=y.tolist(), n=[int(ca[c].sum()), int(cb[c].sum())])
    X = np.array([np.r_[x, 1] for x, _ in pairs]); Y = np.array([y for _, y in pairs])
    lam = 50.0                                                   # ridge toward identity (few classes)
    I = np.vstack([np.eye(3), np.zeros((1, 3))])
    M = np.linalg.solve(X.T @ X + lam * np.diag([1, 1, 1, 0]), X.T @ Y + lam * np.diag([1, 1, 1, 0]) @ I)
    err = np.abs(X @ M - Y).max(1)
    rep = dict(classes=rep, matrix=M.tolist(), fit_err=err.tolist(), before_err=[float(np.abs(x - y).max()) for x, y in pairs])
    o.write_text(json.dumps(rep, indent=1))
    print("grade classes", list(rep["classes"]), "before", np.round(rep["before_err"], 1), "after", np.round(err, 1), flush=True)
    return rep


# ---------------------------------------------------------------- 6 frames
def alpha(m):
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)


def drawing(name):
    if name == "K":
        return key()
    o = T / f"comp_{name}.png"
    if o.exists():
        return rd(o)
    pl = rd(T / "plate.png").astype(np.float32)
    img, m = hero_layer(name)
    M = np.float32(json.loads((T / "grade.json").read_text())["matrix"])
    img = np.clip(np.concatenate([img.astype(np.float32), np.ones_like(img[..., :1], np.float32)], -1) @ M, 0, 255)
    a = alpha(m)[..., None]
    a[a < 1 / 255] = 0
    out = np.round(pl * (1 - a) + img * a).astype(np.uint8)
    cv2.imwrite(str(o), out); cv2.imwrite(str(T / f"alpha_{name}.png"), (a[..., 0] * 255).round().astype(np.uint8))
    return out


def frames():
    for n, _ in SEQ:
        drawing(n)
        print("comp", n, flush=True)
    tiles = []
    for n, d in SEQ:
        t = cv2.resize(drawing(n)[0:1080, 200:1300], (330, 324), interpolation=cv2.INTER_AREA)
        cv2.putText(t, f"{'key' if n == 'K' else n} x{d}", (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        tiles.append(t)
    cv2.imwrite(str(D / "walkin_strip.png"), np.hstack(tiles))


# ---------------------------------------------------------------- 7 export to the film
def export():
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.png"):
        f.unlink()
    lines = ["S1-02d-anim (2026-10-28): the walk-in as 8 drawings over one fixed plate (tools/walkin_build.py,",
             "art/wip/inbetween-gpt/walkin). Contacts on the step sounds: key at cut frame 0 (sound 1.5),",
             "p4 right heel strike at 16 (sound 16.5), p8 left heel strike at 31 (sound 31.5); p8 holds past the cut",
             "and its 4-frame dissolve. Plays once."]
    k = 0
    for i, (n, d) in enumerate(SEQ, 1):
        nm = f"{i:02d}-{'key' if n == 'K' else n}"
        cv2.imwrite(str(OUT / f"{nm}.png"), drawing(n))
        lines.append(f"  {nm}.png  {d} frames      (cut frames {k}..{k + d - 1})")
        k += d
    (OUT / "PLAY.txt").write_text("\n".join(lines) + "\n")
    print((OUT / "PLAY.txt").read_text())


# ---------------------------------------------------------------- 8 check
def check():
    rep = {}
    pl = rd(T / "plate.png").astype(int)
    K = key().astype(int)
    hole = rd(T / "plate_hole.png")[..., 0] > 0
    rep["plate_vs_key_outside_hole_max"] = int(np.abs(pl - K)[~hole].max())
    names = [n for n, _ in SEQ]
    for n in names[1:]:
        c = drawing(n).astype(int); a = rd(T / f"alpha_{n}.png")[..., 0]
        rep.setdefault("bg_maxdiff_vs_plate_outside_alpha", {})[n] = int(np.abs(c - pl)[a == 0].max())
        rep.setdefault("bg_maxdiff_vs_key_outside_alpha_and_hole", {})[n] = int(np.abs(c - K)[(a == 0) & ~hole].max())
    # size / position per drawing: matte bbox
    km = key_matte()
    for n in names:
        m = km if n == "K" else rd(T / f"alpha_{n}.png")[..., 0]
        ys, xs = np.where(m > 127)
        rep.setdefault("hero_bbox", {})[n] = dict(x0=int(xs.min()), x1=int(xs.max()), y1=int(ys.max()),
                                                  waist_w=int(np.ptp(np.where(m[300] > 127)[0])) if (m[300] > 127).any() else 0)
    # halo: edge pixels lighter than the plate by > 15
    for n in names[1:]:
        c = cv2.cvtColor(drawing(n), cv2.COLOR_BGR2GRAY).astype(int); a = rd(T / f"alpha_{n}.png")[..., 0]
        z = (a > 0) & (a < 255)
        p = cv2.cvtColor(pl.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(int)
        rep.setdefault("halo_edge_lighter_pct", {})[n] = round(float(((c - p)[z] > 15).mean() * 100), 2)
    rep["herofit"] = {a: b for a, b in json.loads((T / "herofit.json").read_text()).items() if a != "A"}
    rep["reg"] = {p: dict(cc=round(v["cc"], 4)) for p, v in json.loads((T / "reg.json").read_text()).items()}
    (D / "walkin_check.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    stages = sys.argv[1:] or ["upscale", "register", "matte", "herofit", "plate", "grade", "frames", "export", "check"]
    for s in stages:
        globals()[s]()
