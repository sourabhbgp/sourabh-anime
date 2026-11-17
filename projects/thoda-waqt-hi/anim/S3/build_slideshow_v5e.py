"""Thoda Waqt S3 v5e = v5d + the remaining QA fixes for Scene 3 (worker qa23, 2026-11-17; anim/JOIN/QA-S1-S5.md,
QA-FIX-BRIEF-ALL.md). v5d (B5, B6 hard cuts) is kept. Scene clock (film = S3 + 64.417). Art: plates-qa23/ (Codex
in-place edits, only the named region pasted back on the locked plate; before/after on anim/JOIN/qafix-all.html).

  S12 S3-01b: his hand flat on the grille's upright (palm flat, fingers up) as in S3-01/S3-02, not hooked on the bar.
  S13 shot 3 re-cropped: zoom 1.05 > 1.09 on the plate's bottom edge (was 1.00 > 1.07 from the top): the thali's near
      rim ends ~1540 px (was ~1650); his head stays clear of the top bar's corners (centre top, ~170-200 px).
  S15 shot 3: the thali and her hands settle the last 8 plate px onto the desk, easing in, landing on the clink 5.78.
  S14 shot 3: after the 02ab in-between, her arms and sari slide out to the right over 6.033 to 6.55 (one layer, eased,
      smeared over its 1/48 s travel), instead of vanishing in one frame.
  S16 shot 7: the push runs on the plate's bottom edge (zoom 1.06 > 1.14): the face-down phone and its glow sit
      ~120 px higher (glow ~1500-1610 px, was ~1630-1730).
  S17 S3-08a/b: friend A laughs with OPEN eyes (features only, his locked head; mouths patch unchanged).
  B9  S3-11 and S3-10: the quilt is the grey-white diamond-stitched quilt of the S3-09 wide (S3-11 = the Codex edit,
      fist kept; S3-10 = only the quilt areas pasted, face, tear and flowered pillow untouched). Night grade = the
      plates' own light + the v5 layers, as before.
  S18 S3-11: the fist tightens on the blanket sound (39.85): ib1 (39.833, 2 fr) > mid (39.917, 2 fr) > tight from 40.0.
  N5  (clean ones) S3-08b his small smile reaches the eyes (lower lids up, features only); the S3-10 tear is bigger
      (bead 1.4x, highlight 2 to 3 px, trail wider); the 07c > 08 dissolve 0.5 s (was 0.7) so he shows twice for less
      time. Not done: the scooter in S3-12 (it is on the only road, in the foreground; raising it 150 px puts it on the
      kerb).

Output by splice (anim/JOIN/qafix_tools.splice): the changed shots' frames rendered here, their GOPs re-encoded, every
other GOP and the audio v5d's bytes.
  .venv-parler/bin/python build_slideshow_v5e.py [--fps 24|30] [--still T] [--strip T0 T1 DIR] [--frames]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow_v5d as V5D              # noqa: E402  (v5d: imports v5 as b, patches b.frame for B5/B6)

b = V5D.b
RFPS = b.RFPS
PQ = HERE / "plates-qa23"
FR = 1 / 24


def _put(name, path):
    im = Image.open(path).convert("RGB")
    b._cache[name] = (im, *b._inner(im))


# ---- plates: S12, S17, N5 smile, B9, S18 states
for n in ("S3-01b", "S3-08a", "S3-08b", "S3-10", "S3-11"):
    _put(n, PQ / f"{n}.png")
for k in ("ib1", "mid", "tight"):
    _put(f"S3-11#{k}", PQ / f"S3-11#{k}.png")
FIST = [(956 / 24 - 1e-3, "S3-11#ib1"), (958 / 24 - 1e-3, "S3-11#mid"), (960 / 24 - 1e-3, "S3-11#tight")]

# ---- S13: shot 3 on the plate's bottom edge
S3 = b.SHOTS[2]
w0, w1 = 100 / 1.05, 100 / 1.09
S3["cam"] = ([0.0, 100 - w0, w0, w0], [0.0, 100 - w1, w1, w1])

# ---- S16: shot 7 on the plate's bottom edge
S7 = b.SHOTS[6]
v0, v1 = 100 / 1.06, 100 / 1.14
S7["cam"] = ([100 - v0, 100 - v0, v0, v0], [9.0, 100 - v1, v1, v1])

# ---- N5: the 07c > 08 dissolve 0.5 s
K3D = round(b.mid("3D_in"), 3)
assert K3D in b.XDS
b.XDS[K3D] = 0.5

# ---- N5: the tear on S3-10, bigger and readable
F = b.s3_faces
F.BEAD = (F.BEAD[0] * 1.4, F.BEAD[1] * 1.4)


def draw_tear(reg, t, ox, oy):
    st = F.tear_state(t)
    if st is None:
        return reg
    Hh, Ww = reg.shape[:2]
    yy, xx = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
    xx += ox
    yy += oy
    light = np.zeros((Hh, Ww), np.float32)
    if st["u"] > 0:
        for k in np.linspace(0, st["u"], 240):
            p, _ = F._polyline_at(F.LINE, k)
            d = np.hypot(xx - p[0], yy - p[1])
            light = np.maximum(light, 0.2 * np.exp(-(d / 1.8) ** 2))
    p, v = F._polyline_at(F.LINE, st["u"])
    n = np.array([-v[1], v[0]])
    dx, dy = xx - p[0], yy - p[1]
    along, across = dx * v[0] + dy * v[1], dx * n[0] + dy * n[1]
    wx, wy = F.BEAD[0] * st["r"], F.BEAD[1] * st["r"]
    e = np.sqrt((across / wx) ** 2 + (along / wy) ** 2)
    body = np.clip((1.0 - e) * 2.5, 0, 1)
    rim = np.clip(1.0 - np.abs(e - 0.85) * 4.0, 0, 1) * (along > -0.3 * wy)
    hx, hy = p[0] - 0.35 * wx, p[1] - 0.4 * wy
    spec = np.clip(1.5 - np.hypot(xx - hx, yy - hy) / (1.3 * st["r"] + 0.6), 0, 1)
    light = np.maximum(light, 0.5 * body)
    cool = np.array([196.0, 212.0, 245.0], np.float32)
    reg *= (1.0 - 0.45 * rim)[..., None]
    reg += (cool - reg) * light[..., None]
    reg += (np.array([238.0, 244.0, 255.0], np.float32) - reg) * np.clip(spec, 0, 1)[..., None]
    return reg


F.draw_tear = draw_tear

# ---- S15 / S14: shot 3's moving layer (her arms, hands, sari + the thali)
from scipy import ndimage as ND                 # noqa: E402

_lay = {}


def _arr(name):
    return np.asarray(Image.open(b.FRAMES / f"{name}.png").convert("RGB"), np.float32)


def layers02():
    if not _lay:
        a, ab, bb = _arr("S3-02a"), _arr("S3-02ab"), _arr("S3-02b")
        h, w = a.shape[:2]
        # her (arms, hands, sari) in 02a / 02ab: where it differs from 02b (no her)
        def her(x, th=12):
            d = np.abs(x - bb).max(2) > th
            d[:, :470] = False                                   # she is on the right; the room never moves
            d = ND.binary_closing(ND.binary_opening(d, iterations=1), iterations=5)
            lab, n = ND.label(d)
            sizes = ND.sum(d, lab, range(1, n + 1))
            keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > 3000])
            holes = ND.binary_fill_holes(keep) & ~keep           # only small holes (skin close to the wood)
            hl, hn = ND.label(holes)
            hs = ND.sum(holes, hl, range(1, hn + 1))
            keep |= np.isin(hl, [i + 1 for i, s in enumerate(hs) if s < 1500])
            return ND.gaussian_filter(ND.binary_dilation(keep, iterations=2).astype(np.float32), 1.5)
        # the thali (plate px, measured on the 02a grid): one ellipse round the rim, katori and food
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        thali = (((xx - 372) / 336) ** 2 + ((yy - 1213) / 160) ** 2 <= 1).astype(np.float32)
        thali = ND.gaussian_filter(thali, 1.5)
        _lay["a"], _lay["ma"] = a, np.clip(her(a) + thali, 0, 1)[..., None]
        _lay["ab"], _lay["mab"] = ab, (her(ab) * (1 - np.clip(thali * 1.2, 0, 1)))[..., None]   # the thali stays
        _lay["b"] = bb
    return _lay


SETTLE = (5.27, 5.78, 8.0)        # S15: from, landing (the clink), plate px it comes down
SLIDE = (6.033, 6.55, 470.0)      # S14: from (02ab's last frame), gone, plate px to the right


def settle_dy(t):
    t0, t1, d = SETTLE
    if t >= t1:
        return 0.0
    u = max(0.0, (t - t0) / (t1 - t0))
    return d * (1 - u) ** 2                           # eases into the desk


def slide_dx(t):
    t0, t1, d = SLIDE
    u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    return d * (0.3 * u + 0.7 * u * u)                # moving at once (her pull back), speeding up as she turns away


def shift(img, m, dx, dy):
    """img*m moved by (dx, dy) px (sub-pixel by bilinear), returned with its moved mask."""
    sh = (dy, dx, 0)
    return ND.shift(img * m, sh, order=1, mode="constant"), ND.shift(m, sh, order=1, mode="constant")


def plate_settle(t):
    L = layers02()
    dy = round(settle_dy(t), 2)
    key = f"S3-02a#dy{dy:.2f}"
    if key not in b._cache:
        rgb, m = shift(L["a"], L["ma"], 0.0, -dy)
        out = L["a"] * (1 - m) + rgb
        _put_arr(key, out)
    return key


def plate_slide(t):
    """02b with her layer moved right by slide_dx(t); motion blur = the layer smeared along x over the distance it
    travels in a 180-degree shutter (1/48 s), premultiplied, so no stepped copies."""
    L = layers02()
    x0, x1 = slide_dx(t - 1 / 96), slide_dx(t + 1 / 96)
    blur = max(1, int(round(abs(x1 - x0))))
    key = f"S3-02b#dx{(x0 + x1) / 2:.1f}_{blur}"
    if key not in b._cache:
        pm, m = L["ab"] * L["mab"], L["mab"]
        if blur > 1:
            pm = ND.uniform_filter1d(pm, blur, axis=1, mode="constant")
            m = ND.uniform_filter1d(m, blur, axis=1, mode="constant")
        sh = (0.0, (x0 + x1) / 2, 0.0)
        rgb, mm = ND.shift(pm, sh, order=1, mode="constant"), ND.shift(m, sh, order=1, mode="constant")
        _put_arr(key, L["b"] * (1 - mm) + rgb)
    return key


def _put_arr(key, arr):
    if len([k for k in b._cache if "#d" in k]) > 40:
        for k in [k for k in b._cache if "#d" in k]:
            del b._cache[k]
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    b._cache[key] = (im, *b._inner(im))


_render_plate = b.render_plate


def render_plate(name, box, t=None):
    if t is not None:
        if name == "S3-02a" and t < SETTLE[1]:
            name = plate_settle(t)
        elif name == "S3-02b" and SLIDE[0] <= t < SLIDE[1]:
            name = plate_slide(t)
        elif name == "S3-11":
            for at, n in FIST:
                if t >= at:
                    name = n
    return _render_plate(name, box, t)


b.render_plate = render_plate
frame = b.frame      # v5d's (B5/B6 hard cuts) over v5's
OLD = HERE / ("S3-slideshow-v5d.mp4" if RFPS == 24 else f"S3-slideshow-v5d-{RFPS}fps.mp4")
OUT = HERE / ("S3-slideshow-v5e.mp4" if RFPS == 24 else f"S3-slideshow-v5e-{RFPS}fps.mp4")


def windows():
    """Scene-time spans whose picture changed (shots 2, 3, 7, the 3D_in dissolve, 10, 12, 13), with a frame margin."""
    def span(i):
        s = b.SHOTS[i - 1]
        a, e = b.vis(s["start"], s["end"], i == 1, i == len(b.SHOTS))
        return a, e
    old_x = 0.7
    out = [span(2), span(3), span(7), (K3D - old_x / 2, K3D + old_x / 2), span(10), span(12), span(13)]
    return out


def changed_frames():
    ns = set()
    for a, e in windows():
        ns.update(range(max(0, int(a * RFPS) - 1), int(e * RFPS) + 2))
    n_all = round(b.SCENE_END * RFPS)
    return sorted(n for n in ns if n < n_all)


def main():
    if "--still" in sys.argv:
        t = float(b.arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"v5e_still_{t:.3f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:05d}.png")
        return
    sys.path.insert(0, str(HERE.parent / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    print("frames to render", len(ns))
    new = {n: frame(n / RFPS) for n in ns}
    info = Q.splice(OLD, new, OUT)
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"v5e-splice-{RFPS}.json").write_text(json.dumps(dict(info, windows=windows()), indent=1,
                                                                      default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
