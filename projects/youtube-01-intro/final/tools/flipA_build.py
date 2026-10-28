"""Walk test version A: pure flipbook of 8 ChatGPT walk drawings over the S1-02i hallway plate.

Run from anywhere:
  /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python tools/flipA_build.py [--beta 0.5]

Stages (cached in art/wip/cutout/flipA/tmp/): Real-ESRGAN x4 upscale, matte, colour match, registration,
per-frame single affine resample from the 4x master onto plate.png, floor reflection, ffmpeg.
Outputs in art/wip/cutout/flipA/: walk_A.mp4 (3 frames per drawing), walk_A2.mp4 (2 frames), walk_A_strip.png.
"""
import argparse, json, subprocess, shutil
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

FINAL = Path(__file__).resolve().parents[1]
CUT = FINAL / "art/wip/cutout"
OUT = CUT / "flipA"
TMP = OUT / "tmp"
ESR = Path.home() / "tools/realesrgan"
SHOT = FINAL / "art/graded3/S1-02i.png"
PLATE = CUT / "plate.png"
MATTE0 = CUT / "matte.png"

FPS = 24
DUR = 3.0
SHRINK = 0.04                  # total scale loss over the 3 s
VP = (985.0, 845.0)            # hallway vanishing point (baseboard lines), perspective shrink centre
ORIG_SHOULDERS = (806, 1087)   # sleeve trim extents of the S1-02i hero
ORIG_RFOOT_Y = 950             # S1-02i planted (picture-right) foot bottom
# which foot is planted in each drawing: R = picture-right (his right), L = picture-left
STANCE = {1: "R", 2: "R", 3: "R", 4: "R", 5: "L", 6: "L", 7: "L", 8: "L"}
FOOT_X = {"R": (900, 1045), "L": (700, 870)}   # x range of each foot in the 4x panels (read off the contact sheet)
DRAWING2_FIX = True            # drawing 2 draws the planted right foot 25 up-px FORWARD of drawing 1: use a fitted value


def upscale():
    for i in range(1, 9):
        o = TMP / f"up_0{i}.png"
        if o.exists():
            continue
        subprocess.run([str(ESR / "realesrgan-ncnn-vulkan"), "-i", str(CUT / f"refs/walk_ref_0{i}.png"), "-o", str(o),
                        "-m", str(ESR / "models"), "-n", "realesrgan-x4plus-anime"], check=True, capture_output=True)


