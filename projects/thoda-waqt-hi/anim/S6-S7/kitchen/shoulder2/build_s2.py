"""S7-01 kitchen shoulder2 (worker shoulder2, 2026-11-18): gif2 with D03, D04, D05, D14, D16 REDRAWN as Codex in-place
edits of the frames that already carry the steady shoulder (D07 = gif2 f253 for the reach, D11 = f266 for the bite).
Same CHART, same 86 frames (216..301), same lips/faces (gif2's lips.py + faces2.py), room = P1. Frames whose drawing was
not redrawn (P1, D07, D08, D09, D11) are gif2's files bit for bit.
  PY build_s2.py frames [pick D03=N03a ...]   -> frames24/NNNN.png + chart.json
  PY build_s2.py measure                      -> track.json (shoulder cap vs D07, before = gif2, after = shoulder2) + shoulder-plot.png
PY = uv run --with numpy --with scipy --with pillow --with opencv-python-headless --with matplotlib python"""
import sys, json, hashlib, shutil
from pathlib import Path
import numpy as np, cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
G2 = HERE.parent / "gif2"
PW, PH = 941, 1672
yy, xx = np.mgrid[0:PH, 0:PW]
PICK = {"D03": "N03a", "D04": "N04a", "D05": "N05a", "D14": "N14a", "D16": "N16a"}
if (HERE / "pick.json").exists():
    PICK = json.loads((HERE / "pick.json").read_text())
BASE = {"D03": "D07", "D04": "D07", "D05": "D07", "D08": "D07", "D09": "D07", "D14": "D11", "D16": "D11"}     # the drawing each redraw was edited from
MODE = "lock" if "lock" in sys.argv else "std"     # std = gif/'s own matte build on the redrawn drawing (USED); lock = base-lock test (patchy, not used)
TH = 26
L = lambda p: np.asarray(Image.open(p).convert("RGB"), np.float32)

def frames(out):
    sys.path.insert(0, str(G2)); argv = sys.argv; sys.argv = [sys.argv[0]]
    import build_gif2 as B2                       # lips + faces2 installed into BG, no shoulder module
    sys.argv = argv
    BG = B2.BG
    shim = HERE / "_shim"; (shim / "draw").mkdir(parents=True, exist_ok=True); (shim / "masks").mkdir(exist_ok=True)
    for d, n in PICK.items():
        shutil.copy(HERE / "draw" / f"{n}.png", shim / "draw" / f"{d}.png")
    bd, gif_here = BG.build_drawing, BG.HERE
    from scipy import ndimage as nd
    P1, CL = BG.P1, BG.CL
    def std_build(name):                           # gif/'s own build of a redrawn drawing (draw/ + masks/ in _shim)
        BG.HERE = shim
        try:
            return bd(name)
        finally:
            BG.HERE = gif_here
    LOCK = {}
    def locked(name):
        """BASE LOCK: the frame is the BASE drawing's own gif2 layer (D07 / D11: jacket, shoulder, tap, ladle, potatoes,
        pixel for pixel) and the redrawn drawing shows ONLY where it differs from that base (the arm: its new place and
        the place it left). D14/D16: his lower face from the drawing as in gif2 (the potato at his lips)."""
        if name in LOCK: return LOCK[name]
        base = BASE[name]
        srcB, mB, _ = bd(base)                     # gif/'s own drawing + matte (reads gif/draw; BG.save is a no-op here)
        srcN, mN, info = std_build(name)           # registered on the room, clean room where P1's arm was
        Bf = P1 * (1 - mB) + srcB * mB
        Nf = P1 * (1 - mN) + srcN * mN
        Z = BG.LIMB_ZONE > 0
        d = nd.gaussian_filter(np.abs(Nf - Bf).max(2), 1.5)
        ch = (d > TH) & Z & ~BG.face_lock(name)
        ch = nd.binary_opening(ch, iterations=2); ch = nd.binary_closing(ch, iterations=4)
        lab, n = nd.label(ch)
        if n:
            sz = nd.sum(ch, lab, range(1, n + 1))
            ch = np.isin(lab, [i + 1 for i, s_ in enumerate(sz) if s_ > 500])
        ch = nd.binary_fill_holes(ch)
        ch = nd.binary_dilation(ch, iterations=3) & ~BG.face_lock(name)
        if name in BG.LOWER_FACE_FREE:             # his lower face: the drawing's own (as gif2)
            cx, cy, s_ = BG.FACE_HIM
            ch |= (mN[..., 0] > 0.5) & BG.oval(BG.FACE_HIM, 0.55, 0.6) & (yy > cy + s_ * 0.05)
        m = np.clip(nd.gaussian_filter(ch.astype(np.float32), 1.2) * 1.3, 0, 1)
        m[~nd.binary_dilation(ch, iterations=3)] = 0
        Image.fromarray((m * 255).astype(np.uint8)).save(shim / "masks" / f"{name}-lock.png")
        print(name, "base", base, "lock px", int(ch.sum()), "of std matte", info["matte_px"])
        LOCK[name] = (srcB, mB, Nf, m[..., None])
        return LOCK[name]
    BG.save = lambda a, p: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p) if "_shim" in str(p) else None
    out.mkdir(exist_ok=True)
    for f in range(216, 302):
        d = BG.drawing_at(f)
        if d not in PICK:
            shutil.copy(G2 / "frames24" / f"{f:04d}.png", out / f"{f:04d}.png"); continue
        A = BG.faces(f / 24)
        if MODE == "lock":
            srcB, mB, Nf, m = locked(d)
            A = A * (1 - mB) + srcB * mB
            A = A * (1 - m) + Nf * m
        else:
            srcN, mN, _ = std_build(d) if d not in LOCK else LOCK[d]; LOCK[d] = (srcN, mN, None)
            A = A * (1 - mN) + srcN * mN
        Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).save(out / f"{f:04d}.png")
    dr, last = [], None
    for f in range(216, 302):
        p = out / f"{f:04d}.png"; h = hashlib.md5(p.read_bytes()).hexdigest()
        if h != last:
            dr.append({"frame24": f, "time": round(f / 24, 4), "plate": p.name}); last = h
    (out / "chart.json").write_text(json.dumps({"move": "kitchen", "method": "gif2 with D03, D04, D05, D14, D16 redrawn on "
        "one shared shoulder (shoulder2/build_s2.py): same chart, lips and faces as gif2", "clock": "scene t (S6S7 E1 timing)",
        "window": [9.0, 12.6], "size": [PW, PH], "fps": 24, "drawings": dr, "picks": PICK}, indent=1))
    print("distinct", len(dr), "picks", PICK)

