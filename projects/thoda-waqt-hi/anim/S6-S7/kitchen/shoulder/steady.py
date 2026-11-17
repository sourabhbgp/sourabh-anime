"""S7-01 kitchen: steadier shoulder for the gif2 reach/bite (worker shoulder, 2026-11-18). Same frames, same timing.
Per drawing, his whole arm+jacket layer (the drawing's own matte, x < 560, faded out by 620 so her ladle side stays)
is SHIFTED rigidly (no rotation, no warp) so the shoulder cap lies on a steady path: no up/down bob, half the lean.
Faces (lips) = gif2's, room = P1, frames without a drawing are gif2's bit for bit.
  PY steady.py measure   -> track (shoulder cap per frame, before) into track.json
  PY steady.py frames    -> frames24/NNNN.png + chart.json (216..301), then measure again (after)
PY = uv run --with numpy scipy pillow opencv-python-headless."""
import sys, json, hashlib
from pathlib import Path
import numpy as np, cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
G2 = HERE.parent / "gif2"
PW, PH = 941, 1672
yy, xx = np.mgrid[0:PH, 0:PW]
CAP = ((np.hypot((xx - 235) / 55, (yy - 770) / 40) < 1) & (yy > 738)).astype(np.uint8) * 255
REF = 253                                     # D07 frame = the reference shoulder
g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)
L = lambda p: np.asarray(Image.open(p).convert("RGB"), np.float32)

def cap_pos(ref, a):
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(g(ref), g(a), W, cv2.MOTION_TRANSLATION,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-6), CAP, 7)
    except cv2.error:
        return None
    return [round(float(W[0, 2]), 2), round(float(W[1, 2]), 2)]

def measure(d):
    ref = L(G2 / "frames24" / f"{REF:04d}.png")
    return {f: cap_pos(ref, L(d / f"{f:04d}.png")) for f in range(216, 302)}

# measured shoulder cap vs D07 (gif2, MOTION_TRANSLATION on CAP): dx, dy
CAPM = {"D03": (-12.3, 3.2), "D04": (-5.0, -2.6), "D05": (-0.3, -4.1), "D07": (0, 0), "D08": (5.3, -0.7),
        "D09": (5.0, -1.8), "D11": (-1.1, -0.8), "D14": (-10.3, 4.5), "D16": (-6.4, 2.3)}
# D14/D16: hand at his lips over the drawing's own lower face: not shifted (the potato must stay on the mouth)
KEEP = {"D14", "D16"}
def target(d):
    if d in KEEP:
        return CAPM[d]
    x, y = CAPM[d]
    return (0.5 * x, 0.0)                       # half the lean, no bob

def shift(a, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(a, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def person(BG, d, src, m):
    """soft mask of his body (jacket, shirt, sleeve, skin, hair edge) inside the drawing's matte, viewer-left side."""
    from scipy import ndimage as nd
    hsv = cv2.cvtColor(np.clip(src, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    sat = hsv[..., 1] / 255.0
    diff = nd.gaussian_filter(np.abs(src - BG.CL).max(2), 1.2)
    P = (diff > 35) & (sat > 0.22) & (m[..., 0] > 0.3) & (xx < 565) & ~BG.face_lock(d)
    P = nd.binary_closing(nd.binary_opening(P, iterations=1), iterations=3)
    lab, n = nd.label(P)
    keep = set(np.unique(lab[740:850, 180:300])) - {0}
    P = np.isin(lab, list(keep)); P = nd.binary_fill_holes(P)
    P = nd.binary_dilation(P, iterations=1) & (m[..., 0] > 0.05) & ~BG.face_lock(d)
    return np.clip(nd.gaussian_filter(P.astype(np.float32), 0.8), 0, 1)

def frames(out):
    sys.path.insert(0, str(G2)); sys.argv = [sys.argv[0]]
    import build_gif2 as B2                       # installs lips + faces2 into BG (no shoulder module)
    BG = B2.BG
    BG.save = lambda a, p: None                  # never rewrite gif/masks
    w = np.clip((620 - xx) / 60.0, 0, 1).astype(np.float32)[..., None]     # his side 1, her ladle side 0
    face = BG.face_lock("D07")[..., None]
    out.mkdir(exist_ok=True); used = {}
    for f in range(216, 302):
        d = BG.drawing_at(f)
        src_p = G2 / "frames24" / f"{f:04d}.png"
        if d == "P1" or d in KEEP:
            Image.open(src_p).save(out / f"{f:04d}.png"); continue
        A0, _ = BG.frame(f)                       # rebuild == gif2's own frame (checked)
        chk = float(np.abs(A0 - L(src_p)).max())
        if chk > 2: print("rebuild differs (ecc/codec noise), output = gif2 + delta", f, round(chk, 1))
        src, m, _ = BG._D[d]
        tx, ty = target(d); mx, my = CAPM[d]
        dx, dy = tx - mx, ty - my
        used[d] = (round(dx, 1), round(dy, 1))
        P = person(BG, d, src, m)                 # HIS body pixels only (no room, no ladle, no her hand)
        Ps = shift(P, dx, dy); Ss = shift(src, dx, dy)
        hole = np.clip(P - Ps, 0, 1)[..., None]   # where he was and no longer is: the clean room
        o = A0 * (1 - hole) + BG.CL * hole
        Ps = Ps[..., None]
        o = o * (1 - Ps) + Ss * Ps
        o = L(src_p) + (o - A0)                   # gif2's own pixels wherever the shift changes nothing
        Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(out / f"{f:04d}.png")
    # chart.json (distinct frames)
    dr, last = [], None
    for f in range(216, 302):
        p = out / f"{f:04d}.png"; h = hashlib.md5(p.read_bytes()).hexdigest()
        if h != last:
            dr.append({"frame24": f, "time": round(f / 24, 4), "plate": p.name}); last = h
    (out / "chart.json").write_text(json.dumps({"move": "kitchen", "method": "gif2 + steady shoulder (shoulder/steady.py): "
        "rigid shift of his arm layer per drawing, same frames and timing as gif2", "clock": "scene t (S6S7 E1 timing)",
        "window": [9.0, 12.6], "size": [PW, PH], "fps": 24, "drawings": dr, "shifts_px": used}, indent=1))
    print("shifts", used, "distinct", len(dr))

if __name__ == "__main__":
    what = sys.argv[1:] or ["frames"]
    if "measure" in what:
        before = measure(G2 / "frames24")
        (HERE / "track.json").write_text(json.dumps({"before": before}, indent=1))
    if "frames" in what:
        frames(HERE / "frames24")
        tr = json.loads((HERE / "track.json").read_text()) if (HERE / "track.json").exists() else {}
        tr["after"] = measure(HERE / "frames24")
        (HERE / "track.json").write_text(json.dumps(tr, indent=1))
