"""Shot 53 (26.47-30.5): flame flicker throughout (plate, f2, f3, irregular 3-4 frames, on all three plates: the
flame region is identical in 03a/03b/03c); her hand with the chimta slides in from the left (c1 as a rigid cut-out,
then c2 closer), pinch (c3), lift (c4), 03b held up, c5 past vertical, c6 landed golden with the chimta on it, c7
the chimta lifts away and slides out left (rigid), 03c clean. Writes s456anim/shots/53."""
import os, random, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
from d import patch, compose, write_seq, alpha_of, FR, WD  # noqa: E402

FPS = 30
real = lambda p: __import__("os").path.exists(p) and __import__("os").path.getsize(p) > 0
S, E = 26.47, 30.5
pp = f"{WD}/p53"
ZF = [[470, 1160, 700, 1228]]
ZC = [[0, 540, 941, 1158]]
BASE = {"c4b": "03b", "c1": "03a", "c2": "03a", "c3": "03a", "c4": "03a", "c5": "03b", "c6": "03c", "c7": "03c"}
KEY = {"03a": "53pan", "03b": "53pan", "03c": "53pan"}


def patches(only=None):
    os.makedirs(pp, exist_ok=True)
    for n in ["f2", "f3"]:
        if real(f"{WD}/raw/53{n}.png") and (not only or n in only):
            patch(FR("03a"), f"{WD}/raw/53{n}.png", ZF, f"{pp}/{n}.png", key="53flame", thr=10)
    for n, b in BASE.items():
        if real(f"{WD}/raw/53{n}.png") and (not only or n in only):
            # c6 / c7: the golden paratha stays 03c's own pixels (only the hand, chimta and the tips change)
            z = [[0, 540, 430, 1158]] if n in ("c6", "c7") else ZC
            patch(FR(b), f"{WD}/raw/53{n}.png", z, f"{pp}/{n}.png", key="53pan", thr=16, edge=True)


def drawing(n):
    """full RGB of drawing n (its base plate + its patch); plates by name."""
    if n in ("03a", "03b", "03c"):
        return np.asarray(Image.open(FR(n)).convert("RGB"), np.float32)
    return np.asarray(compose(FR(BASE[n]), [f"{pp}/{n}.png"]), np.float32)


def hand_matte(n):
    """the hand + chimta pixels of drawing n: its patch alpha, minus the paratha (warm pale) where the base has it."""
    return np.asarray(Image.open(f"{pp}/{n}.png").convert("RGBA"), np.float32)[..., 3] / 255


def slid(n, dx, blur):
    """drawing n's hand + chimta moved dx px whole over its base plate (the hand cut-out)."""
    D = drawing(n)
    B = np.asarray(Image.open(FR(BASE[n])).convert("RGB"), np.float32)
    a = hand_matte(n)
    H, W = a.shape
    pm = np.dstack([D * a[..., None], a])
    out = np.zeros_like(pm)
    if dx < 0:
        out[:, :W + dx] = pm[:, -dx:]
    elif dx > 0:
        out[:, dx:] = pm[:, :W - dx]
    else:
        out = pm
    if blur >= 2:
        out = ndi.uniform_filter1d(out, int(blur), axis=1, mode="nearest")
    al = out[..., 3:4]
    rgb = np.where(al > 1e-4, out[..., :3] / np.maximum(al, 1e-4), 0)
    return Image.fromarray(np.uint8(np.clip(B * (1 - al) + rgb * al + 0.5, 0, 255))), al[..., 0] > 0.004


def cut(base, dx, dy, blur):
    """c6's hand + chimta (h6.png, cut by its difference from 03c) moved whole by dx, dy over plate base."""
    q = np.asarray(Image.open(f"{WD}/h6.png").convert("RGBA"), np.float32)
    a = q[..., 3] / 255
    pm = np.dstack([q[..., :3] * a[..., None], a])
    pm = np.roll(np.roll(pm, dy, axis=0), dx, axis=1)
    if dx < 0:
        pm[:, dx:] = 0
    if dy < 0:
        pm[dy:, :] = 0
    elif dy > 0:
        pm[:dy, :] = 0
    if blur >= 2:
        pm = ndi.uniform_filter1d(pm, int(blur), axis=1, mode="nearest")
    al = pm[..., 3:4]
    rgb = np.where(al > 1e-4, pm[..., :3] / np.maximum(al, 1e-4), 0)
    B = np.asarray(Image.open(FR(base)).convert("RGB"), np.float32)
    return Image.fromarray(np.uint8(np.clip(B * (1 - al) + rgb * al + 0.5, 0, 255))), al[..., 0] > 0.004


