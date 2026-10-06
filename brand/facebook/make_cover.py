"""Builds the Facebook page cover (1640x856) from the family character sheet.

Run from the repo root: python3 brand/facebook/make_cover.py
Writes brand/facebook/cover.png (kept local, not in git).
Text sits between x 320 and 830 so the profile picture (bottom left) and the
family art (from x 856) never overlap it.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1640, 856
FONT = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"

src = Image.open("brand/characters/family-sheet-papa.png").convert("RGB")
bg = src.getpixel((1500, 40))
im = Image.new("RGB", (W, H), bg)

# Mummy, Papa, Beta, waist up; paint over the edge of the neighbouring head panel.
fam = src.crop((918, 140, 1536, 645))
ImageDraw.Draw(fam).rectangle((0, 0, 24, 220), fill=bg)
h = 600
fam = fam.resize((int(fam.width * h / fam.height), h), Image.LANCZOS)
im.paste(fam, (W - fam.width - 50, H - h))

d = ImageDraw.Draw(im)
x = 320
small = ImageFont.truetype(FONT, 34)
d.text((x, 170), "Sourabh", font=ImageFont.truetype(FONT, 112), fill=(30, 42, 68))
d.text((x + 4, 305), "Animated Stories", font=ImageFont.truetype(FONT, 60), fill=(217, 87, 43))
d.text((x + 6, 395), "Learn AI through stories", font=small, fill=(74, 82, 102))
d.text((x + 6, 445), "New Hindi episode every week", font=small, fill=(74, 82, 102))
im.save("brand/facebook/cover.png")
