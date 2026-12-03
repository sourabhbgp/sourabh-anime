"""Pastes the chosen tears eye edits (jobs_tears.py, art/s3/edits/) onto the Scene 3 frames, only inside a feathered
eye box. Base = the untouched frames in edits/pre-tears/, so it can be re-run. 04a and 04b get the SAME eyes (one edit),
so the a -> b dissolve does not jump; outside the box every pixel is the base frame's."""
import os
from PIL import Image, ImageChops, ImageDraw, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = os.path.join(D, "art/s3/edits")
# frame: (edit, box, edit's vertical offset in px: edit content sits dy px higher than the frame)
plan = {
 "S3-04a": ("S3-04-tears-v2", (248, 878, 548, 994), 1),
 "S3-04b": ("S3-04-tears-v2", (248, 878, 548, 994), 1),
 # 05a, 06a: round 2 (jobs_tears.py): a square face crop edited, scaled back and registered on the frame (-placed)
 "S3-05a": ("S3-05a-tears-r2v2-placed", (155, 743, 335, 822), 0),
 "S3-06a": ("S3-06a-tears-r2v2-placed", (258, 758, 332, 826), 0),
}
for f, (e, box, dy) in plan.items():
    base = Image.open(os.path.join(E, "pre-tears", f + ".png")).convert("RGB")
    ed = Image.open(os.path.join(E, e + ".png")).convert("RGB").resize(base.size, Image.LANCZOS)
    if dy: ed = ImageChops.offset(ed, 0, dy)
    m = Image.new("L", base.size, 0); x0, y0, x1, y1 = box
    ImageDraw.Draw(m).rectangle((x0 + 5, y0 + 5, x1 - 5, y1 - 5), fill=255)
    Image.composite(ed, base, m.filter(ImageFilter.GaussianBlur(5))).save(os.path.join(D, "board/frames", f + ".png"))
    print("ok", f)