def build():
    rng = random.Random(53)
    have = [s for s in ["f2", "f3"] if os.path.exists(f"{pp}/{s}.png")]
    flame, t, cur = [], S, None
    while t < E - 1e-6:
        nxt = rng.choice([s for s in ["P"] + have if s != cur] or ["P"])
        flame.append((round(t * FPS), nxt))
        cur = nxt
        t += rng.choice([3, 4]) / FPS
    flame[0] = (round(S * FPS), "P")
    ok = lambda n: os.path.exists(f"{pp}/{n}.png")
    # the hand track: (time, drawing, slide dx, blur, beat)
    # (time, drawing, dx, dy, blur, beat); "H@03a" = the c6 hand cut-out over a plate
    track = [(S, "03a", 0, 0, 0, "tawa, hold")]
    for i, (dx, bl) in enumerate([(-330, 40), (-180, 30), (-90, 18), (-45, 8)]):
        track.append((27.43 + i * 2 / FPS, "H@03a", dx, 0, bl, "chimta slides in"))
    track += [(27.7, "H@03a", -32, 0, 0, "tips near the edge (searching)"),
              (28.1, "H@03a", -14, 0, 0, "tips reach the edge"),
              (28.4, "H@03a", 0, 0, 0, "pinch")]
    if ok("c4"):
        track.append((28.85, "c4", 0, 0, 0, "lift the near edge"))
    if ok("c4b"):
        track.append((29.03, "c4b", 0, 0, 0, "lifting, paratha slanting up"))
    track.append((29.2, "03b", 0, 0, 0, "held up mid-flip (03b)"))
    if ok("c5"):
        track.append((29.45, "c5", 0, 0, 0, "past vertical"))
    track.append((29.65, "c6" if ok("c6") else "H@03c", 0, 0, 0, "lands golden, chimta on it"))
    for i, (dx, dy, bl) in enumerate([(-6, -10, 0), (-50, -18, 12), (-150, -26, 30), (-320, -32, 40)]):
        track.append((29.8 + i * 2 / FPS, "H@03c", dx, dy, bl, "chimta lifts away" if i == 0 else "chimta slides out"))
    track.append((29.8 + 4 * 2 / FPS, "03c", 0, 0, 0, "golden, clean"))
    trk = [(round(t * FPS), n, dx, dy, bl, b) for t, n, dx, dy, bl, b in track]

    def at(lst, f):
        return [x for x in lst if x[0] <= f][-1]

    out, cache, last, since = [], {}, None, 0
    allowed = np.zeros((1672, 941), bool)
    P = np.asarray(Image.open(FR("03a")).convert("RGB"), np.int16)
    for pl in ("03b", "03c"):
        allowed |= np.abs(np.asarray(Image.open(FR(pl)).convert("RGB"), np.int16) - P).max(2) > 1
    for f in range(round(S * FPS), round(E * FPS)):
        fl = at(flame, f)[1]
        _, n, dx, dy, bl, beat = at(trk, f)
        st = (n, dx, dy, fl)
        if st == last or (last is not None and f - since < 2):   # debounce: every drawing held 2 frames or more
            continue
        last, since = st, f
        name = f"53-{n.replace('@', '-')}{'' if not (dx or dy) else f'-x{-dx}y{-dy}'}-{fl}"
        if name not in cache:
            if n in ("03a", "03b", "03c"):
                im = Image.open(FR(n)).convert("RGB")
            elif n.startswith("H@"):
                im, m = cut(n[2:], dx, dy, bl)
                allowed |= m
            else:
                im = compose(FR(BASE[n]), [f"{pp}/{n}.png"])
                allowed |= alpha_of(f"{pp}/{n}.png")
            cache[name] = compose(im, [f"{pp}/{fl}.png" if fl != "P" else None])
        out.append((name, cache[name], f / FPS, f"{beat}, flame {fl}"))
    for s in have:
        allowed |= alpha_of(f"{pp}/{s}.png")
    write_seq("53", out, FR("03a"), allowed)


if __name__ == "__main__":
    if "patches" in sys.argv:
        patches(sys.argv[2:] or None)
    else:
        build()
