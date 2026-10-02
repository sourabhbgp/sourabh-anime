"""Bake the crayon lettering "Happy Birthday Mummy" onto the class 2 photo's card band.

In:  brand/characters/beta-class2-photo.png (1440x2564)
Out: video/assets/img/v8/s6-photo.png (derived, not in git)
Run from the project dir: /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-v8/s6/make_photo.py
Band on the hd photo (frame space x 4/3): top edge (260,1088) to (1345,1210), ruled line (240,1295) to (1320,1410);
centre about (790,1250), tilted 6.4 degrees down to the right. A child's hand: each letter a little rotated and
off the baseline (fixed seed), waxy grain with paper showing through, a second lighter pass.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = "/Users/sourabh/Desktop/instagram-brand/"
SRC = ROOT + "brand/characters/beta-class2-photo.png"
OUT = ROOT + "projects/everyday-ai-mummy-birthday-hi/video/assets/img/v8/s6-photo.png"
FONT = ROOT + "projects/everyday-ai-mummy-birthday-hi/video/assets/fonts/gaegu-700.ttf"
TEXT = "Happy Birthday Mummy"
CX, CY, ANG = 792, 1252, 6.4      # band centre and tilt on the hd photo
SIZE = 104                       # font px on the hd photo (line about 90 px = about 68 px in the frame)
RED = np.array([222, 36, 36], float)

rng = np.random.default_rng(7)
photo = Image.open(SRC).convert("RGB")
W, H = photo.size

# 1. letters on a flat canvas, each jittered like a seven-year-old's hand
font = ImageFont.truetype(FONT, SIZE)
cw, ch = 1400, 300
canvas = Image.new("L", (cw, ch), 0)
x = 40.0
for c in TEXT:
    adv = font.getlength(c)
    if c != " ":
        g = Image.new("L", (SIZE * 2, SIZE * 2), 0)
        ImageDraw.Draw(g).text((SIZE // 2, SIZE // 3), c, font=font, fill=255)
        rot = rng.uniform(-6, 6)
        sc = rng.uniform(0.94, 1.08)
        g = g.resize((int(g.width * sc), int(g.height * sc)), Image.LANCZOS).rotate(rot, Image.BICUBIC)
        dy = rng.uniform(-6, 6)
        canvas.paste(Image.new("L", g.size, 255), (int(x - SIZE // 2), int(60 + dy)), g)
    x += adv * 0.98 + (rng.uniform(0, 4) if c != " " else 6)
bbox = canvas.getbbox()
canvas = canvas.crop(bbox)
m = np.asarray(canvas, float) / 255.0
m = ndimage.grey_dilation(m, size=(3, 3))                     # broad crayon stroke
near = ndimage.gaussian_filter(m, 1.5) > 0.12                 # rough edges only next to the letters

# 2. crayon: rough edges, waxy streaks with paper showing through
edge = ndimage.gaussian_filter(rng.standard_normal(m.shape), 1.2)
m = np.clip(m + edge * 0.35 - 0.05, 0, 1) * near
streak = ndimage.gaussian_filter(rng.standard_normal(m.shape), (0.6, 3.0))     # horizontal-ish wax streaks
streak = ndimage.rotate(streak, 35, reshape=False, mode="reflect")
grain = ndimage.gaussian_filter(rng.standard_normal(m.shape), 0.7)
tex = np.clip(0.80 + streak * 0.9 + grain * 0.35, 0.15, 1.0)
alpha = np.clip(m * tex, 0, 1) * 0.92

# 3. rotate to the band and place it, centred on the band
a_img = Image.fromarray((alpha * 255).astype(np.uint8)).rotate(-ANG, Image.BICUBIC, expand=True)
layer = np.zeros((H, W), float)
ax, ay = CX - a_img.width // 2, CY - a_img.height // 2
A = np.asarray(a_img, float) / 255.0
layer[ay:ay + A.shape[0], ax:ax + A.shape[1]] = A
# second, lighter pass offset by 2 px (crayon gone over twice)
layer2 = np.roll(np.roll(layer, 2, 0), -2, 1) * 0.35
layer = np.clip(layer + layer2 * (1 - layer), 0, 1)

# 4. multiply-like blend onto the paper (keeps the paper's light and shade)
p = np.asarray(photo, float)
shade = p.mean(axis=2, keepdims=True) / 235.0          # paper brightness
col = RED[None, None, :] * np.clip(shade, 0.6, 1.05)
L = layer[..., None]
out = p * (1 - L) + col * L
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(OUT)
print("text box", a_img.size, "at", ax, ay, "->", OUT)
