"""gif2 face merge fix (worker kgif2, 2026-11-17, Sourabh's note: lower face read as a soft smudged patch, jaw broken).
Rules: her 'closed' = P1's own pixels (P1 draws her with the closed smile). His P1 mouth is the OPEN grin, so his
'closed' is pasted like any state.
Other states: paste ONLY the mouth itself: alpha = where the aligned state differs from P1 (both mouths' strokes, the
new mouth's interior), closed + filled, grown 2 px, feathered 1 px, and only inside the skin (2 px off the jaw line), so
the jaw/cheek outline, skin and line sharpness stay P1's own. Tone matched on the paste ring; light unsharp on the state
to match P1's line sharpness (it is a resampled Codex crop).
"""
import numpy as np, cv2
from scipy import ndimage as nd

def skin_inside(crop, cx, cy):
    skin = (crop[..., 0] > 150) & (crop[..., 0] - crop[..., 2] > 45) & (crop[..., 1] > 90)
    lab, _ = nd.label(skin)
    ids = set(lab[int(cy) - 15:int(cy) + 16, int(cx) - 25:int(cx) + 26].ravel()) - {0}
    inside = nd.binary_fill_holes(nd.binary_closing(np.isin(lab, list(ids)), iterations=2))
    return nd.binary_erosion(inside, iterations=2)

def sharpen(a, amt=0.6, sig=1.0):
    b = np.stack([nd.gaussian_filter(a[..., k], sig) for k in range(3)], -1)
    return np.clip(a + amt * (a - b), 0, 255)

def mouth_alpha(state, plate, cx, cy, rx, ry, thr=26):
    """state, plate: same-size crops; (cx, cy) mouth centre; (rx, ry) window radii."""
    h, w = plate.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    win = np.hypot((xx - cx) / rx, (yy - cy) / ry) < 1
    d = nd.gaussian_filter(np.abs(state - plate).max(2), 0.8)
    m = (d > thr) & win
    m = nd.binary_closing(m, iterations=3)
    m = nd.binary_fill_holes(m)
    lab, n = nd.label(m)
    if n:
        sz = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 25])
    m = nd.binary_dilation(m, iterations=2) & skin_inside(plate, cx, cy)
    return np.clip(nd.gaussian_filter(m.astype(np.float32), 1.0) * 1.25, 0, 1)

def mouth_pixels(crop, cx, cy, rx, ry, tol=38):
    """the mouth itself: non-skin pixels in the window that are CONNECTED to the mouth core (lips, teeth, inside),
    holes filled; separate strokes (jaw, cheek, chin, hair) are never taken."""
    h, w = crop.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    win = np.hypot((xx - cx) / rx, (yy - cy) / ry) < 1
    ring = win & ~(np.hypot((xx - cx) / (rx * .6), (yy - cy) / (ry * .6)) < 1)
    skin = np.median(crop[ring], 0)
    m = (np.abs(crop - skin).max(2) > tol) & win
    core = np.hypot((xx - cx) / (rx * .4), (yy - cy) / (ry * .4)) < 1
    lab, n = nd.label(m)
    keep = set(np.unique(lab[core & m]).tolist()) - {0}
    m = np.isin(lab, list(keep))
    return nd.binary_fill_holes(nd.binary_closing(m, iterations=1)) & win

LINE_MUM = np.array([168., 96., 74.])      # her P1 lip line (sampled: P1's closed smile, darkest strokes)
def restyle_mum(state, cx, cy, rx, ry):
    """her open mouths in P1's own lip style: soft brown-pink outer lip line (no black ring), dark only at the
    opening, softer (less saturated) inside, no grey-blue ring."""
    st = state.copy()
    M = mouth_pixels(st, cx, cy, rx, ry)
    lum = st.mean(2)
    outer = M & ~nd.binary_erosion(M, iterations=2)
    blue = M & ((st.max(2) - st.min(2)) < 55) & (lum > 70) & (lum < 212)        # the grey-blue ring (low saturation)
    blue = nd.binary_dilation(blue, iterations=1) & M & (lum > 60) & ~(lum > 212)
    dark = M & (lum < 115)
    red = M & (st[..., 0] > 140) & (st[..., 1] < 120) & ~dark
    a = lambda m, c, w: np.where(m[..., None], st * (1 - w) + np.asarray(c, np.float32) * w, st)
    st = a(blue, (205., 128., 112.), 1.0)                                   # ring -> soft lip pink
    st = a(dark & outer, LINE_MUM, 0.85)                                    # outer line -> P1's lip brown
    st = a(dark & ~outer, (92., 38., 36.), 0.7)                             # the opening: dark red-brown, not black
    st = a(red, (214., 122., 112.), 0.45)                                   # inside: P1's softer pink
    th = M & (lum > 215)
    st = a(th, (246., 236., 226.), 0.5)                                     # teeth warm white
    return st

