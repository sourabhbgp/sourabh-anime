#!/usr/bin/env python3
"""Reel 13 motion design overlays: rain on window glass (far fine rain, the Scene 1 streak layer, drops that bead and
slide), drops sliding down window bars, splashes on a sill, slow cloud light from the windows, dust motes in the window
light, ceiling fans turning, and a very small handheld drift for emotional closes.

Everything works in PLATE space (the HD drawing, 1440x2559) BEFORE the build's camera crop, so the overlays stay glued
to the room while the camera pushes. Nothing here moves or warps any part of the drawing: rain, drops, motes and light
are drawn over it; a fan's blades are cut out once, the ceiling under them is filled, and the same blades are redrawn
turning (a rigid layer on its own, the room never moves). Masks and fan layers are built once per shot from the shot's
first drawing (windows, fans and ceiling are pixel-identical in every drawing of a shot) and reused for every frame.
Every effect is a pure function of time, so dissolves and random frame access are safe.

How to call (see s1anim/build.py and s2anim/build.py):

    import motionfx as mfx
    FX = {
      "02": mfx.Shot(seed=2,
            glass=[(0.0, 0.03, 0.20, 0.50)],       # window boxes (fractions of the plate); mask keeps bright glass only
            glass_lum=95,                          # glass threshold (lower for darker glass)
            rain_alpha=0.55,                       # Scene 1's streak strength
            drops=1.0,                             # drops on the glass: density x size scale (0 = none)
            bars=[(x0, y0, x1, y1, width)],        # optional: drops sliding down window bars (fractions)
            sill=[(x, y), ...],                    # optional: polygon of a sill top that rain splashes on
            light=0.10,                            # cloud light strength near the windows (0 = none)
            light_side="left",                     # where the window light comes from when glass is out of frame
            motes=[(x0, y0, x1, y1)], n_motes=18,  # dust in the window light
            fans=[mfx.Fan(hub=(0.66, 0.105), reach=0.27)],
            drift=3.0),                            # handheld micro drift in OUTPUT pixels (0 = none)
    }
    im = FX[sid].apply(plate_image, t_shot, rain_t=reel_clock)   # PIL RGB in, PIL RGB out (same size)
    dx, dy = FX[sid].drift_at(t_shot)                            # add to the camera centre (output px)

Checks: `debug_masks(shot, plate)` draws what a shot's overlays touch (glass blue, window light yellow, fan fits red,
bars green, sill pink, mote boxes yellow). Fan(...) finds the axis from the rod, the blade plane where the blades leave
the housing, and the fan's circle from its two long side blades; check a new fan with a few `layer(t)` frames before
rendering (a very small or half-cut fan may not fit: leave it still). Window boxes must hold glass only where the glass
is blue-grey; skin, rust and walls drop out of the mask by colour.
Scene 3 (s3anim/build.py): copy the FX table pattern from s2anim/build.py, and call FX[sid].apply() in render() as
there (rain_t on the reel's rain clock if the scene continues the same rain).
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

FPS = 30


def smooth(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


# --------------------------------------------------------------------------------------------------------- noise


def smooth_noise(w, h, cell, seed):
    """Tileable smooth noise in [-1, 1], size (h, w), features about `cell` px."""
    rng = np.random.default_rng(seed)
    f = ndimage.gaussian_filter(rng.standard_normal((h, w)), cell, mode="wrap")
    f -= f.mean()
    return (f / (np.abs(f).max() + 1e-6)).astype(np.float32)


# --------------------------------------------------------------------------------------------------------- rain


def streak_tile(w, h, seed=13, density=2600, lmin=18, lmax=46, vmin=60, vmax=150, blur=0.6, slant=0.12):
    """Scene 1's rain streak layer (same seed and look): thin slanted lines, grey levels, slightly blurred."""
    import random
    rng = random.Random(seed)
    tile = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(tile)
    for _ in range(int(w * h / density)):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        ln = rng.uniform(lmin, lmax)
        d.line([(x, y), (x - ln * slant, y + ln)], fill=rng.randint(vmin, vmax), width=1)
    return np.asarray(tile.filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32) / 255.0


_TILES = {}


def tile(kind, w, h):
    key = (kind, w, h)
    if key not in _TILES:
        if kind == "mid":
            _TILES[key] = streak_tile(w, h)
        else:   # far rain beyond the glass: finer, shorter, softer, denser
            _TILES[key] = streak_tile(w, h, seed=29, density=1500, lmin=8, lmax=20, vmin=50, vmax=110, blur=0.9,
                                      slant=0.10)
    return _TILES[key]


# --------------------------------------------------------------------------------------------------------- fan


