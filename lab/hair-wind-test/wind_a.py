# Hair in wind test, method A (docs/research/hair-wind/README.md): the lead's hair is cut out as its own layer and
# moved by a travelling wave pinned at the scalp, over a clean plate (klein edit with the hair removed), baked into
# held drawings (3 frames at 30 fps, an occasional 4). One wind direction (from picture right), one shared gust curve
# W(t) drives the dust (now) and the hair (0.15 s later). Face, eyes, ears, body and background are never deformed.
# Exception to "no part warps" approved by Sourabh 2026-10-26 (cut-out hair layer only, roots pinned, held drawings).
# Usage (repo root): .venv-parler/bin/python lab/hair-wind-test/wind_a.py [--smooth] [--frames a,b]
# Inputs: art/head.png (k1 head crop), art/klein/{matte-2,matte-5,plate-2}.png (Modal klein edits, art/jobs.json).
import sys, time, pathlib, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "lab/expression-test-v4"))
import compose_v4 as C                                   # base frame, k1 key, lamp/glint life, BOX

FPS, DUR, W_OUT, H_OUT = 30, 5.0, 1080, 1920
X0, Y0 = C.BOX[:2]; N = 512
WIND = np.array([-0.96, -0.28]); WIND /= np.linalg.norm(WIND)   # toward picture left, slightly up (x, y)
PERP = np.array([WIND[1], -WIND[0]])
A_MAX = 13.0              # tip travel in base px at full gust (x1.43 on the 1080 frame)
KAPPA = 2.0               # radians of lag from root to tip (C to S curves)
FRINGE_GAIN = 0.42        # v2: fringe travel relative to the outer locks
HAIR_LAG = 0.15           # s, hair answers the gust after the dust
BLINK_T = 3.45            # one blink (4 closed frames)
HOLDS = [3, 3, 4, 3, 3, 3, 4, 3, 3, 4, 3, 3]                     # drawing holds, frames at 30 fps

def img(p, size=N):
    return np.asarray(Image.open(p).convert("RGB").resize((size, size), Image.LANCZOS)).astype(np.float32)

