"""Pastes the fix-4 edits (art/s3/edits/) onto the frames, each only inside its feathered box; a and b of one shot get the
same stove box so they stay registered."""
import os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fr = lambda n: os.path.join(D, "board/frames", n + ".png"); ed = lambda n: os.path.join(D, "art/s3/edits", n + ".png")
def paste(base, src, box):
    m = Image.new("L", base.size, 0); ImageDraw.Draw(m).rectangle(box, fill=255)
    return Image.composite(Image.open(src).convert("RGB"), base, m.filter(ImageFilter.GaussianBlur(12)))
plan = {
 "S3-02a": [("S3-02a-tawa", (270, 730, 560, 880))],
 "S3-03a": [("S3-03a-tawa", (630, 820, 800, 930))],
 "S3-03b": [("S3-03b-eyes", (230, 620, 540, 745)), ("S3-03a-tawa", (630, 820, 800, 930))],
 "S3-04a": [("S3-04a-tawa", (560, 750, 720, 860))],
 "S3-04b": [("S3-04a-tawa", (560, 750, 720, 860))],
 "S3-05a": [("S3-05a-fix", (340, 730, 620, 880)), ("S3-05a-fix", (60, 1340, 370, 1672))],
 "S3-06a": [("S3-06a-fix", (350, 740, 620, 880)), ("S3-06a-fix", (40, 1420, 345, 1672))],
}
for f, steps in plan.items():
    im = Image.open(fr(f)).convert("RGB")
    for e, box in steps: im = paste(im, ed(e), box)
    im.save(fr(f)); print("ok", f)
