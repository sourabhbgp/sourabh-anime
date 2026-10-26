# "Ten minute" v4 compositor: base platform + pose keys (body cuts behind blinks) + head patches (mouth from the voice,
# closed-eye blinks, hair sway cycles) + background life drawn on top (lamp flicker, dust motes, moths, window glints),
# slow push-in, voice muxed. No region of a drawing is ever warped: only whole drawings swap and light/particles are added.
# Usage (repo root): .venv-parler/bin/python lab/expression-test-v4/compose_v4.py [out.mp4] [--frames a,b,c] [--debug]
import json, subprocess, sys, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]; V3 = ROOT / "lab/expression-test"
F, P = HERE / "art/face", HERE / "art/pose"
BOX = (90, 50, 602, 562); W, H, FPS = 1080, 1920, 30
PUSH = (1.0, 1.08); TOTAL = 32.6
LINES = [("01-excited", 0.0), ("02-confused", 4.888), ("03-irritated", 7.657), ("04-angry", 12.307),
         ("05-hurt", 18.627), ("06-choked", 22.641), ("07-resolve", 27.768)]
# key timeline: (start, key). Every change sits in the middle of a blink.
KEYS = [(0.0, "k1"), (4.75, "k2"), (7.5, "k3"), (17.25, "kh"), (18.5, "k4"), (27.6, "k5")]
POSE = {"k1": "p1-tickets", "k2": None, "k3": "p2b-angry-lean", "kh": None, "k4": "p3b-hurt-s9", "k5": "p4b-stand-clean"}
BLINKS = [2.2, 4.75, 6.4, 7.5, 9.9, 13.7, 17.25, 18.5, 20.9, 23.9, 26.1, 27.6, 29.7, 31.6]
HAIR_ON = {"k1": False, "k2": False, "k3": False, "kh": False, "k4": False, "k5": False}   # hair sway removed (read as two hair layers swapping)
HAIR_CYCLE = [(None, 14), ("hl", 8), (None, 8), ("hr", 8)]          # anime holds, frames
LAMPS = [(142, 96, 1.0), (516, 281, 0.45), (97, 292, 0.4)]          # x, y, strength (base pixels)

def img(p): return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
def lum(a): return a.mean(2)
def blur(m, r): return nd.gaussian_filter(m, r)

def ellipse(cx, cy, rx, ry, n=512):
    y, x = np.mgrid[0:n, 0:n]; d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
    return np.clip((1.3 - d) / 0.6, 0, 1)

def aligned(var, ref, region):
    best, out = None, var; keep = 1 - np.clip(region * 3, 0, 1)
    for dy in range(-6, 7, 2):
        for dx in range(-6, 7, 2):
            v = np.roll(var, (dy, dx), (0, 1)); e = (np.abs(v - ref).mean(2) * keep)[60:450, 60:450].mean()
            if best is None or e < best: best, out = e, v
    return out

def patch(var, ref, region, lo=10, span=25, grow=9, soft=5):
    v = aligned(var, ref, region)
    m = np.clip((np.abs(v - ref).mean(2) - lo) / span, 0, 1)
    m = blur(nd.maximum_filter(m, grow), soft) * region
    return v, m[..., None]

def bbox_ellipse(d, thr, ylo, yhi, pad, minr):
    m = np.zeros_like(d, bool); m[ylo:yhi] = d[ylo:yhi] > thr
    m = nd.binary_opening(m, iterations=2)
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = np.percentile(xs, 2), np.percentile(xs, 98), np.percentile(ys, 2), np.percentile(ys, 98)
    return (x0 + x1) / 2, (y0 + y1) / 2, max((x1 - x0) / 2 + pad, minr), max((y1 - y0) / 2 + pad, minr * 0.7)

base = img(P / "base.png")
yy, xx = np.mgrid[0:1344, 0:768].astype(np.float32)

def head_paste(dst_full, ref_crop, var_crop, region):
    """Paste var into a full frame where it differs from ref (both 512 crops of BOX)."""
    v, m = patch(var_crop, ref_crop, region)
    x0, y0 = BOX[:2]; out = dst_full.copy()
    out[y0:y0 + 512, x0:x0 + 512] = out[y0:y0 + 512, x0:x0 + 512] * (1 - m) + v * m
    return out