def classes(a, region=None):
    """Colour classes on an RGB int array. Returns dict of bool masks."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    s = a.sum(2)
    navy = (b > r + 20) & (b > g + 15) & (s < 450) & (s > 80)
    must = (r > 150) & (b < 120) & (r - b > 100) & (g - b > 50)
    skin = (r > 170) & (r - b > 50) & (g > 110) & (g - b > 15) & (r - g > 35) & ~must
    dark = (s < 200) & (np.abs(r - b) < 20)
    out = dict(shirt=navy, trim=must, skin=skin, dark=dark)
    if region is not None:
        out = {k: v & region for k, v in out.items()}
    return out


def matte(a):
    """Soft alpha off white, holes filled, eroded, edge colour decontaminated toward the dark outline."""
    a = a.astype(np.float32)
    dist = 255.0 - a.min(2)                       # 0 on white
    hard = dist > 40
    lab, n = nd.label(hard)
    sz = nd.sum(hard, lab, range(1, n + 1))
    keep = np.isin(lab, 1 + np.where(sz > 2000)[0])
    keep = nd.binary_closing(keep, iterations=4)
    filled = nd.binary_fill_holes(keep)
    # fill only holes that are not open white background (gaps between legs / arm and body stay see-through)
    hl, hn = nd.label(filled & ~keep)
    for h in range(1, hn + 1):
        hm = hl == h
        if hm.sum() > 600 and np.median(dist[hm]) < 12:
            filled[hm] = False
    keep = filled
    inner = nd.binary_erosion(keep, iterations=10)
    soft = np.clip((dist - 20) / 180.0, 0, 1)      # outline (dark) -> 1, white -> 0
    alpha = np.where(inner, 1.0, soft * keep)
    alpha = nd.grey_erosion(alpha, size=(9, 9))     # erode 4 px at 4x = 1 px at output
    alpha = np.maximum(alpha, nd.binary_erosion(keep, iterations=8).astype(np.float32))
    # decontaminate: in the edge band use the darkest colour nearby (the outline), not the white mix
    band = (alpha > 0) & ~nd.binary_erosion(keep, iterations=8)
    darkest = np.stack([nd.minimum_filter(a[..., c], size=7) for c in range(3)], 2)
    rgb = a.copy()
    rgb[band] = darkest[band]
    return rgb, alpha


def measure(a, alpha):
    ai = a.astype(int)
    fg = alpha > 0.5
    c = classes(ai)
    lab, n = nd.label(c["shirt"])
    sz = nd.sum(c["shirt"], lab, range(1, n + 1))
    shirt = nd.binary_fill_holes(nd.binary_closing(lab == 1 + np.argmax(sz), iterations=3))
    sy, sx = np.where(shirt)
    cxs = sx.mean()
    my, mx = np.where(c["trim"])
    sl = (my > sy.min()) & (my < sy.min() + 0.5 * (sy.max() - sy.min()))
    L = mx[sl & (mx < cxs - 100)].min()
    R = mx[sl & (mx > cxs + 100)].max()
    dark = ai.sum(2) < 200
    hem = next(y for y in range(int(np.percentile(sy, 99)), a.shape[0]) if dark[y, int(cxs - 260):int(cxs + 260)].mean() < 0.35)
    rows = (sy > sy.min() + 400) & (sy < sy.max() - 60)
    dy, dx = np.where(dark[sy.max():hem])
    ys, _ = np.where(fg)
    feet = {}
    for k, (x0, x1) in FOOT_X.items():
        yy, xx = np.where(fg[1450:, x0:x1])
        feet[k] = int(yy.max() + 1450)
    return dict(top=int(ys.min()), shirt_top=int(sy.min()), shirt_bot=int(sy.max()), hem=int(hem), sl_L=int(L), sl_R=int(R),
                shw=int(R - L), cx=float((sx[rows].mean() + dx.mean()) / 2), feet=feet)


def colour_stats(a, masks):
    # robust: median and 10..90 percentile spread (means were pulled by fold highlights and stripes)
    return {k: (np.median(a[m], 0), np.percentile(a[m], 90, 0) - np.percentile(a[m], 10, 0) + 1e-3)
            for k, m in masks.items() if m.sum() > 200}


def colour_match(a, alpha, meas, tgt):
    """Per-class, per-channel gain/offset toward the S1-02i hero; masks feathered so outlines stay put."""
    ai = a.astype(int)
    H = a.shape[0]
    rows = np.arange(H)[:, None]
    shorts_reg = (rows > meas["shirt_bot"] - 40) & (rows < meas["hem"] + 10)
    c = classes(ai, alpha > 0.99)
    sh = c["dark"] & shorts_reg & (ai.sum(2) > 30)    # shorts fill, not the black outlines
    masks = dict(shirt=c["shirt"], trim=c["trim"], skin=c["skin"], shorts=sh)
    src = colour_stats(a, masks)
    out = a.copy()
    report = {}
    for k, m in masks.items():
        if k not in src or k not in tgt:
            continue
        mu_s, sd_s = src[k]
        mu_t, sd_t = tgt[k]
        gain = np.clip(sd_t / sd_s, *((0.4, 1.2) if k == "shorts" else (0.85, 1.15)))
        w = nd.gaussian_filter(m.astype(np.float32), 2.0)[..., None]
        mapped = (a - mu_s) * gain + mu_t
        out = out * (1 - w) + mapped * w
        report[k] = dict(src=[round(float(v), 1) for v in mu_s], tgt=[round(float(v), 1) for v in mu_t],
                         gain=[round(float(v), 2) for v in gain])
    return np.clip(out, 0, 255), report


def target_stats():
    a = np.asarray(Image.open(SHOT).convert("RGB")).astype(int)
    m = np.asarray(Image.open(MATTE0)) > 250
    m = nd.binary_erosion(m, iterations=3)
    c = classes(a, m)
    rows = np.arange(a.shape[0])[:, None]
    sh = c["dark"] & (rows > 470) & (rows < 660) & (a.sum(2) > 60)
    return colour_stats(a.astype(np.float32), dict(shirt=c["shirt"], trim=c["trim"], skin=c["skin"], shorts=sh))


def build_masters():
    upscale()
    tgt = target_stats()
    info = {}
    for i in range(1, 9):
        a = np.asarray(Image.open(TMP / f"up_0{i}.png").convert("RGB")).astype(np.float32)
        rgb, alpha = matte(a)
        m = measure(rgb, alpha)
        rgb, rep = colour_match(rgb, alpha, m, tgt)
        np.save(TMP / f"master_0{i}.npy", np.concatenate([rgb * alpha[..., None], alpha[..., None] * 255], 2).astype(np.float32))
        Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA").save(TMP / f"master_0{i}.png")
        m["colour"] = rep
        info[i] = m
        print("master", i, {k: v for k, v in m.items() if k != "colour"}, flush=True)
    (TMP / "measure.json").write_text(json.dumps(info, indent=1))
    return info


def plan(info, beta):
    """Scale, horizontal centre and per-drawing vertical offsets (screen px, before perspective shrink)."""
    s0 = (ORIG_SHOULDERS[1] - ORIG_SHOULDERS[0]) / np.median([info[i]["shw"] for i in range(1, 9)])
    cx_t = (ORIG_SHOULDERS[0] + ORIG_SHOULDERS[1]) / 2
    # pinned-foot positions (body coords, 4x px, down positive): foot planted across each change k -> k+1
    f = {i: dict(info[i]["feet"]) for i in range(1, 9)}
    if DRAWING2_FIX:
        f[2]["R"] = (f[1]["R"] + f[3]["R"]) / 2
    df = []
    for k in range(1, 9):
        n = k % 8 + 1
        foot = STANCE[k]                         # the foot that stays on the floor across this change
        df.append(f[n][foot] - f[k][foot])
    df = np.array(df, float)
    pinned = -df                                 # body offset change that keeps that foot still
    step = beta * (pinned - pinned.mean())       # cycle closes (no net travel); drift comes from perspective
    o = np.concatenate([[0.0], np.cumsum(step)[:-1]])
    slide = (df + step) * s0                     # foot slide on screen at each change
    # vertical anchor: drawing 1's planted right foot on the S1-02i planted foot
    ty1 = ORIG_RFOOT_Y - f[1]["R"] * s0
    ty = {i: ty1 + o[i - 1] * s0 for i in range(1, 9)}
    tx = {i: cx_t - info[i]["cx"] * s0 for i in range(1, 9)}
    return dict(s0=s0, tx=tx, ty=ty, slide=slide.tolist(), df=(df * s0).tolist(), feet=f)


def place(pl, i, t):
    """Affine screen = S * p + T for drawing i at time t (s), including the perspective shrink about VP."""
    sc = 1 - SHRINK * t / DUR
    S = pl["s0"] * sc
    Tx = VP[0] + sc * (pl["tx"][i] - VP[0])
    Ty = VP[1] + sc * (pl["ty"][i] - VP[1])
    return S, Tx, Ty


_cache = {}


def master(i, S):
    if i not in _cache:
        m = np.load(TMP / f"master_0{i}.npy")
        sig = max(0.0, 0.5 / S - 0.5) * 0.9      # anti-alias prefilter for the ~0.54 downscale
        _cache[i] = [Image.fromarray(nd.gaussian_filter(m[..., c], sig)) for c in range(4)]
    return _cache[i]


def render_fig(i, S, Tx, Ty):
    """Single bicubic affine resample of the premultiplied 4x master into a full-frame layer."""
    inv = (1 / S, 0, -Tx / S, 0, 1 / S, -Ty / S)
    ch = [np.asarray(c.transform((1920, 1080), Image.AFFINE, inv, resample=Image.BICUBIC)) for c in master(i, S)]
    pre = np.clip(np.stack(ch[:3], 2), 0, 255)
    al = np.clip(ch[3] / 255.0, 0, 1)
    pre = np.minimum(pre, al[..., None] * 255)
    return pre, al


def reflection(pre, al, floor_y):
    """Grey, faded mirror of the figure about the floor line (like the S1-02i floor)."""
    H = pre.shape[0]
    y = np.arange(H)
    src = 2 * floor_y - y                       # row mirrored into row y
    ok = (y > floor_y) & (src >= 0)
    rp = np.zeros_like(pre); ra = np.zeros_like(al)
    idx = np.clip(src, 0, H - 1).astype(int)
    rp[ok] = pre[idx[ok]]; ra[ok] = al[idx[ok]]
    lum = rp @ np.array([0.3, 0.59, 0.11])
    rp = rp * 0.45 + lum[..., None] * 0.55
    fade = np.clip(1 - (y - floor_y) / 150.0, 0, 1) ** 1.5 * 0.28
    fade[~ok] = 0
    rp = nd.gaussian_filter(rp, (2.5, 1.0, 0)); ra = nd.gaussian_filter(ra, (2.5, 1.0))
    return rp * fade[:, None, None], ra * fade[:, None]


def frames(pl, hold, plate):
    n = int(DUR * FPS)
    for fi in range(n):
        t = fi / FPS
        i = (fi // hold) % 8 + 1
        S, Tx, Ty = place(pl, i, t)
        pre, al = render_fig(i, S, Tx, Ty)
        floor_y = Ty + max(pl["feet"][i].values()) * S
        rp, ra = reflection(pre, al, floor_y)
        img = plate * (1 - ra[..., None]) + rp
        img = img * (1 - al[..., None]) + pre
        yield fi, i, (S, Tx, Ty), np.clip(img + 0.5, 0, 255).astype(np.uint8)


def encode(d, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(d / "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", str(out)], check=True)


# ---------------------------------------------------------------------------------------------------------------
# A3 / A4: following camera. The plate zooms about the hallway vanishing point (a dolly behind him), his size stays
# s0, and each hold is placed so the foot on the floor sits on its own floor point (locked at the hold's centre frame).

VP_F = (967.0, 838.0)          # mean of baseboard (985, 845) and tile grout (950, 830) intersections
EASE = 6                       # frames of camera ease-in
FOLLOW_DUR = 3.0               # planned length; the render stops earlier at ZCAP
ZCAP = 1.7                     # past this zoom the far door and the kid read bigger than him (he would be past the wall)
# foot that is on the floor across the hold of drawing k (the one planted in the hold before)
LOCK = {1: "L", 2: "R", 3: "R", 4: "R", 5: "R", 6: "L", 7: "L", 8: "L"}
LANDS = {1: "R", 5: "L"}       # drawing in which a foot lands (gets a new floor point)


def iso(v):
    """Pool-adjacent-violators: non-decreasing fit."""
    blocks = [[x, 1] for x in v]
    i = 0
    while i < len(blocks) - 1:
        if blocks[i][0] / blocks[i][1] > blocks[i + 1][0] / blocks[i + 1][1]:
            blocks[i][0] += blocks[i + 1][0]; blocks[i][1] += blocks[i + 1][1]; del blocks[i + 1]; i = max(i - 1, 0)
        else:
            i += 1
    out = []
    for t, n in blocks:
        out += [t / n] * n
    return out


_feet = None


def foot_xy():
    """Bottom y and x centre (bottom 30 rows) of each foot in each 4x master (cached)."""
    global _feet
    if _feet is not None:
        return _feet
    fx = {}
    for i in range(1, 9):
        al = np.load(TMP / f"master_0{i}.npy", mmap_mode="r")[..., 3] > 128
        fx[i] = {}
        for k, (x0, x1) in FOOT_X.items():
            yy, xx = np.where(al[1450:, x0:x1])
            yb = yy.max(); sel = yy > yb - 30
            fx[i][k] = (float(xx[sel].mean() + x0), float(yb + 1450))
    _feet = fx
    return fx


def fitted_feet(info):
    raw = foot_xy()
    fy = {i: {k: raw[i][k][1] for k in "LR"} for i in range(1, 9)}
    fx = {i: {k: raw[i][k][0] for k in "LR"} for i in range(1, 9)}
    fy[2]["R"] = (fy[1]["R"] + fy[3]["R"]) / 2           # drawing 2's foot is drawn forward: fitted
    r = iso([fy[1]["R"], fy[2]["R"], fy[3]["R"], fy[4]["R"], fy[5]["R"]])
    l = iso([fy[5]["L"], fy[6]["L"], fy[7]["L"], fy[8]["L"], fy[1]["L"]])
    fit = {i: dict(fy[i]) for i in range(1, 9)}
    for n, i in enumerate([1, 2, 3, 4, 5]):
        fit[i]["R"] = r[n]
    for n, i in enumerate([5, 6, 7, 8, 1]):
        fit[i]["L"] = l[n]
    # x: the planted foot does not move sideways while on the floor; use its mean x over the stance
    fitx = {i: dict(fx[i]) for i in range(1, 9)}
    for foot, seq in (("R", [1, 3, 4, 5]), ("L", [5, 6, 7, 8, 1])):   # drawing 2 R x is unreliable
        m = float(np.mean([fx[i][foot] for i in seq]))
        for i in seq + ([2] if foot == "R" else []):
            fitx[i][foot] = m
    return fy, fit, fx, fitx


def zoom_fn(rate, hold_frames):
    """Geometric dolly zoom with a smoothstep ease over the first EASE frames, per frame (continuous)."""
    n = int(FOLLOW_DUR * FPS)
    sp = np.array([min(1.0, f / EASE) for f in range(n)])
    sp = sp * sp * (3 - 2 * sp)
    tau = np.concatenate([[0.0], np.cumsum((sp[1:] + sp[:-1]) / 2)]) / FPS
    return np.exp(rate * tau)


def follow_plan(info, hold, rate):
    s0 = plan(info, 0)["s0"]
    _, fit, _, fitx = fitted_feet(info)
    n = int(FOLLOW_DUR * FPS)
    z = zoom_fn(rate, hold)
    nh = int(np.ceil(n / hold))
    P = {}
    holds = []
    for h in range(nh):
        k = h % 8 + 1
        tc = min(h * hold + (hold - 1) / 2, n - 1)
        zc = np.interp(tc, np.arange(n), z)
        if h == 0:     # start exactly where S1-02i's hero stands
            Ty = ORIG_RFOOT_Y - fit[1]["R"] * s0
            Tx = (ORIG_SHOULDERS[0] + ORIG_SHOULDERS[1]) / 2 - info[1]["cx"] * s0
            for foot in "LR":
                sx, sy = Tx + fitx[1][foot] * s0, Ty + fit[1][foot] * s0
                P[foot] = (VP_F[0] + (sx - VP_F[0]) / zc, VP_F[1] + (sy - VP_F[1]) / zc)
        else:
            F = LOCK[k]
            sx = VP_F[0] + zc * (P[F][0] - VP_F[0]); sy = VP_F[1] + zc * (P[F][1] - VP_F[1])
            Tx = sx - fitx[k][F] * s0; Ty = sy - fit[k][F] * s0
            if k in LANDS:
                G = LANDS[k]
                gx, gy = Tx + fitx[k][G] * s0, Ty + fit[k][G] * s0
                P[G] = (VP_F[0] + (gx - VP_F[0]) / zc, VP_F[1] + (gy - VP_F[1]) / zc)
        holds.append(dict(h=h, k=k, Tx=Tx, Ty=Ty, tc=tc, zc=zc, lock=LOCK[k] if h else "L", PF=P[LOCK[k]] if h else P["L"]))
    return dict(s0=s0, z=z, holds=holds, P=P, fit=fit, fitx=fitx)


def lock_errors(info, fp, hold):
    """Per frame: screen distance between the locked foot (as drawn, raw) and its floor point."""
    fy, fit, fx, fitx = fitted_feet(info)
    s0 = fp["s0"]; z = fp["z"]; n = len(z)
    # rebuild floor points as the plan did, then measure drawn (unfitted) foot vs floor every frame
    errs = []
    P = {}
    for h, H in enumerate(fp["holds"]):
        k = H["k"]
        if h == 0:
            for foot in "LR":
                P[foot] = (VP_F[0] + (H["Tx"] + fitx[1][foot] * s0 - VP_F[0]) / H["zc"],
                           VP_F[1] + (H["Ty"] + fit[1][foot] * s0 - VP_F[1]) / H["zc"])
            F = "R"
        else:
            F = LOCK[k]
            if k in LANDS:
                G = LANDS[k]
                P[G] = (VP_F[0] + (H["Tx"] + fitx[k][G] * s0 - VP_F[0]) / H["zc"],
                        VP_F[1] + (H["Ty"] + fit[k][G] * s0 - VP_F[1]) / H["zc"])
        for f in range(h * hold, min((h + 1) * hold, n)):
            floor = (VP_F[0] + z[f] * (P[F][0] - VP_F[0]), VP_F[1] + z[f] * (P[F][1] - VP_F[1]))
            dx, dy = ride(fp, H, f)
            raw_y = dy + H["Ty"] + (fy[k][F] if not (k == 2 and F == "R") else foot_xy()[2]["R"][1]) * s0
            pan = fp.get("pan", np.zeros(n))
            pc = float(np.interp(H["tc"], np.arange(n), pan))
            raw_x = dx + H["Tx"] - pc + fx[k][F] * s0
            errs.append((f, k, F, floor[1] - (dy + H["Ty"] + fit[k][F] * s0), floor[1] - raw_y, floor[0] - pan[f] - raw_x))
    return errs


def solve_rate(info, hold):
    """Dolly rate that keeps him in place on average (no net climb or sink of the body over the run)."""
    best = None
    for rate in np.linspace(0.1, 1.5, 141):
        fp = follow_plan(info, hold, rate)
        ty = np.array([H["Ty"] for H in fp["holds"]])
        k = len(ty) - (len(ty) % 8 or 8)
        drift = abs(ty[8:][:: 8].mean() - ty[0]) if len(ty) > 8 else 0
        cyc = ty[: (len(ty) // 8) * 8].reshape(-1, 8).mean(1)
        slope = abs(np.polyfit(np.arange(len(cyc)), cyc, 1)[0]) if len(cyc) > 1 else abs(ty[-1] - ty[0])
        if best is None or slope < best[0]:
            best = (slope, rate)
    return best[1]


_plate2 = None


def pan_curve(fp, hold):
    """Camera pan (whole plate, px) that keeps his body x roughly fixed: smoothed hold x, continuous per frame."""
    n = len(fp["z"])
    tc = np.array([H["tc"] for H in fp["holds"]]); tx = np.array([H["Tx"] for H in fp["holds"]]) - fp["holds"][0]["Tx"]
    c = np.interp(np.arange(n), tc, tx)
    c = nd.gaussian_filter1d(c, 4.0, mode="nearest")
    return c - c[0]


def plate_at(z, pan=0.0):
    # sampled from the 1x plate (z <= ZCAP, so frame 0 equals plate.png and the cut from the still is clean)
    global _plate2
    if _plate2 is None:
        a = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
        _plate2 = [Image.fromarray(a[..., c]) for c in range(3)]
    # screen = VP + z (p - VP) - pan, p in plate px
    a, c = 1 / z, VP_F[0] * (1 - 1 / z) + pan / z
    e, f = 1 / z, VP_F[1] * (1 - 1 / z)
    return np.stack([np.asarray(ch.transform((1920, 1080), Image.AFFINE, (a, 0, c, 0, e, f), resample=Image.BICUBIC))
                     for ch in _plate2], 2)


def ride(fp, H, f):
    """Per-frame mode: how far the locked floor point moves between the hold's centre frame and frame f."""
    if not fp.get("perframe"):
        return 0.0, 0.0
    n = len(fp["pan"])
    z = fp["z"]; zc = H["zc"]; pc = float(np.interp(H["tc"], np.arange(n), fp["pan"]))
    return ((z[f] - zc) * (H["PF"][0] - VP_F[0]) - (fp["pan"][f] - pc), (z[f] - zc) * (H["PF"][1] - VP_F[1]))


