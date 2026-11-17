"""Scene 7 kitchen (worker kvid): the whole S7-01 shot 9.2-12.6 s as drawings for the hook ("kitchen").
P1 hold ("Dho liye!" on him) > reach+tap clip (P1>P2) > P2 hold > bite clip (P2>P3) ("Chal hat!" on her) > P3 hold.
Model pixels only inside one soft mask in the crop (composite.Move, the handover method); every face is the plates'
own (faces.py head tracking) with Codex mouth states from faces/raw pasted on the lip chart.
  .venv-parler/bin/python kitchen/kcomp.py <reach clip> <bite clip> [--export]
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
MV = HERE.parent
sys.path.insert(0, str(MV))
import composite as C, faces as FX   # noqa: E402

KF = MV.parent / "kitchen" / "frames"
PW, PH = C.PW, C.PH
SC = PW / 1080
K = json.loads((HERE / "in" / "crops.json").read_text())
CROP = tuple(int(round(v * SC)) for v in K["crop"])
T_IN, T_OUT = 9.0, 12.6                       # the S7-01 shot (soft cut in from 9.2 - 8 frames; S7-02 at 12.6)
TM = {"reach": dict(t0=10.37, t1=10.90, pick="every3"),   # P1 holds through "Dho liye!"; tap on its sound 10.9
      "bite": dict(t0=11.05, t1=11.70, pick="every3")}    # potato at his lips on the bite sound 11.7
ZONES = [(150, 560, 500, 1400), (620, 580, 900, 1460), (430, 760, 720, 1010)]   # him, her, stove (941 px)
FB = json.loads((HERE / "faces" / "boxes.json").read_text())   # face -> [plate, x, y, size] (1080 px)

# fix 1 (one room): P2/P3 are redrawn off P1's camera (P2 about 8% closer). align.py fitted x' = s*x + t (941 px) that
# puts each room on P1's; plates and model drawings are warped onto P1's camera, and outside the action zone every
# frame is P1's own room.
AL = {"P1": dict(s=1.0, tx=0.0, ty=0.0), **json.loads((HERE / "work" / "align.json").read_text())}
import os
if os.environ.get("KALIGN"):   # kalign: plates at their own drawn camera (kalign.py registers them)
    AL = {k: dict(s=1.0, tx=0.0, ty=0.0) for k in ("P1", "P2", "P3")}
def warp_full(a, T, cval=None):
    s, tx, ty = T["s"], T["tx"], T["ty"]
    if s == 1.0 and tx == 0 and ty == 0: return a
    f = lambda c: nd.affine_transform(c, np.diag([1 / s, 1 / s]), offset=(-ty / s, -tx / s), order=1, mode="nearest")
    return np.stack([f(a[..., k]) for k in range(3)], -1) if a.ndim == 3 else f(a)
_pl = {}
def plate(name):
    if name not in _pl:
        a = np.asarray(Image.open(KF / f"{name}.png").convert("RGB").resize((PW, PH), Image.LANCZOS), np.float32)
        _pl[name] = warp_full(a, AL[name])
    return _pl[name]
CUR = {}
_read = C.read_clip
def read_clip(path, size, crop):
    """the model's drawings, each warped by the camera between its end plates (lerp), so they live on P1's camera."""
    fr = _read(path, size, crop)
    X0, Y0, X1, Y1 = crop
    Ta, Tb = AL[CUR["a"]], AL[CUR["b"]]
    A, B = plate(CUR["a"])[Y0:Y1, X0:X1], plate(CUR["b"])[Y0:Y1, X0:X1]
    n = len(fr) - 1; out = []
    for i, f in enumerate(fr):
        w = i / n
        s_ = Ta["s"] * (1 - w) + Tb["s"] * w; tx = Ta["tx"] * (1 - w) + Tb["tx"] * w; ty = Ta["ty"] * (1 - w) + Tb["ty"] * w
        if abs(s_ - 1) < 1e-4 and abs(tx) < .01 and abs(ty) < .01: out.append(f); continue
        M_ = np.diag([1 / s_, 1 / s_]); off = ((Y0 - ty) / s_ - Y0, (X0 - tx) / s_ - X0)
        g = np.stack([nd.affine_transform(f[..., k], M_, offset=off, order=1, mode="constant", cval=-1) for k in range(3)], -1)
        bad = (g < -0.5).any(2, keepdims=True)
        out.append(np.where(bad, A * (1 - w) + B * w, g))
    return out
C.read_clip = read_clip
for _k, (_pl_, _x, _y, _s) in list(FB.items()):
    _T = AL[_pl_]
    FB[_k] = [_pl_, (_T["s"] * _x * SC + _T["tx"]) / SC, (_T["s"] * _y * SC + _T["ty"]) / SC, _T["s"] * _s]
C.plate = plate
C.CROPS.update({m: dict(first=a, last=b, crop=CROP, size=K["size"], frames=33) for m, (a, b) in K["moves"].items()})
C.TIMING.update(TM)

# ---------------------------------------------------------------- mouth states (Codex edits of the face crops)
def chart_him(t):     # v2's "Dho liye!" chart (REPORT-v2), aa = the plate's own open grin
    for t0, st in reversed([(-9, "closed"), (9.375, "slight"), (9.417, "o"), (9.583, "slight"), (9.625, "ee"),
                            (9.708, None), (9.833, "ee"), (9.917, None), (10.125, "slight"), (10.208, "closed")]):
        if t >= t0: return st
def chart_mum(t):     # "Chal hat!" option A, re-charted (REPORT-v2), aa = plate
    for t0, st in reversed([(-9, "closed"), (11.0, "ee"), (11.042, None), (11.083, "slight"), (11.125, None),
                            (11.333, "slight"), (11.375, "closed"), (11.458, None), (11.625, "slight"),
                            (11.708, "closed"), (11.792, "slight"), (11.875, "closed"), (12.042, "smile")]):
        if t >= t0: return st
# which face on which plate carries a chart (others: the plate as drawn)
CHART = {"P1": [("himP1", chart_him)], "P2": [("mumP2", chart_mum)], "P3": [("mumP3", chart_mum)]}
_st = {}
MOUTH = {"himP1": (106, 122), "mumP2": (92, 126), "mumP3": (88, 110)}   # in the 170 px box (1080 px)
def state_patch(face, st):
    """(rgb, alpha, x, y) in 941 px: the state's mouth area only, aligned to the plate crop by a small shift search."""
    k = (face, st)
    if k in _st: return _st[k]
    pl, x, y, s = FB[face]
    p = HERE / "faces" / "raw" / f"{face}-{st}.png"
    if not p.exists():
        _st[k] = None; return None
    s9 = int(round(s * SC)); x9, y9 = int(round(x * SC)), int(round(y * SC))
    crop = plate(pl)[y9:y9 + s9, x9:x9 + s9]
    src = Image.open(p).convert("RGB")
    best = None
    for sc in np.arange(0.94, 1.065, 0.02):     # Codex reframes a little: scale + shift, fitted on the upper face
        n = int(round(s9 * sc)) + 20
        big = np.asarray(src.resize((n, n), Image.LANCZOS), np.float32)
        o = (n - s9) // 2
        for dy in range(-10, 11, 2):
            for dx in range(-10, 11, 2):
                yy, xx = o + dy, o + dx
                if yy < 0 or xx < 0 or yy + s9 > n or xx + s9 > n: continue
                e = np.abs(big[yy:yy + s9, xx:xx + s9][: int(s9 * .62)] - crop[: int(s9 * .62)]).mean()
                if best is None or e < best[0]: best = (e, sc, xx, yy, n)
    e, sc, xx, yy, n = best
    big = np.asarray(src.resize((n, n), Image.LANCZOS), np.float32)
    best2 = None
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if yy + dy < 0 or xx + dx < 0 or yy + dy + s9 > n or xx + dx + s9 > n: continue
            e2 = np.abs(big[yy + dy:yy + dy + s9, xx + dx:xx + dx + s9][: int(s9 * .62)] - crop[: int(s9 * .62)]).mean()
            if best2 is None or e2 < best2[0]: best2 = (e2, xx + dx, yy + dy)
    e, xx, yy = best2
    st_img = big[yy:yy + s9, xx:xx + s9]
    cx, cy = (v * SC * AL[pl]['s'] for v in MOUTH[face])        # the plate's own mouth centre: the ellipse covers old + new mouth
    yy_, xx_ = np.mgrid[0:s9, 0:s9]
    r = np.hypot((xx_ - cx) / (s9 * 0.21), (yy_ - cy) / (s9 * 0.15))
    al = np.clip((1.3 - r) / 0.3, 0, 1)
    # fix 3: only INSIDE the plate's face (skin component round the mouth, holes = the mouth filled), 2 px off the
    # jaw outline, so the plate's own jaw line and the background beside the face are never Codex pixels
    cr = crop
    skin = (cr[..., 0] > 150) & (cr[..., 0] - cr[..., 2] > 45) & (cr[..., 1] > 90)
    lab, n_ = nd.label(skin)
    ids = set(lab[int(cy) - 15:int(cy) + 16, int(cx) - 25:int(cx) + 26].ravel()) - {0}
    inside = nd.binary_fill_holes(nd.binary_closing(np.isin(lab, list(ids)), iterations=2))
    inside = nd.binary_erosion(inside, iterations=3)
    al = al * np.clip(nd.gaussian_filter(inside.astype(np.float32), 1.2) * 1.2, 0, 1)
    ring = (al > 0.05) & (al < 0.6)
    if ring.sum() > 50:
        st_img = st_img + (cr[ring] - st_img[ring]).mean(0)      # tone matched on the paste edge
    best = (e,)
    _st[k] = (st_img, al, x9, y9, round(float(best[0]), 1))
    return _st[k]

