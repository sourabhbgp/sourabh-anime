"""S7-01 kitchen as DRAWN in-betweens (worker kib, 2026-11-17). Held drawings, static set, static heads.
P1 > IB-r1 > IB-r2 > P2 > IB-b1 > IB-b2 > P3 on P1's camera (941x1672 builder size).

Every frame = ONE ROOM (P1's own pixels outside the people/stove zone) + the key's people (registered plates, kalign's
regm: the key with its lip-chart mouth) + for an in-between ONLY the moving arm(s) from the Codex drawing (registered
onto its key, pasted inside a mask = where the drawing differs from the key, limited to that drawing's arm zone, faces
cut out, feathered, colour matched on the mask's edge).
  PY ib/build_ib.py            -> ib/out/*.png (the drawings), ib/out/masks/*.png, ib/chart.json
  PY ib/build_ib.py --frames   -> also ib/frames24/NNNN.png for every 24 fps frame 9.0-12.6 (preview)
PY = the cv venv (numpy scipy pillow opencv)."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
KIT = HERE.parent
MK = KIT.parent / "moves" / "kitchen"
sys.path.insert(0, str(MK)); sys.path.insert(0, str(MK.parent))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import kalign as KA, kcomp as KC          # noqa: E402  (regm = registered plate + lip-chart mouth, 941 px)
sys.argv = _argv
PW, PH = KA.PW, KA.PH
S = PW / 1080
OUT = HERE / "out"; (OUT / "masks").mkdir(parents=True, exist_ok=True)

def load941(p):
    return np.asarray(Image.open(p).convert("RGB").resize((PW, PH), Image.LANCZOS), np.float32)

P1 = KC.plate("P1")
# ---------------------------------------------------------------- one room: P1's pixels outside the people + stove
ZONES = [(150, 560, 500, 1410), (615, 575, 905, 1465), (425, 755, 725, 1015)]     # him, her, stove (941 px)
def people_alpha():
    m = np.zeros((PH, PW), np.float32)
    for x0, y0, x1, y1 in ZONES:
        m[y0:y1, x0:x1] = 1
    return np.clip(nd.gaussian_filter(m, 14) * 1.15, 0, 1)[..., None]
PA = people_alpha()

def keyplate(key, t):
    """the key's people (with the lip chart at t) in P1's one room."""
    name = {"P1": "P1", "P2": "P2", "P3": "P3"}[key]
    P = KA.regm(name, t)
    return P if key == "P1" else P1 * (1 - PA) + P * PA

# ---------------------------------------------------------------- in-betweens: which key, which arm zone
# zone = polygon(s) in 941 px where this drawing may change (the moving arms + where they were); faces never
R_ = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
# arm zones only (941 px, read off ib/diag/diffs.png): Codex also redraws the window, shelf and counter edge a little,
# so the zone is just the moving arms, the hand's path and where the arm was; faces cut out (see face_cut)
IB = {
    "IB-r1": dict(key="P1", src="P1.png", zones=[[(175, 690), (470, 690), (470, 950), (500, 950), (500, 1045), (175, 1045)]]),
    "IB-r2": dict(key="P2", src="P2-reg.png", zones=[R_(300, 775, 575, 935), R_(410, 635, 800, 890)]),
    "IB-b1": dict(key="P2", src="P2-reg.png", zones=[R_(215, 740, 575, 945), R_(395, 700, 800, 890)]),
    "IB-b2": dict(key="P3", src="P3-reg.png", zones=[R_(165, 680, 480, 1010), R_(425, 690, 800, 915)],
                  lower_face_free="himP3"),   # the potato leaves his lips: his mouth + chin from the drawing (no line on him)
}
FACE_OVALS = {"P1": ["himP1", "mumP1"], "P2": ["himP2", "mumP2"], "P3": ["himP3", "mumP3"]}

def face_cut(key, lower_free=None):
    """1 everywhere except the two face ovals of the key (features + jaw), soft edge. lower_free: that face keeps only
    the eyes/brows/hair locked (the oval's upper part), its mouth and chin may come from the drawing."""
    m = np.ones((PH, PW), np.float32)
    yy, xx = np.mgrid[0:PH, 0:PW]
    for f in FACE_OVALS[key]:
        cx, cy, s = KA.face_c(f) if f in KC.FB else (0, 0, 0)
        if not s:
            continue
        r = np.hypot((xx - cx) / (s * 0.40), (yy - cy) / (s * 0.42))
        c = np.clip((r - 1.0) / 0.12, 0, 1)
        if f == lower_free:
            c = np.maximum(c, np.clip((yy - (cy + s * 0.02)) / 6.0, 0, 1))
        m = np.minimum(m, c)
    return m

def register(raw, ref, zone_mask):
    """ECC affine of the Codex drawing onto its key, on everything outside the change zone."""
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)
    msk = ((zone_mask < 0.01) * 255).astype(np.uint8)
    W = np.eye(2, 3, dtype=np.float32)
    for lv in (4, 2, 1):
        Sm = np.array([[1 / lv, 0, 0], [0, 1 / lv, 0], [0, 0, 1]], np.float32)
        a = cv2.resize(g(ref), None, fx=1 / lv, fy=1 / lv); b = cv2.resize(g(raw), None, fx=1 / lv, fy=1 / lv)
        m = cv2.resize(msk, None, fx=1 / lv, fy=1 / lv, interpolation=cv2.INTER_NEAREST)
        W3 = np.vstack([W, [0, 0, 1]]).astype(np.float32)
        Wl = (Sm @ W3 @ np.linalg.inv(Sm))[:2].astype(np.float32)
        try:
            _, Wl = cv2.findTransformECC(a, b, Wl, cv2.MOTION_AFFINE,
                                         (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 3)
            W = (np.linalg.inv(Sm) @ np.vstack([Wl, [0, 0, 1]]) @ Sm)[:2].astype(np.float32)
        except cv2.error as e:
            print("ecc fail", lv, e)
    R = cv2.warpAffine(raw, W, (PW, PH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    err = float(np.abs(R - ref)[msk > 0].mean())
    return R, W, err

def poly_mask(polys):
    import PIL.ImageDraw as D
    im = Image.new("L", (PW, PH), 0); d = D.Draw(im)
    for p in polys:
        d.polygon(p, fill=255)
    return np.asarray(im, np.float32) / 255

def build_ib(name, raw_path):
    c = IB[name]
    ref = load941(KIT / "frames" / c["src"])          # what Codex edited
    raw = load941(raw_path)
    Z = np.clip(nd.gaussian_filter(poly_mask(c["zones"]), 7) * 1.1, 0, 1)   # soft zone edge: never a straight seam
    R, W, err = register(raw, ref, nd.binary_dilation(Z > 0, iterations=25).astype(np.float32))
    d = nd.gaussian_filter(np.abs(R - ref).max(2), 2.0)
    ch = (d > 22) & (Z > 0)
    ch = nd.binary_closing(ch, iterations=6)
    ch = nd.binary_fill_holes(ch)
    lab, n = nd.label(ch)                                  # drop specks (texture redraw), keep the arm blobs
    if n:
        sizes = nd.sum(ch, lab, range(1, n + 1))
        ch = np.isin(lab, [i + 1 for i, s_ in enumerate(sizes) if s_ > 900])
    ch = nd.binary_dilation(ch, iterations=7)
    m = np.clip(nd.gaussian_filter(ch.astype(np.float32), 3.0) * 1.2, 0, 1) * Z
    m = m * face_cut(c["key"], c.get("lower_face_free"))
    ring = (m > 0.02) & (m < 0.5)                          # colour gain/offset on the mask's edge
    if ring.sum() > 200:
        a, b = R[ring], ref[ring]
        g_ = np.clip(b.std(0) / (a.std(0) + 1e-3), 0.85, 1.15)
        R = (R - a.mean(0)) * g_ + b.mean(0)
    Image.fromarray((m * 255).astype(np.uint8)).save(OUT / "masks" / f"{name}.png")
    print(f"{name}: reg err {err:.1f} (outside the zone), mask px {int((m > 0.5).sum())}, ecc {np.round(W, 3).tolist()}")
    return np.clip(R, 0, 255), m[..., None]

# ---------------------------------------------------------------- the chart (24 fps, held drawings)
# P1 holds through "Dho liye!" (9.34-10.16, mouths to 10.21) and a beat; reach on fours; tap lands on the ladle sound
# 10.9 (frame 262 = 10.917); P2 holds the tap + "Chal"; snatch on fours; potato at his lips on the bite sound 11.7.
CHART = [(216, "P1"), (254, "IB-r1"), (258, "IB-r2"), (262, "P2"), (273, "IB-b1"), (277, "IB-b2"), (281, "P3")]
T_IN, T_OUT = 9.0, 12.6

def drawing_at(f):
    return max((x for x in CHART if x[0] <= f), key=lambda x: x[0])[1]

_IB = {}
def frame(f):
    t = f / 24
    d = drawing_at(f)
    if d in IB:
        if d not in _IB:
            _IB[d] = build_ib(d, HERE / "raw" / f"{d}.png")
        R, m = _IB[d]
        base = keyplate(IB[d]["key"], t)
        return base * (1 - m) + R * m
    return keyplate(d, t)

if __name__ == "__main__":
    for d in IB:
        if (HERE / "raw" / f"{d}.png").exists():
            _IB[d] = build_ib(d, HERE / "raw" / f"{d}.png")
    for f0, d in CHART:
        Image.fromarray(np.clip(frame(f0), 0, 255).astype(np.uint8)).save(OUT / f"{d}.png")
    if "--frames" in sys.argv:
        fd = HERE / "frames24"; fd.mkdir(exist_ok=True)
        prev = None
        for f in range(int(T_IN * 24), int(T_OUT * 24)):
            Image.fromarray(np.clip(frame(f), 0, 255).astype(np.uint8)).save(fd / f"{f:04d}.png")
        print("frames24 written")
