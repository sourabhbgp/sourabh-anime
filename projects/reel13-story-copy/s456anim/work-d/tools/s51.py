"""Shot 51 (21.43-23.77): knob turn (k1, k2), flame up and cycling (h1-h3), both arms slide out left as ONE rigid
cut-out over S5-01b (on twos, a little horizontal motion blur), 01b from 23.1. Writes s456anim/shots/51."""
import random
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
from d import patch, compose, write_seq, alpha_of, FR, WD  # noqa: E402

FPS = 30
real = lambda p: __import__("os").path.exists(p) and __import__("os").path.getsize(p) > 0
S, E = 21.43, 23.77
pp = f"{WD}/p51"
ZF = [[740, 800, 941, 912]]                 # flame zone (under the pan, above the stove top)
ZH = [[560, 940, 941, 1281]]                # hand + knob zone
rng = random.Random(51)


def patches():
    import os
    os.makedirs(pp, exist_ok=True)
    for n in [x for x in ["h1", "h2", "h3"] if real(f"{WD}/raw/51{x}.png")]:
        patch(FR("01a"), f"{WD}/raw/51{n}.png", ZF, f"{pp}/{n}.png", key="51flame", thr=12, edge=True)
    for n in [x for x in ["k1", "k2"] if real(f"{WD}/raw/51{x}.png")]:
        patch(FR("01a"), f"{WD}/raw/51{n}.png", ZH, f"{pp}/{n}.png", key="51hand", thr=14, edge=True)


def arms_layer(handpatch):
    """RGBA of the two arms as drawn in 01a + handpatch (the k2 hand), matte = arm01a | the patch's hand pixels."""
    A = np.asarray(compose(FR("01a"), [handpatch]), np.float32)
    m = np.load(f"{WD}/arm01a.npy")
    if handpatch:
        q = np.asarray(Image.open(handpatch).convert("RGBA"), np.float32)
        skin = (A[..., 0] > A[..., 2] + 15) & (A[..., 1] > 0.5 * A[..., 0])
        hp = (q[..., 3] > 128) & ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(skin, iterations=4)),
                                                      iterations=3)
        m = m | hp
    a = ndi.gaussian_filter(m.astype(np.float32), 1.0)
    return A, a


def shifted(A, a, dx, blur):
    """the arms moved dx px (whole, rigid), horizontal box blur of length blur (premultiplied)."""
    H, W = a.shape
    pm = np.dstack([A * a[..., None], a])
    out = np.zeros_like(pm)
    dx = int(round(dx))
    if dx < 0:
        out[:, :W + dx] = pm[:, -dx:]
    else:
        out[:, dx:] = pm[:, :W - dx]
    # the arms come from beyond the left edge: extend the edge column into the freed strip (never empty skin)
    if dx > 0:
        out[:, :dx] = out[:, dx:dx + 1]
    if blur >= 2:
        out = ndi.uniform_filter1d(out, int(blur), axis=1, mode="nearest")
    al = out[..., 3:4]
    rgb = np.where(al > 1e-4, out[..., :3] / np.maximum(al, 1e-4), 0)
    return rgb, al[..., 0]


def over(B, rgb, al):
    return B * (1 - al[..., None]) + rgb * al[..., None]


if __name__ == "__main__" and "patches" in sys.argv:
    patches()


def knob_rot(base, deg):
    """S5-01b's knob disk turned deg anticlockwise (a rigid round part, rotated whole about its own centre)."""
    B = np.asarray(base, np.float32).copy()
    cx, cy, rx, ry = 798.0, 1062.0, 61.0, 90.0     # the knob face ellipse on 01b (measured, knobfit.png)
    from PIL import Image as I
    box = (int(cx - rx - 4), int(cy - ry - 4), int(cx + rx + 5), int(cy + ry + 5))
    patchim = I.fromarray(np.uint8(B[box[1]:box[3], box[0]:box[2]]))
    w, h = patchim.size
    # the face is seen at an angle (ellipse): rotate in the face's own circle space (stretch x to a circle, rotate,
    # squeeze back): a rigid turn of the round knob as seen in perspective
    k = ry / rx
    circ = patchim.resize((round(w * k), h), I.BICUBIC).rotate(deg, I.BICUBIC)
    back = np.asarray(circ.resize((w, h), I.BICUBIC), np.float32)
    yy, xx = np.mgrid[box[1]:box[3], box[0]:box[2]].astype(np.float32)
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    al = np.clip((1.0 - d) / 0.07, 0, 1)[..., None]
    B[box[1]:box[3], box[0]:box[2]] = B[box[1]:box[3], box[0]:box[2]] * (1 - al) + back * al
    return B


