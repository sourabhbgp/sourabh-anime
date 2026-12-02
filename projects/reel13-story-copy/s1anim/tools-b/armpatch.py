"""Arm-only patches (fix round 1): paste ONLY the moving arm/hand/piece of each edit, and fill the plate's old arm
spot from ONE shared fill so the shirt, tin and food under it never change between drawings.

arm_set(plate, edits{name: path}, zone, sleeve_box, piece_boxes{name: [box]}, out_dir, fill_order, plate_piece)
  skin mask = orange skin colour (R-B > 60, B > 55) dilated 4 px (takes the outline), plus the sleeve where it
  differs from the plate, plus the held piece box; all inside zone. Each edit is registered globally (comp) then
  locally (integer shift on a ring around the zone)."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import comp


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def box_mask(shape, boxes):
    return comp.zone_mask(shape, boxes)


def skin(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r - b > 60) & (b > 55) & (r > 120) & (r - g > 25)


def register(P, path, Z):
    Ei = Image.open(path).convert("RGB")
    H, W = P.shape[:2]
    if Ei.size != (W, H):
        Ei = Ei.resize((W, H), Image.LANCZOS)
    err, s, dx, dy = comp.register(P, np.asarray(Ei, np.float32), Z)
    E = np.asarray(comp.warp(Ei, s, dx, dy, (W, H)), np.float32)
    # local refine: integer shift on a ring around the zone
    ring = ndi.binary_dilation(Z, iterations=40) & ~ndi.binary_dilation(Z, iterations=6)
    best = (1e9, 0, 0)
    ys, xs = np.nonzero(ring)
    y0, y1, x0, x1 = ys.min() + 8, ys.max() - 8, xs.min() + 8, xs.max() - 8
    Pg, Eg, rg = comp.gray(P)[y0:y1, x0:x1], comp.gray(E), ring[y0:y1, x0:x1]
    for ddx in range(-8, 9):
        for ddy in range(-8, 9):
            e = float(np.mean(np.abs(Eg[y0 - ddy:y1 - ddy, x0 - ddx:x1 - ddx] - Pg)[rg]))
            if e < best[0]:
                best = (e, ddx, ddy)
    E = np.roll(np.roll(E, best[2], 0), best[1], 1)
    # colour match on the ring
    for c in range(3):
        x, y = E[..., c][ring], P[..., c][ring]
        g = float(np.clip(np.std(y) / (np.std(x) + 1e-6), 0.9, 1.1))
        E[..., c] = (E[..., c] - x.mean()) * g + y.mean()
    print(f"  {path.split('/')[-1]}: s {s:.3f} d ({dx:+.1f},{dy:+.1f}) local ({best[1]:+d},{best[2]:+d}) ring err {best[0]:.1f}")
    return np.clip(E, 0, 255)


def armmask(A, P, Z, sleeve_box, pieces, thr=24, ref=None):
    m = skin(A) & Z
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes >= 150)[0])
    if ref is not None and pieces:      # the held piece: pixels in its box that differ from the hand-free picture
        pc = box_mask(A.shape, pieces) & (ndi.gaussian_filter(np.abs(A - ref).max(2), 1.0) > 30)
        pc = ndi.binary_fill_holes(ndi.binary_closing(pc, iterations=3))
        m = m | (pc & Z)
    else:
        m = m | (box_mask(A.shape, pieces) & Z)
    if sleeve_box:
        sl = box_mask(A.shape, [sleeve_box]) & (np.abs(A - P).max(2) > thr)
        sl = ndi.binary_fill_holes(ndi.binary_closing(sl, iterations=8)) & box_mask(A.shape, [sleeve_box])
        lab, n = ndi.label(sl | ndi.binary_dilation(m, iterations=3))
        keep = set(np.unique(lab[m])) - {0}
        m = m | (np.isin(lab, list(keep)) & sl)
    m = ndi.binary_dilation(m, iterations=4)
    m = ndi.binary_closing(m, iterations=4)
    m = ndi.binary_fill_holes(m)
    return m & Z


def save(E, m, out, feather=2.5):
    a = ndi.gaussian_filter(m.astype(np.float32), feather)
    a = np.where(m, np.maximum(a, 0.5), a)        # never thinner than the matte
    a = ndi.gaussian_filter(a, 1.0)
    rgba = np.dstack([E, np.clip(a, 0, 1) * 255]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out)


def arm_set(plate, edits, zone, sleeve_box, pieces, plate_piece, out_dir, fill_order, split_y=None, rgrow=5,
            ref=None, arms_only=False):
    P = load(plate)
    Z = comp.zone_mask(P.shape, zone)
    E = {k: register(P, v, Z) for k, v in edits.items()}
    Rf = register(P, ref, Z) if ref else None
    N = {k: armmask(E[k], P, Z, sleeve_box, pieces.get(k, []), ref=Rf) for k in E}
    if arms_only:
        for k in E:
            save(E[k], N[k], f"{out_dir}/{k}.png")
            print(f"  {k}: arm px {int(N[k].sum())}")
        return
    R = armmask(P, P, Z, sleeve_box, plate_piece) & ~box_mask(P.shape, [sleeve_box])
    R = ndi.binary_dilation(R, iterations=rgrow) & Z
    # shared fill of the old arm spot: from the first edit (fill_order) whose own arm is not there
    F = np.zeros_like(P)
    have = np.zeros(P.shape[:2], bool)
    parts = [R] if split_y is None else [R & (np.arange(R.shape[0])[:, None] < split_y),
                                          R & (np.arange(R.shape[0])[:, None] >= split_y)]
    for Rp in parts:
        for k in fill_order:
            take = Rp & ~N[k] & ~have
            if not take.any():
                continue
            # local alignment of this source to the plate right around the hole part (tin rim, food, shirt)
            ring = ndi.binary_dilation(take, iterations=16) & ~ndi.binary_dilation(R, iterations=2) & ~N[k]
            if split_y is not None:
                lo = Rp is parts[1]
                yy = np.arange(R.shape[0])[:, None]
                ring &= (yy >= split_y - 6) if lo else (yy < split_y + 6)
            ys, xs = np.nonzero(ndi.binary_dilation(take, iterations=40))
            y0, y1, x0, x1 = max(ys.min(), 24), min(ys.max() + 1, R.shape[0] - 24), max(xs.min(), 24), min(xs.max() + 1, R.shape[1] - 24)
            Pg, Eg, rg = comp.gray(P)[y0:y1, x0:x1], comp.gray(E[k]), ring[y0:y1, x0:x1]
            best = (1e9, 0, 0)
            for dy in range(-20, 21):
                for dx in range(-20, 21):
                    e = float(np.mean(np.abs(Eg[y0 - dy:y1 - dy, x0 - dx:x1 - dx] - Pg)[rg]))
                    if e < best[0]:
                        best = (e, dx, dy)
            Ek = np.roll(np.roll(E[k], best[2], 0), best[1], 1)
            print(f"  fill from {k}: local ({best[1]:+d},{best[2]:+d}) err {best[0]:.1f} px {int(take.sum())}")
            F[take] = Ek[take]
            have |= take
    fillm = have
    save(F, fillm, f"{out_dir}/fill.png")
    for k in E:
        save(E[k], N[k], f"{out_dir}/{k}.png")
        print(f"  {k}: arm px {int(N[k].sum())}")
    print(f"  fill px {int(fillm.sum())} of old-arm {int(R.sum())}")
