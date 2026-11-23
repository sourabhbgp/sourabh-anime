"""builder3 helpers (E1, E2, E3 step 2). Plates are float RGB 941x1672 (PS); E3-02's 941x1872 frames are their centre
1672 rows (what step 1 shows). Edits are registered on their key (ORB similarity outside the changed zone, anim/H/hlib)
and pasted only inside a difference matte, so outside it every pixel is the key's own (hand-action rule)."""
import json, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[3]
FR = PROJ / "board/frames"
WORK = HERE / "work"
sys.path.insert(0, str(PROJ / "anim/H"))
import hlib  # noqa: E402

PS = (941, 1672)
FPS = 30


def rgb(p, size=PS):
    im = Image.open(p).convert("RGB")
    if im.size == (941, 1872):
        im = im.crop((0, 100, 941, 1772))
    return np.asarray(im if im.size == size else im.resize(size, Image.LANCZOS), np.float32)


@lru_cache(maxsize=40)
def frame(name):
    return rgb(FR / f"{name}.png")


@lru_cache(maxsize=60)
def img(path):
    return rgb(path)


@lru_cache(maxsize=60)
def mask(path):
    return np.asarray(Image.open(path).convert("L"), np.float32) / 255


def save(a, p):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(p)


def save_mask(m, p):
    Image.fromarray(np.clip(m * 255 + 0.5, 0, 255).astype(np.uint8), "L").save(p)


def register(edit, key, box):
    e = cv2.cvtColor(edit.astype(np.uint8), cv2.COLOR_RGB2BGR)
    k = cv2.cvtColor(key.astype(np.uint8), cv2.COLOR_RGB2BGR)
    return cv2.cvtColor(hlib.register(e, k, box), cv2.COLOR_BGR2RGB).astype(np.float32)


def diffmask(A, K, zone, thr=22, close=9, grow=5, feather=3.0, keep_largest=0, exclude=None, coarse=0):
    """1 where A differs from K inside zone (x0,y0,x1,y1); holes filled, grown, feathered. coarse = blur both first
    (sigma px), so a redrawn texture (knit) does not count, only shapes (a hand moving over it)."""
    if coarse:
        A, K = cv2.GaussianBlur(A, (0, 0), coarse), cv2.GaussianBlur(K, (0, 0), coarse)
    d = cv2.GaussianBlur(np.abs(A - K).max(axis=2), (0, 0), 1.2)
    m = (d > thr).astype(np.uint8)
    z = np.zeros_like(m)
    x0, y0, x1, y1 = zone
    z[y0:y1, x0:x1] = 1
    m &= z
    for b in exclude or []:
        m[b[1]:b[3], b[0]:b[2]] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    if keep_largest:
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1:
            m = np.isin(lab, np.argsort(-st[1:, cv2.CC_STAT_AREA])[:keep_largest] + 1).astype(np.uint8)
    ff = m.copy()
    h, w = m.shape
    cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 1)
    m = m | (1 - ff)
    if grow:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1, 2 * grow + 1)))
    m = m.astype(np.float32) * z
    if feather:
        m = cv2.GaussianBlur(m, (0, 0), feather)
    return np.clip(m, 0, 1)


def comp(base, layer, a):
    a = a[..., None] if a.ndim == 2 else a
    return layer * a + base * (1 - a)


# ---------------- lip sync ----------------
STATES = json.load(open(HERE / "states.json"))["lines"]


@lru_cache(maxsize=12)
def mouths(tag):
    """The four aligned mouths (RGBA, face-box size) and the face box in plate px."""
    d = HERE / "lipsync" / tag
    box = json.load(open(d / "box.json"))["box"]
    ms = []
    for i in range(4):
        a = np.asarray(Image.open(d / f"mouth{i}.png").convert("RGBA"), np.float32)
        ms.append((a[..., :3], a[..., 3] / 255))
    return box, ms


def state(line, n):
    L = STATES[line]
    k = n - L["first"]
    return L["states"][k] if 0 <= k < len(L["states"]) else None


def paste_mouth(plate, tag, s):
    """Paste mouth state s (0..3) of face tag onto a copy of plate (head locked: the face box never moves)."""
    if s is None:
        return plate
    (x, y, size), ms = mouths(tag)
    out = plate.copy()
    m, a = ms[s]
    if m.shape[0] != size:
        m = cv2.resize(m, (size, size), interpolation=cv2.INTER_AREA)
        a = cv2.resize(a, (size, size), interpolation=cv2.INTER_AREA)
    out[y:y + size, x:x + size] = comp(out[y:y + size, x:x + size], m, a)
    return out


def sched(t, steps):
    """steps = [(t_from, value), ...] sorted; the value whose t_from <= t is latest (first value before all)."""
    v = steps[0][1]
    for t0, val in steps:
        if t >= t0 - 1e-6:
            v = val
    return v


def lowfix(R, K, zone, thr=26, sigma=24, **opt):
    """An edit that Codex also re-lit (whole sweater a shade brighter): find the real change on a copy whose low
    frequencies are the key's, then correct the edit's low frequencies from the unchanged pixels only (normalized
    blur), so the pasted part sits in the key's light with no seam. Returns (corrected edit, matte)."""
    G = lambda a: cv2.GaussianBlur(a, (0, 0), sigma)
    m0 = diffmask(R + (G(K) - G(R)), K, zone, thr=thr, **opt)
    w = 1 - np.clip(cv2.dilate(m0, np.ones((31, 31), np.uint8)), 0, 1)
    num = G((K - R) * w[..., None])
    den = G(w)[..., None] + 1e-4
    Rc = R + num / den
    return Rc, m0