class Key:
    def __init__(self, k):
        self.k = k; d = F / k
        if POSE[k]:
            full = img(P / f"{POSE[k]}.png"); src = img(d / "src.png")
        else:                                               # face edit of the base pose: paste the edited head once
            bsrc = img(F / "base-src.png"); src = img(d / "key.png")
            y, x = np.mgrid[0:512, 0:512]; region = np.clip(np.minimum(np.minimum(x, y), np.minimum(511 - x, 511 - y)) / 60 - 0.3, 0, 1)
            v = aligned(src, bsrc, np.zeros((512, 512), np.float32)); sq = (region ** 2)[..., None]   # whole head, no smile ghost
            full = base.copy(); x0, y0 = BOX[:2]
            full[y0:y0 + 512, x0:x0 + 512] = full[y0:y0 + 512, x0:x0 + 512] * (1 - sq) + v * sq
            src = full[BOX[1]:BOX[1] + 512, BOX[0]:BOX[0] + 512].copy()
        self.src = src
        e2 = img(d / "e2.png")
        self.eye_ell = ellipse(*bbox_ellipse(np.abs(e2 - src).mean(2), 45, 120, 380, 22, 40))
        self.mouths = []
        if (d / "m0.png").exists():
            m0 = img(d / "m0.png"); mv = [m0] + [img(d / f"m{i}.png") for i in (1, 2, 3)]
            self.mouth_ell = ellipse(*bbox_ellipse(np.abs(mv[3] - m0).mean(2), 40, 260, 500, 24, 40))
            # key head = pose head with the closed mouth pasted in; open mouths diff against m0
            v, m = patch(m0, src, self.mouth_ell)
            self.head = src * (1 - m) + v * m
            self.mouths = [(None, None)] + [patch(x, m0, self.mouth_ell) for x in mv[1:]]
            self.mouth_masks = [np.zeros((512, 512, 1), np.float32)] + [x[1] for x in self.mouths[1:]]
        else:
            self.head = src.copy()
        self.eyes = patch(e2, src, self.eye_ell)
        self.hair = {}
        if HAIR_ON[k]:
            ecy = self.eye_ell.nonzero()[0].min()       # top of the eye ellipse ~ brow line
            for h in ("hl", "hr"):
                if not (d / f"{h}.png").exists(): continue
                hv = img(d / f"{h}.png")
                dark = (lum(self.src) < 70) | (lum(hv) < 70)
                reg = np.zeros((512, 512), np.float32); reg[:max(ecy - 10, 0)] = 1
                reg = blur(np.clip(nd.binary_dilation(dark, iterations=18) * reg, 0, 1).astype(np.float32), 6)
                reg = reg * (1 - np.clip(self.eye_ell * 2, 0, 1))
                self.hair[h] = patch(hv, self.src, reg, lo=12, span=25, grow=7, soft=4)
        # body layer: the pose drawn over the base only where it differs (no background drift at body cuts)
        self.full = full
        d0 = np.abs(full - base).mean(2) > 22; d = d0.copy(); d[:620, 520:] = False   # train side never comes from the pose
        if k == "k1": d[380:600, 500:660] = d0[380:600, 500:660]                       # except the lifted tickets
        s = d.reshape(336, 4, 192, 4).max((1, 3))
        s = nd.binary_closing(s, iterations=10, border_value=0); s = nd.binary_fill_holes(s); s = nd.binary_opening(s, iterations=2)
        lab, nl = nd.label(s)
        if nl: s = nd.binary_fill_holes(lab == (np.argmax(nd.sum(s, lab, range(1, nl + 1))) + 1))
        m = nd.binary_dilation(np.kron(s, np.ones((4, 4))) > 0.5, iterations=6).astype(np.float32)
        hx, hy = BOX[0] + 256, BOX[1] + 256
        m = np.maximum(m, (((xx - hx) / 225) ** 2 + ((yy - hy) / 235) ** 2 < 1).astype(np.float32))   # whole head from the pose
        m = np.maximum(m, np.clip((yy - 640) / 60, 0, 1))                                             # bench and floor from the pose
        self.body = blur(m, 6)[..., None]

    def head_at(self, hair, blink, ms):
        h = self.head.copy(); m_all = np.zeros((512, 512, 1), np.float32)
        if hair and hair in self.hair:
            v, m = self.hair[hair]; h = h * (1 - m) + v * m; m_all = np.maximum(m_all, m)
        if blink:
            v, m = self.eyes; h = h * (1 - m) + v * m; m_all = np.maximum(m_all, m)
        if ms and self.mouths:
            v, m = self.mouths[ms]; h = h * (1 - m) + v * m; m_all = np.maximum(m_all, m)
        return h, m_all

    def frame(self, hair, blink, ms):
        h, m_all = self.head_at(hair, blink, ms)
        full = self.full.copy(); body = self.body.copy(); x0, y0 = BOX[:2]
        full[y0:y0 + 512, x0:x0 + 512] = h
        body[y0:y0 + 512, x0:x0 + 512] = np.maximum(body[y0:y0 + 512, x0:x0 + 512], m_all)
        return base * (1 - body) + full * body, body