def native_paste(plate, state, cx, cy, rx, ry):
    """P1's own mouth inpainted away with P1's own skin, then ONLY the state's mouth pixels on top (1 px soft edge)."""
    h, w = plate.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    inside = skin_inside(plate, cx, cy)
    win = np.hypot((xx - cx) / rx, (yy - cy) / ry) < 1
    skin = np.median(plate[win & inside & ~mouth_pixels(plate, cx, cy, rx, ry, tol=20)], 0)
    inner = np.hypot((xx - cx) / (rx * .6), (yy - cy) / (ry * .62)) < 1
    dd = np.abs(plate - skin).max(2)
    lines = nd.binary_dilation(dd > 70, iterations=2)          # every real line (jaw, lips) and its anti-alias
    marks = (dd > 16) & inner & (yy > cy + 3)
    lab, n = nd.label(marks)                       # only small, faint, isolated marks (old chin shading), never lines
    if n:
        sz = nd.sum(marks, lab, range(1, n + 1))
        touch = set(np.unique(lab[lines]).tolist())
        marks = np.isin(lab, [i + 1 for i, s_ in enumerate(sz) if s_ < 40 and (i + 1) not in touch])
    mouthzone = np.hypot((xx - cx) / (rx * .8), (yy - cy) / (ry * .72)) < 1      # the mouth, never the jaw or hair
    old = nd.binary_dilation((mouth_pixels(plate, cx, cy, rx, ry, tol=20) & mouthzone) | marks, iterations=2) & mouthzone
    clean = cv2.inpaint(np.clip(plate, 0, 255).astype(np.uint8), old.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA).astype(np.float32)
    new = mouth_pixels(state, cx, cy, rx, ry) & (np.hypot((xx - cx) / (rx * .8), (yy - cy) / (ry * .66)) < 1)
    al = np.clip(nd.gaussian_filter(nd.binary_dilation(new, iterations=1).astype(np.float32), 0.7) * 1.2, 0, 1)
    return clean * (1 - al[..., None]) + state * al[..., None], np.maximum(old, al > 0.02)

def blend(plate, state, al):
    ring = (al > 0.05) & (al < 0.7)
    if ring.sum() > 20:
        state = state + (plate[ring] - state[ring]).mean(0)
    return plate * (1 - al[..., None]) + state * al[..., None]

def install(BG, KC):
    SC = KC.SC
    _cache = {}

    def with_mouths(name, t):
        P = KC.plate(name).copy()
        for face, ch in KC.CHART.get(name, []):
            st = ch(t)
            if not st:
                continue
            sp = KC.state_patch(face, st)
            if sp is None:
                continue
            rgb, _, x, y, _ = sp
            s = rgb.shape[0]
            k = (face, st)
            crop = P[y:y + s, x:x + s]
            if k not in _cache:
                cx, cy = (v * SC * KC.AL[KC.FB[face][0]]["s"] for v in KC.MOUTH[face])
                _cache[k] = native_paste(crop, sharpen(rgb), cx, cy, s * 0.27, s * 0.21)[0]
            P[y:y + s, x:x + s] = _cache[k]
        return P
    KC.with_mouths = with_mouths

    orig = BG.mum_patch
    def mum_patch(st):
        r = orig(st)
        if r is None:
            return None
        big, _ = r
        mx, my = BG.MOUTH_MUM
        x0, y0, x1, y1 = int(mx - 70), int(my - 60), int(mx + 70), int(my + 60)
        res, chg = native_paste(BG.P1[y0:y1, x0:x1], restyle_mum(sharpen(big[y0:y1, x0:x1], 0.3), mx - x0, my - y0, 42, 34),
                                mx - x0, my - y0, 42, 34)
        out = BG.P1.copy(); out[y0:y1, x0:x1] = res
        al = np.zeros(big.shape[:2], np.float32)
        al[y0:y1, x0:x1] = np.clip(nd.gaussian_filter(nd.binary_dilation(chg, iterations=1).astype(np.float32), 0.6) * 1.3, 0, 1)
        return out, al[..., None]
    BG.mum_patch = mum_patch
