# S4 v5 (CARD REWORK, STORYBOARD-v5.md): bakes S4's text and composites onto the drawn BLANK paper and copies every
# S4 panel into video/assets/img/p2/. Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s4/make_art.py
# Deterministic (fixed seeds). Quads are hd panel px [TL, TR, BR, BL], measured on the hd panels (2026-10-07).
#  - her slips on the box (Gaegu 700, ball-pen blue #23367A at 92 percent): "Class 1", "Class 3" (v4, unchanged)
#  - PRINT front (CARD-ASSETS, LETTER=1: media/art/card/print-front.png, P1 s6-photo with the crayon lettering) on the
#    drawn grey of the print in `p2s4-ins-photo-noslip` (baked) and `p2s4-print` (a 2x RGBA overlay: shot 4 pushes into
#    the grin to about 2.4x, so the photo is its own sharp layer; placement + match data go to s4/print-ov.json)
#  - OLD CARD (aged) under the clear sleeve in `p2s4-ins-photo-noslip`, lit by the drawn paper, the sleeve's drawn
#    highlights laid back on top
#  - PRINT back: her words "Mera Sourabh, Class 2." / "Pehla card." in her hand on the drawn back of `p2s4-print-back`
#    (three lines here, so the cap height reaches 48 frame px at phone size; the words are the same)
#  - the full-frame photo (shots 5, 7, 13): P1 s6-photo copied as p2s4-photo.png
import json, shutil
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"; CARD = ART / "card"
FONT = str(ROOT / "video/assets/fonts/gaegu-700.ttf")
PHOTO = ROOT.parent / "everyday-ai-mummy-birthday-hi/video/assets/img/v8/s6-photo.png"   # = CARD-ASSETS LETTER=1

# v4's emotion panels (Sourabh 2026-10-06: card and photo face HIM, their plain backs toward us) and the flashback
PLAIN = ["untie", "face2", "face-blink2", "face-mouth2", "idea2", "idea-set2", "phone2", "fb-hold", "fb-take", "fb-hug"]
SLIP_BOX = {"Class 3": [(281, 1386), (719, 1223), (815, 1426), (371, 1596)],
            "Class 1": [(802, 1228), (996, 1178), (1104, 1346), (879, 1421)]}
PRINT_NS = [(490, 531), (892, 461), (962, 938), (544, 1003)]          # print picture (drawn grey), p2s4-ins-photo-noslip
SLEEVE_CARD = [(296, 1369), (1049, 1239), (1268, 1822), (427, 1999)]  # the card under the clear sleeve, same panel
PRINT_PR = [(420, 647), (1022, 578), (1115, 1470), (508, 1543)]       # print picture (drawn grey), p2s4-print
PR_BOX = (380, 540, 1150, 1580)                                       # overlay crop (hd px) round PRINT_PR
BACK = [(416, 543), (1157, 605), (1030, 1662), (343, 1604)]           # the print's back (drawn paper), p2s4-print-back
GRIN = (775, 769)                                                     # the child's grin in s6-photo px
BLUE = (0x23, 0x36, 0x7A)

def load(n): return np.asarray(Image.open(ART / f"p2s4-{n}-hd.png").convert("RGB")).astype(float)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"p2s4-{n}.png")

def coeffs(quad, w, h):
    """PIL PERSPECTIVE coefficients: output (panel) px -> input (canvas) px, canvas w x h onto quad."""
    src = [(0, 0), (w, 0), (w, h), (0, h)]; A = []; b = []
    for (X, Y), (x, y) in zip(quad, src):
        A.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y]); b.append(x)
        A.append([0, 0, 0, X, Y, 1, -y * X, -y * Y]); b.append(y)
    return np.linalg.solve(np.array(A, float), np.array(b, float))