# ---------- background life ----------
b_l = lum(base)
warm = (b_l > 170) & (base[..., 0] >= base[..., 2]) & (yy < 640)
LAMP = np.clip(blur(warm.astype(np.float32), 18) * 2.2, 0, 1)            # lamp glow area
cone = np.zeros_like(b_l)
for lx, ly, s in LAMPS:
    d = np.hypot((xx - lx) / 1.0, (yy - ly) / 1.6); cone += s * np.exp(-(d / (150 * (0.5 + s / 2))) ** 2)
CONE = np.clip(cone, 0, 1)
win = (b_l > 150) & (base[..., 0] > base[..., 2] + 20) & (yy > 230) & (yy < 580) & (xx > 400)
WIN = blur(nd.binary_opening(win, iterations=1).astype(np.float32), 1.0)
rng = np.random.default_rng(7)
MOTES = [dict(lamp=LAMPS[i % 2 if i % 5 else 2], ox=rng.uniform(-120, 120), oy=rng.uniform(-20, 260), ph=rng.uniform(0, 6.3),
              sp=rng.uniform(0.05, 0.18), r=rng.uniform(0.7, 1.5), a=rng.uniform(0.35, 0.9)) for i in range(70)]
MOTHS = [dict(lamp=LAMPS[0], rad=rng.uniform(18, 34), w=rng.uniform(1.6, 2.6), ph=rng.uniform(0, 6.3)) for _ in range(2)] + \
        [dict(lamp=LAMPS[1], rad=14, w=2.2, ph=1.0)]