class Fan:
    """A ceiling fan in the plate. hub = (x, y) fractions of the motor housing centre (found exactly from the
    drawing near this guess); reach = blade tip distance as a fraction of the plate width (search radius).
    The blades are cut out (dark against the ceiling), the ceiling under them filled, and the blades redrawn turning
    in the fan's own plane (an ellipse fitted to the three blade tips), motion blurred over the shutter."""

    def __init__(self, hub, reach, rps=0.7, hub_r=None, dark=22, rod=True, phase=0.0, ccw=True, cut=(), blade_w=None, root=None, cut_hub=False):
        """cut: extra polygons (plate fractions) of drawn blade that the dark-blade mask misses (a light, wide,
        foreshortened blade pointing at the camera); they are cut out and filled like the other blades."""
        self.cut = [list(p) for p in cut]
        self.cut_hub = cut_hub          # the cut polygons also trim the hub mask (a fallback ellipse that hangs below the disc)
        self.root = root                # fraction of the blade length rebuilt from the solid blade (offset brackets)
        self.blade_w = blade_w          # closing window (plate px) for very wide, near blades; default 3% of width
        self.hub, self.reach, self.rps, self.hub_r0, self.dark = hub, reach, rps, hub_r, dark
        self.rod, self.phase, self.ccw = rod, phase, ccw
        self.ready = False

    def prepare(self, im):
        iw, ih = im.size
        R = int(self.reach * iw * 1.45)    # (fix 1: was 1.12, long blades were clipped at the box edge)
        cx, cy = self.hub[0] * iw, self.hub[1] * ih
        x0, y0 = int(max(cx - R, 0)), int(max(cy - R * 0.8, 0))
        x1, y1 = int(min(cx + R, iw)), int(min(cy + R * 0.8, ih))
        rgb = np.asarray(im.crop((x0, y0, x1, y1)), dtype=np.float32)
        lum = rgb @ np.array([0.299, 0.587, 0.114], np.float32)
        # ceiling without the thin dark blades: a grey closing removes dark strokes narrower than the window
        bw = self.blade_w or max(9, int(iw * 0.03))
        ceil = ndimage.grey_closing(lum, size=(bw, bw))
        ceil = ndimage.uniform_filter(ceil, 9)
        depth = ceil - lum
        h, w = lum.shape
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        lx, ly = cx - x0, cy - y0
        hr = (self.hub_r0 or 0.031) * iw                 # housing half-width
        # the axis: the rod and canopy above the housing are the darkest vertical line near the guess
        c0, c1 = int(max(lx - 0.06 * iw, 0)), int(min(lx + 0.06 * iw, w))
        r1 = int(max(ly - 0.025 * ih, 8))
        col = ndimage.uniform_filter1d(np.clip(depth[:r1, c0:c1], 0, None).mean(0), 5)
        lx = c0 + float(np.argmax(col))
        blade = depth > self.dark
        blade = ndimage.binary_opening(blade, iterations=1)
        # the blade plane: where the blades leave the housing, just outside it on both sides
        ring = blade & (np.abs(xx - lx) > hr * 1.1) & (np.abs(xx - lx) < hr * 1.9) & (np.abs(yy - ly) < 0.035 * ih)
        if ring.sum() > 20:
            ly = float(yy[ring].mean())
        self.c = (lx, ly)
        lab, n = ndimage.label(blade)
        if n == 0:
            raise ValueError("fan: no blades found")
        # keep components touching the housing (the blades); drop ceiling stains
        hubzone = np.hypot(xx - lx, (yy - ly) * 1.6) < hr * 1.6
        keep = np.unique(lab[hubzone & blade])
        keep = keep[keep > 0]
        blade = np.isin(lab, keep)
        hubmask = np.hypot((xx - lx) / hr, (yy - ly) / (hr * 0.75)) < 1.0
        hubmask |= (np.abs(xx - lx) < hr * 0.85) & (yy < ly) & (yy > ly - hr * 1.3)   # housing top
        if self.hub_r0 is None:
            # the drawn housing itself (fix 1): the ellipse guess was narrower than the motor body, so the ceiling fill
            # ate its sides and turning blades carried pieces of it. Brown/bronze against the blue-grey ceiling, the
            # thin blades and brackets opened away, the blob at the axis kept, holes filled.
            warm = (rgb[..., 0] - rgb[..., 2] > 6) | (depth > self.dark)
            rad = max(6, int(iw * 0.011))
            disk = np.hypot(*np.mgrid[-rad:rad + 1, -rad:rad + 1]) <= rad
            body = ndimage.binary_opening(warm, structure=disk)
            lab_b, nb = ndimage.label(body)
            ids = np.unique(lab_b[np.hypot(xx - lx, yy - ly) < hr * 0.5])
            ids = ids[ids > 0]
            if len(ids):
                hous = ndimage.binary_fill_holes(np.isin(lab_b, ids))
                r2 = int(rad * 1.8)                                   # drop narrow blade roots sticking out
                hous = ndimage.binary_opening(hous, structure=np.hypot(*np.mgrid[-r2:r2 + 1, -r2:r2 + 1]) <= r2) | \
                    (hous & (yy < ly - hr * 0.3) & (np.abs(xx - lx) < hr * 0.9))      # (the thin rod/bell top stays)
                # bounded to a hub-sized shape: below the blade plane the bowl (never a wide front blade), above it
                # the bell up to the rod
                hous &= np.where(yy > ly, np.hypot((xx - lx) / (hr * 1.5), (yy - ly) / (hr * 0.88)) < 1.0,
                                 (np.abs(xx - lx) < hr * 1.55) & (yy > ly - hr * 2.2))
                ell = np.hypot((xx - lx) / hr, (yy - ly) / (hr * 0.75)) < 1.0
                if (hous & (yy > ly)).sum() > 0.8 * (ell & (yy > ly)).sum():     # a plausible bowl, else keep the guess
                    hubmask = ndimage.binary_dilation(hous, iterations=2) | (hubmask & (yy < ly))
        rodmask = np.zeros_like(blade)
        if self.rod:
            rodmask = (np.abs(xx - lx) < hr * 0.55) & (yy < ly)
        static = hubmask | rodmask
        bl = blade & ~static
        # blade tips -> fan plane (affine of a circle)
        pts = np.argwhere(bl)
        d = np.hypot(pts[:, 1] - lx, pts[:, 0] - ly)
        ang = np.arctan2(pts[:, 0] - ly, pts[:, 1] - lx)
        far = d > np.percentile(d, 60)
        tips = []
        used = np.zeros(len(pts), bool)
        for _ in range(3):
            cand = np.where(far & ~used)[0]
            if not len(cand):
                break
            i = cand[np.argmax(d[cand])]
            tips.append((pts[i, 1] - lx, pts[i, 0] - ly))
            used |= np.abs(np.angle(np.exp(1j * (ang - ang[i])))) < 0.6
        if len(tips) < 3:
            raise ValueError("fan: could not find three blade tips")
        # the fan's circle: the two longest (side) blades define it exactly, the third sits at 120 degrees (the drawing
        # is not a perfect flat circle in perspective, so a fit through all three tips would stretch blades as they turn)
        tips.sort(key=lambda p: -math.hypot(p[0], p[1]))
        p1, p2, p3 = (np.array(q, np.float64) for q in tips)
        best = None
        for sg in (1, -1):
            U = np.array([[1.0, math.cos(sg * 2 * math.pi / 3)], [0.0, math.sin(sg * 2 * math.pi / 3)]])
            M = np.stack([p1, p2], 1) @ np.linalg.inv(U)
            pred = M @ np.array([math.cos(sg * 4 * math.pi / 3), math.sin(sg * 4 * math.pi / 3)])
            err = np.hypot(*(pred - p3))
            if best is None or err < best[0]:
                best = (err, sg, M)
        _, sg, self.M = best
        self.Mi = np.linalg.inv(self.M)
        self.units = [np.array([math.cos(sg * k * 2 * math.pi / 3), math.sin(sg * k * 2 * math.pi / 3)]) for k in range(3)]
        self.orig_tips = [p1, p2, p3]
        tips = [tuple(p1)]                                            # the strip: the longest, least foreshortened blade
        # blade layer (RGBA): soft alpha from darkness, only the blade components
        alpha = np.clip((depth - self.dark * 0.5) / (self.dark * 0.9), 0, 1) * ndimage.binary_dilation(bl, iterations=2)
        alpha *= ~static
        alpha = ndimage.gaussian_filter(alpha, 0.6)
        self.sprite = np.dstack([rgb, alpha[..., None] * 255]).astype(np.uint8)
        # each blade as a straight strip (length along its axis x width across), redrawn later along the turning axis
        # with its drawn width: rotating the flat picture would fatten a blade that points away (its thickness is not
        # in the fan plane)
        self.blades = []
        for tx, ty in tips:
            L = math.hypot(tx, ty)
            dx, dy = tx / L, ty / L
            nx, ny = -dy, dx
            ss = np.arange(0, L + 8, 1.0, dtype=np.float32)
            # measured width at 60% of the length
            vv = np.arange(-60, 61, 1.0, dtype=np.float32)
            px = lx + 0.6 * L * dx + vv * nx
            py = ly + 0.6 * L * dy + vv * ny
            prof = ndimage.map_coordinates(alpha, [py, px], order=1, cval=0)
            on = np.where(prof > 0.5)[0]
            bwid = float(on.max() - on.min() + 1) if len(on) else 20.0
            Wd = int(bwid * 1.6) + 6
            vv = np.arange(-Wd / 2, Wd / 2, 1.0, dtype=np.float32)
            S, V = np.meshgrid(ss, vv, indexing="xy")
            PX, PY = lx + S * dx + V * nx, ly + S * dy + V * ny
            chans = [ndimage.map_coordinates(rgb[..., k], [PY, PX], order=1, mode="nearest") for k in range(3)]
            al = ndimage.map_coordinates(alpha, [PY, PX], order=1, cval=0)
            # only this blade: keep the strip's alpha connected to its axis line (drop neighbours near the hub)
            al *= (np.abs(V) < bwid * 0.75)
            # the root: no gap between hub and blade at any angle (fix 1, Sourabh "a gap on the rotating fan"). Start
            # the blade where it is solid outside the housing and repeat that cross-section inward to the axis; the
            # hub (drawn on top) hides the inner part, so the blade always meets the housing and carries no piece of
            # housing or bracket round with it.
            sx = np.arange(0, L + 8, 1.0)
            inside = ndimage.map_coordinates(static.astype(np.float32), [ly + sx * dy, lx + sx * dx], order=0, cval=0)
            out_s = np.where(inside < 0.5)[0]
            s_hub = int(out_s[0]) if len(out_s) else 0
            colmax = al.max(axis=0)
            solid = np.where((np.arange(len(colmax)) > s_hub + 2) & (colmax > 0.6))[0]
            if len(solid):
                r0 = int(solid[0]) + 3
                if self.root:
                    r0 = max(r0, int(self.root * L))
                for ch in chans:
                    ch[:, :r0] = ch[:, r0:r0 + 1]
                al[:, :r0] = al[:, r0:r0 + 1]
            strip = np.dstack(chans + [al * 255]).astype(np.uint8)
            for u0 in self.units:
                self.blades.append(dict(img=Image.fromarray(strip, "RGBA"), L=L, Wd=Wd, u0=u0))
        # ceiling under the blades: normalized convolution fill + texture borrowed from the closing's neighbourhood
        hole = ndimage.binary_dilation(bl, iterations=4)
        # plus each drawn blade's whole footprint (light brass brackets are not dark enough for the blade mask)
        for q in self.orig_tips:
            L = float(np.hypot(*q))
            d = q / L
            along = (xx - lx) * d[0] + (yy - ly) * d[1]
            across = np.abs(-(xx - lx) * d[1] + (yy - ly) * d[0])
            hole |= (along > 0) & (along < L + 6) & (across < self.blades[0]["Wd"] * 0.42)
        if self.cut:
            cm = Image.new("L", (w, h), 0)
            dc = ImageDraw.Draw(cm)
            for poly in self.cut:
                dc.polygon([(px * iw - x0, py * ih - y0) for px, py in poly], fill=255)
            cutm = ndimage.binary_dilation(np.asarray(cm) > 0, iterations=3)
            hole |= cutm
            static &= ~(cutm if self.cut_hub else (cutm & ~hubmask))
        # brass bracket remnants next to the housing (warm, not blade-dark, not the housing): filled too (fix 1)
        warm2 = (rgb[..., 0] - rgb[..., 2] > 6) & (np.hypot(xx - lx, (yy - ly) * 1.3) < hr * 2.3) & (yy > ly - hr * 0.6)
        hole |= ndimage.binary_dilation(warm2 & ~ndimage.binary_dilation(static, iterations=1), iterations=2)
        hole &= ~static
        keepw = (~(hole | ndimage.binary_dilation(static, iterations=3))).astype(np.float32)   # fill from ceiling only
        # multi-scale normalized convolution: the finest scale that has enough ceiling around wins
        fill = np.zeros_like(rgb)
        got = np.zeros(keepw.shape, np.float32)
        for sig in (5, 10, 20, 40, 80):
            den = ndimage.gaussian_filter(keepw, sig)
            ok = np.clip(den / 0.15, 0, 1) * (1 - got)
            for ch in range(3):
                fill[..., ch] += ndimage.gaussian_filter(rgb[..., ch] * keepw, sig) / (den + 1e-6) * ok
            got += ok
        fill /= np.maximum(got, 1e-6)[..., None]
        # texture: the high-pass of the ceiling a little way off, so the fill is not a smooth smear
        hp = rgb - ndimage.gaussian_filter(rgb, (3, 3, 0))
        farw = (~ndimage.binary_dilation(blade | static, iterations=10)).astype(np.float32)
        sh = np.roll(hp, (int(bw * 1.5), int(bw * 2.0)), axis=(0, 1))
        shw = np.roll(farw, (int(bw * 1.5), int(bw * 2.0)), axis=(0, 1))
        fill += sh * shw[..., None] * 0.8
        hs = ndimage.gaussian_filter(hole.astype(np.float32), 1.5)[..., None]
        clean = rgb * (1 - hs) + fill * hs
        # the hub and rod sit on top again (static, as drawn)
        st = ndimage.gaussian_filter(static.astype(np.float32), 1.0)[..., None]
        self.static_rgba = np.dstack([rgb, st[..., 0:1] * 255]).astype(np.uint8)
        self.clean = Image.fromarray(np.clip(clean, 0, 255).astype(np.uint8))
        self.box = (x0, y0, x1, y1)
        # paste only where the fan lives (its swept disc, the filled hole, the hub), so nothing else in the box is touched
        q = np.stack([xx - lx, yy - ly]).reshape(2, -1)
        uc = (self.Mi @ q).reshape(2, h, w)
        sweep = np.hypot(uc[0], uc[1]) < 1.10
        region = ndimage.binary_dilation(sweep | hole | static, iterations=3)
        self.pmask = Image.fromarray((ndimage.gaussian_filter(region.astype(np.float32), 1.5) * 255).astype(np.uint8))
        self.ready = True

    def layer(self, t, shutter=0.5, samples=6):
        """The fan box at time t: clean ceiling + turning blades (motion blurred) + static hub and rod."""
        x0, y0, x1, y1 = self.box
        w, h = x1 - x0, y1 - y0
        lx, ly = self.c
        acc = np.zeros((h, w, 4), np.float32)
        step = 2 * math.pi * self.rps / FPS
        sgn = -1 if self.ccw else 1
        for k in range(samples):
            th = sgn * (2 * math.pi * self.rps * t + self.phase + step * shutter * k / max(samples - 1, 1))
            Rm = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
            lay = np.zeros((h, w, 4), np.float32)              # this shutter sample: blades over each other
            for bd in self.blades:
                a = self.M @ (Rm @ bd["u0"])                     # the blade axis in the picture now
                La = math.hypot(a[0], a[1]) + 1e-6
                n = np.array([-a[1], a[0]]) / La
                # strip (sx, sy) -> picture: c + sx * a / L + (sy - Wd/2) * n ; PIL wants picture -> strip
                B = np.array([[a[0] / bd["L"], n[0]], [a[1] / bd["L"], n[1]]])
                Bi = np.linalg.inv(B)
                off = -Bi @ np.array([lx, ly])
                coef = (Bi[0, 0], Bi[0, 1], off[0], Bi[1, 0], Bi[1, 1], off[1] + bd["Wd"] / 2)
                r = np.asarray(bd["img"].transform((w, h), Image.AFFINE, coef, resample=Image.BILINEAR), np.float32)
                ra = r[..., 3:4] / 255
                lay[..., :3] = lay[..., :3] * (1 - ra) + r[..., :3] * ra
                lay[..., 3:4] = lay[..., 3:4] + (1 - lay[..., 3:4]) * ra
            acc[..., :3] += lay[..., :3]                         # premultiplied colour
            acc[..., 3:4] += lay[..., 3:4]
        acc /= samples                                           # motion blur: the mean of the shutter samples
        acc_s = acc
        acc_s[..., :3] = acc_s[..., :3] / np.maximum(acc_s[..., 3:4], 1e-4)
        acc_s[..., 3:4] *= 255
        al = acc_s[..., 3:4] / 255
        base = np.asarray(self.clean, np.float32)
        out = base * (1 - al) + acc_s[..., :3] * al
        st = self.static_rgba.astype(np.float32)
        sa = st[..., 3:4] / 255
        out = out * (1 - sa) + st[..., :3] * sa
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# --------------------------------------------------------------------------------------------------------- shot