def homog(src, dst):
    """3x3 H with dst ~ H src (4 point pairs)"""
    A = []; b = []
    for (x, y), (X, Y) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -x * X, -y * X]); b.append(X)
        A.append([0, 0, 0, x, y, 1, -x * Y, -y * Y]); b.append(Y)
    h = np.linalg.solve(np.array(A, float), np.array(b, float)); return np.append(h, 1).reshape(3, 3)

def warp(canvas, quad, size):
    """canvas (PIL L, RGB or RGBA) onto quad of a panel of size (W, H); 2x supersampled for clean edges."""
    W, H = size; q2 = [(x * 2, y * 2) for x, y in quad]
    big = canvas.transform((W * 2, H * 2), Image.PERSPECTIVE, tuple(coeffs(q2, *canvas.size)), Image.BICUBIC)
    return big.resize((W, H), Image.LANCZOS)

def quad_mask(quad, size):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon(quad, fill=255)
    return np.asarray(m, float) / 255

def qsize(q):
    w = (np.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) + np.hypot(q[2][0] - q[3][0], q[2][1] - q[3][1])) / 2
    h = (np.hypot(q[3][0] - q[0][0], q[3][1] - q[0][1]) + np.hypot(q[2][0] - q[1][0], q[2][1] - q[1][1])) / 2
    return w, h

def subquad(q, u0, u1, v0, v1):
    """bilinear sub-quad of q (u along TL->TR, v along TL->BL)"""
    P = [np.array(p, float) for p in q]
    def at(u, v): return tuple((1 - v) * ((1 - u) * P[0] + u * P[1]) + v * ((1 - u) * P[3] + u * P[2]))
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]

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