# ---- measure: the shoulder cap (as shoulder/steady.py) vs gif2's D07 frame, translation ECC
CAP = ((np.hypot((xx - 235) / 55, (yy - 770) / 40) < 1) & (yy > 738)).astype(np.uint8) * 255   # steady.py's cap (the sleeve head: also turns with the arm)
YOKE = ((xx > 200) & (xx < 300) & (yy > 735) & (yy < 792)).astype(np.uint8) * 255     # shoulder top line + yoke seam + collar wing: does not turn with the arm
g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)
def cap_pos(ref, a, CAP=CAP):
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(g(ref), g(a), W, cv2.MOTION_TRANSLATION,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-6), CAP, 7)
    except cv2.error:
        return None
    return [round(float(W[0, 2]), 2), round(float(W[1, 2]), 2)]
MASK = YOKE
def track(d):
    ref = L(G2 / "frames24" / "0253.png"); c = {}; o = {}
    for f in range(246, 302):
        p = d / f"{f:04d}.png"; h = hashlib.md5(p.read_bytes()).hexdigest()
        if h not in c: c[h] = cap_pos(ref, L(p), MASK)
        o[f] = c[h]
    return o
def measure():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    tr = {"note": "shoulder top line + yoke seam (x 200-300, y 735-792) vs gif2 f253 (D07), px, translation ECC; frames 246..301 (P1 216..245 = hands up, not comparable)",
          "before_gif2": track(G2 / "frames24"), "after_shoulder2": track(HERE / "frames24")}
    (HERE / "track.json").write_text(json.dumps(tr, indent=1))
    fs = list(range(246, 302)); fig, ax = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    for k, (lab, col) in {"before_gif2": ("v5 / gif2", "tab:red"), "after_shoulder2": ("shoulder2", "tab:green")}.items():
        for i, nm in enumerate(("x (lean) px", "y (bob, + = down) px")):
            ax[i].step(fs, [tr[k][f][i] if tr[k][f] else np.nan for f in fs], where="post", color=col, label=lab, lw=2)
            ax[i].set_ylabel(nm); ax[i].grid(alpha=.3); ax[i].axhline(0, color="k", lw=.5)
    for f, n in ((246, "D03"), (248, "D04"), (250, "D05"), (253, "D07"), (257, "D08"), (261, "D09"), (266, "D11"), (273, "D14"), (280, "D16")):
        ax[0].axvline(f, color="gray", lw=.5, ls=":"); ax[0].text(f + .2, ax[0].get_ylim()[1], n, fontsize=8, va="top")
        ax[1].axvline(f, color="gray", lw=.5, ls=":")
    ax[0].legend(); ax[1].set_xlabel("frame (24 fps, scene clock)"); ax[0].set_title("S7 kitchen: his right shoulder (top line + yoke seam) per frame, relative to D07")
    fig.tight_layout(); fig.savefig(HERE / "shoulder-plot.png", dpi=110)
    for k in ("before_gif2", "after_shoulder2"):
        v = {f: tr[k][f] for f in (246, 248, 250, 253, 257, 261, 266, 273, 280)}; print(k, v)

if __name__ == "__main__":
    what = sys.argv[1:] or ["frames", "measure"]
    for a in what:
        if "=" in a: k, v = a.split("="); PICK[k] = v
    if "frames" in what: frames(HERE / ("frames24-lock" if MODE == "lock" else "frames24"))
    if "measure" in what: measure()