def smoothstep(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

def gust(t):
    """Shared wind strength 0.5..1: steady breeze plus one gust (rise 1.4-2.1 s, fall to 3.9 s)."""
    up = smoothstep((t - 1.4) / 0.7); down = 1 - smoothstep((t - 2.3) / 1.6)
    return 0.5 + 0.5 * up * down

# ---------- layers (all in the 512 head crop, base pixel scale) ----------
def build_layers():
    A = HERE / "art"
    o = img(A / "head.png"); P = img(A / "klein/plate-2.png")
    r, g, b = o[..., 0], o[..., 1], o[..., 2]; L = o.mean(2)
    green = np.zeros((N, N), bool)
    for n in ("matte-2", "matte-5"):
        m = img(A / f"klein/{n}.png"); green |= (m[..., 1] - np.maximum(m[..., 0], m[..., 2])) > 50
    green = nd.binary_dilation(green, iterations=8)
    # skull = bald head skin in the plate
    skin = (P[..., 0] > 150) & (P[..., 0] - P[..., 2] > 40) & (P[..., 1] > 100)
    lab, _ = nd.label(skin); skull = nd.binary_fill_holes(nd.binary_closing(lab == lab[150, 260], iterations=3))
    # core hair: inside the green matte, dark, and different from the bald plate
    hair = green & (L < 125) & (np.abs(o - P).mean(2) > 25)
    hair = nd.binary_closing(nd.binary_opening(hair, iterations=1), iterations=2)
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = np.isin(lab, 1 + np.nonzero(sz > 150)[0])
    hair = nd.binary_fill_holes(hair); hair[262:, :175] = False                  # sideburn behind the phone stays
    # grow into the outer spikes (neutral black over sky/roof) and the thin rim-lit strands top left
    out = ~nd.binary_erosion(skull, iterations=4)
    cand = (L < 78) & (np.abs(r - b) < 13) & out
    loc = np.zeros_like(cand); loc[:240, :] = True
    cand |= loc & nd.binary_dilation(hair, iterations=45) & out & (L < nd.median_filter(L, 11) - 14) & ((b - r) < 5)
    cand[330:] = False; cand[262:, :205] = False
    for _ in range(45): hair |= nd.binary_dilation(hair) & cand
    strands = loc & out & (L < nd.median_filter(L, 11) - 14) & ((b - r) < 5)
    hair |= strands & nd.binary_dilation(hair, iterations=6)                      # wisp tails with a gap to the mass
    # per-shot roto fix: the blurred roof/sky edge right of the crown spike is neutral dark and leaked in
    leak = np.zeros_like(hair); leak[128:166, 380:412] = True
    hair &= ~(leak & ~green)
    # warm highlights inside the mass belong to the hair (they must move with it)
    hair |= nd.binary_closing(hair, iterations=4) & (L < 120)
    holes = nd.binary_fill_holes(hair) & ~hair
    lab, n = nd.label(holes)
    for i in range(1, n + 1):
        h = lab == i
        if h.sum() < 60 or L[h].mean() < 95: hair |= h
    lab, n = nd.label(hair); sz = nd.sum(hair, lab, range(1, n + 1)); hair = lab == (1 + np.argmax(sz))
    hair |= nd.binary_dilation(hair, iterations=1) & (L < 150)                   # anti-aliased outline pixels move too
    alpha = np.clip(nd.gaussian_filter(hair.astype(np.float32), 0.6) * 1.15, 0, 1)

    # weight: geodesic distance inside the hair from the roots (scalp cap above the forehead)
    bare = skull & ~hair
    top = np.nonzero(bare.any(1))[0].min()                                        # first visible forehead skin row
    roots = hair & nd.binary_erosion(skull, iterations=10); roots[top - 6:] = False
    dist = np.full((N, N), np.inf, np.float32); dist[roots] = 0; front = roots.copy(); seen = roots.copy()
    cross = nd.generate_binary_structure(2, 1)
    for k in range(1, 260):
        front = nd.binary_dilation(front, cross) & hair & ~seen
        if not front.any(): break
        dist[front] = k; seen |= front
    dist[~np.isfinite(dist) & hair] = 0
    w_geo = smoothstep((dist - 6) / 60) ** 1.2
    w = w_geo.copy()
    k1 = C.Key("k1")
    eyes = nd.binary_dilation(k1.eye_ell > 0.3, iterations=10).astype(np.float32)
    eyeblur = np.clip(nd.gaussian_filter(eyes, 6) * 1.6, 0, 1)
    w *= 1 - eyeblur                                                             # side locks near the eyes stay still
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    # v2: the fringe (hair over the forehead, below the hairline) moves too, small: pinned at the hairline by the
    # geodesic weight, scaled so gust tips travel about 5.5 px base (about 8 px on the 1080 frame), half damped over eyes
    face_zone = nd.binary_dilation(skull, iterations=4) & (yy > top - 4)
    fringe = hair & face_zone
    w_f = w_geo * FRINGE_GAIN * (1 - 0.5 * eyeblur)
    ear = (r > 150) & (r - b > 40) & ~nd.binary_dilation(skull, iterations=3) & (xx > 300) & (yy > 200) & (yy < 340)
    ear = nd.binary_dilation(ear, iterations=8).astype(np.float32)
    w *= 1 - np.clip(nd.gaussian_filter(ear, 6) * 1.6, 0, 1)                   # the lock in front of the ear stays (plate ear differs)
    phone = np.hypot(np.maximum(0, xx - 190), np.maximum(0, 240 - yy))          # 0 inside the phone corner (x<190, y>240)
    w = np.where(fringe, w_f, w)
    w *= smoothstep(phone / 40)
    w[~hair] = 0
    # extend the weight outward (tips move into the background) and soften it
    _, (iy, ix) = nd.distance_transform_edt(~hair, return_indices=True)
    w_ext = nd.gaussian_filter(w[iy, ix], 2.0)
    # phase: upwind (right) side leads, plus a low-frequency random field so neighbouring locks differ
    rng = np.random.default_rng(3)
    noise = nd.gaussian_filter(rng.standard_normal((N, N)), 16); noise /= np.abs(noise).max()
    noise2 = nd.gaussian_filter(rng.standard_normal((N, N)), 22); noise2 /= np.abs(noise2).max()
    cx = np.nonzero(skull.any(0))[0].mean()
    phi = 1.3 * (xx - cx) / 150 + 0.9 * noise
    phi2 = 1.1 * noise2
    move = np.clip(w_ext * 4, 0, 1)                                              # where the plate may show
    # background behind the outer tips: filled from the original's own bokeh (normalized convolution); the klein
    # plate is used only inside the skull (forehead behind the bangs), where the original has no clean pixels
    known = (~nd.binary_dilation(hair, iterations=3)).astype(np.float32)
    fill = np.zeros_like(o)
    for sig in (24, 10, 4):                                                      # coarse to fine
        num = np.stack([nd.gaussian_filter(o[..., c] * known, sig) for c in range(3)], 2)
        den = nd.gaussian_filter(known, sig)[..., None]
        est = num / np.maximum(den, 1e-4); ok = den > 0.02
        fill = np.where(ok, est, fill)
    inside = nd.gaussian_filter(nd.binary_erosion(skull, iterations=2).astype(np.float32), 2)[..., None]
    P = P * inside + fill * (1 - inside)
    # v2: below the hairline nothing comes from the AI plate: gaps behind the fringe are the original's own
    # forehead skin extended inward (only warm skin pixels are sources, never eye, brow or line pixels)
    skin_known = (~nd.binary_dilation(hair, iterations=2)) & (r > 140) & (r - b > 35) & (L > 110) & face_zone
    sk = skin_known.astype(np.float32); sfill = np.zeros_like(o)
    for sig in (16, 6, 2.5):
        num = np.stack([nd.gaussian_filter(o[..., c] * sk, sig) for c in range(3)], 2)
        den = nd.gaussian_filter(sk, sig)[..., None]
        sfill = np.where(den > 0.02, num / np.maximum(den, 1e-4), sfill)
    fz = face_zone[..., None]
    P = np.where(fz, sfill, P)
    return dict(o=o, P=P, hair=hair, alpha=alpha, w=w_ext, w_in=w, phi=phi, phi2=phi2, move=move, yy=yy, xx=xx,
                key=k1, roots=roots, face_zone=face_zone, fringe=fringe, eyes=eyes > 0)

def hair_draw(Ly, t):
    """Displacement field (dy, dx) of the hair at drawing time t."""
    tt = t - HAIR_LAG
    ts = np.linspace(0, max(tt, 0), 200)                                         # integrate frequency (faster in gusts)
    Phi = 2 * np.pi * np.trapezoid((0.85 + 0.45 * gust(ts)) / 1.5, ts) if tt > 0 else 0.0
    Phi2 = 2 * np.pi * np.trapezoid((0.85 + 0.45 * gust(ts)) / 1.1, ts) if tt > 0 else 0.0
    A = A_MAX * gust(tt)
    th = Phi + Ly["phi"] - KAPPA * Ly["w"]; th2 = Phi2 + Ly["phi2"] - KAPPA * Ly["w"]
    lean = 0.6 + 0.3 * np.sin(th) + 0.1 * np.sin(th2)                            # never below 0.2: no ping-pong
    side = 0.28 * np.sin(2 * th + 0.6)                                            # figure-eight tip path
    s = A * Ly["w"]
    dx = s * (WIND[0] * lean + PERP[0] * side); dy = s * (WIND[1] * lean + PERP[1] * side)
    return dy, dx

def head_frame(Ly, F, t, still=False):
    """F: 512 head crop of the frame (blink applied). Returns the head crop with the moved hair."""
    a0 = Ly["alpha"][..., None]
    m = np.clip(nd.gaussian_filter(nd.binary_dilation(Ly["hair"], iterations=3).astype(np.float32), 1), 0, 1) * Ly["move"]
    m = np.where(Ly["face_zone"], Ly["alpha"] * Ly["move"], m)                   # face: only under the hair itself
    U = F * (1 - m[..., None]) + Ly["P"] * m[..., None]                          # clean plate only where hair can move
    if still: return F
    dy, dx = hair_draw(Ly, t)
    sy, sx = Ly["yy"] - dy, Ly["xx"] - dx
    pre = np.concatenate([F * a0, a0], 2)
    wp = np.stack([nd.map_coordinates(pre[..., c], [sy, sx], order=3, mode="nearest") for c in range(4)], 2)
    a = np.clip(wp[..., 3:], 0, 1); rgb = np.clip(wp[..., :3], 0, 255)
    return U * (1 - a) + rgb

# ---------- wind dust (same W as the hair, on 2s) ----------
rng = np.random.default_rng(11)
DUST = [dict(x=rng.uniform(0, 900), y=rng.uniform(20, 760), sp=rng.uniform(0.7, 1.3), r=rng.uniform(0.7, 1.6),
             a=rng.uniform(0.35, 0.95), ph=rng.uniform(0, 6.3), fall=rng.uniform(-4, 10)) for _ in range(85)]

def dust_offset(t):
    ts = np.linspace(0, t, 300); return np.trapezoid(40 + 230 * (gust(ts) - 0.5) * 2 + 60 * gust(ts), ts) if t > 0 else 0.0

def draw_dust(fr, t, body):
    open_ = 1 - np.clip(body[..., 0] * 1.5, 0, 1)
    travel = dust_offset(t); v = 40 + 230 * (gust(t) - 0.5) * 2 + 60 * gust(t)
    add = np.zeros_like(fr)
    for d in DUST:
        x = (d["x"] - travel * d["sp"]) % 940 - 90
        y = d["y"] + d["fall"] * t + 7 * np.sin(t * 2.3 + d["ph"]) + 18 * WIND[1] * travel * d["sp"] / 200
        xi, yi = int(np.clip(x, 0, 767)), int(np.clip(y, 0, 1343))
        lit = 0.18 + 0.82 * C.CONE[yi, xi]
        a = d["a"] * lit * open_[yi, xi]
        if a < 0.02: continue
        col = (255, 232, 190) if C.CONE[yi, xi] > 0.25 else (200, 205, 220)
        C.splat(add, x, y, d["r"], col, a)
        if v * d["sp"] > 170:                                                      # streak in the gust
            C.splat(add, x - WIND[0] * 3, y - WIND[1] * 3, d["r"] * 0.8, col, a * 0.5)
    return fr + add

# ---------- render ----------
def schedule(n):
    """Frame -> drawing time (start of its hold)."""
    out, i, k = [], 0, 0
    while i < n:
        h = HOLDS[k % len(HOLDS)]; out += [i / FPS] * h; i += h; k += 1
    return out[:n]

def to_out(fr):
    sc = H_OUT / 1344; im = Image.fromarray(fr.clip(0, 255).astype(np.uint8))
    im = im.resize((round(768 * sc), H_OUT), Image.LANCZOS); l = (im.width - W_OUT) // 2
    return im.crop((l, 0, l + W_OUT, H_OUT))

def main():
    args = sys.argv[1:]; smooth = "--smooth" in args
    only = None
    if "--frames" in args: only = [int(x) for x in args[args.index("--frames") + 1].split(",")]
    t0 = time.time(); Ly = build_layers(); print(f"layers {time.time() - t0:.1f}s, hair px {int(Ly['hair'].sum())}")
    key = Ly["key"]
    full, body = key.frame(None, False, 0); fullb, _ = key.frame(None, True, 0)
    n = int(DUR * FPS); sched = list(np.arange(n) / FPS) if smooth else schedule(n)
    name = "hair-wind-test-smooth" if smooth else "hair-wind-test"
    out_dir = HERE / "out"; out_dir.mkdir(exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    cache = {}; drawings = []
    for i in (only or range(n)):
        t = i / FPS; td = sched[i]
        blink = -2 <= int(round((t - BLINK_T) * FPS)) < 2
        F = (fullb if blink else full)[Y0:Y0 + N, X0:X0 + N]
        ck = (td, blink)
        if ck not in cache:
            cache = {ck: head_frame(Ly, F, td)}
            if not blink and (not drawings or drawings[-1][0] != td): drawings.append((td, cache[ck]))
        fr = (fullb if blink else full).copy(); fr[Y0:Y0 + N, X0:X0 + N] = cache[ck]
        tdust = np.floor(t * 15) / 15                                              # effects on 2s
        fr = lamp_life(fr, t, body)
        fr = draw_dust(fr, tdust, body)
        to_out(fr).save(tmp / f"{i:05d}.png")
    print(f"frames {time.time() - t0:.1f}s")
    if only: print("frames in", tmp); return
    mp4 = out_dir / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(mp4)], check=True)
    if smooth: print("wrote", mp4); return
    # contact sheet: every drawing, head region of the output frame
    thumbs = []
    for k, (td, h) in enumerate(drawings):
        fr = full.copy(); fr[Y0:Y0 + N, X0:X0 + N] = h
        crop = to_out(fr).crop((220, 110, 880, 660)).resize((300, 250), Image.LANCZOS)
        ImageDraw.Draw(crop).text((6, 4), f"{k + 1} t={td:.2f}", fill=(255, 80, 80))
        thumbs.append(crop)
    cols = 8; rows = (len(thumbs) + cols - 1) // cols; sheet = Image.new("RGB", (cols * 300, rows * 250), (20, 20, 20))
    for k, th in enumerate(thumbs): sheet.paste(th, ((k % cols) * 300, (k // cols) * 250))
    sheet.save(out_dir / "drawings-sheet.png")
    # changed-pixel map: max change of every output frame vs the first, white = changed (> 8 levels)
    ref = np.asarray(Image.open(tmp / "00000.png")).astype(np.float32); mx = np.zeros(ref.shape[:2], np.float32)
    for i in range(n):
        if abs(i / FPS - BLINK_T) < 0.2: continue                                 # the blink is expected change
        mx = np.maximum(mx, np.abs(np.asarray(Image.open(tmp / f"{i:05d}.png")).astype(np.float32) - ref).max(2))
    np.save(out_dir / "changed.npy", mx)
    # character only (no dust, no lamp life): every drawing vs the untouched k1 frame
    base_out = np.asarray(to_out(full)).astype(np.float32); mh = np.zeros_like(mx)
    for td, h in drawings:
        fr = full.copy(); fr[Y0:Y0 + N, X0:X0 + N] = h
        mh = np.maximum(mh, np.abs(np.asarray(to_out(fr)).astype(np.float32) - base_out).max(2))
    np.save(out_dir / "changed-hair.npy", mh)
    panels = []
    for m in (mh, mx):
        vis = base_out * 0.35; vis[m > 8] = [255, 255, 255]; vis[(m > 3) & (m <= 8)] = [255, 120, 0]
        panels.append(Image.fromarray(vis.astype(np.uint8)))
    pm = Image.new("RGB", (W_OUT * 2 + 20, H_OUT), (255, 255, 255)); pm.paste(panels[0], (0, 0)); pm.paste(panels[1], (W_OUT + 20, 0))
    d = ImageDraw.Draw(pm); d.text((20, 20), "character only (hair layer)", fill=(255, 255, 0)); d.text((W_OUT + 40, 20), "full frame (dust, lamp flicker, glints)", fill=(255, 255, 0))
    pm.save(out_dir / "changed-pixels.png")
    print(f"wrote {mp4}, {len(drawings)} drawings, total {time.time() - t0:.1f}s")

def lamp_life(fr, t, body):
    """Lamp flicker and window glints from v4, without the old motes and moths (the wind dust replaces them)."""
    m, mo = C.MOTES, C.MOTHS; C.MOTES, C.MOTHS = [], []
    try: return C.life(fr, t, body)
    finally: C.MOTES, C.MOTHS = m, mo

if __name__ == "__main__":
    main()