def text_canvas(lines, quad, frac, tilt=0.0, jitter=None, seed=1, lh=1.05, max_h=0.80, offs=None):
    """L canvas the quad's aspect, the lines centred (offs: per-line x offset, fraction of CW), the widest line `frac`
    of the width (or the block max_h tall)"""
    w, h = qsize(quad); CH = int(CW * h / w)
    rng = np.random.default_rng(seed)
    size = 200
    for _ in range(3):
        f = ImageFont.truetype(FONT, size)
        wmax = max(line_width(t, f, jitter, size) for t in lines)
        size = int(size * min(frac * CW / wmax, max_h * CH / (len(lines) * size * lh)))
    f = ImageFont.truetype(FONT, size)
    big = Image.new("L", (CW * 2, CH * 2), 0)
    block = len(lines) * size * lh
    for i, t in enumerate(lines):
        lw = line_width(t, f, jitter, size)
        x = CW - lw / 2 + (offs[i] * CW if offs else 0); y = CH - block / 2 + i * size * lh - size * 0.18
        glyph_line(big, t, f, x, y, jitter, rng, size)
    big = big.rotate(tilt, Image.BICUBIC, center=(CW, CH))
    can = big.crop((CW // 2, CH // 2, CW // 2 + CW, CH // 2 + CH))
    return can, size

def cap_px(quad, size, scale=0.75):
    """cap height in FRAME px (cover fit of a 1440 wide panel: 0.75) for a font of `size` canvas px"""
    w, _ = qsize(quad); return size * 0.61 * (w / CW) * scale

REPORT = []

def pen(a, lines, quad, frac, tilt, name, seed, lh=1.05, max_h=0.80, jitter=None, offs=None):
    can, size = text_canvas(lines, quad, frac, tilt=tilt, seed=seed, lh=lh, max_h=max_h, jitter=jitter, offs=offs)
    al = np.asarray(warp(can, quad, (a.shape[1], a.shape[0])), float) / 255
    rng = np.random.default_rng(seed + 100)
    al *= np.clip(0.9 + 0.1 * ndimage.gaussian_filter(rng.standard_normal(al.shape), 0.8), 0.7, 1.0)   # ball-pen skip
    al *= paper(a); REPORT.append(f"{name}: {' / '.join(lines)}: cap {cap_px(quad, size):.0f} frame px at 1.00")
    return ink(a, al, BLUE, 0.92)

# ---- PRINT front: the picture area of print-front.png (inside its 64 px white border), cropped to the drawn quad's
# aspect from the top (the face and the lettering kept; a little grass off the bottom)
def print_picture(quad):
    pf = Image.open(CARD / "print-front.png").convert("RGB")
    w, h = qsize(quad); bw = pf.width - 128; bh = int(round(bw * h / w))
    return pf.crop((64, 64, 64 + bw, 64 + bh)), (bw, bh)

def drawn_grey(a, quad):
    """the art's blank grey picture area inside quad (not his thumbs), and the lamp light the art drew on it"""
    H, W = a.shape[:2]; inside = quad_mask(quad, (W, H))
    grey = inside * ((a.max(2) - a.min(2)) < 60) * (a.mean(2) > 90)
    grey = ndimage.binary_closing(grey > 0.5, iterations=2) * (inside > 0.5)
    grey = ndimage.binary_opening(grey, iterations=1).astype(float)
    lit = np.stack([ndimage.gaussian_filter(a[..., c] * grey, 30) / np.maximum(ndimage.gaussian_filter(grey, 30), 1e-3) for c in range(3)], -1)
    ref = np.percentile(lit[grey > 0.5].mean(1), 92)
    light = np.clip(lit / ref, 0.45, 1.05) * np.array([1.0, 0.97, 0.90])[None, None, :] * 0.96
    return grey, light

def print_on(a, quad, name):
    pic, (bw, bh) = print_picture(quad)
    H, W = a.shape[:2]
    pw = np.asarray(warp(pic, quad, (W, H)), float)
    grey, light = drawn_grey(a, quad)
    m = ndimage.gaussian_filter(grey, 0.8)[..., None]
    REPORT.append(f"{name}: print-front picture {bw}x{bh} onto {qsize(quad)[0]:.0f}x{qsize(quad)[1]:.0f} hd px")
    return a * (1 - m) + (pw * light) * m

def print_overlay(a, quad, box, k=2):
    """RGBA overlay of the print picture at k x the hd panel, cropped to box; returns (image, match data)"""
    x0, y0, x1, y1 = box
    crop = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8)).resize(((x1 - x0) * k, (y1 - y0) * k), Image.BICUBIC)
    c = np.asarray(crop, float)
    q = [((x - x0) * k, (y - y0) * k) for x, y in quad]
    pic, (bw, bh) = print_picture(quad)
    pw = np.asarray(warp(pic, q, (c.shape[1], c.shape[0])), float)
    grey, light = drawn_grey(c, q)
    al = ndimage.gaussian_filter(grey, 0.8 * k)
    rgba = np.dstack([np.clip(pw * light, 0, 255), al * 255]).astype(np.uint8)
    # photo px -> hd panel px: the picture shows s6-photo x 0..1440, y 140..140 + 1440 * bh / bw (print-front's crop)
    s6w = Image.open(PHOTO).width; ph = s6w * bh / bw
    Hm = homog([(0, 140), (s6w, 140), (s6w, 140 + ph), (0, 140 + ph)], quad)
    g = np.array([GRIN[0], GRIN[1], 1.0]); gp = Hm @ g; gp = gp[:2] / gp[2]
    eps = 20.0; J = np.zeros((2, 2))
    for i in range(2):
        d = g.copy(); d[i] += eps; dp = Hm @ d; J[:, i] = (dp[:2] / dp[2] - gp) / eps
    scale = np.sqrt(abs(np.linalg.det(J))); ang = np.degrees(np.arctan2(J[1, 0] - J[0, 1], J[0, 0] + J[1, 1]))
    REPORT.append(f"print overlay {rgba.shape[1]}x{rgba.shape[0]} (x{k}); grin at panel {gp[0]:.0f},{gp[1]:.0f}; photo->panel scale {scale:.4f}, angle {ang:.2f} deg")
    return Image.fromarray(rgba, "RGBA"), {"box": list(box), "grin_panel": [float(gp[0]), float(gp[1])], "photo_to_panel_scale": float(scale),
                                          "angle_deg": float(ang), "grin_photo": list(GRIN), "photo_size": list(Image.open(PHOTO).size)}

