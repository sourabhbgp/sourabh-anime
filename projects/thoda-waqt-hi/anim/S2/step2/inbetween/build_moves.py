"""Thoda Waqt S2 step 2: drawn in-betweens as PATCHES on the approved keys (board/frames, 941x1672).

Each in-between drawing (Codex edit of key A toward key B, draw/<id>.png) is
  1. registered to key A on everything outside the move's box (scale + shift, brute force on a blurred half-size copy),
  2. graded to A (per-channel mean/std on a ring just outside the moving region),
  3. pasted ONLY inside the moving region: where A, B or the drawing differ inside the move's box (dilated, closed,
     feathered 5 px). Outside it the frame is A blended to B by the drawing's fraction (A and B are the same room on
     the same camera; only redraw noise differs) for whole-figure moves, and key A for part moves (a blend there
     ghosts the part's old position), so nothing outside the moving part jumps.
Several parts may move in one frame (S2-14 b to c: her hand and his fingers): each part pastes its own region.

Output: frames/<move>-<n>.png (full 941x1672 key-sized frames) and moves.json: per move, the swaps in SCENE time at
24 fps (hard swaps on twos; the S2 builder shows frame k from its time until the next swap, then the key B).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S2/step2/inbetween/build_moves.py [move ...]
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
KEYS = HERE.parents[3] / "board" / "frames"
DRAW, OUT = HERE / "draw", HERE / "frames"
FPS = 24

# box = x0, y0, x1, y1 on the 941x1672 key: the region a part may move in (everything else is A/B only)
MOVES = {
    "S2-11bc-head": dict(a="S2-11b", b="S2-11c", box=(300, 630, 580, 930), frames=[
        (183, [("S2-11bc-h17", 1 / 6)]), (185, [("S2-11bc-h50", 1 / 2)]), (187, [("S2-11bc-h83", 5 / 6)])],
        b_from=189, note="his head lifts: thirds both ends (ease out of the hang, ease into 11c), on twos; 11c from "
                         "7.875, held to the cut on his turn"),
    # r50 came out at about 0.8 of the way (hand nearly at his shoulder): used as the late drawing; r12 unused
    "S2-14ab-hand": dict(a="S2-14a", b="S2-14b", box=(400, 520, 760, 1180), frames=[
        (462, [("S2-14ab-r40", 0.35)]), (464, [("S2-14ab-r50", 0.8)])],
        b_from=466, note="her right hand leaves her lap and rises beside his shoulder (hand_lifts 19.26): 0.35 (r40, "
                         "hand at his sleeve), 0.8 (r50, at his shoulder), slowing into 14b, on twos; 14b from 19.417. "
                         "r12 (drawn, unused) sat back at her chest and made the hand zigzag sideways"),
    # p50 came out at about 0.8 (already resting): used as the late drawing; p40 = not touching yet
    "S2-14bc-touch": dict(a="S2-14b", b="S2-14c", thr=(14, 16), frames=[
        (482, [("S2-14bc-p40", 0.4, (400, 500, 730, 900), (565, 470, 740, 628)), ("S2-14bc-f50", 0.5, (140, 840, 660, 1280), (505, 830, 660, 905))]),
        (484, [("S2-14bc-p50", 0.8, (400, 500, 730, 900), (565, 470, 740, 628)), ("S2-14bc-f83", 5 / 6, (140, 840, 660, 1280), (505, 830, 660, 905))])],
        b_from=486, note="her hand settles on his shoulder while his fingers let go (fingers_let_go 20.26): about "
                         "halfway, then most of the way (slow-in), on twos; 14c from 20.25"),
    # l50 came out at about 0.75 (arm already round him): used as the late drawing; l40 = halfway to it
    "S2-16ab-lean": dict(a="S2-16a", b="S2-16b", box=(0, 330, 941, 1672), thr=(30, 15, True), frames=[
        (583, [("S2-16ab-l40", 0.4)]), (585, [("S2-16ab-l50", 0.75)])],
        b_from=587, note="he gives way, her arm goes round him: 0.4, 0.75, on twos; 16b from 24.458 "
                         "(head_to_shoulder 24.463)"),
    "S2-16bc-lean": dict(a="S2-16b", b="S2-16c", box=(0, 330, 941, 1672), thr=(30, 15, True), frames=[
        (595, [("S2-16bc-l50", 0.55)]), (597, [("S2-16bc-l85", 0.85)])],
        b_from=599, note="his head onto her shoulder, her hand to his head: 0.55, 0.85 (slow-in), on twos; 16c "
                         "from 24.958, before catch_1 25.11 (16c's hold is the video-model agent's)"),
}


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def gray(a):
    return a @ np.array([0.3, 0.59, 0.11], np.float32)


def warp(img, s, dx, dy):
    """img scaled by s about its centre and shifted by dx, dy (pixels), same size."""
    h, w = img.shape[:2]
    cy, cx = (h - 1) / 2, (w - 1) / 2
    out = np.empty_like(img)
    mat = np.array([[1 / s, 0], [0, 1 / s]])
    off = np.array([cy - (cy + dy) / s, cx - (cx + dx) / s])
    for c in range(img.shape[2]):
        out[..., c] = nd.affine_transform(img[..., c], mat, offset=off, order=1, mode="nearest")
    return out


def register(d, a, keep):
    """scale, dx, dy that line drawing d up with key a on the keep mask (half size, blurred), then refined."""
    ga, gd = nd.gaussian_filter(gray(a), 1.5), nd.gaussian_filter(gray(d), 1.5)
    ga2, gd2, k2 = ga[::2, ::2], gd[::2, ::2], keep[::2, ::2]
    best = None
    for s in np.arange(0.97, 1.0301, 0.005):
        for dx in range(-12, 13, 2):
            for dy in range(-12, 13, 2):
                g = warp(gd2[..., None], s, dx / 2, dy / 2)[..., 0]
                e = np.abs(g - ga2)[k2].mean()
                if best is None or e < best[0]:
                    best = (e, s, dx, dy)
    _, s0, dx0, dy0 = best
    for s in np.arange(s0 - 0.004, s0 + 0.0041, 0.002):
        for dx in range(dx0 - 2, dx0 + 3):
            for dy in range(dy0 - 2, dy0 + 3):
                g = warp(gd[..., None], s, dx, dy)[..., 0]
                e = np.abs(g - ga)[keep].mean()
                if e < best[0]:
                    best = (e, s, dx, dy)
    return best


def region(a, b, d, box, th=14, close=8, solid=False, exclude=None):
    """where the part is in A, B or the drawing, inside box (minus exclude): the strong A-to-B change always (the
    part's old and new place, so no sliver of it survives), plus where the drawing differs from A (noise removed),
    closed, filled, dilated."""
    x0, y0, x1, y1 = box
    m = np.zeros(a.shape[:2], bool)
    dab = nd.gaussian_filter(np.abs(a - b).mean(2), 2)[y0:y1, x0:x1]
    dad = nd.gaussian_filter(np.abs(a - d).mean(2), 2)[y0:y1, x0:x1]
    sub = nd.binary_opening(np.maximum(dab, dad) > th, iterations=2)
    lab, n = nd.label(sub)
    if n:
        sizes = nd.sum(sub, lab, range(1, n + 1))
        sub = np.isin(lab, [i + 1 for i, z in enumerate(sizes) if z > 400])
    sub |= dab > 30
    sub = nd.binary_closing(sub, iterations=close)
    sub = nd.binary_fill_holes(sub)
    if solid:   # whole figures move: fill every column from the top of the people to the bottom of the box
        top = np.where(sub.any(0), sub.argmax(0), sub.shape[0])
        rows = np.arange(sub.shape[0])[:, None]
        sub = rows >= nd.minimum_filter1d(top, 25)[None, :]
    sub = nd.binary_dilation(sub, iterations=6)
    m[y0:y1, x0:x1] = sub
    if exclude:
        ex0, ey0, ex1, ey1 = exclude
        m[ey0:ey1, ex0:ex1] = False
    return m


def grade(d, a, m):
    """match d's colour to a on a ring just outside m."""
    ring = nd.binary_dilation(m, iterations=14) & ~m
    out = d.copy()
    for c in range(3):
        ma, sa = a[..., c][ring].mean(), a[..., c][ring].std() + 1e-3
        md, sd = d[..., c][ring].mean(), d[..., c][ring].std() + 1e-3
        out[..., c] = (d[..., c] - md) * min(max(sa / sd, 0.9), 1.1) + ma
    return np.clip(out, 0, 255)


def feather(m, r=5):
    """soft alpha that is 1 inside m and falls to 0 over r px outside it (box edges clamp to 0)."""
    dist = nd.distance_transform_edt(~m)
    return np.clip(1 - dist / r, 0, 1)[..., None]


def build(name, mv, log):
    a, b = load(KEYS / f"{mv['a']}.png"), load(KEYS / f"{mv['b']}.png")
    swaps = []
    for n, (frame, parts) in enumerate(mv["frames"]):
        t = parts[0][1]
        # figure moves (solid mask over both people): the room outside blends A to B; part moves: key A only
        base = a * (1 - t) + b * t if len(mv.get("thr", ())) > 2 else a.copy()
        info = []
        masks = np.zeros(a.shape[:2], np.float32)
        for part in parts:
            pid, frac = part[0], part[1]
            box = part[2] if len(part) > 2 else mv["box"]
            exclude = part[3] if len(part) > 3 else mv.get("exclude")
            src = DRAW / f"{pid}.png"
            if not src.exists():
                info.append(dict(id=pid, missing=True))
                continue
            d = load(src)
            if d.shape != a.shape:
                d = np.asarray(Image.fromarray(d.astype(np.uint8)).resize(a.shape[1::-1], Image.LANCZOS), np.float32)
            x0, y0, x1, y1 = box
            keep = np.ones(a.shape[:2], bool)
            keep[max(0, y0 - 40):y1 + 40, max(0, x0 - 40):x1 + 40] = False
            e, s, dx, dy = register(d, a, keep)
            dr = warp(d, s, dx, dy)
            m = region(a, b, dr, box, *mv.get("thr", (14, 8)), exclude=exclude)
            dr = grade(dr, a, m)
            al = feather(m)
            masks = np.maximum(masks, al[..., 0])
            base = base * (1 - al) + dr * al
            ys, xs = np.where(m)
            info.append(dict(id=pid, t=round(frac, 3), scale=round(float(s), 4), shift=[int(dx), int(dy)],
                             fit_err=round(float(e), 2), region=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
                             if len(xs) else None, area_pct=round(100 * float(m.mean()), 2)))
        out = OUT / f"{name}-{n + 1}.png"
        Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(out)
        dbg = (np.clip(base, 0, 255) * (0.35 + 0.65 * masks[..., None])).astype(np.uint8)
        Image.fromarray(dbg).resize((470, 836)).save(OUT / f"{name}-{n + 1}-mask.jpg")
        swaps.append(dict(frame=frame, time=round(frame / FPS, 4), image=str(out.relative_to(HERE)), parts=info))
        print(name, n + 1, info)
    log[name] = dict(a=mv["a"], b=mv["b"], swaps=swaps, b_from=mv["b_from"], b_time=round(mv["b_from"] / FPS, 4),
                     note=mv["note"])


def main():
    OUT.mkdir(exist_ok=True)
    pick = sys.argv[1:] or list(MOVES)
    path = HERE / "moves.json"
    log = json.loads(path.read_text()) if path.exists() else {}
    log.pop("_", None)
    for name in pick:
        build(name, MOVES[name], log)
    log["_"] = ("24 fps scene frames. For each move: key a until the first swap, each in-between from its frame for "
                "2 frames (on twos), key b from b_from. Hard swaps, no dissolves.")
    path.write_text(json.dumps(log, indent=1))


if __name__ == "__main__":
    main()
