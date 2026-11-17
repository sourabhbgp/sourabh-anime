"""kgrid step 2 (worker kgrid, 2026-11-17): S7-01 kitchen move from ONE grid (raw/grid-N.png, panels 1..6 on P1's
camera via cut_reg.py). Every frame = P1's own pixels outside ONE fixed soft mask (room, counter, cabinets, his legs,
her body below the shoulders: diff 0 there), inside it: P1/P2/P3 approved plates with their lip charts (regm) on the
keys, the grid panel on the in-betweens (colour matched on the mask edge) with the nearest key's faces pasted
(template-tracked onto the drawn head).  PY grid/build_grid.py g1 [--frames]  -> grid/out, grid/frames24"""
import sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent; KIT = HERE.parent
sys.path.insert(0, str(KIT / "ib")); _a = sys.argv; sys.argv = [sys.argv[0]]
import build_ib as B                    # noqa: E402  (KA.regm, KC.plate, face_c)
sys.argv = _a
KA, KC = B.KA, B.KC
PW, PH = KA.PW, KA.PH
TAG = sys.argv[1] if len(sys.argv) > 1 else "g1"
OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
P1 = KC.plate("P1")

# ---------------------------------------------------------------- ONE fixed mask (941 px), never changes per frame
POLYS = [
    [(140, 555), (480, 555), (480, 740), (470, 960), (300, 968), (140, 960)],            # his head, torso, both arms
    [(330, 950), (480, 945), (480, 1040), (330, 1040)],                                   # his left hand onto the counter
    [(400, 735), (650, 735), (650, 935), (400, 935)],                                     # kadhai, his reach, the ladle
    [(520, 720), (705, 720), (720, 880), (520, 890)],                                     # her right (ladle) arm
]
HER_HEAD = (741, 680, 100, 125)          # ellipse cx, cy, rx, ry (head + hair, above the shoulders)
def fixed_mask():
    im = Image.new("L", (PW, PH), 0); d = ImageDraw.Draw(im)
    for p in POLYS: d.polygon(p, fill=255)
    cx, cy, rx, ry = HER_HEAD; d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    m = np.asarray(im, np.float32) / 255
    return np.clip(nd.gaussian_filter(m, 9) * 1.15, 0, 1)
M = fixed_mask(); M3 = M[..., None]

def load(p): return np.asarray(Image.open(p).convert("RGB"), np.float32)
def colour_to_p1(X):
    ring = (M > 0.05) & (M < 0.6)
    a, b = X[ring], P1[ring]
    g = np.clip(b.std(0) / (a.std(0) + 1e-3), 0.85, 1.15)
    X = (X - a.mean(0)) * g + b.mean(0)
    # low-frequency residual so the panel's wall/counter tone meets P1's at the mask edge
    res = nd.gaussian_filter(P1 - X, (25, 25, 0))
    w = np.clip(1 - M, 0, 1)[..., None]
    return X + res * np.clip(w * 2 + 0.25, 0, 1)

FACES = {"P1": ["himP1", "mumP1"], "P2": ["himP2", "mumP2"], "P3": ["himP3", "mumP3"]}
def face_alpha(cx, cy, s):
    yy, xx = np.mgrid[0:PH, 0:PW]
    r = np.hypot((xx - cx) / (s * 0.46), (yy - cy) / (s * 0.52))
    return np.clip((1.0 - r) / 0.18, 0, 1)
def track(X, K, cx, cy, s, rng=45):
    """where the key's face (K around cx,cy) sits in the drawing X: translation by template match."""
    h = int(s * 0.45)
    g = lambda a: cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    t = g(K)[int(cy) - h:int(cy) + h, int(cx) - h:int(cx) + h]
    y0, x0 = int(cy) - h - rng, int(cx) - h - rng
    win = g(X)[y0:y0 + 2 * h + 2 * rng, x0:x0 + 2 * h + 2 * rng]
    r = cv2.matchTemplate(win, t, cv2.TM_CCOEFF_NORMED); _, v, _, (mx, my) = cv2.minMaxLoc(r)
    return mx - rng, my - rng, v

# drawing -> (source, nearest key for faces)
# P2/P3 plates are drawn bigger than P1 (stove doubled, hips seam under the lock), so panels 4 and 6 carry the
# bodies on P1's scale and the approved P2/P3 faces (with their lip charts) are pasted onto them
# g5 takes the P2 faces: P3's face patch carries the potato at his lips (double potato with the drawn hand)
IBS = {"g2": ("2", "P1"), "g3": ("3", "P2"), "P2": ("4", "P2"), "g5": ("5", "P2"), "P3": ("6", "P3")}
_cache = {}
def drawing_content(d, t):
    if d == "P1":
        return KA.regm(d, t)
    src, key = IBS[d]
    if d not in _cache:
        X = colour_to_p1(load(HERE / "panels" / f"{TAG}-{src}.png"))
        offs = {}
        for f in FACES[key]:
            cx, cy, s = KA.face_c(f)
            offs[f] = track(X, KA.regm(key, -9), cx, cy, s)
        _cache[d] = (X, offs)
        print(d, {k: (v[0], v[1], round(v[2], 2)) for k, v in offs.items()})
    X, offs = _cache[d]
    X = X.copy(); K = KA.regm(key, t)
    for f, (dx, dy, v) in offs.items():
        cx, cy, s = KA.face_c(f)
        Ks = np.roll(np.roll(K, dy, 0), dx, 1)
        a = face_alpha(cx + dx, cy + dy, s)[..., None]
        X = X * (1 - a) + Ks * a
    return X

CHART = [(216, "P1"), (254, "g2"), (258, "g3"), (262, "P2"), (275, "g5"), (281, "P3")]
T_IN, T_OUT = 9.0, 12.6
def drawing_at(f): return max((x for x in CHART if x[0] <= f), key=lambda x: x[0])[1]
def frame(f):
    t = f / 24; C = drawing_content(drawing_at(f), t)
    return P1 * (1 - M3) + C * M3

if __name__ == "__main__":
    Image.fromarray((M * 255).astype(np.uint8)).save(OUT / "mask.png")
    for f0, d in CHART:
        Image.fromarray(np.clip(frame(f0), 0, 255).astype(np.uint8)).save(OUT / f"{d}.png")
    json.dump(dict(move="kitchen", method="one grid (kgrid): P1 room lock + one fixed mask", window=[T_IN, T_OUT],
                   drawings=[dict(frame24=a, time=round(a / 24, 4), drawing=b) for a, b in CHART]),
              open(HERE / "chart.json", "w"), indent=1)
    if "--frames" in sys.argv:
        fd = HERE / "frames24"; fd.mkdir(exist_ok=True); mx = 0
        for f in range(int(T_IN * 24), int(T_OUT * 24)):
            F = np.clip(frame(f), 0, 255)
            mx = max(mx, float(np.abs(F - P1)[M < 0.002].max()))
            Image.fromarray(F.astype(np.uint8)).save(fd / f"{f:04d}.png")
        print("frames24 written; max diff vs P1 outside the mask:", round(mx, 2))
