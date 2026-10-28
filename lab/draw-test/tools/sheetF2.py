"""Builds model-sheet/model_sheet.png from model.json and the F renders."""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/"
M = json.load(open(ROOT + "model-sheet/model.json"))
F = ROOT + "out/F2/"
font = lambda n: ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", n)
Wd, Ht = 3000, 2100
sheet = Image.new("RGB", (Wd, Ht), (246, 244, 240))
d = ImageDraw.Draw(sheet)
d.text((40, 24), "LEAD (Sourabh) MODEL SHEET v2  /  TV-anime cel rules", fill=(20, 20, 24), font=font(46))
d.text((40, 84), "Key light upper left, warm. Rim: thin, lit side only, never a glow. One shadow tone per region, hard edges.", fill=(70, 70, 76), font=font(26))

# palette
x0, y0 = 40, 140
d.text((x0, y0), "PALETTE", fill=(20, 20, 24), font=font(32))
y = y0 + 50
for region, cols in M["palette"].items():
    if isinstance(cols, str):
        cols = {"line": cols}
    d.text((x0, y + 14), region, fill=(30, 30, 34), font=font(24))
    x = x0 + 130
    for name, hx in cols.items():
        d.rectangle([x, y, x + 64, y + 46], fill=hx, outline=(120, 120, 120))
        d.text((x, y + 50), f"{name}", fill=(60, 60, 60), font=font(15))
        d.text((x, y + 68), hx, fill=(110, 110, 110), font=font(13))
        x += 92
    y += 100

# line weights
lx, ly = 40, y + 20
d.text((lx, ly), "LINE WEIGHTS (radius at 3x, tapered ends)", fill=(20, 20, 24), font=font(32))
ly += 54
L = M["lines"]
for name, val in [("silhouette", L["silhouette"][1]), ("hair silhouette, shadow side", L["hair_silhouette_shadow"]),
                  ("hair silhouette, lit side", L["hair_silhouette_lit"]), ("inner", L["inner"][1]),
                  ("hair strand", L["hair_strand"][1]), ("detail (crease, lower lash)", L["detail"][1])]:
    n = 60
    for i in range(n):
        t = i / (n - 1)
        r = val * 3 * max(0.25, np.sin(np.pi * t) ** 0.5)
        cx = lx + 20 + t * 520
        d.ellipse([cx - r, ly + 20 - r, cx + r, ly + 20 + r], fill=(14, 10, 12))
    d.text((lx + 570, ly + 6), f"{name}: {val}", fill=(40, 40, 44), font=font(22))
    ly += 50

# eyes open / closed
face = Image.open(F + "F2_face.png")
closed = Image.open(F + "F2_face_closed.png")
box = (600, 1262, 1080, 1522)
ex, ey = 1180, 140
d.text((ex, ey), "EYE (settei): opening between lash and lower lid; iris ellipse cut by the lid, 3 hard steps; pupil; 2 catchlights / closed", fill=(20, 20, 24), font=font(28))
sheet.paste(face.crop(box).resize((880, 477), Image.LANCZOS), (ex, ey + 44))
sheet.paste(closed.crop(box).resize((880, 477), Image.LANCZOS), (ex + 900, ey + 44))
d.text((ex, ey + 530), "brows: one tapered stroke on the traced centre line; crease and lower lash are detail-weight lines", fill=(70, 70, 76), font=font(22))

# hair shine design over the face, with the head circle
hx0, hy0 = 1180, 720
d.text((hx0, hy0), "HAIR: shine = 5 separate shapes on the head circle, zig-zag lower edge, pointed ends, widest at the crown, none at the sides", fill=(20, 20, 24), font=font(24))
fimg = face.copy().convert("RGB")
fd = ImageDraw.Draw(fimg)
H = M["hair"]
cx, cy = (H["head_center_src"][0] - 640) * 9, H["head_center_src"][1] * 9
R = H["head_radius_src"] * 9
fd.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 60, 60), width=6)
rr = H["shine_band"]["r_top"]
for a0, a1 in H["shine_band"]["segments"]:
    fd.arc([cx - R * rr, cy - R * rr, cx + R * rr, cy + R * rr], a0, a1, fill=(60, 200, 255), width=8)
sheet.paste(fimg.resize((640, 640)), (hx0, hy0 + 44))
# shadow map: where the shaded frame differs from the flats
a = np.asarray(Image.open(F + "face_0001.png").convert("RGB")).astype(int)
b = np.asarray(Image.open(F + "face_0002.png").convert("RGB")).astype(int)
diff = np.abs(a - b).sum(-1) > 18
flats = np.asarray(Image.open(F + "F2_face_flats.png").convert("RGB")).astype(float)
m = flats.copy()
m[diff] = m[diff] * 0.35 + np.array([200, 40, 160]) * 0.65
sheet.paste(Image.fromarray(m.astype(np.uint8)).resize((640, 640)), (hx0 + 680, hy0 + 44))
d.text((hx0 + 680, hy0 + 692), "shadow and shine map (magenta) over the flats", fill=(70, 70, 76), font=font(22))
d.text((hx0, hy0 + 692), "red: head circle  /  blue: the 5 shine shapes (top edge)", fill=(70, 70, 76), font=font(22))

# rules text
ry = 1520
rules = ["SKIN: one shadow tone. Under the fringe (3.5 px band), neck under the chin, inside the ear, arm crease, under the sleeves.",
         "SHIRT: navy base + one shadow, max 6 masses, max 3 folds. SHORTS: #333336 base, shadow max 35 percent in 4 masses, grey stripe inset on the side seam.",
         "HAIR: near-black base, darker shadow, grey shine (never blue); spiky tips kept sharp; strand lines thin and tapered.",
         "LINES: tinted by region (dark brown on skin, near-black on hair, navy-black on the shirt). Specks under 20 px are dropped."]
for r_ in rules:
    d.text((40, ry), r_, fill=(30, 30, 34), font=font(24))
    ry += 40
full = Image.open(F + "F2_full_1920.png")
sheet.paste(full.crop((480, 0, 960, 1080)).resize((280, 630)), (Wd - 320, Ht - 660))
sheet.save(ROOT + "model-sheet/model_sheet.png")
print("ok")
