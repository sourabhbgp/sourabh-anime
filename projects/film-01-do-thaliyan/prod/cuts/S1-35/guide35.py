"""rough in-between guide (A3 -> A4) for cell 4: A4's dhoti above the hem + shins/feet drawn as flat shapes at the
halfway positions (planted heel 515 on ground 459; swing foot lifted forward). A guide for Codex only, never comped."""
import numpy as np
from PIL import Image, ImageDraw
X0, Y0, CW, CH = 772, 516, 764, 508
sheet = Image.open('prod/cuts/S1-35/legsA-raw.png').convert('RGBA')
c4 = sheet.crop((X0, Y0, X0 + CW, Y0 + CH)); a = np.asarray(c4).copy()
SKIN, SHADE, INK, SOLE, STRAP = (196, 122, 70, 255), (168, 98, 56, 255), (45, 30, 25, 255), (62, 50, 46, 255), (80, 64, 58, 255)
g = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
def shin(knee, ankle, wk=58, wa=34, col=SKIN):
    (kx, ky), (ax, ay) = knee, ankle; v = np.array([ax - kx, ay - ky], float); n = np.array([-v[1], v[0]]) / np.linalg.norm(v)
    pts = [tuple(np.array(knee) + n * wk / 2), tuple(np.array(knee) - n * wk / 2), tuple(np.array(ankle) - n * wa / 2), tuple(np.array(ankle) + n * wa / 2)]
    d.polygon(pts, fill=col, outline=INK, width=3)
def foot(heel, toe, lift_toe=0, col=SKIN):
    (hx, hy), (tx, ty) = heel, toe
    d.polygon([(hx, hy), (tx, ty), (tx, ty - 16), (tx + 40, ty - 30), (hx - 10, hy - 48), (hx + 6, hy - 30)], fill=col, outline=INK, width=3)
    d.line([(hx + 4, hy + 2), (tx - 4, ty + 2)], fill=SOLE, width=14)
    d.line([(tx + 50, ty - 22), (hx - 60, hy - 34)], fill=STRAP, width=10)
# swing (far) leg first, behind: halfway between A3 (foot lifted behind) and A4 (reaching)
shin((330, 200), (300, 365), col=SHADE); foot((335, 405), (165, 412), col=SHADE)
# planted (near) leg in front: heel on 515, flat on ground 459
shin((420, 198), (500, 418)); foot((520, 459), (330, 459))
g = np.asarray(g).copy()
hem = np.zeros((CH, CW), bool); hem[:196] = True                 # keep A4 above its hem line
keep = a[..., 3] > 0
out = np.zeros_like(a); out[hem & keep] = a[hem & keep]
lower = ~hem | ~keep; m = (g[..., 3] > 0) & lower; out[m] = g[m]
img = sheet.copy(); img.paste(Image.fromarray(out, 'RGBA'), (X0, Y0)); img.save('prod/cuts/S1-35/guide-sheet.png')
bg = Image.new('RGB', (CW, CH), (150, 190, 150)); o = Image.fromarray(out, 'RGBA'); bg.paste(o, mask=o.split()[3]); bg.resize((382, 254)).save('/tmp/s1lib/s35/guide-c4.jpg')
