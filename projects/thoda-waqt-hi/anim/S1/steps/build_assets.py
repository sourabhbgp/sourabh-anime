"""Thoda Waqt S1 shot 8 (S1-05ta, 17.10 to 18.51): the girl's walk, assets (worker s1steps, 2026-11-18).

The kitchen method on a walk seen from high behind: ONE locked plate (anim/S1/qafix12/plates/S1-05ta.png). Codex drew, as
in-place edits of a 2x crop of that plate (art/crop-key.png = plate x 520..990, y 600..1436):
  art/clean.png      the road with her and the umbrella removed
  art/p1..p6.png     six walk drawings, only her skirt hem and feet changed (L contact, R lift, R passing, R contact,
                     L lift, L passing; the front foot alternates L, R)
This script registers every drawing on the key (scale + shift, measured on the umbrella), and writes, in plate pixels:
  assets/clean-plate.png   the plate with her region replaced by the clean road (feathered); everything else = the plate
  assets/fig-pN.png        RGBA figure: the umbrella = the PLATE's own pixels (the same in all six), below the rim the
                           skirt and feet of drawing N through a tight matte
  assets/meta.json         the figure box, the rim line, the registration numbers
  assets/check-*.jpg       sheets to look at
Run:  .venv-parler/bin/python build_assets.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
ART = HERE / "art"
OUT = HERE / "assets"
PLATE = HERE.parent / "qafix12" / "plates" / "S1-05ta.png"
X0, Y0, CW, CH = 520, 600, 470, 836          # the crop in plate pixels
SC = 941 / CW                                # the drawings are 2.002x
POSES = ["p1", "p2", "p3", "p4", "p5", "p6"]


def rim_y(x):
    """The umbrella's lower rim over her skirt (plate pixels): the split between the plate's umbrella and a drawing."""
    return 1149.0 + (x - 668.0) * (18.0 / 142.0)


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def gray(a):
    return a @ np.array([0.299, 0.587, 0.114], np.float32)


def edges(g):
    g = nd.gaussian_filter(g, 1.5)
    return np.hypot(nd.sobel(g, 0), nd.sobel(g, 1))


def phase(a, b):
    """Shift (dy, dx) to apply to b so it lies on a, and the peak height."""
    wy, wx = np.hanning(a.shape[0])[:, None], np.hanning(a.shape[1])[None]
    A, B = np.fft.rfft2((a - a.mean()) * wy * wx), np.fft.rfft2((b - b.mean()) * wy * wx)
    R = A * np.conj(B)
    r = np.fft.irfft2(R / (np.abs(R) + 1e-6), a.shape)
    k = np.unravel_index(np.argmax(r), r.shape)
    dy, dx = [(v if v < n // 2 else v - n) for v, n in zip(k, r.shape)]
    return dy, dx, float(r.max())


def register(key, img, win=(slice(360, 1090), slice(40, 900)), scales=np.arange(0.94, 1.0601, 0.005)):
    """img (the 2x drawing) -> the key's 2x grid: a scale about the centre and a shift, found on the umbrella
    (rows 360..1090 of the 2x crop: above her skirt). The clean road has no umbrella: it is measured on the top band
    (the kerb and its reflections), scale 1."""
    H, W = key.shape[:2]
    ek = edges(gray(key))[win]
    best = None
    for s in scales:
        im = Image.fromarray(img.astype(np.uint8)).resize((round(W * s), round(H * s)), Image.BICUBIC)
        canvas = Image.new("RGB", (W, H))
        ox, oy = (W - im.width) // 2, (H - im.height) // 2
        canvas.paste(im, (ox, oy))
        e = edges(gray(np.asarray(canvas).astype(np.float32)))[win]
        dy, dx, pk = phase(ek, e)
        if best is None or pk > best[0]:
            best = (pk, s, dy, dx)
    pk, s, dy, dx = best
    im = Image.fromarray(img.astype(np.uint8)).resize((round(W * s), round(H * s)), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H))
    canvas.paste(im, ((W - im.width) // 2 + dx, (H - im.height) // 2 + dy))
    return np.asarray(canvas).astype(np.float32), dict(scale=round(float(s), 3), dx=int(dx), dy=int(dy), peak=round(pk, 3))


def to_plate(a2):
    """A registered 2x drawing -> the crop at plate size (470 x 836)."""
    return np.asarray(Image.fromarray(np.clip(a2 + 0.5, 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS)
                      ).astype(np.float32)


def colour_dist(a, b):
    return np.sqrt(((nd.gaussian_filter(a, (1, 1, 0)) - nd.gaussian_filter(b, (1, 1, 0))) ** 2).sum(-1))


def solid(m, close=3, open_=1):
    m = nd.binary_closing(m, iterations=close) if close else m
    m = nd.binary_fill_holes(m)
    m = nd.binary_opening(m, iterations=open_) if open_ else m
    lab, n = nd.label(m)
    if n > 1:
        sizes = nd.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    return nd.binary_fill_holes(m)


def main():
    OUT.mkdir(exist_ok=True)
    plate = load(PLATE)
    key2 = load(ART / "crop-key.png")
    keyc = plate[Y0:Y0 + CH, X0:X0 + CW]
    meta = dict(crop=[X0, Y0, CW, CH], reg={})
    reg = {}
    for n in ["clean"] + POSES:
        if n == "clean":
            a2, info = register(key2, load(ART / f"{n}.png"), win=(slice(0, 330), slice(0, 941)), scales=[1.0])
            assert abs(info["dx"]) <= 3 and abs(info["dy"]) <= 3, info
        else:
            a2, info = register(key2, load(ART / f"{n}.png"))
        reg[n] = to_plate(a2)
        meta["reg"][n] = info
        print(n, info, flush=True)
    clean = reg["clean"]
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    px, py = xx + X0, yy + Y0
    below = py > rim_y(px)                                   # under the rim line (her skirt and feet side)
    legzone = below & (px > 630) & (px < 860) & (py < 1330)

    # ---- the umbrella (and her, as drawn in the plate): Codex's green-screen edit of the key, in place (art/matte-green.png).
    # (The difference to the clean road left holes: the umbrella's dark side is the road's colour.)
    g2, info = register(key2, load(ART / "matte-green.png"))
    meta["reg"]["matte-green"] = info
    print("matte-green", info, flush=True)
    assert abs(info["scale"] - 1.0) <= 0.02 and abs(info["dx"]) <= 4 and abs(info["dy"]) <= 4, info
    gp = to_plate(g2)
    green = gp[..., 1] - np.maximum(gp[..., 0], gp[..., 2])
    fig_key = solid(green < 70, close=1, open_=0) | ((green < 70) & (yy > 150))
    loose = fig_key.copy()                                   # with the drops that have left the rim (not her: they
    #                                                          are wiped with her old place, see the hole)
    lab, k = nd.label(fig_key)                               # the body and the drips that hang off it
    if k > 1:
        sizes = nd.sum(fig_key, lab, range(1, k + 1))
        body = nd.binary_dilation(lab == 1 + int(np.argmax(sizes)), iterations=4)
        fig_key = np.isin(lab, [i for i in range(1, k + 1) if (body & (lab == i)).any()])
    umb = fig_key & ~legzone

    # ---- per drawing: skirt and feet under the rim
    figs = {}
    for n in POSES:
        a = reg[n]
        dd = colour_dist(a, clean)
        g = gray(a)
        warm = (a[..., 0] - a[..., 2] > 18) & (g > 45)       # skirt, skin, brown shoes against the blue-black road
        m = legzone & ((dd > 30) | warm)
        m &= ~((py > 1235) & (g < 40) & ~warm)               # her dark reflection on the road is not her
        m = nd.binary_opening(m, iterations=1)
        m = nd.binary_closing(m, iterations=2)
        lab, k = nd.label(m)
        if k > 1:                                            # keep the pieces that hang together with the skirt
            sizes = nd.sum(m, lab, range(1, k + 1))
            big = 1 + int(np.argmax(sizes))
            near = nd.binary_dilation(lab == big, iterations=5)
            keep = {big} | {i for i in range(1, k + 1) if sizes[i - 1] > 12 and (near & (lab == i)).any()}
            m = np.isin(lab, list(keep))
        m = nd.binary_fill_holes(m)
        alpha = np.maximum(umb, m).astype(np.float32)
        alpha = np.clip(nd.gaussian_filter(alpha, 0.7) * 1.25 - 0.125, 0, 1)
        # colour: the plate above the rim, the drawing below, a 2 px soft seam
        k_seam = np.clip((py - rim_y(px) + 1.0) / 2.0, 0, 1)[..., None] * legzone[..., None]
        k_seam = np.where(umb[..., None] & ~legzone[..., None], 0.0, k_seam)
        rgb = keyc * (1 - k_seam) + a * k_seam
        figs[n] = np.dstack([rgb, alpha * 255.0])
    ys, xs = np.where(np.max([f[..., 3] for f in figs.values()], 0) > 2)
    bx0, by0, bx1, by1 = int(xs.min()) - 3, int(ys.min()) - 3, int(xs.max()) + 4, int(ys.max()) + 4
    meta["fig_box"] = [X0 + bx0, Y0 + by0, X0 + bx1, Y0 + by1]
    for n, f in figs.items():
        Image.fromarray(np.clip(f[by0:by1, bx0:bx1] + 0.5, 0, 255).astype(np.uint8), "RGBA").save(OUT / f"fig-{n}.png")

    # ---- the clean plate: her whole region (every drawing's figure, the plate's figure, her reflection) from clean
    allfig = fig_key.copy()
    for f in figs.values():
        allfig |= f[..., 3] > 20
    hole = nd.binary_dilation(allfig, iterations=10) | nd.binary_dilation(loose, iterations=6)
    refl = (px > 640) & (px < 850) & (py > 1200) & (py < 1400)              # her reflection on the road
    hole = hole | refl
    hole &= (xx > 6) & (xx < CW - 7) & (yy > 6) & (yy < CH - 7)
    k = np.clip(nd.gaussian_filter(hole.astype(np.float32), 5.0) * 1.6 - 0.3, 0, 1)
    k *= np.clip(np.minimum.reduce([xx, CW - 1 - xx, yy, CH - 1 - yy]) / 12.0, 0, 1)
    # match the clean road to the plate just outside the hole (per channel gain)
    ring = nd.binary_dilation(hole, iterations=26) & ~nd.binary_dilation(hole, iterations=8)
    gain = np.array([keyc[..., c][ring].mean() / max(clean[..., c][ring].mean(), 1e-3) for c in range(3)])
    meta["clean_gain"] = [round(float(v), 3) for v in gain]
    cp = plate.copy()
    cp[Y0:Y0 + CH, X0:X0 + CW] = keyc * (1 - k[..., None]) + np.clip(clean * gain, 0, 255) * k[..., None]
    Image.fromarray(np.clip(cp + 0.5, 0, 255).astype(np.uint8)).save(OUT / "clean-plate.png")
    Image.fromarray((k * 255).astype(np.uint8)).save(OUT / "hole.png")
    outside = np.abs(cp - plate).max(-1)
    outside[Y0:Y0 + CH, X0:X0 + CW][k > 0] = 0
    meta["diff_outside_hole"] = float(outside.max())
    (OUT / "meta.json").write_text(json.dumps(meta, indent=1))
    print("fig box", meta["fig_box"], "clean gain", meta["clean_gain"], "diff outside the hole", meta["diff_outside_hole"])

    # ---- check sheets: every figure over magenta, and over the clean plate in place
    cpc = cp[Y0:Y0 + CH, X0:X0 + CW]
    tiles, tiles2 = [], []
    for n in POSES:
        f = figs[n]
        al = f[..., 3:4] / 255.0
        tiles.append(f[..., :3] * al + np.array([255.0, 0, 255.0]) * (1 - al))
        tiles2.append(f[..., :3] * al + cpc * (1 - al))
    for name, tl in (("check-matte", tiles), ("check-inplace", tiles2 + [keyc])):
        sheet = np.concatenate([t[150:, :] for t in tl], 1)
        Image.fromarray(np.clip(sheet + 0.5, 0, 255).astype(np.uint8)).save(OUT / f"{name}.jpg", quality=90)


if __name__ == "__main__":
    main()