def sleeve_card(a):
    """OLD CARD (aged) under the clear sleeve: lit by the drawn paper's light, the sleeve's white highlights on top,
    a faint plastic veil"""
    H, W = a.shape[:2]
    card = Image.open(CARD / "card-old-aged.png").convert("RGBA")
    cw = np.asarray(warp(card, SLEEVE_CARD, (W, H)), float)
    rgb, al = cw[..., :3], cw[..., 3] / 255
    inside = quad_mask(SLEEVE_CARD, (W, H))
    lum = a.mean(2); chroma = a.max(2) - a.min(2)
    pap = (inside > 0.5) & (lum > 170) & (chroma < 110) & (chroma > 25)      # drawn cream paper (not ink, not the white highlights)
    lit = ndimage.gaussian_filter(lum * pap, 40) / np.maximum(ndimage.gaussian_filter(pap.astype(float), 40), 1e-3)
    ref = np.percentile(lit[pap], 90)
    light = np.clip(lit / ref, 0.55, 1.04)[..., None] * np.array([1.0, 0.97, 0.92])[None, None, :]
    out = a * (1 - al[..., None]) + rgb * light * al[..., None]
    veil = 0.07 * al[..., None]; out = out * (1 - veil) + np.array([228, 226, 235.])[None, None, :] * veil
    hl = np.clip((lum - 228) / 22, 0, 1) * (chroma < 38) * (inside > 0.5)
    hl = ndimage.gaussian_filter(hl, 0.7)[..., None] * 0.85
    out = out * (1 - hl) + a * hl
    REPORT.append(f"sleeve card: card-old-aged onto {qsize(SLEEVE_CARD)[0]:.0f}x{qsize(SLEEVE_CARD)[1]:.0f} hd px")
    return out

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n in PLAIN: shutil.copy(ART / f"p2s4-{n}-hd.png", OUT / f"p2s4-{n}.png")
    for n in ("ins-box", "ins-elephant"):   # 2026-10-07 (v5b): the art agent REMOVED the slips (no "Class" labels on screen): copy only
        shutil.copy(ART / f"p2s4-{n}-hd.png", OUT / f"p2s4-{n}.png"); continue
        a = load(n)
        a = pen(a, ["Class 3"], SLIP_BOX["Class 3"], 0.75, 2.0, f"{n} Class 3", 11)
        a = pen(a, ["Class", "1"], SLIP_BOX["Class 1"], 0.90, -1.5, f"{n} Class 1", 12, lh=0.90, max_h=0.98)
        save(a, n)
    a = load("ins-photo-noslip"); a = print_on(a, PRINT_NS, "noslip print"); a = sleeve_card(a); save(a, "ins-photo-noslip")
    a = load("print"); shutil.copy(ART / "p2s4-print-hd.png", OUT / "p2s4-print.png")
    ov, info = print_overlay(a, PRINT_PR, PR_BOX); ov.save(OUT / "p2s4-print-ov.png")
    info["panel_h"] = a.shape[0]
    a = load("print-back")
    tq = subquad(BACK, 0.03, 0.97, 0.10, 0.60)
    a = pen(a, ["Mera Sourabh,", "Class 2.", "Pehla card."], tq, 0.97, 2.0, "print back", 31, lh=1.12, max_h=0.92,
            offs=[0.0, -0.08, 0.03], jitter=(2.5, 0.03, 3))
    save(a, "print-back")
    info["back_words_panel"] = [float(np.mean([p[0] for p in tq])), float(np.mean([p[1] for p in tq]))]
    shutil.copy(PHOTO, OUT / "p2s4-photo.png")
    (HERE / "print-ov.json").write_text(json.dumps(info, indent=1) + "\n")
    print("\n".join(REPORT))
