# v11: copy of v10/hair.py reading hairmap11.json
#!/usr/bin/env python3
"""Ep 02 v10: v9/hair.py with the v10 fine-strand map (hairmap10.json), a tapered loose tip on one end of every
strand and a light rim on the upper side of each strand (V10-BRIEF point 7). Was: Ep 02 v9: v6/hair.py with the v9 map (hairmap9.json: 6 clumps + lash strands) and a screen-size floor (wmin).
Ep 02 v6 original note follows.

Many SHORT FINE hairs in drifts (each one a tapered, slightly curved stroke: near-black body, a grey sheen along its
middle, a soft contact shadow), some across features and some past the face outline. The map is final/v6/hairmap.json
(written by gen_hairmap.py) in the opening plate's space (board/frames/S1-01a.png, 941 px wide).

    import sys; sys.path.insert(0, "final/v6"); import hair
    A = hair.affine([(ax, ay), (bx, by), (mx, my)])        # your face's amber-eye centre, brown-eye centre, mouth centre (px)
    out = hair.draw(img_bgr_float32, A)                     # all hair ("lots of hair": every face after the opening)
    out = hair.draw(img, A, skin=hair.auto_skin(img, A))    # turned heads: drops hairs that would float off the skin
    out = hair.draw(img, A, skip={"tuft"}, groups={0, 1})   # leave out named hairs / keep only some landing groups

Groups: 0 on his face at frame 0, 1 the forehead landing, 2 the eyelid and cheek landing, 3 to 5 the later snips.
Names: "tuft" = the 6 longer hairs on the nose tip (it lands, is blown up and lands back: it stays for the whole reel);
"edge*" = hairs that stick out past the cheek or jaw outline; "lash", "lip", "bridge*" sit across features.
cv2 + numpy only.
"""
import json
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
BODY_C = np.array([30.0, 24.0, 26.0], np.float32)        # BGR near-black, as his hair
SHEEN_C = np.array([118.0, 104.0, 100.0], np.float32)    # cool grey sheen along the middle
SHADOW_C = np.array([96.0, 132.0, 196.0], np.float32)    # skin shade tone under the hair
RIM_C = np.array([226.0, 230.0, 240.0], np.float32)      # v10: light rim on the upper side of each strand
_MAP = None
RIM = 0.55


def load(path=None):
    global _MAP
    if path is None:
        if _MAP is None:
            _MAP = json.loads((HERE / "hairmap11.json").read_text())
        return _MAP
    return json.loads(Path(path).read_text())


def affine(face_landmarks, hm=None):
    """2x3 affine: the plate's landmarks (amber eye, brown eye, mouth) -> this face's landmarks."""
    hm = hm or load()
    L0 = np.float32([hm["landmarks"][k] for k in ("eye_amber", "eye_brown", "mouth")])
    return cv2.getAffineTransform(L0, np.float32(face_landmarks))


def pts(h, n=15):
    """centre line of one hair in plate space"""
    u = np.linspace(-0.5, 0.5, n)
    L, b = h["L"], h.get("bend", 0.0)
    lx, ly = u * L, b * L * (0.25 - u * u) * 4
    ca, sa = np.cos(h["ang"]), np.sin(h["ang"])
    return np.stack([h["c"][0] + lx * ca - ly * sa, h["c"][1] + lx * sa + ly * ca], 1)