def follow_render(info, name, hold, rate, perframe):
    fp = follow_plan(info, hold, rate)
    fp["perframe"] = perframe
    n = int(np.argmax(fp["z"] >= ZCAP)) + 1 if fp["z"][-1] >= ZCAP else len(fp["z"])
    fp["n"] = n
    d = TMP / f"frames_{name}"
    shutil.rmtree(d, ignore_errors=True); d.mkdir()
    S = fp["s0"]
    pan = pan_curve(fp, hold)
    fp["pan"] = pan
    for f in range(n):
        H = fp["holds"][f // hold]
        k = H["k"]
        pc = float(np.interp(H["tc"], np.arange(len(pan)), pan))
        dx, dy = ride(fp, H, f)
        pre, al = render_fig(k, S, H["Tx"] - pc + dx, H["Ty"] + dy)
        floor_y = H["Ty"] + dy + max(fp["fit"][k].values()) * S
        rp, ra = reflection(pre, al, floor_y)
        img = plate_at(fp["z"][f], pan[f])
        img = img * (1 - ra[..., None]) + rp
        img = img * (1 - al[..., None]) + pre
        Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8)).save(d / f"{f:03d}.png")
    encode(d, OUT / f"{name}.mp4")
    return fp


def follow_main(info, only=None):
    plate = None
    report = {}
    jobs = (("walk_A3", 3, True), ("walk_A4", 2, True), ("walk_A3_hold", 3, False), ("walk_A4_hold", 2, False),
            ("walk_A5", 4, True), ("walk_A6", 5, True))
    for name, hold, perframe in jobs:
        if only and name not in only:
            continue
        rate = solve_rate(info, hold)
        fp = follow_render(info, name, hold, rate, perframe)
        errs = [e for e in lock_errors(info, fp, hold) if e[0] < fp["n"]]
        e_fit = np.abs([e[3] for e in errs]); e_raw = np.abs([e[4] for e in errs if e[1] != 2])
        e_x = np.abs([e[5] for e in errs]); e_2 = np.abs([e[4] for e in errs if e[1] == 2])
        per = {k: round(float(np.abs([e[4] for e in errs if e[1] == k]).max()), 1) for k in range(1, 9)}
        fp["holds"] = [H for H in fp["holds"] if H["h"] * hold < fp["n"]]
        ty = [H["Ty"] for H in fp["holds"]]; tx = [H["Tx"] for H in fp["holds"]]
        z = fp["z"][: fp["n"]]
        report[name] = dict(frames=fp["n"], seconds=round(fp["n"] / FPS, 2), rate=round(float(rate), 3), z_1s=round(float(z[min(24, len(z) - 1)]), 3), z_end=round(float(z[-1]), 3),
                            lock_err_fitted_max=round(float(e_fit.max()), 2), lock_err_drawn_max_not2=round(float(e_raw.max()), 2),
                            lock_err_drawing2=round(float(e_2.max()), 2), lock_err_y_per_drawing=per,
                            pan_end=round(float(fp["pan"][fp["n"] - 1]), 1),
                            lock_err_x_max=round(float(e_x.max()), 2),
                            body_jumps=[round(float(b - a), 1) for a, b in zip(ty, ty[1:])],
                            body_y_range=round(float(max(ty) - min(ty)), 1), body_x_on_screen=[round(float(v - tx[0] - np.interp(H["tc"], np.arange(len(fp["pan"])), fp["pan"])), 1)
                                              for v, H in zip(tx, fp["holds"])],
                            zoom_per_frame=[round(float(v), 3) for v in z])
        print(name, {k: v for k, v in report[name].items() if k != "zoom_per_frame"}, flush=True)
        if name == "walk_A3":
            tiles = []
            for H in fp["holds"][:8]:
                f = int(round(H["tc"]))
                tiles.append(Image.open(TMP / f"frames_{name}/{f:03d}.png").crop((700, 0, 1220, 1080)))
            strip = Image.new("RGB", (520 * 8, 1080))
            for i, t in enumerate(tiles):
                strip.paste(t, (520 * i, 0))
            strip.save(OUT / "walk_A3_strip.png")
    rp = TMP / "follow_report.json"
    old = json.loads(rp.read_text()) if rp.exists() else {}
    old.update(report)
    rp.write_text(json.dumps(old, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beta", type=float, default=0.5, help="0 = body steady, feet slide; 1 = equal foot slides, body jumps")
    ap.add_argument("--remeasure", action="store_true")
    ap.add_argument("--extras", action="store_true", help="also render walk_A_beta0.mp4 and walk_A_beta1.mp4 (3-frame holds)")
    ap.add_argument("--follow", action="store_true", help="only the following-camera versions walk_A3..A6")
    ap.add_argument("--only", nargs="*", help="with --follow: names to render, e.g. walk_A5 walk_A6")
    args = ap.parse_args()
    TMP.mkdir(parents=True, exist_ok=True)
    if args.remeasure or not (TMP / "measure.json").exists() or not (TMP / "master_08.npy").exists():
        info = build_masters()
    else:
        info = {int(k): v for k, v in json.loads((TMP / "measure.json").read_text()).items()}
    if args.follow:
        follow_main(info, args.only)
        return
    pl = plan(info, args.beta)
    print("scale %.4f" % pl["s0"], "foot slide per change (px):", [round(v, 1) for v in pl["slide"]],
          "pinned body move per change:", [round(-v, 1) for v in pl["df"]], flush=True)
    plate = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
    log = {}
    jobs = [("walk_A", 3, pl), ("walk_A2", 2, pl)]
    if args.extras:
        jobs += [("walk_A_beta0", 3, plan(info, 0.0)), ("walk_A_beta1", 3, plan(info, 1.0))]
    for name, hold, p in jobs:
        d = TMP / f"frames_{name}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        for fi, i, aff, img in frames(p, hold, plate):
            Image.fromarray(img).save(d / f"{fi:03d}.png")
            log.setdefault(name, []).append([fi, i] + [round(float(v), 2) for v in aff])
        encode(d, OUT / f"{name}.mp4")
        print("wrote", name, flush=True)
    # strip: the 8 drawings composited at t = 0, cropped around him
    tiles = []
    for i in range(1, 9):
        S, Tx, Ty = place(pl, i, 0)
        pre, al = render_fig(i, S, Tx, Ty)
        img = plate * (1 - al[..., None]) + pre
        tiles.append(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).crop((740, 0, 1160, 1080)))
    strip = Image.new("RGB", (420 * 8, 1080))
    for k, t in enumerate(tiles):
        strip.paste(t, (420 * k, 0))
    strip.save(OUT / "walk_A_strip.png")
    (TMP / "plan.json").write_text(json.dumps(dict(plan={k: v for k, v in pl.items()}, frames=log), indent=1, default=float))
    print("done")


if __name__ == "__main__":
    main()
