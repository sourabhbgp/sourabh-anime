"""gif2 step 2 (worker kgif2): his right shoulder follows the video model's shoulder motion.
Track: moves/raw/kvid3-Va-s777.mp4 (on disk, no new runs), retimed by moves/kvid3/timeline.json ("a": 24 fps on twos
from 9.0). Per video frame: ECC Euclidean (shift + angle) of the shoulder cap + upper-arm root patch against frame 0
-> track.json (smoothed). Per drawing: the same fit of the drawing's shoulder patch against P1. Correction per drawing =
video pose at that time o (drawing pose)^-1, applied to the drawing's whole arm layer (src + matte) about the shoulder
joint; the matte gains the jacket shoulder + upper arm, feathered inside the sleeve so the joint never snaps.
  PY shoulder.py track   -> track.json, shoulder-track.png
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
S67 = HERE.parents[1]
CLIP = S67 / "moves" / "raw" / "kvid3-Va-s777.mp4"
TL = json.loads((S67 / "moves" / "kvid3" / "timeline.json").read_text())["a"]
PW, PH = 941, 1672
PIV = (258.0, 790.0)               # his right shoulder joint (941 px), viewer-left
yy, xx = np.mgrid[0:PH, 0:PW]
PATCH = (np.hypot(xx - 250, yy - 785) < 62) & (yy > 735)          # shoulder cap + upper-arm root (below the jaw)
SHOULDER_ADD = (np.hypot((xx - 262) / 70.0, (yy - 815) / 95.0) < 1) & (yy > 752)  # jacket shoulder + upper arm, below the jaw/hair
F0 = 216

def g(a):
    return cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)

def pose(ref, mov, mask=PATCH):
    """(dx, dy, deg) of mov's patch vs ref's, about the pivot."""
    W = None
    for mode, blur in ((cv2.MOTION_EUCLIDEAN, 5), (cv2.MOTION_EUCLIDEAN, 9), (cv2.MOTION_TRANSLATION, 9)):
        W0 = np.eye(2, 3, dtype=np.float32)
        try:
            _, W = cv2.findTransformECC(g(ref), g(mov), W0, mode,
                                        (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-6),
                                        (mask * 255).astype(np.uint8), blur)
            break
        except cv2.error:
            W = None
    if W is None:
        return None
    ang = np.degrees(np.arctan2(W[1, 0], W[0, 0]))
    p = W[:, :2] @ np.array(PIV) + W[:, 2]          # where the ref's pivot lands in mov
    return float(p[0] - PIV[0]), float(p[1] - PIV[1]), float(ang)

def video():
    cap = cv2.VideoCapture(str(CLIP)); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        out.append(cv2.resize(f, (PW, PH), interpolation=cv2.INTER_LANCZOS4)[..., ::-1].astype(np.float32))
    return out

def track():
    V = video()
    raw = []
    for i, f in enumerate(V):           # chain frame to frame (robust), accumulate
        raw.append(pose(V[0], f) or (raw[-1] if raw else (0, 0, 0)))
    raw = np.array(raw)
    sm = np.stack([nd.gaussian_filter1d(raw[:, k], 1.5, mode="nearest") for k in range(3)], 1)
    per24 = {F0 + i: sm[TL[min(i // 2, len(TL) - 1)]].tolist() for i in range(86)}
    js = {"clip": CLIP.name, "pivot": PIV, "raw_per_video_frame": raw.round(2).tolist(),
          "smoothed_per_video_frame": sm.round(2).tolist(), "per_frame24": per24}
    (HERE / "track.json").write_text(json.dumps(js, indent=0))
    return js

def plot(js, dpos):
    W, H = 1200, 520
    im = Image.new("RGB", (W, H), (250, 250, 248)); d = ImageDraw.Draw(im)
    fs = sorted(int(k) for k in js["per_frame24"])
    X = lambda f: 60 + (f - fs[0]) / (fs[-1] - fs[0]) * (W - 90)
    for k, (name, col, lo, hi, y0) in enumerate([("dx px", (200, 40, 40), -12, 12, 20), ("dy px", (40, 140, 40), -12, 12, 190),
                                                  ("angle deg", (40, 60, 200), -8, 8, 360)]):
        h = 150; Y = lambda v: y0 + h - (np.clip(v, lo, hi) - lo) / (hi - lo) * h
        d.rectangle([60, y0, W - 30, y0 + h], outline=(200, 200, 200)); d.line([(60, Y(0)), (W - 30, Y(0))], fill=(220, 220, 220))
        d.text((4, y0 + 4), name, fill=col)
        d.line([(X(f), Y(js["per_frame24"][str(f)][k] if str(f) in js["per_frame24"] else js["per_frame24"][f][k])) for f in fs], fill=col, width=2)
        for nm, (f, before, after) in dpos.items():
            d.ellipse([X(f) - 4, Y(before[k]) - 4, X(f) + 4, Y(before[k]) + 4], outline=(120, 120, 120))
            d.ellipse([X(f) - 3, Y(after[k]) - 3, X(f) + 3, Y(after[k]) + 3], fill=col)
            if k == 0: d.text((X(f) - 10, 4), nm, fill=(0, 0, 0))
    d.text((60, H - 16), "line = video shoulder (kvid3 s777, smoothed, on the gif chart); grey ring = drawing as drawn; dot = drawing after fit", fill=(0, 0, 0))
    im.save(HERE / "shoulder-track.png")

# ---------------------------------------------------------------- applied in build_gif2 (BG = gif/build_gif.py)
# LOCAL fit: the rigid correction (drawn shoulder -> video shoulder) acts fully on the shoulder cap and upper arm and
# fades to zero before the elbow (R_IN..R_OUT from the joint), so the hand contacts (kadhai, ladle tap, potato at the
# lips) stay exactly where the drawing put them while the shoulder moves on the video's smooth path.
R_IN, R_OUT = 70.0, 185.0
FITS = {}
def local_warp(a, R, piv):
    r = np.hypot(xx - piv[0], yy - piv[1])
    w = np.clip((R_OUT - r) / (R_OUT - R_IN), 0, 1); w = w * w * (3 - 2 * w)
    fx = R[0, 0] * xx + R[0, 1] * yy + R[0, 2] - xx
    fy = R[1, 0] * xx + R[1, 1] * yy + R[1, 2] - yy
    mx = (xx - w * fx).astype(np.float32); my = (yy - w * fy).astype(np.float32)
    return cv2.remap(a.astype(np.float32), mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def install(BG):
    if not (HERE / "track.json").exists():
        return
    js = json.loads((HERE / "track.json").read_text())
    per = {int(k): v for k, v in js["per_frame24"].items()}
    orig = BG.build_drawing
    when = {d: f for f, d in BG.CHART}
    drawn = {}
    for f, d in BG.CHART:
        if d != "P1":
            drawn[d] = pose(BG.P1, BG.load(BG.HERE / "draw" / f"{d}.png"))
    names = [d for _, d in BG.CHART if d != "P1"]
    for i, d in enumerate(names):                     # a failed fit: the mean of its neighbours
        if drawn[d] is None:
            nb = [drawn[n] for n in names[max(0, i - 1):i + 2] if drawn[n] is not None]
            drawn[d] = tuple(np.mean(nb, 0)) if nb else (0, 0, 0)

    def build(name):
        src, m, info = orig(name)
        D = BG.load(BG.HERE / "draw" / f"{name}.png")
        dp, tg = drawn[name], per[when[name]]
        da = tg[2] - dp[2]
        px, py = PIV[0] + dp[0], PIV[1] + dp[1]
        R = cv2.getRotationMatrix2D((px, py), -da, 1.0)
        R[0, 2] += tg[0] - dp[0]; R[1, 2] += tg[1] - dp[1]
        add = SHOULDER_ADD & ~BG.face_lock(name)
        diff = nd.gaussian_filter(np.abs(D - BG.P1).max(2), 2) > 10
        seam = np.clip(nd.gaussian_filter((add & (diff | (np.hypot(xx - PIV[0], yy - PIV[1]) < 55))).astype(np.float32), 6) * 1.6, 0, 1)
        m2 = np.maximum(m[..., 0], seam)
        src2 = local_warp(src, R, (px, py))
        m2 = np.clip(local_warp(m2, R, (px, py)), 0, 1) * (~BG.face_lock(name)) * np.clip((yy - 740) / 12.0, 0, 1)
        info = dict(info, shoulder_drawn=np.round(dp, 2).tolist(), shoulder_target=np.round(tg, 2).tolist(),
                    correction_deg=round(float(da), 2))
        FITS[name] = (when[name], list(dp), list(tg))
        return src2, m2[..., None].astype(np.float32), info
    BG.build_drawing = build

if __name__ == "__main__":
    if "plot" in sys.argv:
        js = json.loads((HERE / "track.json").read_text())
        fits = json.loads((HERE / "fits.json").read_text())
        plot(js, {k: (v[0], v[1], v[2]) for k, v in fits.items()})
        sys.exit()
    js = track()
    print("track", np.array(js["smoothed_per_video_frame"]).round(1).tolist())
