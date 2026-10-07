# B2 (review 1): the startle FACE on the wet panel, so the clutching hands and the pulled-up blanket carry through the
# clang swap. All bed-side edits share one base (p2s1v13-bed-side-hd), so the coordinates are the same.
# Mask = E4's face ellipse (215,880 to 720,1320) MINUS E3's hands polygon (260,1260 760,1260 780,1580 240,1580), blur 14.
#   .venv-parler/bin/python video-p2/s1v13/make_startle_wet.py   (from P2) -> media/art/p2s1v13-bed-startle-wet-hd.png
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
A = Path(__file__).resolve().parents[2] / "media/art"
wet = Image.open(A / "p2s1v13-bed-wet-hd.png").convert("RGB"); st = Image.open(A / "p2s1v13-bed-startle-hd.png").convert("RGB")
assert wet.size == st.size
m = Image.new("L", wet.size, 0); d = ImageDraw.Draw(m); d.ellipse([215, 880, 720, 1320], fill=255)
d.polygon([(260, 1260), (760, 1260), (780, 1580), (240, 1580)], fill=0)
m = m.filter(ImageFilter.GaussianBlur(14))
Image.composite(st, wet, m).save(A / "p2s1v13-bed-startle-wet-hd.png")
print("wrote p2s1v13-bed-startle-wet-hd.png")