def splat(fr, x, y, r, col, a):
    x0, x1, y0, y1 = int(x - 4 * r) - 1, int(x + 4 * r) + 2, int(y - 4 * r) - 1, int(y + 4 * r) + 2
    if x1 < 0 or y1 < 0 or x0 >= 768 or y0 >= 1344: return
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, 768), min(y1, 1344)
    g = np.exp(-(((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (2 * r * r)))[..., None] * a
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - g * 0.0) + g * np.array(col, np.float32)

def life(fr, t, body):
    open_ = 1 - np.clip(body[..., 0] * 1.5, 0, 1)                       # nothing drawn over him
    f = 0.035 * np.sin(2 * np.pi * 0.6 * t) + 0.02 * np.sin(2 * np.pi * 2.3 * t + 1) + 0.012 * np.sin(2 * np.pi * 7.1 * t)
    if (t % 9.0) < 0.12: f -= 0.06                                      # rare small dip, like an old tube
    fr = fr * (1 + (LAMP * f)[..., None] * open_[..., None])
    period, pos = 7.0, ((t % 7.0) / 7.0) * 900 - 100                    # glints slide along the windows
    g = np.exp(-(((xx + 0.35 * yy) - (pos + 120)) / 30) ** 2)
    fr = fr + (WIN * g * open_)[..., None] * np.array([95, 85, 60], np.float32)
    add = np.zeros_like(fr)
    for m in MOTES:
        lx, ly, s = m["lamp"]; tt = t * m["sp"]
        x = lx + m["ox"] + 18 * np.sin(tt * 2.1 + m["ph"]) + 6 * np.sin(t * 0.9 + m["ph"] * 3)
        y = ly + ((m["oy"] + 22 * t * m["sp"] * 3) % 280) - 20 + 5 * np.sin(t * 1.3 + m["ph"])
        xi, yi = int(np.clip(x, 0, 767)), int(np.clip(y, 0, 1343))
        a = m["a"] * CONE[yi, xi] * open_[yi, xi] * (0.7 + 0.3 * np.sin(t * 3 + m["ph"]))
        if a > 0.02: splat(add, x, y, m["r"], (255, 235, 190), a)
    for m in MOTHS:
        lx, ly, s = m["lamp"]; ph = m["ph"]
        x = lx + m["rad"] * np.sin(t * m["w"] + ph) + 6 * np.sin(t * 7.3 + ph)
        y = ly + 14 + 0.6 * m["rad"] * np.sin(t * m["w"] * 1.37 + ph * 2) + 5 * np.sin(t * 9.1 + ph)
        flap = 0.55 + 0.45 * abs(np.sin(t * 38 + ph))
        splat(add, x, y, 1.8, (250, 240, 215), 0.9 * flap)
        splat(add, x + 2.2 * np.sin(t * 38), y - 0.8, 1.2, (250, 240, 215), 0.6 * flap)
    return fr + add

# ---------- timeline ----------
def lipflap(name):
    r = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(V3 / f"media/voice/{name}.wav"), str(FPS)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)["states"]

def main():
    args = sys.argv[1:]; frames_only = None; debug = "--debug" in args
    if "--frames" in args:
        i = args.index("--frames"); frames_only = [int(x) for x in args[i + 1].split(",")]; del args[i:i + 2]
    args = [a for a in args if a != "--debug"]
    out = pathlib.Path(args[0]) if args else HERE / "out/ten-minute-v4.mp4"; out.parent.mkdir(exist_ok=True)
    keys = {k: Key(k) for _, k in KEYS}
    flaps = [(s, lipflap(n)) for n, s in LINES]
    n = int(round(TOTAL * FPS)); tmp = pathlib.Path(tempfile.mkdtemp()) if frames_only is None else HERE / "out/frames"
    tmp.mkdir(exist_ok=True)
    key_start = {}
    for i in (frames_only or range(n)):
        t = i / FPS
        ks, k = [(s, k) for s, k in KEYS if s <= t + 1e-6][-1]
        ms = 0
        for s, st in flaps:
            j = int(round((t - s) * FPS))
            if 0 <= j < len(st): ms = st[j]
        blink = any(-2 <= int(round((t - b) * FPS)) < 2 for b in BLINKS)   # 4 closed frames, centred on the cut
        hair = None
        if keys[k].hair:
            j = int(round((t - ks) * FPS)) - 20; total = sum(c for _, c in HAIR_CYCLE)
            if j >= 0:
                j %= total
                for name, c in HAIR_CYCLE:
                    if j < c: hair = name; break
                    j -= c
        fr, body = keys[k].frame(hair, blink, ms)
        fr = life(fr, t, body)
        z = PUSH[0] + (PUSH[1] - PUSH[0]) * (t / TOTAL)
        sc = max(W / 768, H / 1344) * z; im = Image.fromarray(fr.clip(0, 255).astype(np.uint8))
        im = im.resize((round(768 * sc), round(1344 * sc)), Image.LANCZOS)
        cx, cy = im.width / 2, im.height * 0.40
        l, tp = int(min(max(cx - W / 2, 0), im.width - W)), int(min(max(cy - H / 2, 0), im.height - H))
        im.crop((l, tp, l + W, tp + H)).save(tmp / f"{i:05d}.png")
        if debug: print(i, k, ms, blink, hair, flush=True)
    if frames_only is not None: print("frames in", tmp); return
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "%05d.png"),
                    "-i", str(V3 / "media/voice/full-listen.wav"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], check=True)
    print("wrote", out, n, "frames")

if __name__ == "__main__":
    main()