class Shot:
    def __init__(self, seed=1, glass=(), glass_lum=95, rain_alpha=0.55, far_alpha=0.35, drops=1.0, drop_size=1.0,
                 bars=(), sill=None, light=0.10, light_side="left", glass_light=0.16, motes=(), n_motes=0,
                 fans=(), drift=0.0, wind=(0.035, 0.012)):
        self.seed, self.glass, self.glass_lum = seed, list(glass), glass_lum
        self.rain_alpha, self.far_alpha, self.drops, self.drop_size = rain_alpha, far_alpha, drops, drop_size
        self.bars, self.sill = list(bars), sill
        self.light, self.light_side, self.glass_light = light, light_side, glass_light
        self.motes, self.n_motes, self.fans, self.drift = list(motes), n_motes, list(fans), drift
        self.wind = wind
        self.ready = False

    # ---------------------------------------------------------------- set up from the shot's first drawing
    def prepare(self, im):
        iw, ih = im.size
        self.size = (iw, ih)
        rng = np.random.default_rng(self.seed)
        for f in self.fans:
            f.prepare(im)
        lum = np.asarray(im.convert("L"), np.float32)
        box = np.zeros_like(lum)
        for x0, y0, x1, y1 in self.glass:
            box[int(y0 * ih):int(y1 * ih), int(x0 * iw):int(x1 * iw)] = 1
        rgbf = np.asarray(im, np.float32)
        blue = np.clip((rgbf[..., 2] - rgbf[..., 0] + 6) / 16, 0, 1)      # glass and rainy sky are blue-grey, skin and rust are not
        g = np.clip((lum - self.glass_lum) / 60, 0, 1) * box * blue
        g = ndimage.gaussian_filter(g, 2)
        self.gmask = g
        if g.max() > 0:
            ys, xs = np.where(g > 0.02)
            self.gbox = (max(xs.min() - 4, 0), max(ys.min() - 4, 0), min(xs.max() + 5, iw), min(ys.max() + 5, ih))
        else:
            self.gbox = None
        # window light map (low res): soft glow spreading from the glass, or from one side if no glass in frame
        lw, lh = 90, 160
        if self.gbox is not None:
            small = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((lw, lh), Image.BILINEAR), np.float32) / 255
            W = ndimage.gaussian_filter(small, 14, mode="nearest")
            W = W / (W.max() + 1e-6)
            W = np.clip(W * 1.4, 0, 1) ** 0.8
        else:
            xx = np.linspace(0, 1, lw)[None, :].repeat(lh, 0)
            yy = np.linspace(0, 1, lh)[:, None].repeat(lw, 1)
            W = {"left": 1 - xx, "right": xx, "top": 1 - yy, "topleft": 1 - 0.6 * xx - 0.4 * yy}[self.light_side]
            W = np.clip(W, 0, 1) * 0.8 + 0.2
        self.W = W.astype(np.float32)
        self.Gs = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((lw, lh), Image.BILINEAR), np.float32) / 255
        self.noise = smooth_noise(256, 256, 22, self.seed + 101)
        # drops on the glass
        self.beads, self.sliders = [], []
        if self.gbox is not None and self.drops > 0:
            gx0, gy0, gx1, gy1 = self.gbox
            area = float((g > 0.5).sum())
            pts = np.argwhere(g > 0.5)
            nb = int(area / 9000 * self.drops)
            ns = max(2, int(area / 60000 * self.drops))
            s = self.drop_size
            for i in range(nb):
                y, x = pts[rng.integers(len(pts))]
                self.beads.append(dict(x=float(x), y=float(y), r=float(rng.uniform(1.6, 3.6) * s),
                                       life=float(rng.uniform(3, 8)), off=float(rng.uniform(0, 8))))
            for i in range(ns):
                self.sliders.append(dict(period=float(rng.uniform(2.8, 5.5)), off=float(rng.uniform(0, 6)),
                                         seed=int(rng.integers(1 << 30))))
            self.gpts = pts
        # bars (drops sliding down the bars) and sill splashes
        self.barbeads = []
        for bi, (bx0, by0, bx1, by1, bw) in enumerate(self.bars):
            for k in range(3):
                self.barbeads.append(dict(bar=bi, period=float(rng.uniform(2.5, 4.5)), off=float(rng.uniform(0, 5)),
                                          seed=int(rng.integers(1 << 30))))
        if self.sill:
            poly = [(x * iw, y * ih) for x, y in self.sill]
            m = Image.new("L", (iw, ih), 0)
            ImageDraw.Draw(m).polygon(poly, fill=255)
            self.sillpts = np.argwhere(np.asarray(m) > 0)
        # motes
        self.mote = []
        for x0, y0, x1, y1 in self.motes:
            for i in range(self.n_motes):
                self.mote.append(dict(x=float(rng.uniform(x0, x1) * iw), y=float(rng.uniform(y0, y1) * ih),
                                      r=float(rng.uniform(1.3, 3.0)), a=float(rng.uniform(0.25, 0.55)),
                                      vx=float(rng.uniform(-5, 9)), vy=float(rng.uniform(-3, 4)),
                                      ph=float(rng.uniform(0, 6.28)), f=float(rng.uniform(0.08, 0.25)),
                                      box=(x0 * iw, y0 * ih, x1 * iw, y1 * ih)))
        self.ready = True

    # ---------------------------------------------------------------- per frame
    def apply(self, im, t, rain_t=None):
        if not self.ready:
            self.prepare(im)
        rain_t = t if rain_t is None else rain_t
        im = im.copy()
        for f in self.fans:
            im.paste(f.layer(t), f.box[:2], f.pmask)
        arr = np.asarray(im, np.float32).copy()
        if self.gbox is not None:
            self._rain(arr, t, rain_t)
        if self.bars:
            self._bars(arr, t)
        if self.sill:
            self._splashes(arr, t)
        if self.light > 0 or self.glass_light > 0:
            self._light(arr, t)
        if self.mote:
            self._motes(arr, t)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    def _rain(self, arr, t, rain_t):
        iw, ih = self.size
        x0, y0, x1, y1 = self.gbox
        g = self.gmask[y0:y1, x0:x1]
        sub = arr[y0:y1, x0:x1]
        col = np.array([225, 232, 240], np.float32)
        # far rain (beyond, slower, finer) then Scene 1's mid streaks (same clock and speed as before)
        for kind, speed, k in (("far", 520, self.far_alpha), ("mid", 900, self.rain_alpha)):
            T = tile(kind, iw, ih)
            off = int(rain_t * speed) % ih
            s = np.roll(T, off, axis=0)[y0:y1, x0:x1]
            a = (s * g * k)[..., None]
            sub[:] = sub * (1 - a) + col * a
        # drops on the glass
        if not (self.beads or self.sliders):
            return
        dark = np.zeros(g.shape, np.float32)
        hi = np.zeros(g.shape, np.float32)
        trail = np.zeros(g.shape, np.float32)
        for b in self.beads:
            u = ((t + b["off"]) % b["life"]) / b["life"]
            a = smooth(u / 0.04) * smooth((1 - u) / 0.08)
            if a > 0.01:
                self._stamp(dark, hi, b["x"] - x0, b["y"] - y0, b["r"], b["r"], a)
        s = self.drop_size
        for sl in self.sliders:
            ph = (t + sl["off"]) / sl["period"]
            cyc = math.floor(ph)
            u = (ph - cyc) * sl["period"]
            r = np.random.default_rng(sl["seed"] + cyc * 7919)
            yx = self.gpts[r.integers(len(self.gpts))]
            px, py = float(yx[1]), float(yx[0])
            rad = r.uniform(2.6, 4.6) * s
            v = r.uniform(55, 140) * s
            wob, wph = r.uniform(1.5, 3.5), r.uniform(0, 6.28)
            hold = r.uniform(0.2, 0.9)                     # it sits a moment before it runs
            fade = smooth(u / 0.1) * smooth((sl["period"] - u) / 0.35)
            if u < hold:
                self._stamp(dark, hi, px - x0, py - y0, rad, rad, fade)
                continue
            uu = u - hold
            dy = v * (uu + 0.55 / wob * math.sin(wob * uu + wph) - 0.55 / wob * math.sin(wph))
            dx = 1.8 * s * math.sin(0.9 * uu + wph)
            # trail from the start to the drop
            n = max(2, int(dy / 3))
            for j in range(n):
                f = j / n
                tx, ty = px + dx * f - x0, py + dy * f - y0
                ix, iy = int(tx), int(ty)
                if 0 <= iy < trail.shape[0] and 0 <= ix < trail.shape[1]:
                    trail[iy, max(ix - 1, 0):ix + 2] = np.maximum(trail[iy, max(ix - 1, 0):ix + 2], fade * (0.35 + 0.65 * f))
            self._stamp(dark, hi, px + dx - x0, py + dy - y0, rad * 0.9, rad * 1.35, fade)
        trail = ndimage.gaussian_filter(trail, 0.8)
        dark *= g
        hi *= g
        trail *= g
        sub *= (1 - 0.22 * dark - 0.10 * trail)[..., None]
        sub += (np.array([235, 240, 245], np.float32) - sub) * (0.75 * hi + 0.12 * trail)[..., None]

    @staticmethod
    def _stamp(dark, hi, x, y, rx, ry, a):
        h, w = dark.shape
        R = int(max(rx, ry) * 2 + 3)
        xi0, yi0 = int(x) - R, int(y) - R
        xi1, yi1 = xi0 + 2 * R + 1, yi0 + 2 * R + 1
        if xi1 <= 0 or yi1 <= 0 or xi0 >= w or yi0 >= h:
            return
        yy, xx = np.mgrid[yi0:yi1, xi0:xi1].astype(np.float32)
        dd = np.hypot((xx - x) / rx, (yy - y) / ry)
        body = np.clip((1.0 - dd) * max(rx, 1.5), 0, 1)
        rim = body * np.clip(dd * 1.3, 0, 1)
        h1 = np.exp(-(((xx - x + 0.3 * rx) ** 2) / (0.12 * rx * rx + 0.3) + ((yy - y + 0.35 * ry) ** 2) / (0.12 * ry * ry + 0.3)))
        h2 = 0.35 * np.exp(-(((xx - x - 0.1 * rx) ** 2) / (0.1 * rx * rx + 0.3) + ((yy - y - 0.5 * ry) ** 2) / (0.06 * ry * ry + 0.3)))
        cx0, cy0 = max(xi0, 0), max(yi0, 0)
        cx1, cy1 = min(xi1, w), min(yi1, h)
        sl = (slice(cy0 - yi0, cy1 - yi0), slice(cx0 - xi0, cx1 - xi0))
        dark[cy0:cy1, cx0:cx1] = np.maximum(dark[cy0:cy1, cx0:cx1], (0.5 * body + 0.6 * rim)[sl] * a)
        hi[cy0:cy1, cx0:cx1] = np.maximum(hi[cy0:cy1, cx0:cx1], ((h1 + h2) * body)[sl] * a)

    def _bars(self, arr, t):
        iw, ih = self.size
        dark = np.zeros((ih, iw), np.float32)
        hi = np.zeros((ih, iw), np.float32)
        trail = np.zeros((ih, iw), np.float32)
        s = self.drop_size
        for bb in self.barbeads:
            bx0, by0, bx1, by1, bw = self.bars[bb["bar"]]
            ph = (t + bb["off"]) / bb["period"]
            cyc = math.floor(ph)
            u = (ph - cyc) * bb["period"]
            r = np.random.default_rng(bb["seed"] + cyc * 104729)
            f0 = r.uniform(0.0, 0.7)
            side = r.uniform(-0.25, 0.25)
            v = r.uniform(0.05, 0.12)                       # fraction of the bar length per second
            wob, wph = r.uniform(2, 4), r.uniform(0, 6.28)
            fade = smooth(u / 0.15) * smooth((bb["period"] - u) / 0.4)
            f = f0 + v * (u + 0.6 / wob * math.sin(wob * u + wph) - 0.6 / wob * math.sin(wph))
            if f > 1:
                continue
            X = (bx0 + (bx1 - bx0) * f + bw * side) * iw
            Y = (by0 + (by1 - by0) * f) * ih
            Xs, Ys = (bx0 + (bx1 - bx0) * f0 + bw * side) * iw, (by0 + (by1 - by0) * f0) * ih
            rad = r.uniform(3.0, 5.0) * s
            n = max(2, int((Y - Ys) / 3))
            for j in range(n):
                q = j / n
                ix, iy = int(Xs + (X - Xs) * q), int(Ys + (Y - Ys) * q)
                if 0 <= iy < ih and 0 <= ix < iw:
                    trail[iy, max(ix - 1, 0):ix + 2] = np.maximum(trail[iy, max(ix - 1, 0):ix + 2], fade * (0.3 + 0.7 * q))
            self._stamp(dark, hi, X, Y, rad * 0.85, rad * 1.25, fade)
        if not hi.any():
            return
        y0, y1 = int(min(b[1] for b in self.bars) * ih) - 20, int(max(b[3] for b in self.bars) * ih) + 20
        y0, y1 = max(y0, 0), min(y1, ih)
        sub = arr[y0:y1]
        tr = ndimage.gaussian_filter(trail[y0:y1], 1.0)
        sub *= (1 - 0.30 * dark[y0:y1] - 0.12 * tr)[..., None]
        sub += (np.array([225, 232, 240], np.float32) - sub) * (0.85 * hi[y0:y1] + 0.06 * tr)[..., None]

    def _splashes(self, arr, t):
        """Rain landing on the sill: a tiny ring and a few flecks, each about 0.2 s, about 9 a second."""
        rate, life = 9.0, 0.26
        k0 = int(math.floor((t - life) * rate))
        k1 = int(math.floor(t * rate))
        ih, iw = arr.shape[:2]
        lay = np.zeros((ih, iw), np.float32)
        s = self.drop_size
        for k in range(k0, k1 + 1):
            r = np.random.default_rng(self.seed * 1000003 + k * 7)
            tk = k / rate + r.uniform(0, 1 / rate)
            u = (t - tk) / life
            if not (0 <= u < 1):
                continue
            yx = self.sillpts[r.integers(len(self.sillpts))]
            x, y = float(yx[1]), float(yx[0])
            a = (1 - u) ** 1.5 * r.uniform(0.6, 1.0)
            rx = (3 + 13 * u) * s
            ry = rx * 0.32
            # ring
            R = int(rx + 3)
            yy, xx = np.mgrid[int(y) - R:int(y) + R + 1, int(x) - R:int(x) + R + 1].astype(np.float32)
            dd = np.hypot((xx - x) / rx, (yy - y) / max(ry, 0.8))
            ring = np.exp(-((dd - 1) ** 2) / 0.08) * a
            ya, xa = int(y) - R, int(x) - R
            if ya >= 0 and xa >= 0 and ya + 2 * R + 1 <= ih and xa + 2 * R + 1 <= iw:
                lay[ya:ya + 2 * R + 1, xa:xa + 2 * R + 1] = np.maximum(lay[ya:ya + 2 * R + 1, xa:xa + 2 * R + 1], ring)
            # flecks thrown up and falling
            for j in range(4):
                vx = r.uniform(-16, 16) * s
                vy = r.uniform(18, 34) * s
                fx = x + vx * u * life * 4
                fy = y - (vy * u - 0.5 * 60 * s * u * u) * life * 4
                ix, iy = int(fx), int(fy)
                if 1 <= iy < ih - 2 and 1 <= ix < iw - 2:
                    lay[iy:iy + 2, ix:ix + 2] = np.maximum(lay[iy:iy + 2, ix:ix + 2], a * 0.9)
        if lay.any():
            lay = ndimage.gaussian_filter(lay, 0.7)
            arr += (np.array([230, 236, 242], np.float32) - arr) * (lay * 0.7)[..., None]

    def _light(self, arr, t):
        ih, iw = arr.shape[:2]
        lw, lh = self.W.shape[1], self.W.shape[0]
        n = self.noise
        ox = (t * self.wind[0] * 256) % 256
        oy = (t * self.wind[1] * 256) % 256
        # sample the tileable noise on the low-res light grid (cloud shadows drifting with the wind)
        k = 256 / lw * 0.55                      # same scale on both axes (the light grid cells are square)
        xs = (np.arange(lw) * k + ox) % 256
        ys = (np.arange(lh) * k + oy) % 256
        N = ndimage.map_coordinates(n, np.meshgrid(ys, xs, indexing="ij"), order=1, mode="wrap")
        gain = 1 + self.light * self.W * N + self.glass_light * self.Gs * N
        G = np.asarray(Image.fromarray(gain.astype(np.float32), "F").resize((iw, ih), Image.BILINEAR), np.float32)
        arr *= G[..., None]

    def _motes(self, arr, t):
        ih, iw = arr.shape[:2]
        for m in self.mote:
            bx0, by0, bx1, by1 = m["box"]
            x = m["x"] + m["vx"] * t + 6 * math.sin(m["f"] * 6.28 * t + m["ph"])
            y = m["y"] + m["vy"] * t + 4 * math.sin(m["f"] * 4.1 * t + m["ph"] * 1.7)
            x = bx0 + (x - bx0) % (bx1 - bx0)
            y = by0 + (y - by0) % (by1 - by0)
            # fade near the wrap edges so motes never pop
            ex = min(x - bx0, bx1 - x) / 40
            ey = min(y - by0, by1 - y) / 40
            Wv = self.W[min(int(y / ih * self.W.shape[0]), self.W.shape[0] - 1), min(int(x / iw * self.W.shape[1]), self.W.shape[1] - 1)]
            a = m["a"] * smooth(min(ex, ey)) * (0.55 + 0.45 * math.sin(m["f"] * 9 * t + m["ph"])) * float(Wv)
            if a < 0.01:
                continue
            r = m["r"]
            R = int(r * 3 + 2)
            xi, yi = int(x), int(y)
            if not (R <= xi < iw - R - 1 and R <= yi < ih - R - 1):
                continue
            yy, xx = np.mgrid[yi - R:yi + R + 1, xi - R:xi + R + 1].astype(np.float32)
            dot = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * a
            sub = arr[yi - R:yi + R + 1, xi - R:xi + R + 1]
            sub += (np.array([236, 230, 214], np.float32) - sub) * dot[..., None]

    def drift_at(self, t):
        """Handheld-like micro drift (output px): three slow sines, never a shake."""
        if not self.drift:
            return 0.0, 0.0
        a = self.drift
        s = self.seed
        dx = a * (0.55 * math.sin(0.83 * t + s) + 0.30 * math.sin(1.37 * t + 2.1 * s) + 0.15 * math.sin(2.21 * t + 0.7 * s))
        dy = a * (0.50 * math.sin(0.71 * t + 1.3 * s) + 0.32 * math.sin(1.19 * t + 0.4 * s) + 0.18 * math.sin(1.93 * t + 2.9 * s))
        return dx, dy


