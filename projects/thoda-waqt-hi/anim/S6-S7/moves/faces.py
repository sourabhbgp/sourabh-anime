"""S6-S7 moves: faces are never the model's. While a move plays, each face's features (eyes, brows, nose, mouth: a soft
ellipse inside the face box) are the APPROVED plate's own pixels, moved with the model's head: the head is tracked in
each drawing by normalised cross-correlation against the model's own end drawing (translation, plus small rotation and
scale for the lean), and the plate's patch is pasted there. First half of the move: the first plate's features;
second half: the last plate's (the change on the action, as v1's hard cut; the turn's change sits inside a blink built
from the plates' own lids). One-plate moves (lean) use that plate's features throughout.
"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import fftconvolve

HERE = Path(__file__).resolve().parent
STATES = HERE.parent / "faces" / "states"
FBOX = None

# per move: faces = [(name, plate-A box, plate-B box)] with boxes (x0, y0, x1, y1) in plate px round the features
# (None = that end has no plate: use the other); search = max px the head may move from the end position;
# rot = rotation search (deg); blink = (A lids face, B lids face) for a blink at the A > B change (turn)
CFG = {
    "turn": dict(faces=[("him", (300, 400, 560, 690), (620, 330, 880, 600))], search=420, rot=(0,), scale=(0.95, 1.0, 1.05),
                 blink=("him64b", "him64c")),
    "reach": dict(faces=[("him", (350, 575, 470, 700), (395, 585, 515, 715)),
                         ("mum", (650, 595, 735, 705), (635, 600, 735, 720))], search=90, rot=(0,), scale=(1.0,),
                  blink=None),
    "lean": dict(faces=[("mum", None, (425, 712, 510, 805))], search=110, rot=tuple(range(-24, 25, 4)),
                 scale=(0.95, 1.0, 1.05), blink=None),
}


def ncc(img, tpl):
    img = np.asarray(img, np.float64); tpl = np.asarray(tpl, np.float64)
    img = img - img.mean()
    t = tpl - tpl.mean(); tn = np.sqrt((t * t).sum())
    num = fftconvolve(img, t[::-1, ::-1], mode="valid")
    s1 = fftconvolve(img, np.ones_like(t), mode="valid")
    s2 = fftconvolve(img * img, np.ones_like(t), mode="valid")
    return num / (np.sqrt(np.maximum(s2 - s1 * s1 / t.size, 1e-6)) * tn)


def warp(a, ang, sc):
    """rotate (deg) + scale a patch (H, W, C) about its centre, same size."""
    if ang == 0 and sc == 1.0:
        return a
    h, w = a.shape[:2]
    th = np.deg2rad(ang)
    c, s = np.cos(th) / sc, np.sin(th) / sc
    M = np.array([[c, -s], [s, c]])
    off = np.array([h / 2, w / 2]) - M @ np.array([h / 2, w / 2])
    if a.ndim == 2:
        return nd.affine_transform(a, M, offset=off, order=1, mode="nearest")
    return np.stack([nd.affine_transform(a[..., k], M, offset=off, order=1, mode="nearest") for k in range(a.shape[2])], -1)


def ellipse(h, w, soft=0.22):
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot((xx - (w - 1) / 2) / (w / 2), (yy - (h - 1) / 2) / (h / 2))
    return np.clip((1 - r) / soft, 0, 1)


def head_track(draw_gray, tpl, centre, search, rots, scales):
    """best (cx, cy, ang, sc) of tpl (a grey head patch from the model's end drawing) in draw_gray near centre."""
    H, W = draw_gray.shape
    th, tw = tpl.shape
    x0 = int(max(0, centre[0] - search - tw)); x1 = int(min(W, centre[0] + search + tw))
    y0 = int(max(0, centre[1] - search - th)); y1 = int(min(H, centre[1] + search + th))
    reg = draw_gray[y0:y1, x0:x1]
    best = None
    for ang in rots:
        for sc in scales:
            t = warp(tpl, ang, sc)
            m = ncc(reg, t)
            yy, xx = np.unravel_index(np.argmax(m), m.shape)
            v = m[yy, xx]
            if best is None or v > best[0]:
                best = (float(v), x0 + xx + tw / 2, y0 + yy + th / 2, ang, sc)
    return best


def _lids(face, st):
    import json
    global FBOX
    if FBOX is None:
        FBOX = json.loads((HERE.parent / "faces" / "boxes.json").read_text())
    p = STATES / f"{face}-{st}.png"
    a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
    _, x, y, _s = FBOX[face]
    return a[..., :3], a[..., 3:] / 255, (x, y)


def plate_with(P, face, st):
    if st is None:
        return P
    rgb, al, (x, y) = _lids(face, st)
    out = P.copy()
    h, w = rgb.shape[:2]
    out[y:y + h, x:x + w] = out[y:y + h, x:x + w] * (1 - al) + rgb * al
    return out


TRACKS = {}


def for_move(move):
    if move not in CFG:
        return None
    cfg = CFG[move]

    def apply(M, j, out):
        n = len(M.plates_pending) if hasattr(M, "plates_pending") else len(M.draw)
        if j == 0 and M.A is not None or j == n - 1 and M.B is not None:
            return out                                  # the ends ARE the plates
        X0, Y0 = M.crop[:2]
        D = M.draw[j]
        g = D.mean(2)
        first_half = j < n // 2
        st_a = st_b = None
        if cfg["blink"]:                                # the change sits inside a blink: half, closed | closed, half
            k = n // 2
            st_a = {k - 2: "half", k - 1: "closed"}.get(j)
            st_b = {k: "closed", k + 1: "half"}.get(j)
        for name, boxA, boxB in cfg["faces"]:
            use_a = (first_half and boxA is not None) or boxB is None
            box = boxA if use_a else boxB
            src = M.A if use_a else M.B
            if cfg["blink"]:
                src = plate_with(src, cfg["blink"][0] if use_a else cfg["blink"][1], st_a if use_a else st_b)
            x0, y0, x1, y1 = box
            # the template: the MODEL's own end drawing at the plate's face box (the model's head, its style)
            endD = M.draw[0] if use_a else M.draw[-1]
            tpl = endD[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0].mean(2)
            prev = TRACKS.get((move, name, j - 1 if use_a else j + 1))
            c0 = prev[1:3] if prev else ((x0 + x1) / 2 - X0, (y0 + y1) / 2 - Y0)
            r = head_track(g, tpl, c0, cfg["search"], cfg["rot"], cfg["scale"])
            TRACKS[(move, name, j)] = r
            _, cx, cy, ang, sc = r
            patch = src[y0:y1, x0:x1]
            h, w = patch.shape[:2]
            al = ellipse(h, w)
            pw_, al_w = warp(patch, ang, sc), warp(al, ang, sc)
            px = int(round(X0 + cx - w / 2)); py = int(round(Y0 + cy - h / 2))
            reg = out[py:py + h, px:px + w]
            out[py:py + h, px:px + w] = reg * (1 - al_w[..., None]) + pw_ * al_w[..., None]
        return out

    def run(M, j, out):
        # track order: first half forward from drawing 0, second half backward from the last
        return apply(M, j, out)
    return run