def build(hand="k2b", knob_deg=0.0, flames=("h1", "h2", "h3")):
    rng = random.Random(51)
    f0, f1 = round(S * FPS), round(E * FPS)
    have = [f for f in flames if __import__("os").path.exists(f"{pp}/{f}.png")] or ["P"]
    # flame: plate (low) to 22.0, then the high drawings cycled irregularly every 3-4 frames
    flame, t, cur = [(f0, "P")], 22.0, None
    while t < E - 1e-6:
        nxt = rng.choice([s for s in have if s != cur] or have)
        flame.append((round(t * FPS), nxt))
        cur = nxt
        t += rng.choice([3, 4]) / FPS
    hands = [(f0, "P")]
    import os
    if os.path.exists(f"{pp}/k1b.png"):
        hands.append((round(21.8 * FPS), "k1b"))
    if os.path.exists(f"{pp}/{hand}.png"):
        hands.append((round(21.933 * FPS), hand))
    rigid = len(hands) == 1                      # no Codex hand: the knob turns rigidly under her fixed fingers
    if rigid:
        hands += [(round(21.8 * FPS), "r12"), (round(21.9 * FPS), "r24"), (round(22.0 * FPS), "r30")]
        knob_deg = 30.0
    last_hand = hands[-1][1]
    A, a = arms_layer(f"{pp}/{last_hand}.png" if not rigid and last_hand != "P" else None)
    Bclean = np.asarray(Image.open(f"{WD}/clean51.png").convert("RGB"), np.float32)
    B01b = np.asarray(Image.open(f"{WD}/clean51.png").convert("RGB"), np.float32)
    if knob_deg:
        B01b = knob_rot(B01b, knob_deg)
    # the slide: 22.3 to 23.1 on twos, ease in (the arms gather speed), out of frame by 23.1
    slide = []
    n = 12
    for i in range(1, n + 1):
        u = i / n
        dx = -860 * (u ** 1.7)
        prev = -860 * (((i - 1) / n) ** 1.7)
        slide.append((round((22.3 + (i - 1) * 2 / FPS) * FPS), round(dx), abs(dx - prev) * 0.5))
    slide.append((round(23.1 * FPS), None, 0))
    flame_alpha = {s: alpha_of(f"{pp}/{s}.png") for s in have if s != "P"}

    def at(lst, f):
        return [x for x in lst if x[0] <= f][-1]

    out, cache, last, since = [], {}, None, 0
    for f in range(f0, f1):
        fl = at(flame, f)[1]
        sl = at(slide, f) if f >= slide[0][0] else None
        hd = at(hands, f)[1]
        st = (fl, hd if sl is None else ("slide", sl[1]))
        if st == last or (last is not None and f - since < 2):   # debounce: every drawing held 2 frames or more
            continue
        last, since = st, f
        if sl is None:
            name = f"51-{fl}-{hd}"
            if name not in cache:
                if hd.startswith("r"):
                    Bk = over(knob_rot(Bclean, float(hd[1:])), A, a)
                    yy, xx = np.mgrid[0:Bk.shape[0], 0:Bk.shape[1]]
                    kz = ndi.gaussian_filter(((((xx - 798) / 64) ** 2 + ((yy - 1062) / 94) ** 2) < 1).astype(np.float32),
                                             2)[..., None]                 # only the knob changes: 01a elsewhere
                    Bk = np.asarray(Image.open(FR("01a")).convert("RGB"), np.float32) * (1 - kz) + Bk * kz
                    base_im = Image.fromarray(np.uint8(np.clip(Bk + 0.5, 0, 255)))
                    cache[name] = compose(base_im, [f"{pp}/{fl}.png" if fl != "P" else None])
                else:
                    cache[name] = compose(FR("01a"), [f"{pp}/{hd}.png" if hd != "P" else None,
                                                      f"{pp}/{fl}.png" if fl != "P" else None])
            beat = {"P": "hands on clock and knob", "k1b": "knob turning", "k2b": "knob turned"}.get(
                hd, f"knob turned {hd[1:]} deg (rigid knob, fingers held)")
        else:
            dx = sl[1]
            name = f"51-{fl}-out" if dx is None else f"51-{fl}-s{-dx:03d}"
            if name not in cache:
                Bb = B01b.copy()
                if dx is not None:
                    rgb, al = shifted(A, a, dx, sl[2])
                    Bb = over(Bb, rgb, al)
                im = Image.fromarray(np.uint8(np.clip(Bb + 0.5, 0, 255)))
                cache[name] = compose(im, [f"{pp}/{fl}.png" if fl != "P" else None])
            beat = "arms gone (01b)" if dx is None else f"arms slide out {-dx}px"
        out.append((name, cache[name], f / FPS, beat + f", flame {fl}"))
    allowed = np.load(f"{WD}/arm01a.npy").copy()
    allowed |= np.abs(np.asarray(Image.open(FR("01a")).convert("RGB"), np.int16)
                      - np.asarray(Image.open(f"{WD}/clean51.png").convert("RGB"), np.int16)).max(2) > 1
    for p in list(flame_alpha.values()):
        allowed |= p
    for hnd in ["k1b", hand]:
        if os.path.exists(f"{pp}/{hnd}.png"):
            allowed |= alpha_of(f"{pp}/{hnd}.png")
    allowed |= np.zeros_like(allowed)
    yy, xx = np.mgrid[0:allowed.shape[0], 0:allowed.shape[1]]
    allowed |= ((xx - 798) / 68) ** 2 + ((yy - 1062) / 98) ** 2 < 1        # the knob face (turned)
    am = a > 0.01
    for _, dx, bl in slide:                                                  # every slid (and blurred) arm
        if dx is not None:
            sh = np.zeros_like(am)
            sh[:, :am.shape[1] + dx] = am[:, -dx:]
            allowed |= ndi.binary_dilation(sh, iterations=int(bl) + 3)
    write_seq("51", out, FR("01a"), allowed)


if __name__ == "__main__" and "build" in sys.argv:
    build(knob_deg=float(sys.argv[sys.argv.index("--knob") + 1]) if "--knob" in sys.argv else 0.0)
