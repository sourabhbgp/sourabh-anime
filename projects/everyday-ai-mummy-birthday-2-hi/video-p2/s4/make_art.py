# Bakes S4's text and the photo onto the drawn BLANK paper (multiply, paper pixels only: a thumb over the paper keeps
# its own pixels) and copies every S4 panel into video/assets/img/p2/. Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s4/make_art.py
# Deterministic (fixed seeds). Quads are hd panel px [TL, TR, BR, BL] (media/art/ART-MAP.md, S4).
#  - her slips (Gaegu 700, ball-pen blue #23367A at 92 percent, S3's label spec): "Class 1", "Class 3",
#    "Sourabh ka pehla card," / "Class 2"
#  - the photo: part 1's s6-photo.png (class 2 photo with the crayon lettering) cropped to the print's own aspect, aged
#    (saturation -15 percent, warm paper tint, faint sheen) and lit by the art's own grey (the lamp's gradient)
#  - the card front: "Happy Birthday Mummy" with part 1's make_photo.py crayon recipe (red #DE2424, child's jitter)
#  - the card inside: "MUMY I LUV YOU." / "SOURABH 2-B" in a seven-year-old's pencil (#55575E at 85 percent, grain)
import shutil
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"
FONT = str(ROOT / "video/assets/fonts/gaegu-700.ttf")
PHOTO = ROOT.parent / "everyday-ai-mummy-birthday-hi/video/assets/img/v8/s6-photo.png"

# v3 (Sourabh 2026-10-06: he was looking at the backs; more emotion): the *2 panels and the chest hug show only the
# plain backs of the card and the photo, so nothing is baked on them (the card-front lettering is no longer used)
PLAIN = ["untie", "ins-glue", "ins-glue-crack", "face2", "face-blink2", "face-mouth2", "chest", "idea2", "idea-set2", "phone2"]
SLIP_BOX = {"Class 3": [(281, 1386), (719, 1223), (815, 1426), (371, 1596)],
            "Class 1": [(802, 1228), (996, 1178), (1104, 1346), (879, 1421)]}
SLEEVE = [(450, 1261), (955, 1145), (988, 1254), (485, 1372)]        # the drawn slip (too small to read: 22 px cap)
# v2 (Claude, 2026-10-06): a LARGER slip drawn in code over it, tucked at the top of the sleeve, same tilt (-12.9 deg),
# 580 x 240 hd px, three lines; shot "s" (make_s4.py) is a close insert of it so the ink reads at about 50 px
BIG_SLIP_C, BIG_SLIP_WH, BIG_SLIP_ANG = (733, 1272), (580, 240), -12.9
# the boat slip is boxed in by the elephant slip and the box wall, so it cannot grow: two lines ("Class" / "1") instead
PRINT = [(490, 531), (892, 461), (962, 938), (544, 1003)]
CARD_IN = [(166, 640), (1299, 626), (1316, 1399), (129, 1420)]
BAND = {"face": [(468, 1260), (828, 1257), (828, 1311), (468, 1303)],          # measured at full size (top edge to the ruled line)
        "face-mouth": [(628, 1272), (912, 1258), (912, 1300), (628, 1318)]}    # the card changed hands: its own quad
BLUE = (0x23, 0x36, 0x7A); GREY = (0x55, 0x57, 0x5E); RED = (222, 36, 36)

def load(n): return np.asarray(Image.open(ART / f"p2s4-{n}-hd.png").convert("RGB")).astype(float)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"p2s4-{n}.png")

def coeffs(quad, w, h):
    """PIL PERSPECTIVE coefficients: output (panel) px -> input (canvas) px, canvas w x h onto quad."""
    src = [(0, 0), (w, 0), (w, h), (0, h)]; A = []; b = []
    for (X, Y), (x, y) in zip(quad, src):
        A.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y]); b.append(x)
        A.append([0, 0, 0, X, Y, 1, -y * X, -y * Y]); b.append(y)
    return np.linalg.solve(np.array(A, float), np.array(b, float))

def warp(canvas, quad, size):
    """canvas (PIL L or RGB) onto quad of a panel of size (W, H); 2x supersampled for clean edges."""
    W, H = size; q2 = [(x * 2, y * 2) for x, y in quad]
    big = canvas.transform((W * 2, H * 2), Image.PERSPECTIVE, tuple(coeffs(q2, *canvas.size)), Image.BICUBIC)
    return big.resize((W, H), Image.LANCZOS)

