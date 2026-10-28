"""Composite D renders over the inpainted background: full 1920x1080 frames + 1080x1080 face crops."""
import sys, glob, os
from PIL import Image
D = sys.argv[1]; pre = sys.argv[2]  # e.g. out/D/  gp_
X0, Y0, K, P = 520, 0, 3, 1.5
S = K * P  # render px per source px
bg = Image.open(D + "D_bg.png").convert("RGB")
FACE = (640, 0, 880, 240)  # source coords, 240 px square -> 1080
face_bg = bg.crop(FACE).resize((1080, 1080), Image.LANCZOS)
os.makedirs(D + "full", exist_ok=True); os.makedirs(D + "face", exist_ok=True)
for f in sorted(glob.glob(D + pre + "*.png")):
    n = f[-8:-4]
    im = Image.open(f).convert("RGBA")
    small = im.convert("RGBa").resize((round(im.width / S), round(im.height / S)), Image.LANCZOS).convert("RGBA")
    fr = bg.copy(); fr.paste(small, (X0, Y0), small)
    fr.save(f"{D}full/{pre}{n}.png")
    box = (round((FACE[0] - X0) * S), round((FACE[1] - Y0) * S), round((FACE[2] - X0) * S), round((FACE[3] - Y0) * S))
    fc = im.crop(box).convert("RGBa").resize((1080, 1080), Image.LANCZOS).convert("RGBA")
    out = face_bg.copy(); out.paste(fc, (0, 0), fc)
    out.save(f"{D}face/{pre}{n}.png")
print("ok")
