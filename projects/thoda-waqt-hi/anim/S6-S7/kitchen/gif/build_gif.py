"""S7-01 kitchen 9.0-12.6 by the GIF APPROACH (worker kgif, 2026-11-17).
guide-raw.png (one Codex 4x4 sheet from P1) = the motion; each picked cell -> a Codex IN-PLACE edit of P1
(draw/D*.png). Every frame = P1's own pixels except, per drawing, a TIGHT matte of the moving limbs only
(his right arm, his left forearm, her ladle forearm + ladle) taken from that drawing. Where P1's own raised arms /
ladle were and the drawing has background: lock/clean.png (P1 with the people removed, registered + tone matched).
Faces: P1's heads, never moved; his "Dho liye!" mouths = kcomp chart on himP1; her "Chal hat!" = mouths/mumP1-*.png
(Codex edits of P1's own face crop), mouth region only.
  PY build_gif.py [--frames]   -> out/D*.png, masks/D*.png, chart.json, checks.json, frames24/NNNN.png
PY = cv venv (numpy scipy pillow opencv)."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
MK = KIT.parent / "moves" / "kitchen"
sys.path.insert(0, str(MK)); sys.path.insert(0, str(MK.parent))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import kcomp as KC                      # noqa: E402  (himP1 lip chart on P1)
sys.argv = _argv
PW, PH = 941, 1672
S = PW / 1080
yy, xx = np.mgrid[0:PH, 0:PW]
OUT = HERE / "out"; OUT.mkdir(exist_ok=True); (HERE / "masks").mkdir(exist_ok=True)

def load(p):
    return np.asarray(Image.open(p).convert("RGB").resize((PW, PH), Image.LANCZOS), np.float32)
def save(a, p):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
gray = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY),
                                  (0, 0), 1.2).astype(np.float32)

def ecc(ref, mov, msk):
    W = np.eye(2, 3, dtype=np.float32)
    a, b = gray(ref), gray(mov)
    for lv in (4, 2, 1):
        Sm = np.array([[1 / lv, 0, 0], [0, 1 / lv, 0], [0, 0, 1]], np.float32)
        A = cv2.resize(a, None, fx=1 / lv, fy=1 / lv); B = cv2.resize(b, None, fx=1 / lv, fy=1 / lv)
        m = cv2.resize(msk, None, fx=1 / lv, fy=1 / lv, interpolation=cv2.INTER_NEAREST)
        Wl = (Sm @ np.vstack([W, [0, 0, 1]]) @ np.linalg.inv(Sm))[:2].astype(np.float32)
        try:
            _, Wl = cv2.findTransformECC(A, B, Wl, cv2.MOTION_AFFINE,
                                         (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 3)
            W = (np.linalg.inv(Sm) @ np.vstack([Wl, [0, 0, 1]]) @ Sm)[:2].astype(np.float32)
        except cv2.error as e:
            print("ecc fail", lv, e)
    return W
def warp(a, W):
    return cv2.warpAffine(a, W, (PW, PH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)

P1 = load(KIT / "frames" / "P1.png")
# ---------------------------------------------------------------- clean room registered onto P1 (as lock/)
PEOPLE = np.zeros((PH, PW), bool)
PEOPLE[560:1460, 140:510] = True; PEOPLE[570:1470, 600:910] = True; PEOPLE[760:1010, 420:730] = True
CL = load(KIT / "lock" / "clean.png")
CL = warp(CL, ecc(P1, CL, ((~PEOPLE) * 255).astype(np.uint8)))
room = ~nd.binary_dilation(PEOPLE, iterations=10)
CL = np.clip((CL - CL[room].mean(0)) * (P1[room].std(0) / (CL[room].std(0) + 1e-3)) + P1[room].mean(0), 0, 255)
res = (P1 - CL) * room[..., None]
wsum = nd.gaussian_filter(room.astype(np.float32), 40)[..., None] + 1e-3
CL = np.clip(CL + np.stack([nd.gaussian_filter(res[..., k], 40) for k in range(3)], -1) / wsum, 0, 255)

def poly(polys):
    im = Image.new("L", (PW, PH), 0); d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon(p, fill=255)
    return np.asarray(im, np.float32) / 255

# ---------------------------------------------------------------- zones (941 px)
# LIMB ZONE: where a moving limb may ever be (his arms' whole path to the kadhai and his mouth, her ladle arm)
# minus the faces; the matte is found inside it per drawing. OLD = P1's own raised arms + ladle (to reveal).
FACE_HIM = (313.7, 684.0, 148.1); FACE_MUM = (740.6, 688.3, 148.1)
def oval(c, kx=0.40, ky=0.44):
    cx, cy, s = c
    return np.hypot((xx - cx) / (s * kx), (yy - cy) / (s * ky)) < 1
LIMB_Z = json.loads((HERE / "zones.json").read_text()) if (HERE / "zones.json").exists() else None

# ---------------------------------------------------------------- mouths
def mum_patch(st):
    """her mouth state on P1's face: (rgb, alpha) full frame, or None for P1's own mouth."""
    if st is None:
        return None
    p = HERE / "mouths" / f"mumP1-{st}.png"
    if not p.exists():
        return None
    crop = np.asarray(Image.open(p).convert("RGB").resize((round(340 * S), round(340 * S)), Image.LANCZOS), np.float32)
    x0, y0 = round(680 * S), round(620 * S)
    big = P1.copy(); h, w = crop.shape[:2]
    # small shift search so the redrawn crop lands on P1 (eyes/nose band)
    ref = P1[y0:y0 + h, x0:x0 + w]
    best = (1e9, 0, 0)
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            c = np.roll(np.roll(crop, dy, 0), dx, 1)
            e = np.abs(c[20:int(h * .55), 20:-20] - ref[20:int(h * .55), 20:-20]).mean()
            if e < best[0]: best = (e, dy, dx)
    crop = np.roll(np.roll(crop, best[1], 0), best[2], 1)
    big[y0:y0 + h, x0:x0 + w] = crop
    al = np.zeros((PH, PW), np.float32)
    # mouth ellipse (her mouth in P1 at about 1080px (848, 860) -> 941)
    mx, my = MOUTH_MUM
    al[np.hypot((xx - mx) / 30.0, (yy - my) / 24.0) < 1] = 1
    al = nd.gaussian_filter(al, 3.5)
    return big, al[..., None]
MOUTH_MUM = (850 * S, 826 * S)
def chart_mum(t):
    st = KC.chart_mum(t)
    return {"ee": "ee", "slight": "slight", "closed": None, "smile": None, None: "laugh"}[st]

_mc = {}
def faces(t):
    """P1 with his lip-chart mouth and her mouth state at t (no head moves)."""
    k = (KC.chart_him(t), chart_mum(t))
    if k not in _mc:
        A = KC.with_mouths("P1", t)
        mp = mum_patch(k[1])
        if mp is not None:
            A = A * (1 - mp[1]) + mp[0] * mp[1]
        _mc[k] = A
    return _mc[k]

# ---------------------------------------------------------------- the limb matte, per drawing
# where moving limbs may be (941 px): his arms' whole path (shoulders to kadhai to mouth, his hand on the counter top)
# and her ladle forearm + ladle, LEFT of her shoulder line (her body, braid, head: P1 always)
LIMB_ZONE = poly([[(150, 600), (470, 600), (660, 760), (700, 780), (700, 1000), (520, 1060), (150, 1060)]])
LIMB_ZONE[:, 695:] = 0
FACE_LOCK = oval(FACE_HIM) | oval(FACE_MUM)
LOWER_FACE_FREE = {"D14", "D16"}            # the potato at his lips: hand may cross his chin/mouth
def face_lock(name):
    m = FACE_LOCK.copy()
    if name in LOWER_FACE_FREE:
        cx, cy, s = FACE_HIM
        m &= ~(oval(FACE_HIM) & (yy > cy + s * 0.05))
    return m

def build_drawing(name):
    D = load(HERE / "draw" / f"{name}.png")
    Z = LIMB_ZONE > 0
    W = ecc(P1, D, ((~nd.binary_dilation(Z, iterations=20)) * 255).astype(np.uint8))
    D = warp(D, W)
    outside = ~nd.binary_dilation(Z, iterations=20)
    err = float(np.abs(D - P1)[outside].mean())
    d = nd.gaussian_filter(np.abs(D - P1).max(2), 1.5)
    ch = (d > 28) & Z & ~face_lock(name)
    ch = nd.binary_opening(ch, iterations=2)
    ch = nd.binary_closing(ch, iterations=4)
    lab, n = nd.label(ch)
    if n:
        sz = nd.sum(ch, lab, range(1, n + 1))
        ch = np.isin(lab, [i + 1 for i, s_ in enumerate(sz) if s_ > 400])
    ch = nd.binary_fill_holes(ch)
    ch = nd.binary_dilation(ch, iterations=2) & ~face_lock(name)
    # inside the matte: where the drawing shows plain room (its background ~ the clean room), the clean room
    # ONLY where P1 had a limb/ladle (P1 unlike the clean room) that the drawing removed (drawing like the clean room)
    p1_thing = nd.gaussian_filter(np.abs(P1 - CL).max(2), 1.5) > 40
    bg = (nd.gaussian_filter(np.abs(D - CL).max(2), 1.5) < 22) & p1_thing & ch
    bg = nd.binary_opening(bg, iterations=2)
    lab, n = nd.label(bg)
    if n:
        sz = nd.sum(bg, lab, range(1, n + 1))
        bg = np.isin(lab, [i + 1 for i, s_ in enumerate(sz) if s_ > 150])
    bg = nd.binary_closing(bg, iterations=2)
    b = np.clip(nd.gaussian_filter(bg.astype(np.float32), 1.0) * 1.2, 0, 1)[..., None]
    src = D * (1 - b) + CL * b
    # colour landing on the matte's edge ring (drawing tone onto P1)
    ring = nd.binary_dilation(ch, iterations=3) & ~ch
    m = np.clip(nd.gaussian_filter(ch.astype(np.float32), 1.2) * 1.3, 0, 1)
    m[~nd.binary_dilation(ch, iterations=3)] = 0
    save(m * 255, HERE / "masks" / f"{name}.png")
    info = dict(reg_err_outside=round(err, 2), matte_px=int(ch.sum()), clean_px=int((ch & bg).sum()),
                ecc=np.round(W, 3).tolist())
    print(name, info)
    return src, m[..., None], info

# ---------------------------------------------------------------- chart (24 fps; contacts on the sounds)
# P1 holds through "Dho liye!" (mouths to 10.21); reach on twos from 10.25, hand in the kadhai at 10.42 (reach 10.4);
# ladle wind-up, TAP on f261 (10.875, the ladle sound 10.9); snatch back; potato at his lips f280 (11.67, bite 11.7).
CHART = [(216, "P1"), (246, "D03"), (248, "D04"), (250, "D05"), (253, "D07"), (257, "D08"), (261, "D09"),
         (266, "D11"), (273, "D14"), (280, "D16")]      # D13 (drawn) dropped: its hand sits below D11's, the path doubled back
F0, F1 = 216, 302            # 9.0 .. 12.6 (S7-02 at 12.6)
def drawing_at(f):
    return max((x for x in CHART if x[0] <= f), key=lambda x: x[0])[1]

_D = {}
def frame(f):
    t = f / 24
    A = faces(t)
    d = drawing_at(f)
    if d == "P1":
        return A, np.zeros((PH, PW, 1), np.float32)
    if d not in _D:
        _D[d] = build_drawing(d)
    src, m, _ = _D[d]
    return A * (1 - m) + src * m, m

if __name__ == "__main__":
    avail = [d for _, d in CHART if d == "P1" or (HERE / "draw" / f"{d}.png").exists()]
    CHART[:] = [c for c in CHART if c[1] in avail]
    checks = {}
    for f0, d in CHART:
        fr, m = frame(f0)
        save(fr, OUT / f"{d}.png")
        mouth = np.zeros((PH, PW), bool)
        for c in (FACE_HIM, FACE_MUM):
            mouth |= oval(c, 0.5, 0.55)
        outside = (m[..., 0] == 0) & ~mouth
        checks[d] = dict(frame24=f0, time=round(f0 / 24, 4),
                         diff_to_P1_outside_matte_max=float(np.abs(fr - P1)[outside].max()),
                         **(_D[d][2] if d in _D else {}))
    (HERE / "checks.json").write_text(json.dumps(checks, indent=1))
    (HERE / "chart.json").write_text(json.dumps({"move": "kitchen", "method": "GIF approach (kgif): 4x4 Codex guide, "
        "in-place P1 edits, tight per-drawing limb mattes, P1 elsewhere, lip charts on P1 faces",
        "window": [F0 / 24, F1 / 24], "drawings": [{"frame24": f, "time": round(f / 24, 4), "drawing": d,
        "guide_cell": None if d == "P1" else "G" + d[1:]} for f, d in CHART]}, indent=1))
    print(json.dumps(checks, indent=1))
    if "--frames" in sys.argv:
        fd = HERE / "frames24"; fd.mkdir(exist_ok=True)
        for f in range(F0, F1):
            save(frame(f)[0], fd / f"{f:04d}.png")
        print("frames24 written")