def quad_mask(quad, size, inset=0):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon(quad, fill=255)
    if inset: m = m.filter(ImageFilter.MinFilter(2 * inset + 1))
    return np.asarray(m, float) / 255

def qsize(q):
    w = (np.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) + np.hypot(q[2][0] - q[3][0], q[2][1] - q[3][1])) / 2
    h = (np.hypot(q[3][0] - q[0][0], q[3][1] - q[0][1]) + np.hypot(q[2][0] - q[1][0], q[2][1] - q[1][1])) / 2
    return w, h

def paper(a, lo=150):
    """light, low-chroma paper pixels (a hand over the paper keeps its own pixels)"""
    lum = a.mean(2); chroma = a.max(2) - a.min(2)
    return ((lum > lo) & (chroma < 120)).astype(float)

def ink(a, alpha, rgb, opacity):
    """multiply the ink colour onto the panel through alpha"""
    L = (alpha * opacity)[..., None]; c = np.array(rgb, float)[None, None, :] / 255
    return a * (1 - L) + a * c * L

# ---- text canvases (CW wide, the quad's own aspect, so the warp keeps the letter shapes)
CW = 1200
def glyph_line(draw_to, text, font, x, y, jitter=None, rng=None, size=100):
    """draw text at (x, y) baseline-ish; jitter = (rot deg, scale, dy px) per letter: a child's hand"""
    if not jitter:
        ImageDraw.Draw(draw_to).text((x, y), text, font=font, fill=255); return
    rot, scl, dyj = jitter
    for c in text:
        adv = font.getlength(c)
        if c != " ":
            g = Image.new("L", (size * 2, size * 2), 0)
            ImageDraw.Draw(g).text((size // 2, size // 3), c, font=font, fill=255)
            sc = rng.uniform(1 - scl, 1 + scl)
            g = g.resize((int(g.width * sc), int(g.height * sc)), Image.LANCZOS).rotate(rng.uniform(-rot, rot), Image.BICUBIC)
            draw_to.paste(Image.new("L", g.size, 255), (int(x - size // 2), int(y - size // 3 + rng.uniform(-dyj, dyj))), g)
        x += adv * 0.98 + (rng.uniform(0, size * 0.04) if c != " " else size * 0.06)

def line_width(text, font, jitter, size):
    return sum(font.getlength(c) * 0.98 + (size * 0.02 if c != " " else size * 0.06) for c in text) if jitter else font.getlength(text)

def text_canvas(lines, quad, frac, tilt=0.0, jitter=None, seed=1, lh=1.05, max_h=0.80):
    """L canvas the quad's aspect, the lines centred, the widest line `frac` of the width (or the block max_h tall)"""
    w, h = qsize(quad); CH = int(CW * h / w)
    rng = np.random.default_rng(seed)
    size = 200
    for _ in range(3):   # fit width, then height
        f = ImageFont.truetype(FONT, size)
        wmax = max(line_width(t, f, jitter, size) for t in lines)
        size = int(size * min(frac * CW / wmax, max_h * CH / (len(lines) * size * lh)))
    f = ImageFont.truetype(FONT, size)
    big = Image.new("L", (CW * 2, CH * 2), 0)
    block = len(lines) * size * lh
    for i, t in enumerate(lines):
        lw = line_width(t, f, jitter, size)
        x = CW - lw / 2; y = CH - block / 2 + i * size * lh - size * 0.18
        glyph_line(big, t, f, x, y, jitter, rng, size)
    big = big.rotate(tilt, Image.BICUBIC, center=(CW, CH))
    can = big.crop((CW // 2, CH // 2, CW // 2 + CW, CH // 2 + CH))
    bb = can.getbbox()
    return can, size, bb

def cap_px(quad, size, scale=0.75):
    """cap height in FRAME px (cover fit of a 1440 wide panel: 0.75) for a font of `size` canvas px"""
    w, _ = qsize(quad); return size * 0.61 * (w / CW) * scale

REPORT = []

def pen(a, lines, quad, frac, tilt, name, seed, lh=1.05, max_h=0.80):
    can, size, _ = text_canvas(lines, quad, frac, tilt=tilt, seed=seed, lh=lh, max_h=max_h)
    al = np.asarray(warp(can, quad, (a.shape[1], a.shape[0])), float) / 255
    rng = np.random.default_rng(seed + 100)
    al *= np.clip(0.9 + 0.1 * ndimage.gaussian_filter(rng.standard_normal(al.shape), 0.8), 0.7, 1.0)   # ball-pen skip
    al *= paper(a); REPORT.append(f"{name}: {' / '.join(lines)}: cap {cap_px(quad, size):.0f} frame px")
    return ink(a, al, BLUE, 0.92)

def pencil(a, lines, quad, frac, seed):
    can, size, _ = text_canvas(lines, quad, frac, jitter=(7, 0.08, 9), seed=seed, lh=1.25)
    m = ndimage.grey_dilation(np.asarray(can, float) / 255, size=(3, 3))
    rng = np.random.default_rng(seed)
    m = np.clip(m - 0.15 * (ndimage.gaussian_filter(rng.standard_normal(m.shape), 0.9) > 0.35), 0, 1)   # graphite grain
    grain = np.clip(0.72 + 0.35 * ndimage.gaussian_filter(rng.standard_normal(m.shape), 0.7), 0.35, 1)
    m = ndimage.gaussian_filter(m * grain, 0.6)
    al = np.asarray(warp(Image.fromarray((m * 255).astype(np.uint8)), quad, (a.shape[1], a.shape[0])), float) / 255
    al *= paper(a); REPORT.append(f"card inside: {' / '.join(lines)}: cap {cap_px(quad, size):.0f} frame px")
    return ink(a, al, GREY, 0.85)

def crayon(a, quad, name, seed=7):
    """part 1's make_photo.py recipe on the band, then warped onto it"""
    can, size, _ = text_canvas(["Happy Birthday Mummy"], quad, 0.88, jitter=(6, 0.07, 6), seed=seed, max_h=0.78)
    m = np.asarray(can, float) / 255
    rng = np.random.default_rng(seed)
    m = ndimage.grey_dilation(m, size=(5, 5)); near = ndimage.gaussian_filter(m, 1.5) > 0.12
    m = np.clip(m + ndimage.gaussian_filter(rng.standard_normal(m.shape), 1.2) * 0.35 - 0.05, 0, 1) * near
    streak = ndimage.rotate(ndimage.gaussian_filter(rng.standard_normal(m.shape), (0.6, 3.0)), 35, reshape=False, mode="reflect")
    tex = np.clip(0.80 + streak * 0.9 + ndimage.gaussian_filter(rng.standard_normal(m.shape), 0.7) * 0.35, 0.15, 1.0)
    m = np.clip(m * tex, 0, 1) * 0.92
    al = np.asarray(warp(Image.fromarray((m * 255).astype(np.uint8)), quad, (a.shape[1], a.shape[0])), float) / 255
    al *= paper(a, 130)
    REPORT.append(f"{name} card front: cap {cap_px(quad, size):.0f} frame px")
    L = al[..., None]; shade = np.clip(a.mean(2, keepdims=True) / 235, 0.6, 1.05)
    return a * (1 - L) + (np.array(RED, float)[None, None, :] * shade) * L

def slip_quad(c, wh, ang):
    u = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))]); v = np.array([-u[1], u[0]])
    c = np.array(c, float); w, h = wh[0] / 2, wh[1] / 2
    return [tuple(c - w * u - h * v), tuple(c + w * u - h * v), tuple(c + w * u + h * v), tuple(c - w * u + h * v)]

def draw_slip(a, quad, seed=5):
    """a blank paper slip drawn in the art's manner: warm lamp-lit paper (the drawn slip's own colours, lighter to the
    left where the lamp is), a 3 px dark ink outline, a soft contact shadow, a strip of clear tape over the top edge"""
    H, W = a.shape[:2]; S = 2
    q2 = [(x * S, y * S) for x, y in quad]
    def poly(q, width=0):
        m = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(m)
        d.polygon(q, fill=255) if not width else d.line(q + [q[0]], fill=255, width=width, joint="curve")
        return np.asarray(m.resize((W, H), Image.LANCZOS), float) / 255
    fill = poly(q2)
    sh = ndimage.gaussian_filter(np.roll(np.roll(fill, 9, 0), 5, 1), 7) * (1 - fill)
    a = a * (1 - 0.45 * sh[..., None])
    yy, xx = np.mgrid[0:H, 0:W]
    (x0, y0), (x1, y1) = quad[0], quad[1]
    t = np.clip(((xx - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
    c0, c1 = np.array([244, 199, 155.]), np.array([226, 178, 142.])
    col = c0 * (1 - t[..., None]) + c1 * t[..., None]
    rng = np.random.default_rng(seed)
    col = col * (1 + 0.012 * ndimage.gaussian_filter(rng.standard_normal((H, W)), 2))[..., None]   # paper tooth
    a = a * (1 - fill[..., None]) + col * fill[..., None]
    # clear tape across the top edge, middle
    cx, cy = (np.array(quad[0]) + np.array(quad[1])) / 2; u = (np.array(quad[1]) - np.array(quad[0])); u /= np.linalg.norm(u); v = np.array([-u[1], u[0]])
    tq = [tuple((np.array([cx, cy]) + du * u + dv * v) * S) for du, dv in ((-70, -26), (70, -26), (70, 26), (-70, 26))]
    tape = poly(tq) * 0.30
    a = a * (1 - tape[..., None]) + np.array([255, 246, 232.]) * tape[..., None]
    edge = poly(tq, 2) * 0.25; a = a * (1 - edge[..., None]) + 255 * edge[..., None]
    line = poly(q2, 6); a = a * (1 - line[..., None]) + np.array([44, 24, 24.]) * line[..., None]
    return a

def photo(a):
    W, H = a.shape[1], a.shape[0]
    w, h = qsize(PRINT); asp = w / h
    src = Image.open(PHOTO).convert("RGB"); sw, sh = src.size
    ch = int(sw / asp); y0 = 120
    p = np.asarray(src.crop((0, y0, sw, y0 + ch)), float)
    g = p.mean(2, keepdims=True); p = g + (p - g) * 0.85                          # saturation -15 percent
    p = p * np.array([1.03, 1.0, 0.90])[None, None, :] + np.array([6, 3, 0])       # warm paper tint
    yy, xx = np.mgrid[0:p.shape[0], 0:p.shape[1]]
    sheen = np.exp(-(((xx / p.shape[1] - yy / p.shape[0] * 0.6) - 0.35) / 0.18) ** 2) * 14   # soft matte sheen, diagonal
    p = p * 0.94 + sheen[..., None]
    pw = np.asarray(warp(Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)), PRINT, (W, H)), float)
    inside = quad_mask(PRINT, (W, H))
    grey = inside * ((a[..., 0] - a[..., 2]) < 80)                                # the drawn grey, not his thumbs
    grey = ndimage.binary_closing(grey > 0.5, iterations=2) * (inside > 0.5)
    grey = ndimage.binary_opening(grey, iterations=1).astype(float)
    # the lamp's light as the art drew it on the grey: smoothed colour of the grey, normalised
    lit = np.stack([ndimage.gaussian_filter(a[..., c] * grey, 30) / np.maximum(ndimage.gaussian_filter(grey, 30), 1e-3) for c in range(3)], -1)
    ref = np.percentile(lit[grey > 0.5].mean(1), 92)
    light = np.clip(lit / ref, 0.45, 1.05) * np.array([1.0, 0.97, 0.90])[None, None, :] * 0.96
    m = ndimage.gaussian_filter(grey, 0.8)[..., None]
    REPORT.append(f"photo: crop 1440x{ch} from y {y0} (print aspect {asp:.2f}), print {w * .75:.0f}x{h * .75:.0f} frame px")
    return a * (1 - m) + (pw * light) * m

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n in PLAIN: shutil.copy(ART / f"p2s4-{n}-hd.png", OUT / f"p2s4-{n}.png")
    for n, tilt, seed in (("ins-box", 0, 0), ("ins-elephant", 0, 0)):   # slips pixel-identical in both: same text
        a = load(n)
        a = pen(a, ["Class 3"], SLIP_BOX["Class 3"], 0.75, 2.0, f"{n} Class 3", 11)
        a = pen(a, ["Class", "1"], SLIP_BOX["Class 1"], 0.90, -1.5, f"{n} Class 1", 12, lh=0.90, max_h=0.98)
        save(a, n)
    a = load("ins-photo"); a = photo(a)
    big = slip_quad(BIG_SLIP_C, BIG_SLIP_WH, BIG_SLIP_ANG); a = draw_slip(a, big)
    inner = slip_quad(BIG_SLIP_C, (BIG_SLIP_WH[0] - 40, BIG_SLIP_WH[1] - 30), BIG_SLIP_ANG)   # write inside the margins
    a = pen(a, ["Sourabh ka", "pehla card,", "Class 2"], inner, 0.88, 0.8, "sleeve slip (wide shot; close insert x1.66)", 13, lh=0.98, max_h=0.94)
    REPORT.append("big slip quad " + " ".join(f"{x:.0f},{y:.0f}" for x, y in big)); save(a, "ins-photo")
    a = load("ins-card"); a = pencil(a, ["MUMY I LUV YOU.", "SOURABH 2-B"], CARD_IN, 0.82, 21); save(a, "ins-card")
    print("\n".join(REPORT))