def with_mouths(name, t):
    P = plate(name).copy()
    for face, ch in CHART.get(name, []):
        st = ch(t)
        sp = state_patch(face, st) if st else None
        if sp is None: continue
        rgb, al, x, y, _ = sp
        s = rgb.shape[0]
        P[y:y + s, x:x + s] = P[y:y + s, x:x + s] * (1 - al[..., None]) + rgb * al[..., None]
    return P

# ---------------------------------------------------------------- faces during a move (faces.py tracking)
def fbox(face):
    pl, x, y, s = FB[face]
    m = 0.18 * s     # the features only (eyes to chin), inside the head
    return tuple(int(round(v * SC)) for v in (x + m, y + m * 0.6, x + s - m, y + s - m * 0.3))
FACES = {"reach": [("him", fbox("himP1"), fbox("himP2")), ("mum", fbox("mumP2"), fbox("mumP2"))],
         "bite": [("him", fbox("himP2"), fbox("himP3")), ("mum", fbox("mumP2"), fbox("mumP3"))]}
# mum's P1 box: her P1 face sits about where P2's does (head upright, same place) - tracking finds it
TRACKS = {}
SCORES = []
FIXPOS = {}

def paste_faces(M, j, t, out):
    n = len(M.draw)
    X0, Y0 = M.crop[:2]
    g = M.draw[j].mean(2)
    use_a = j < n // 2
    srcname = M.Aname if use_a else M.Bname
    src = with_mouths(srcname, t)
    for name, boxA, boxB in FACES[M.move]:
        ua = use_a or (M.move == "bite" and name == "him")      # P3's face carries the potato at his lips
        if ua != use_a:
            src_ = with_mouths(M.Aname, t)
        else:
            src_ = src
        x0, y0, x1, y1 = boxA if ua else boxB
        endD = M.draw[0] if ua else M.draw[-1]
        if (M.move, name) in FIXPOS and j in FIXPOS[(M.move, name)]:
            cx, cy = FIXPOS[(M.move, name)][j]
            patch = src_[y0:y1, x0:x1]; h, w = patch.shape[:2]; al = FX.ellipse(h, w)[..., None]
            px = int(round(X0 + cx - w / 2)); py = int(round(Y0 + cy - h / 2))
            out[py:py + h, px:px + w] = out[py:py + h, px:px + w] * (1 - al) + patch * al
            continue
        tpl = endD[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0].mean(2)
        prev = TRACKS.get((M.move, name, j - 1 if ua else j + 1))
        c0 = prev[1:3] if prev else ((x0 + x1) / 2 - X0, (y0 + y1) / 2 - Y0)
        r = FX.head_track(g, tpl, c0, 36, (0,), (1.0,))
        # a weak match or a jump = keep the neighbour's place (the head moves a few px per drawing at most)
        if prev and (r[0] < 0.45 or np.hypot(r[1] - c0[0], r[2] - c0[1]) > 28):
            r = (r[0], c0[0], c0[1], 0, 1.0)
        TRACKS[(M.move, name, j)] = r
        SCORES.append((M.move, name, j, round(float(r[0]), 2)))
        _, cx, cy, _, _ = r
        patch = src_[y0:y1, x0:x1]
        h, w = patch.shape[:2]
        al = FX.ellipse(h, w)[..., None]
        px = int(round(X0 + cx - w / 2)); py = int(round(Y0 + cy - h / 2))
        out[py:py + h, px:px + w] = out[py:py + h, px:px + w] * (1 - al) + patch * al
    return out