def _poly(p, w, tip=0):
    d = np.gradient(p, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    u = np.linspace(-1, 1, len(p))
    if tip:                                   # v10: blunt cut end, long fine loose tip
        t = (u * tip + 1) / 2                 # 0 at the cut end, 1 at the tip
        hw = (w / 2) * np.clip((1 - t) ** 1.3 * np.minimum(1, 0.6 + 2.0 * t), 0, 1)
    else:
        hw = (w / 2) * np.clip(1 - u * u, 0, 1) ** 0.6
    return np.concatenate([p + nrm * hw[:, None], (p - nrm * hw[:, None])[::-1]])


def render(img, hairs, M, ss=3, opacity=None, wmin=1.15, wmul=1.0):
    """Draw hairs (dicts: c, ang, L, bend, w; plate space) through the 2x3 map M onto img (BGR float32). Returns a new image.
    opacity: optional list, one value 0..1 per hair."""
    if not hairs:
        return img
    H, W = img.shape[:2]
    M = np.asarray(M, np.float64)
    sc = float(np.sqrt(abs(np.linalg.det(M[:, :2]))))
    P = [pts(h) for h in hairs]
    allp = np.concatenate(P) @ M[:, :2].T + M[:, 2]
    pad = 8 + 4 * sc
    x0 = int(max(0, np.floor(allp[:, 0].min() - pad))); y0 = int(max(0, np.floor(allp[:, 1].min() - pad)))
    x1 = int(min(W, np.ceil(allp[:, 0].max() + pad))); y1 = int(min(H, np.ceil(allp[:, 1].max() + pad)))
    if x1 <= x0 or y1 <= y0:
        return img
    w, h_ = (x1 - x0) * ss, (y1 - y0) * ss
    rim = np.zeros((h_, w), np.float32)
    body = np.zeros((h_, w), np.float32); sheen = np.zeros((h_, w), np.float32); shad = np.zeros((h_, w), np.float32)
    tmp = np.zeros((h_, w), np.uint8)
    off = np.array([x0, y0], np.float64)
    for i, (h, p) in enumerate(zip(hairs, P)):
        op = 1.0 if opacity is None else float(opacity[i])
        if op <= 0:
            continue
        wd = max(h.get("w", 2.2) * wmul, wmin / sc)               # v9: wmin = the thinnest a hair may be in output px
        tp = h.get("tip", 0)
        q = ((_poly(p, wd, tp) @ M[:, :2].T + M[:, 2]) - off) * ss
        bx0, by0 = np.floor(q.min(0)).astype(int) - 2; bx1, by1 = np.ceil(q.max(0)).astype(int) + 3
        bx0, by0 = max(bx0, 0), max(by0, 0); bx1, by1 = min(bx1, w), min(by1, h_)
        if bx1 <= bx0 or by1 <= by0:
            continue
        sl = (slice(by0, by1), slice(bx0, bx1)); o2 = np.array([bx0, by0])
        t = tmp[sl]; t[:] = 0
        cv2.fillPoly(t, [((q - o2) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
        body[sl] = np.maximum(body[sl], t.astype(np.float32) * (op / 255))
        t[:] = 0
        qr = q + np.array([-0.5, -0.9]) * max(sc, 1.0) * ss          # rim: the strand's own shape nudged up-left
        cv2.fillPoly(t, [((qr - o2) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
        rim[sl] = np.maximum(rim[sl], t.astype(np.float32) * (op / 255))
        t[:] = 0
        qs = q + np.array([0.9, 1.3]) * sc * ss
        cv2.fillPoly(t, [((qs - o2) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
        shad[sl] = np.maximum(shad[sl], t.astype(np.float32) * (op / 255))
        if wd * sc >= 2.4:                                        # sheen only where the hair is wide enough to show it
            m = len(p) // 2; seg = p[m - 2:m + 3]
            qq = ((_poly(seg, wd * 0.45, 0) @ M[:, :2].T + M[:, 2]) - off - np.array([0.25, 0.35]) * sc) * ss
            t[:] = 0
            cv2.fillPoly(t, [((qq - o2) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
            sheen[sl] = np.maximum(sheen[sl], t.astype(np.float32) * (op / 255))
    dn = lambda a: cv2.resize(a, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    body, sheen, shad, rim = dn(body), dn(sheen), dn(shad), dn(rim)
    out = img.copy()
    roi = out[y0:y1, x0:x1]
    s = (cv2.GaussianBlur(shad, (0, 0), 0.8 + 0.25 * sc) * 0.45)[..., None]
    roi = roi * (1 - s) + SHADOW_C * s
    r = (np.clip(rim - body, 0, 1) * RIM)[..., None]
    roi = roi * (1 - r) + RIM_C * r
    b = np.clip(body * 1.08, 0, 1)[..., None] * 0.96
    roi = roi * (1 - b) + BODY_C * b
    g = (sheen * 0.55)[..., None]
    roi = roi * (1 - g) + SHEEN_C * g
    out[y0:y1, x0:x1] = roi
    return out


def select(hm=None, level=1.0, skip=(), groups=(1, 2)):
    """hairs of the map: `groups` (set of ints) or all; `level` 0..1 keeps the first share of each group; skip = names
    (exact, or a prefix ending in *)."""
    hm = hm or load()
    out = []
    for h in hm["hairs"]:
        if groups is not None and h["g"] not in groups:
            continue
        n = h.get("name", "")
        if any(n == s or (s.endswith("*") and n.startswith(s[:-1])) for s in skip):
            continue
        if h.get("r", 0.0) > level:
            continue
        out.append(h)
    return out


def auto_skin(img, A, hm=None, tol=46):
    """bool mask of this face's skin: colour close to the skin sampled at the mapped cheek points, eroded a little"""
    hm = hm or load()
    A = np.asarray(A, np.float64)
    cols = []
    for p in hm["skin_probes"]:
        x, y = (A[:, :2] @ np.array(p) + A[:, 2]).astype(int)
        if 3 <= x < img.shape[1] - 3 and 3 <= y < img.shape[0] - 3:
            cols.append(np.median(img[y - 3:y + 4, x - 3:x + 4].reshape(-1, 3), 0))
    if not cols:
        return np.ones(img.shape[:2], bool)
    c = np.median(np.array(cols), 0)
    m = (np.abs(img - c).sum(2) < tol).astype(np.uint8)
    sc = float(np.sqrt(abs(np.linalg.det(A[:, :2]))))
    k = max(1, int(round(2 * sc)))
    return cv2.erode(m, np.ones((2 * k + 1, 2 * k + 1), np.uint8)) > 0


def draw(img, A, level=1.0, skip=(), groups=(1, 2), skin=None, hm=None, ss=3, wmin=1.15, wmul=1.0):
    """All the stuck hair on one face. img BGR float32. A from affine(). skin: optional bool mask (auto_skin): hairs whose
    centre is off the skin are dropped, except the "edge*" hairs, which are kept only if one of their ends is on skin."""
    hm = hm or load()
    A = np.asarray(A, np.float64)
    hs = select(hm, level, skip, groups)
    if skin is not None:
        keep = []
        Hh, Ww = skin.shape
        on = lambda q: 0 <= int(q[0]) < Ww and 0 <= int(q[1]) < Hh and bool(skin[int(q[1]), int(q[0])])
        for h in hs:
            p = pts(h, 5) @ A[:, :2].T + A[:, 2]
            if h.get("name", "").startswith("edge"):
                ok = on(p[0]) or on(p[-1])
            else:
                ok = on(p[2]) and (on(p[0]) or on(p[-1]))
            if ok:
                keep.append(h)
        hs = keep
    return render(img, hs, A, ss=ss, wmin=wmin, wmul=wmul)