def debug_masks(shot, im):
    """A picture of what the shot's overlays touch: glass (blue), light map (yellow), fans (red boxes)."""
    if not shot.ready:
        shot.prepare(im)
    iw, ih = im.size
    a = np.asarray(im, np.float32) * 0.55
    a[..., 2] += shot.gmask * 120
    W = np.asarray(Image.fromarray(shot.W).resize((iw, ih), Image.BILINEAR), np.float32)
    a[..., 0] += W * 50
    a[..., 1] += W * 50
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    for f in shot.fans:
        d.rectangle(f.box, outline=(255, 0, 0), width=4)
        cx, cy = f.box[0] + f.c[0], f.box[1] + f.c[1]
        for k in range(3):
            ang = 2 * math.pi * k / 3
            p = f.M @ np.array([math.cos(ang), math.sin(ang)])
            d.line([(cx, cy), (cx + p[0], cy + p[1])], fill=(255, 60, 60), width=3)
    for b in shot.bars:
        d.line([(b[0] * iw, b[1] * ih), (b[2] * iw, b[3] * ih)], fill=(0, 255, 0), width=3)
    if shot.sill:
        d.polygon([(x * iw, y * ih) for x, y in shot.sill], outline=(255, 0, 255))
    for x0, y0, x1, y1 in shot.motes:
        d.rectangle((x0 * iw, y0 * ih, x1 * iw, y1 * ih), outline=(255, 255, 0), width=2)
    return out
