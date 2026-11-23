"""Step 2 segment library (builder): renders a scene's shots with step 1's cameras, timing and joins (anim/V3/build_v3.py),
but with each shot's plate drawn per frame by a scene function, and writes a silent segment for the final join.

A scene module passes FNS = {shot_id: fn(t) -> float32 plate (941x1672x3, before the camera)}; shots without a fn
render as step 1. Inside a segment the joins between its own shots are step 1's; at its edges the shot simply runs on
(no blend with a neighbour from another segment) through the join window plus the handles, so join_step2.py can make
the cross-segment joins exactly as step 1.
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

V3 = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(V3))
import build_v3 as B  # noqa: E402

W, H, FPS, FR = B.W, B.H, B.FPS, B.FR
PS = (941, 1672)
FRAMES = B.FR_DIR


def img(p):
    return np.asarray(Image.open(p).convert("RGB").resize(PS, Image.LANCZOS), np.float32)


def frame_img(name):
    return img(FRAMES / f"{name}.png")


def alpha(p, size=PS):
    return np.asarray(Image.open(p).convert("L").resize(size, Image.LANCZOS), np.float32)[..., None] / 255


def render_arr(arr, box, name=None):
    """B.render_plate for a composed array (same 6 px edge pad and registration offset)."""
    a = np.clip(arr + 0.5, 0, 255).astype(np.uint8)
    ph, pw = a.shape[:2]
    big = Image.fromarray(np.pad(a, ((B.PAD, B.PAD), (B.PAD, B.PAD), (0, 0)), mode="edge"))
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    ox, oy = (pw - bw) / 2 + B.PAD, (ph - bh) / 2 + B.PAD
    dx, dy = B.OFFSET.get(name, (0.0, 0.0)) if name else (0.0, 0.0)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100 + dx, oy + bh * y / 100 + dy
    return np.asarray(big.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


def shot_index(sid):
    return next(i for i, s in enumerate(B.SHOTS) if s["id"] == sid)


def frame_t(t, ids, fns):
    """One frame of the segment made of shots `ids` (consecutive), joins to shots outside it ignored."""
    idx = [shot_index(s) for s in ids]
    lo, hi = min(idx), max(idx)
    if t >= B.BLACK_AT - 1e-6 and hi == len(B.SHOTS) - 1:
        return np.zeros((H, W, 3), np.uint8)
    out = None
    for i in idx:
        s = B.SHOTS[i]
        a = -1e9 if i == lo else s["a"]
        b = 1e9 if i == hi else s["b"]
        if not (a - 1e-9 <= t < b):
            continue
        k = 1.0
        j = s["join"]
        if i > lo and j[0] != "hard":
            a1 = s["t"] + j[1] * FR / 2 if j[0] == "soft" else s["t"] + j[1]
            k = B.cos_ease((t - s["a"]) / (a1 - s["a"]))
        if i < hi:
            n = B.SHOTS[i + 1]
            if n["join"][0] != "hard":
                a1 = n["t"] + n["join"][1] * FR / 2 if n["join"][0] == "soft" else n["t"] + n["join"][1]
                k = min(k, 1 - B.cos_ease((t - n["a"]) / (a1 - n["a"])))
        if k <= 1e-4:
            continue
        tt = min(max(t, s["a"]), s["b"] - 1e-6)          # the camera holds its end framing on a handle
        if s["id"] in fns:
            box = B.cam_box(s, tt) if s["cam"][0] != "zoom" else None
            pl = fns[s["id"]](t)
            img_ = render_arr(pl, box, s["plates"][0] if len(s["plates"]) == 1 else None)
        elif s["cam"][0] == "zoom":
            img_ = B.e3_frame(tt)
        else:
            box = B.cam_box(s, tt)
            img_ = None
            for name, wgt in zip(s["plates"], B.weights(s, t)):
                if wgt > 1e-4:
                    r = B.render_plate(name, box) * wgt
                    img_ = r if img_ is None else img_ + r
        out = img_ * k if out is None else out + img_ * k
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def seg_range(ids, handle=2.0):
    """Reel seconds the segment must cover: its first shot's start (minus handle) to its last shot's end incl. the
    outgoing join window (plus handle)."""
    i0, i1 = shot_index(ids[0]), shot_index(ids[-1])
    s0, s1 = B.SHOTS[i0], B.SHOTS[i1]
    t0 = max(0.0, s0["a"] - handle)
    t1 = min(B.N_FRAMES / FPS, s1["b"] + handle)
    return t0, t1


def render_segment(name, ids, fns, out_dir, handle=2.0, jobs=1, frame_fn=None):
    """Writes out_dir/seg-<name>.mov (ProRes 422 HQ, silent) and seg-<name>.json."""
    t0, t1 = seg_range(ids, handle)
    n0, n1 = round(t0 * FPS), round(t1 * FPS)
    out = Path(out_dir) / f"seg-{name}.mov"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt",
                            "yuv422p10le", "-vendor", "apl0", str(out)], stdin=subprocess.PIPE)
    ff = frame_fn or (lambda n: frame_t(n / FPS, ids, fns))
    for n in range(n0, n1):
        enc.stdin.write(ff(n).tobytes())
        if (n - n0) % 60 == 0:
            print(name, "frame", n, "of", n1, flush=True)
    enc.stdin.close()
    enc.wait()
    meta = dict(scene=name, shots=ids, start=n0 / FPS, end=n1 / FPS, first_frame=n0, frames=n1 - n0, fps=FPS,
                handle=handle, clock="reel seconds; frame k of the mov = reel frame first_frame + k",
                file=out.name)
    json.dump(meta, open(Path(out_dir) / f"seg-{name}.json", "w"), indent=1)
    return meta


def strip(ids, fns, t0, t1, d):
    d = Path(d); d.mkdir(parents=True, exist_ok=True)
    for n in range(round(t0 * FPS), round(t1 * FPS)):
        Image.fromarray(frame_t(n / FPS, ids, fns)).save(d / f"f{n:05d}.png")


def register_on(src_path, base_path, box=None, min_good=25):
    """In-place Codex edit -> registered on its key (similarity from SIFT matches outside `box`, the part that
    changes; with too few, identity). Returns float32 RGB at plate size and the measured (scale, dx, dy)."""
    import cv2
    def ld(p):
        return cv2.cvtColor(np.asarray(Image.open(p).convert("RGB").resize(PS, Image.LANCZOS)), cv2.COLOR_RGB2BGR)
    S, P = ld(src_path), ld(base_path)
    msk = None
    if box:
        msk = np.full(S.shape[:2], 255, np.uint8)
        x0, y0, x1, y1 = box
        msk[max(0, y0 - 20):y1 + 20, max(0, x0 - 20):x1 + 20] = 0
    sift = cv2.SIFT_create(6000)
    g1, g2 = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY), cv2.cvtColor(P, cv2.COLOR_BGR2GRAY)
    k1, d1 = sift.detectAndCompute(g1, msk); k2, d2 = sift.detectAndCompute(g2, msk)
    A = None
    if d1 is not None and d2 is not None and len(k1) > 10:
        ms = cv2.BFMatcher().knnMatch(d1, d2, k=2)
        good = [m for m, n in (q for q in ms if len(q) == 2) if m.distance < 0.7 * n.distance]
        if len(good) >= min_good:
            p1 = np.float32([k1[m.queryIdx].pt for m in good]); p2 = np.float32([k2[m.trainIdx].pt for m in good])
            A, _ = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.0)
    if A is None or abs(A[0, 2]) > 6 or abs(A[1, 2]) > 6 or abs(np.hypot(A[0, 0], A[1, 0]) - 1) > 0.01:
        A = np.float64([[1, 0, 0], [0, 1, 0]])
    out = cv2.warpAffine(S, A, PS, flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return cv2.cvtColor(out, cv2.COLOR_BGR2RGB).astype(np.float32), (float(np.hypot(A[0, 0], A[1, 0])), float(A[0, 2]), float(A[1, 2]))
