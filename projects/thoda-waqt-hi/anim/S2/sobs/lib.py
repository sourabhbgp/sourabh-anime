"""Sobs pilot helpers: read a model clip, bring it back to plate px matched to the plate (colour, sharpness), and
measure how far each body part moved against frame 0 (block matching; no optical-flow library in the venv)."""
import json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import masks, prep

HERE = Path(__file__).resolve().parent
X0, Y0, X1, Y1 = prep.CROP
KMAX = 1.5                        # the most unsharp a soft (moving) frame may get
LEAD = "her hand on his shoulder"  # the part the spec is written for: it sits on his shoulder line
# measuring boxes, plate px (x0, y0, x1, y1)
PARTS = {
    "shoulder (far, her hand on it)": (225, 695, 345, 765),
    "her hand on his shoulder": (118, 698, 225, 822),
    "collar / neck": (325, 705, 470, 880),
    "upper back (t-shirt)": (150, 830, 420, 980),
    "sleeve trim left": (50, 985, 190, 1068),
    "sleeve trim right": (400, 1055, 515, 1102),
    "his head (hair)": (400, 505, 590, 600),
    "her hand on his head": (420, 590, 520, 752),
    "her wrist, bangles": (478, 758, 536, 808),
    "HER FACE (must be 0)": (612, 485, 770, 680),
    "her braid + saree (must be 0)": (560, 760, 760, 900),
    "room: board + curtain (must be 0)": (0, 440, 290, 640),
}


def read_raw(path):
    meta = json.loads(Path(path).with_suffix(".json").read_text())
    T, h, w = meta["shape"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def lap_energy(a, m):
    return float((np.abs(nd.laplace(a.mean(2))) * m).sum() / m.sum())


def unsharp(a, k, sigma=1.0):
    return a + k * (a - nd.gaussian_filter(a, (sigma, sigma, 0)))


class Clip:
    """A model clip scaled down onto the plate crop and matched to the plate inside the mask."""

    def __init__(self, path):
        self.path = Path(path)
        self.mask_full, plate = masks.build()
        self.plate = plate.astype(np.float32)
        self.m = self.mask_full[Y0:Y1, X0:X1].copy()
        self.pc = self.plate[Y0:Y1, X0:X1]
        vid = read_raw(path)
        size = (X1 - X0, Y1 - Y0)
        fr = [np.asarray(Image.fromarray(f).resize(size, Image.LANCZOS)).astype(np.float32) for f in vid]
        inside = self.m > 0.5
        f0 = fr[0]
        self.gain, self.off = [], []
        for c in range(3):                                   # colour: frame 0 gets the plate's mean and spread
            a, b = f0[..., c][inside], self.pc[..., c][inside]
            g = float(b.std() / max(a.std(), 1e-3))
            self.gain.append(g); self.off.append(float(b.mean() - g * a.mean()))
        cm = lambda f: f * np.array(self.gain, np.float32) + np.array(self.off, np.float32)   # noqa: E731
        target = lap_energy(self.pc, self.m)                 # sharpness: unsharp strength that equals the plate's
        base = cm(f0)
        self.lap_plate, self.lap_raw = target, lap_energy(base, self.m)
        lo, hi = 0.0, 4.0
        for _ in range(18):
            k = (lo + hi) / 2
            if lap_energy(np.clip(unsharp(base, k), 0, 255), self.m) < target:
                lo = k
            else:
                hi = k
        self.k = k if self.lap_raw < target else 0.0
        # each frame gets its own unsharp strength (a moving frame comes back a little softer), capped
        core = nd.binary_erosion(self.m > 0.95, iterations=12).astype(np.float32)
        tcore = lap_energy(self.pc, core)
        self.frames, self.ks = [], []
        for f in fr:
            base = cm(f)
            lo, hi = 0.0, KMAX
            if lap_energy(base, core) >= tcore:
                hi = 0.0
            else:
                for _ in range(12):
                    k = (lo + hi) / 2
                    if lap_energy(np.clip(unsharp(base, k), 0, 255), core) < tcore:
                        lo = k
                    else:
                        hi = k
            self.ks.append(round(hi, 2))
            self.frames.append(np.clip(unsharp(base, hi), 0, 255))
        self.err0 = float((np.abs(self.frames[0] - self.pc).mean(2) * self.m).sum() / self.m.sum())
        self.gray = [f.mean(2) for f in self.frames]
        self.gplate = self.pc.mean(2)

    def on_plate(self, i):
        """The full plate with model frame i inside the mask."""
        out = self.plate.copy()
        m3 = self.m[..., None]
        out[Y0:Y1, X0:X1] = self.pc * (1 - m3) + self.frames[i] * m3
        return out


def shift(g0, g1, box, half=10, reach=14, step=12):
    """Median (dy, dx) in px of textured patches inside box (crop px) from g0 to g1; + = down / right. Subpixel."""
    x0, y0, x1, y1 = box
    H, W = g0.shape
    dys, dxs = [], []
    for y in range(y0 + half, y1 - half + 1, step):
        for x in range(x0 + half, x1 - half + 1, step):
            if y - half - reach < 0 or x - half - reach < 0 or y + half + reach >= H or x + half + reach >= W:
                continue
            p = g0[y - half:y + half + 1, x - half:x + half + 1]
            if p.std() < 8:
                continue
            n = 2 * reach + 1
            sad = np.empty((n, n), np.float32)
            for a in range(n):
                for b in range(n):
                    q = g1[y + a - reach - half:y + a - reach + half + 1, x + b - reach - half:x + b - reach + half + 1]
                    sad[a, b] = np.abs(p - q).sum()
            a, b = np.unravel_index(np.argmin(sad), sad.shape)

            def sub(v, i):
                if i <= 0 or i >= len(v) - 1:
                    return 0.0
                d = v[i - 1] - 2 * v[i] + v[i + 1]
                return float(0.5 * (v[i - 1] - v[i + 1]) / d) if d > 1e-6 else 0.0
            dys.append(a - reach + sub(sad[:, b], a)); dxs.append(b - reach + sub(sad[a, :], b))
    if not dys:
        return 0.0, 0.0, 0
    return float(np.median(dys)), float(np.median(dxs)), len(dys)


def box_crop(box):
    return (box[0] - X0, box[1] - Y0, box[2] - X0, box[3] - Y0)


def travel(C, i):
    """How far the shoulder line has travelled from rest in model frame i: plate px (dy up is +), and the length."""
    dy, dx, _ = shift(C.gplate, C.gray[i], box_crop(PARTS[LEAD]))
    return -dy, dx, float(np.hypot(dy, dx))
