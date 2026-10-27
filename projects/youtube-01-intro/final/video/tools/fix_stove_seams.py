"""Close-up seams (QA hook-v5 issues 1 and 2), on the BACKGROUND copy only (the panel is never touched), plus the hk masks.
in:  assets/img/bg-stove-close-aligned.png (from align_bg.py), assets/img/v9c/hk-grip.png
out: assets/img/bg-stove-close-final.png, assets/img/mask-hk.png (1080x1920), assets/img/mask-hk-outer.png (1600x1920)
Right join (tiles): the drawn side is blurred toward the panel's depth blur, weight 1 up to the join (x 1264), fading
  to 0 at x 1414, tile rows only (canvas y < 520, fading out by 560, above the pot). The panel's right feather is about
  100 canvas px (177.8 panel px) over the tile rows, the usual 12 px lower down (pot, handle, counter).
Left join (forearm): the side's arm is bent down to meet the panel's (lower outline 441 vs 444: up to +3 px at the join,
  0 at x 536 and at y 294 / 520), then, inside the arm (y 296 to 441), the panel's own edge pixels are extended outward
  over 40 px (x 616 to 656) so the skin tone carries across the join.
"""
from PIL import Image, ImageFilter
A = "assets/img/"
bg = Image.open(A + "bg-stove-close-aligned.png").convert("RGB")
W, H = bg.size
src = Image.open(A + "v9c/hk-grip.png").convert("RGB").resize((1080, 1926), Image.LANCZOS).crop((0, 3, 1080, 1923)).resize((608, 1080), Image.LANCZOS)
ss = lambda t: 0.0 if t <= 0 else 1.0 if t >= 1 else t * t * (3 - 2 * t)

# ---- right: blur ramp
bl = bg.filter(ImageFilter.GaussianBlur(3.2))
out = bg.copy(); po, pb = out.load(), bl.load()
for y in range(0, 560):
    wy = 1.0 if y < 520 else 1 - ss((y - 520) / 40)
    for x in range(1150, 1414):
        w = wy * (1.0 if x <= 1264 else 1 - ss((x - 1264) / 150))
        if w > 0:
            a, b = po[x, y], pb[x, y]
            po[x, y] = tuple(round(a[i] * (1 - w) + b[i] * w) for i in range(3))

# ---- left: bend the side's arm down to the panel's, then carry the panel's edge colour across
ref = out.copy(); pr = ref.load()
def d(x, y):
    fx = ss((x - 536) / 120)
    if 294 <= y <= 444: gy = (y - 294) / 150
    elif 444 < y <= 520: gy = (520 - y) / 76
    else: gy = 0
    return 3.0 * fx * gy
for y in range(290, 524):
    for x in range(536, 656):
        sy = y - d(x, y); y0 = int(sy); t = sy - y0
        a, b = pr[x, y0], pr[x, min(y0 + 1, H - 1)]
        po[x, y] = tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))
ps = src.load()
for y in range(296, 442):
    e = tuple(sum(ps[k, y][i] for k in range(1, 4)) / 3 for i in range(3))
    vy = min(1.0, (y - 296) / 6, (441 - y) / 6)  # ease in and out at the outlines
    for x in range(616, 656):
        w = ss((x - 616) / 40) * vy
        a = po[x, y]; po[x, y] = tuple(round(a[i] * (1 - w) + e[i] * w) for i in range(3))
# under the left feather (x 656 to 680) the arm rows of the background copy take the panel's own pixels, so the feather
# blends panel with panel there (no tone step where the ramp starts)
for y in range(290, 450):
    vy = min(1.0, (y - 290) / 6, (449 - y) / 6)
    for x in range(656, 681):
        a, e = po[x, y], ps[x - 656, y]
        po[x, y] = tuple(round(a[i] * (1 - vy) + e[i] * vy) for i in range(3))
out.save(A + "bg-stove-close-final.png")

# ---- masks (panel px): left ramp 21.333; right ramp 177.8 over the tile rows (panel y < 924), 21.333 ending at 1077
# below panel y 995, blended between
m = Image.new("L", (1080, 1920)); pm = m.load()
mo = Image.new("L", (1600, 1920)); pmo = mo.load()
for y in range(1920):
    v = 0 if y < 924 else 1 if y > 995 else ss((y - 924) / 71)
    r0 = 899.2 * (1 - v) + 1055.667 * v  # ramp start (opaque before)
    for x in range(1080):
        l = min(1.0, x / 21.333)
        r = 1.0 if x <= r0 else max(0.0, (1077 - x) / (1077 - r0))
        a = min(l, r); pm[x, y] = round(255 * a)
        pmo[x, y] = 0 if x < 540 else round(255 * (1 - a))
    for x in range(1080, 1600): pmo[x, y] = 255
def rgba(g): im = Image.new("RGBA", g.size, (0, 0, 0, 0)); im.putalpha(g); return im
rgba(m).save(A + "mask-hk.png"); rgba(mo).save(A + "mask-hk-outer.png")
