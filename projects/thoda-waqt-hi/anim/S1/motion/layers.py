"""Thoda Waqt S1 motion layers: ONE weather system on ONE scene clock (rain, light wind, drips, hair and cloth).

Everything here is a pure function of the scene time t (seconds from the scene start), so the rain never restarts at
a join and every shot that uses a layer sees the same weather at the same instant.

- wind: light breeze blowing toward picture LEFT (WIND = -1; Sourabh 2026-11-16, matching S1-01's drawn hair and
  skirt; the pilot ran toward the right, WIND = +1), slow eased gusts: gust(t) in 0..1.
- leaves: foliage as cut-out layers (Leaves): edge leaves and small clusters sway downwind and flutter, the inner mass
  stays pinned, the background behind is filled from the picture's own pixels, held drawings like the hair.
- rain: 3 depth layers (far fine, mid, near big soft), screen space, slanted left to right by the gust, streak length
  = speed x a 200 degree shutter (the motion blur). Tint and brightness from the shot's own light (warm near the porch
  lamp, cool blue elsewhere). Occluded by the shot's mattes per layer; kept off faces.
- rings: rain rings + tiny splashes on the wet ground, ellipses sized and squashed per shot (perspective), never on
  dry ground; drawn in plate space so the camera move carries them.
- drips: drops form at a point (umbrella rim, hair tip, chin), swell, let go and fall under gravity with a motion
  blurred streak; drawn in plate space.
- warp: hair and cloth as a cut-out layer over a filled plate, roots pinned, a slow wave travelling downwind, held
  drawings (one drawing per HOLD frames), downwind only (hair-wind skill).
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

FPS = 24
HOLD = 3                  # frames per hair/cloth drawing (hair-wind: held drawings, not smooth warps)
SHUTTER = 200 / 360       # rain streak length = speed * SHUTTER / FPS
WIND = -1                 # downwind screen direction: -1 = toward picture LEFT (v1), +1 = right (the pilot)
GUST_FLOOR = 0.40         # v1 steady floor (None = the pilot's gust)
TEMPO = 1.0               # wind flutter speed multiplier (v2: 1.3, about the 'steady' row of the hair-wind table)
SLANT = (0.07, 0.06)      # rain dx/dy: base + gust share (v2 slants a bit more)
RFPS = 24                 # render rate (the rain streak length follows it; timing is always in seconds)


# ---------------------------------------------------------------- helpers
def hash01(*k):
    """Deterministic 0..1 from integers (same value every run)."""
    h = 2166136261
    for v in k:
        h = ((h ^ (int(v) & 0xFFFFFFFF)) * 16777619) & 0xFFFFFFFF
        h ^= h >> 13
        h = (h * 1274126177) & 0xFFFFFFFF
    return (h & 0xFFFFFF) / float(0x1000000)


def smoothstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def poly_mask(size, polys, feather=0.0):
    """Float mask 0..1 of the union of polygons (plate px), optional gaussian feather."""
    im = Image.new("L", size, 0)
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([tuple(map(float, q)) for q in p], fill=255)
    m = np.asarray(im, np.float32) / 255.0
    if feather > 0:
        m = nd.gaussian_filter(m, feather)
    return m


def ellipse_mask(size, cx, cy, rx, ry, feather):
    yy, xx = np.mgrid[0:size[1], 0:size[0]].astype(np.float32)
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    return smoothstep((1.0 - r) * max(rx, ry) / max(feather, 1e-3) + 0.5)


# ---------------------------------------------------------------- the wind clock
def gust(t):
    """Light breeze strength 0..1: slow eased swells (periods 3.7 to 11.9 s), never a storm. v1: a steady floor of
    0.40 (Sourabh: "nothing is moving"; a light steady wind never drops to calm), the swells ride on top."""
    g = (0.55 + 0.22 * math.sin(2 * math.pi * t / 7.3 + 0.4) + 0.14 * math.sin(2 * math.pi * t / 3.7 + 1.9)
         + 0.09 * math.sin(2 * math.pi * t / 11.9 + 4.0))
    g = min(1.0, max(0.12, g))
    return g if GUST_FLOOR is None else GUST_FLOOR + (1 - GUST_FLOOR) * g


def hair_gust(t):
    """The hair answers the air 0.15 s late (hair-wind skill), smoothed over the last 0.4 s (damped)."""
    return sum(gust(t - 0.15 - k * 0.1) * w for k, w in enumerate((0.4, 0.3, 0.2, 0.1)))


def held_time(t):
    """Hair and cloth are held drawings: the pose clock steps every HOLD frames."""
    n = math.floor(t * FPS + 1e-6)
    return (n - n % HOLD) / FPS


def slant(t):
    """Rain dx/dy: slants downwind, a little more in a swell."""
    return WIND * (SLANT[0] + SLANT[1] * gust(t))


# ---------------------------------------------------------------- rain (screen space)
RAIN_LAYERS = {
    # n: particles alive at once; v: screen px/s at 1080 wide; w: line width; a: peak alpha; blur: px; life: s
    "far": dict(n=420, v=1500, w=1, a=0.21, blur=0.6, life=0.32, seed=11),
    "mid": dict(n=150, v=2500, w=2, a=0.26, blur=0.9, life=0.30, seed=23),
    "near": dict(n=16, v=4200, w=4, a=0.15, blur=3.2, life=0.26, seed=37),
}


def rain_alpha(t, W, H, layer, geo=None):
    """Grayscale streak image (float 0..1, H x W) of one rain layer at time t.
    geo: None = falling down the frame, slanted by the wind; or ("vp", x, y, k) = falling away from a top-down camera:
    streaks run toward the vanishing point (x, y) in screen px, k scales the screen speed (foreshortening)."""
    p = RAIN_LAYERS[layer]
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    life = p["life"]
    s = slant(t)
    for i in range(p["n"]):
        off = hash01(p["seed"], i, 999) * life
        c = math.floor((t + off) / life)
        a = (t + off) - c * life                       # age in this life
        sx = (hash01(p["seed"], i, c, 1) * 1.3 - 0.15) * W
        sy = (hash01(p["seed"], i, c, 2) * 1.25 - 0.25) * H
        v = p["v"] * (0.8 + 0.4 * hash01(p["seed"], i, c, 3)) * W / 1080
        if geo is None:
            ux, uy = s, 1.0
        else:
            _, vx, vy, k = geo
            ux, uy = vx - sx, vy - sy
            v *= k
        n = math.hypot(ux, uy)
        ux, uy = ux / n, uy / n
        x, y = sx + ux * v * a, sy + uy * v * a
        L = v * SHUTTER / RFPS
        fade = min(1.0, a / 0.05, (life - a) / 0.05) * p.get("gain", 1.0)
        if fade <= 0:
            continue
        val = int(255 * p["a"] * fade * (0.6 + 0.4 * hash01(p["seed"], i, c, 4)))
        d.line([(x - ux * L, y - uy * L), (x, y)], fill=val, width=p["w"])
    if p["blur"] > 0:
        im = im.filter(ImageFilter.GaussianBlur(p["blur"]))
    return np.asarray(im, np.float32) / 255.0


# ---------------------------------------------------------------- light from the plate itself
def light_map(plate_rgb):
    """(H, W, 3) float: the colour of the light at each point (blurred plate, normalised), used to tint rain, rings
    and drips: warm near the porch lamp, cool blue in the lane."""
    a = plate_rgb.astype(np.float32) / 255.0
    b = np.stack([nd.gaussian_filter(a[..., k], 28) for k in range(3)], -1)
    lum = b.max(-1, keepdims=True)
    tint = b / np.maximum(lum, 1e-3)
    cool = np.array([0.55, 0.70, 1.0], np.float32)
    tint = 0.55 * tint + 0.45 * cool            # rain is never pure orange: water catches the blue sky too
    tint /= tint.max(-1, keepdims=True)
    inten = np.clip(lum / 0.55, 0, 1) ** 0.8
    return tint * (0.45 + 0.9 * inten)


# ---------------------------------------------------------------- ground rings and splashes (plate space)
class Ground:
    """Rain rings on one wet surface. mask: float 0..1 (plate px), where rings may land. size(y): ring radius (plate
    px) at full size; aspect(y): ry / rx. rate: rings per second. Extra emitters (ripples near a body, a splash at a
    beat) via add_burst."""

    def __init__(self, mask, size, aspect, rate, seed, lifes=(0.42, 0.62), alpha=0.55, splash_min=20):
        self.mask, self.size, self.aspect, self.rate, self.seed = mask, size, aspect, rate, seed
        self.lifes, self.alpha, self.splash_min = lifes, alpha, splash_min
        ys, xs = np.nonzero(mask > 0.5)
        self.pts = np.stack([xs, ys], 1)
        self.bursts = []
        self.slots = max(1, int(round(rate * 0.55)))

    def add_burst(self, t0, x, y, rx, life, rings=2, alpha=0.7):
        self.bursts.append((t0, x, y, rx, life, rings, alpha))

    def events(self, t):
        """Rings alive at t: (x, y, rx, aspect, age/life, alpha, rings, splash?)."""
        out = []
        period = self.slots / self.rate
        for i in range(self.slots):
            off = hash01(self.seed, i, 7) * period
            c0 = math.floor((t + off) / period)
            for c in (c0, c0 - 1):                     # the ring born last cycle may still be alive
                born = c * period - off + hash01(self.seed, i, c, 5) * 0.0
                life = self.lifes[0] + (self.lifes[1] - self.lifes[0]) * hash01(self.seed, i, c, 6)
                age = t - born
                if not (0 <= age < life):
                    continue
                k = int(hash01(self.seed, i, c, 1) * len(self.pts))
                x, y = self.pts[k]
                x += hash01(self.seed, i, c, 2) - 0.5
                rx = self.size(y) * (0.6 + 0.5 * hash01(self.seed, i, c, 3))
                out.append((x, y, rx, self.aspect(y), age / life, self.alpha, 1 + (hash01(self.seed, i, c, 4) > 0.6),
                            rx >= self.splash_min))
        for t0, x, y, rx, life, rings, alpha in self.bursts:
            age = t - t0
            if 0 <= age < life:
                out.append((x, y, rx, self.aspect(y), age / life, alpha, rings, False))
        return out

    def draw(self, t, H, W, light):
        """Additive RGB (H, W, 3) of rings and splashes at t (plate space)."""
        acc = np.zeros((H, W, 3), np.float32)
        for x, y, rx, asp, u, alpha, rings, splash in self.events(t):
            for r in range(rings):
                ur = u - 0.18 * r
                if ur <= 0:
                    continue
                R = rx * (0.18 + 0.82 * (1 - (1 - ur) ** 2)) * (1 - 0.35 * r)   # fast then slowing
                A = alpha * (1 - ur) ** 1.6 * (1 - 0.4 * r)
                ry = max(R * asp, 0.8)
                x0, x1 = int(x - R - 3), int(x + R + 4)
                y0, y1 = int(y - ry - 3), int(y + ry + 4)
                x0c, y0c, x1c, y1c = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
                if x0c >= x1c or y0c >= y1c:
                    continue
                yy, xx = np.mgrid[y0c:y1c, x0c:x1c].astype(np.float32)
                q = np.sqrt(((xx - x) / max(R, 0.5)) ** 2 + ((yy - y) / ry) ** 2)
                width = 0.9 / max(ry, 1.0) + 0.06              # line ~1 px thick on the short axis
                ring = np.exp(-((q - 1) / width) ** 2)
                ring += 0.35 * np.exp(-((q - 0.72) / width) ** 2) * (u < 0.6)
                ring *= self.mask[y0c:y1c, x0c:x1c]
                acc[y0c:y1c, x0c:x1c] += (A * ring)[..., None] * light[y0c:y1c, x0c:x1c]
            if splash and u < 0.22:                              # 3 tiny specks jump up and fall
                for j in range(3):
                    ang = (j - 1) * 0.9 + 0.3 * (hash01(int(x), int(y), j) - 0.5)
                    h = math.sin(math.pi * u / 0.22) * rx * 0.35
                    sx, sy = x + math.sin(ang) * rx * 0.25 * (u / 0.22 + 0.3), y - h * math.cos(ang * 0.6)
                    ix, iy = int(round(sx)), int(round(sy))
                    if 1 <= ix < W - 1 and 1 <= iy < H - 1:
                        acc[iy - 1:iy + 1, ix - 1:ix + 1] += 0.35 * (1 - u / 0.22) * light[iy, ix]
        return acc


# ---------------------------------------------------------------- drips (plate space)
class Drips:
    """emitters: (x, y, period s, phase s, gravity px/s2, bead radius px, fall length px, ring_at_end Ground|None).
    A drop swells at the point for 70% of its period, lets go and falls (motion blurred streak), wind drifts it right."""

    def __init__(self, emitters, size, light, ground=None):
        self.em, self.light, self.ground = emitters, light, ground
        self.W, self.H = size
        if ground is not None:     # each drip that lands leaves a small ring
            for x, y, per, ph, g, r, fall, land in emitters:
                if land:
                    T = math.sqrt(2 * fall / g)
                    for c in range(-1, 40):
                        t_let = c * per + ph + 0.7 * per
                        ground.add_burst(t_let + T, x + WIND * 0.05 * fall, y + fall, r * 5, 0.5, rings=1,
                                         alpha=0.6)

    def draw(self, t, H, W):
        acc = np.zeros((H, W, 3), np.float32)
        im = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(im)
        for x, y, per, ph, g, r, fall, land in self.em:
            u = ((t - ph) % per) / per
            col = self.light[int(min(max(y, 0), H - 1)), int(min(max(x, 0), W - 1))]
            if u < 0.7:                                  # swelling bead hanging at the point
                rr = r * (0.35 + 0.65 * (u / 0.7) ** 1.5)
                cy = y + rr * 0.9
                self._dot(acc, x, cy, rr, 0.75 * min(1, u / 0.15), col)
            else:                                        # falling
                tau = (u - 0.7) * per
                tau0 = max(0.0, tau - SHUTTER / RFPS)
                y1, y0 = y + r + 0.5 * g * tau * tau, y + r + 0.5 * g * tau0 * tau0
                if y1 - y - r > fall:
                    continue
                x1, x0 = x + WIND * 0.05 * (y1 - y), x + WIND * 0.05 * (y0 - y)
                v = int(255 * 0.8 * (1 - 0.5 * (y1 - y) / fall))
                d.line([(x0, y0), (x1, y1)], fill=v, width=max(1, int(round(r * 1.1))))
                self._dot(acc, x1, y1, r * 0.8, 0.7, col)
        streak = nd.gaussian_filter(np.asarray(im, np.float32) / 255.0, 0.6)
        return acc + streak[..., None] * 0.8 * np.ones(3, np.float32)

    @staticmethod
    def _dot(acc, x, y, r, a, col):
        H, W = acc.shape[:2]
        x0, x1, y0, y1 = int(x - r - 3), int(x + r + 4), int(y - r - 3), int(y + r + 4)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        if x0 >= x1 or y0 >= y1:
            return
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        q = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / max(r, 0.6)
        body = np.clip(1.3 - q, 0, 1) ** 1.2
        hi = np.exp(-(((xx - (x - 0.35 * r)) ** 2 + (yy - (y - 0.35 * r)) ** 2) / max(0.5, (0.35 * r) ** 2)))
        acc[y0:y1, x0:x1] += (a * (0.45 * body)[..., None] * col + (a * 0.9 * hi)[..., None])


# ---------------------------------------------------------------- hair and cloth: cut-out layer, pinned, downwind
def fill_behind(plate, mask, sigma=7):
    """Plate with the masked region filled from its own surroundings (normalised blur, repeated), so a strand that
    moves downwind uncovers background, not a hole. Never used near the eyes (masks keep out of faces)."""
    a = plate.astype(np.float32)
    keep = (mask < 0.15).astype(np.float32)
    out = a.copy()
    k = keep.copy()
    acc = a * keep[..., None]
    for s in (sigma, sigma * 2.5, sigma * 6):
        num = np.stack([nd.gaussian_filter(acc[..., c], s) for c in range(3)], -1)
        den = nd.gaussian_filter(k, s)[..., None]
        fill = num / np.maximum(den, 1e-4)
        miss = (k < 0.5)[..., None] & (den > 0.02)
        out = np.where(miss & (k[..., None] < 0.5), fill, out)
        k = np.maximum(k, (den[..., 0] > 0.02).astype(np.float32))
        acc = out * k[..., None]
    m = mask[..., None]
    return a * (1 - m) + out * m


class Flutter:
    """One cut-out layer (hair or a hem) on one plate.
    alpha: layer mask 0..1; weight: how free each pixel is (0 at the pinned roots, 1 at the free tips);
    amp: tip travel in plate px at full gust (downwind = +x); lift: dy per dx (negative lifts); wave: (period s,
    wavelength px along x, root-to-tip lag rad)."""

    def __init__(self, alpha, weight, amp, lift=0.0, wave=(2.6, 260.0, 1.6), sway_y=0.0):
        self.alpha, self.weight, self.amp, self.lift, self.wave, self.sway_y = alpha, weight, amp, lift, wave, sway_y
        ys, xs = np.nonzero(alpha > 0.02)
        pad = int(amp * 3 + 8)
        Hh, Ww = alpha.shape
        self.box = (max(ys.min() - pad, 0), min(ys.max() + pad, Hh), max(xs.min() - pad, 0), min(xs.max() + pad, Ww))

    def field(self, t):
        """(dx, dy) over the layer box at pose time t (plate px)."""
        y0, y1, x0, x1 = self.box
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        w = self.weight[y0:y1, x0:x1]
        T, lam, lag = self.wave
        ph = 2 * math.pi * (t * TEMPO / T) - WIND * 2 * math.pi * (xx - x0) / lam - lag * w   # the wave travels downwind
        g = hair_gust(t)
        dx = WIND * self.amp * w * g * (0.62 + 0.38 * np.sin(ph))   # always downwind (never back)
        dy = self.lift * np.abs(dx) + self.sway_y * self.amp * w * g * np.sin(ph * 1.3 + 0.7)
        return dx, dy

    def box_alpha(self):
        y0, y1, x0, x1 = self.box
        return self.alpha[y0:y1, x0:x1] > 0.3

    def tip_travel(self, t_a, t_b):
        """Largest per-pixel move between two drawings (plate px), over the layer only."""
        y0, y1, x0, x1 = self.box
        a = self.alpha[y0:y1, x0:x1] > 0.3
        dxa, dya = self.field(t_a)
        dxb, dyb = self.field(t_b)
        return float(np.hypot(dxb - dxa, dyb - dya)[a].max()) if a.any() else 0.0

    def apply(self, out, plate, fill, t):
        """Composite the displaced layer (cut from plate) over fill, into out (float plate arrays) for pose time t.
        Where the layer does not move (the pinned roots) the plate stays exactly as drawn."""
        y0, y1, x0, x1 = self.box
        y1, x1 = min(y1, out.shape[0]), min(x1, out.shape[1])
        dx, dy = self.field(t)
        dx, dy = dx[:y1 - y0, :x1 - x0], dy[:y1 - y0, :x1 - x0]
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        sy, sx = yy - dy, xx - dx                                       # sample where this pixel came from
        al = nd.map_coordinates(self.alpha, [sy, sx], order=1, mode="nearest")
        mov = np.clip(np.maximum(np.hypot(dx, dy), nd.maximum_filter(np.hypot(dx, dy), 5)) / 0.6, 0, 1)
        o = out[y0:y1, x0:x1]
        for c in range(3):
            lc = nd.map_coordinates(plate[..., c], [sy, sx], order=1, mode="nearest")
            comp = fill[y0:y1, x0:x1, c] * (1 - al) + lc * al
            o[..., c] = o[..., c] * (1 - mov) + comp * mov
        out[y0:y1, x0:x1] = o
        return out


# ---------------------------------------------------------------- foliage: cut-out leaves on the same gust
class Leaves:
    """All the moving foliage of one plate as ONE cut-out layer.
    alpha: leaf mask 0..1 (plate px); weight: how free (1 at edge leaves and small clusters, 0 in the pinned inner
    mass), defined on and around the mask; amp: edge-leaf travel in plate px at full gust (always downwind);
    flutter: share of amp that bobs up and down (a leaf turning in the air); wave: (period s, wavelength px).
    Every cluster gets its own phase (a smooth noise field), so clusters rustle one after another, not as one block.
    Only pixels near the leaves are ever recomputed; everything else is the plate, pixel for pixel."""

    def __init__(self, alpha, weight, amp, flutter=0.30, wave=(2.4, 230.0), seed=1):
        H, W = alpha.shape
        reach = int(math.ceil(amp * 1.5)) + 3
        region = nd.binary_dilation(alpha > 0.03, iterations=reach) & (nd.maximum_filter(weight, reach * 2 + 1) > 0.01)
        self.ys, self.xs = np.nonzero(region)
        self.alpha, self.amp, self.flutter, self.wave = alpha, amp, flutter, wave
        self.w = weight[self.ys, self.xs].astype(np.float32)
        rng = np.random.default_rng(seed)
        n1 = nd.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 28)
        n2 = nd.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 18)
        n1 *= 2.2 * math.pi / max(n1.std(), 1e-6)
        n2 *= 2.2 * math.pi / max(n2.std(), 1e-6)
        self.p1, self.p2 = n1[self.ys, self.xs], n2[self.ys, self.xs]
        self.x = self.xs.astype(np.float32)

    def field(self, t):
        T, lam = self.wave
        g = hair_gust(t)
        ph = 2 * math.pi * t * TEMPO / T - WIND * 2 * math.pi * self.x / lam + self.p1
        fast = 2 * math.pi * t * TEMPO / 0.95 + self.p2
        lean = 0.58 + 0.30 * np.sin(ph) + 0.12 * np.sin(fast)        # 0.16..1: always downwind, never back
        dx = WIND * self.amp * self.w * g * lean
        dy = self.flutter * self.amp * self.w * g * np.sin(fast * 0.8 + 1.3) + 0.12 * np.abs(dx)
        return dx, dy

    def tip_travel(self, t_a, t_b):
        dxa, dya = self.field(t_a)
        dxb, dyb = self.field(t_b)
        on = self.alpha[self.ys, self.xs] > 0.3
        return float(np.hypot(dxb - dxa, dyb - dya)[on].max()) if on.any() else 0.0

    def peak(self, t):
        dx, dy = self.field(t)
        on = self.alpha[self.ys, self.xs] > 0.3
        return float(np.hypot(dx, dy)[on].max()) if on.any() else 0.0

    def apply(self, out, plate, fill, t):
        dx, dy = self.field(t)
        sy, sx = self.ys - dy, self.xs - dx                             # where this pixel's leaf came from
        al = nd.map_coordinates(self.alpha, [sy, sx], order=1, mode="nearest")
        mov = np.clip(np.hypot(dx, dy) / 0.4, 0, 1)
        for c in range(3):
            lc = nd.map_coordinates(plate[..., c], [sy, sx], order=1, mode="nearest")
            comp = fill[self.ys, self.xs, c] * (1 - al) + lc * al
            out[self.ys, self.xs, c] = out[self.ys, self.xs, c] * (1 - mov) + comp * mov
        return out