def build(move, clip):
    CUR.update(a=K["moves"][move][0], b=K["moves"][move][1])
    M = C.Move(move, clip)
    M.build(None)
    n = len(M.plates)
    # order the tracking from the ends inward (first half forward, second half backward)
    order = list(range(1, n // 2)) + list(range(n - 2, n // 2 - 1, -1))
    base = [p.copy() for p in M.plates]
    for j in order:
        M.plates[j] = paste_faces(M, j, M.frames24[j] / C.FPS, M.plates[j])
    if move == "bite":   # fix 2: his head turns mid-bite: weak matches take the place between the good neighbours
        X0, Y0 = M.crop[:2]
        pts = {j: TRACKS[(move, "him", j)] for j in range(1, n - 1) if (move, "him", j) in TRACKS}
        good = {j: (r[1], r[2]) for j, r in pts.items() if r[0] >= 0.5}
        good[0] = (fbox_c("himP2", X0, Y0)); good[n - 1] = fbox_c("himP3", X0, Y0)
        bad = [j for j in pts if j not in good]
        fix = {}
        for j in bad:
            a = max(k for k in good if k < j); b = min(k for k in good if k > j); w = (j - a) / (b - a)
            fix[j] = (good[a][0] * (1 - w) + good[b][0] * w, good[a][1] * (1 - w) + good[b][1] * w)
        FIXPOS[(move, "him")] = fix
        for j in bad:
            M.plates[j] = paste_faces(M, j, M.frames24[j] / C.FPS, base[j].copy())
    return M

def fbox_c(face, X0, Y0):
    x0, y0, x1, y1 = fbox(face)
    return ((x0 + x1) / 2 - X0, (y0 + y1) / 2 - Y0)

ZONE = [None]
SEED0 = {}
def zone(R, B):
    """the action zone (soft, fixed for the whole shot): the people, the stove and the reach corridor, only where the
    aligned plates or the model actually differ from P1's room; outside it every frame is P1's room."""
    X0, Y0, X1, Y1 = CROP
    P1 = plate("P1")
    d = np.maximum(np.abs(plate("P2") - P1).max(2), np.abs(plate("P3") - P1).max(2))
    d = nd.binary_opening(nd.gaussian_filter(d, 3) > 50, iterations=3)       # the figures that change, not redraw lines
    mv = np.zeros((PH, PW), bool)
    for M in (R, B):                                                           # where the model really moves
        bl = [nd.gaussian_filter(M.raw[i], (3, 3, 0)) for i in M.idx]
        m = np.zeros(bl[0].shape[:2], np.float32)
        for f in bl[1:-1]:
            m = np.maximum(m, np.minimum(np.abs(f - bl[0]).max(2), np.abs(f - bl[-1]).max(2)))
        mv[Y0:Y1, X0:X1] |= nd.binary_opening(m > 45, iterations=3)
    rect = np.zeros((PH, PW), bool)
    for x0, y0, x1, y1 in ZONES + [(300, 760, 720, 1010)]: rect[y0 - 40:y1, x0:x1] = True
    rect[:604, 600:] = False                                                  # her shelf stays P1's
    z = (d | mv) & rect
    z = nd.binary_opening(z, iterations=2)
    z = nd.binary_fill_holes(nd.binary_closing(z, iterations=14))
    z = nd.binary_dilation(z, iterations=10)
    SEED0.update(him=face_centre("himP1"), mum=face_centre("mumP1"))
    ZONE[0] = np.clip(nd.gaussian_filter(z.astype(np.float32), 4) * 1.2, 0, 1)[..., None]
    return ZONE[0]

# the room behind the heads (window + towels on his side, the shelf on hers) is drawn differently in P2/P3: there the
# zone is only the heads themselves (hair + skin matte, the component at the head), current frame and P1's own
WIN = {"him": (90, 380, 450, 715)}   # above the window sill: only the heads; her shelf: zone starts below it
HEAD0 = {}
def head_matte(F, region, seed):
    x0, y0, x1, y1 = region
    a = F[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hair = (a.max(2) < 58) & (a.max(2) - a.min(2) < 30)
    skin = (r > 165) & (r - b > 55) & (g > 100) & (g < r) & (b < r - 40)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    disk = np.hypot(xx - (seed[0] - x0), (yy - (seed[1] - y0)) * 0.9) < 118
    face = np.hypot((xx - (seed[0] - x0)) / 58, (yy - (seed[1] - y0 + 6)) / 72) < 1   # the face itself (wall tiles are skin-coloured)
    m = (nd.binary_opening(hair, iterations=2) & disk) | face
    m = nd.binary_closing(m, iterations=3)
    lab, n = nd.label(m)
    if not n: return np.zeros(a.shape[:2], bool)
    sx, sy = int(seed[0] - x0), int(seed[1] - y0)
    keep = set()
    for yy in range(max(0, sy - 30), min(a.shape[0], sy + 30), 3):
        for xx in range(max(0, sx - 30), min(a.shape[1], sx + 30), 3):
            if lab[yy, xx]: keep.add(lab[yy, xx])
    m = np.isin(lab, list(keep))
    return nd.binary_fill_holes(nd.binary_dilation(m, iterations=2))

def one_room(F, seeds):
    Z = ZONE[0].copy()
    P1 = plate("P1")
    for who, reg in WIN.items():
        x0, y0, x1, y1 = reg
        if who not in HEAD0:
            HEAD0[who] = head_matte(P1, reg, SEED0[who])
        m = HEAD0[who] | head_matte(F, reg, seeds.get(who, SEED0[who]))
        z = np.clip(nd.gaussian_filter(m.astype(np.float32), 1.5) * 1.3, 0, 1)
        ramp = np.clip((np.arange(y0, y1) - (y1 - 25)) / 25.0, 0, 1)[:, None]   # into the zone below: no seam
        Z[y0:y1, x0:x1, 0] = np.maximum(z, Z[y0:y1, x0:x1, 0] * ramp)
    return P1 * (1 - Z) + F * Z

def face_centre(face):
    pl, x, y, s = FB[face]
    return ((x + s / 2) * SC, (y + s / 2) * SC)

def frame_at(f, R, B):
    P, lab = _frame_at(f, R, B)
    seeds = {}
    if "-" in lab:
        mv, j = lab.split("-"); j = int(j); M = R if mv == "reach" else B
        X0, Y0 = M.crop[:2]
        for who in ("him", "mum"):
            r = TRACKS.get((mv, who, j))
            if r: seeds[who] = (X0 + r[1], Y0 + r[2])
    else:
        seeds = {"him": face_centre("him" + lab), "mum": face_centre("mum" + lab)}
    if lab.startswith("reach-") and int(lab.split("-")[1]) >= len(R.plates) // 2:
        # his head turns away from us toward the kadhai in the model: no plate face fits that angle, so from the
        # middle of the reach his WHOLE head (hair + face) is P2's own, at P2's place (a head-only cut on the action)
        P = P.copy()
        P2m = with_mouths("P2", f / 24)
        x0, y0, x1, y1 = WIN["him"]
        P[y0:y1, x0:x1] = P2m[y0:y1, x0:x1]
        ext = (90, 380, 450, 800)
        a = head_matte(P2m, ext, face_centre("himP2"))
        a = np.clip(nd.gaussian_filter(nd.binary_dilation(a, iterations=2).astype(np.float32), 1.5) * 1.3, 0, 1)[..., None]
        X0_, Y0_, X1_, Y1_ = ext
        P[Y0_:Y1_, X0_:X1_] = P[Y0_:Y1_, X0_:X1_] * (1 - a) + P2m[Y0_:Y1_, X0_:X1_] * a
        seeds["him"] = face_centre("himP2")
    return one_room(P, seeds), lab

def _frame_at(f, R, B):
    """the picture at 24 fps frame f of the shot."""
    t = f / 24
    for M in (R, B):
        if M.frames24[0] <= f <= M.frames24[-1]:
            j = M.index_at(t)
            if 0 < j < len(M.plates) - 1:
                return M.plates[j], f"{M.move}-{j}"
    name = "P1" if f < R.frames24[-1] else "P2" if f < B.frames24[-1] else "P3"
    return with_mouths(name, t), name

if __name__ == "__main__":
    R = build("reach", MV / sys.argv[1]); B = build("bite", MV / sys.argv[2])
    zone(R, B)
    Image.fromarray((ZONE[0][..., 0] * 255).astype(np.uint8)).save(HERE / "work" / "zone.png")
    tag = Path(sys.argv[1]).stem.split("-s")[-1] + "_" + Path(sys.argv[2]).stem.split("-s")[-1]
    f0, f1 = int(round(T_IN * 24)), int(round(T_OUT * 24))
    seq, last = [], None
    for f in range(f0, f1):
        P, lab = frame_at(f, R, B)
        key = (lab, tuple(st for nm, chs in CHART.items() for _, ch in chs for st in [ch(f / 24)]))
        seq.append((f, P, lab, key != last)); last = key
    info = {m.move: dict(times=[round(x / 24, 3) for x in m.frames24], clip_idx=m.idx, gain=[round(g, 3) for g in m.gain],
                         err_first=round(m.err0, 2), err_last=round(m.err1, 2), unsharp=[round(k, 2) for k in m.ks])
            for m in (R, B)}
    info["mouth_align_err"] = {f"{k[0]}-{k[1]}": v[4] for k, v in _st.items() if v}
    info["track_scores"] = SCORES
    info["mouth_missing"] = [f"{k[0]}-{k[1]}" for k, v in _st.items() if v is None]
    (HERE / "work" / f"kitchen-{tag}-checks.json").write_text(json.dumps(info, indent=1, default=float))
    # contact sheet 9.2-12.6 at 12 fps, crop zoom on the hands area
    X0, Y0, X1, Y1 = CROP
    tiles = []
    for f, P, lab, _ in seq[::2]:
        im = Image.fromarray(np.clip(P[Y0:Y1, X0:X1] + .5, 0, 255).astype(np.uint8)).resize((376, 376), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 4), f"{f / 24:.2f} {lab}", fill=(255, 30, 30)); tiles.append(im)
    cols = 7; rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (376 * cols, 376 * rows))
    for i, im in enumerate(tiles): sheet.paste(im, ((i % cols) * 376, (i // cols) * 376))
    sheet.save(HERE / "work" / f"kitchen-{tag}-sheet.png")
    if "--export" in sys.argv:
        d = HERE / "frames"; d.mkdir(exist_ok=True)
        for p in d.glob("*.png"): p.unlink()
        chart, k = [], 0
        for f, P, lab, new in seq:
            if not new: continue
            fn = f"kitchen-{k:02d}.png"; k += 1
            Image.fromarray(np.clip(P + .5, 0, 255).astype(np.uint8)).save(d / fn)
            chart.append({"frame24": f, "time": round(f / 24, 4), "plate": fn, "what": lab})
        (d / "chart.json").write_text(json.dumps({"move": "kitchen", "clips": [sys.argv[1], sys.argv[2]],
                                                 "window": [T_IN, T_OUT], "drawings": chart}, indent=1))
        print(k, "drawings exported")
    print(json.dumps(info, default=float))
