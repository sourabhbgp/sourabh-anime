"""Preview only (never posted): how a render looks inside the Instagram app, with the app's floating UI drawn on top.
Geometry copied from Sourabh's own screenshot of reel six in the app (591x1280, iPhone): the video fills the height
above the comment bar and is cropped at the sides; name, "AI content", caption bottom-left; the button column right.
Usage (repo root): python3 projects/everyday-ai-nani-ghost-hi/hook-test/ig_preview.py <in.mp4> <out.mp4> [screenshot]
Writes <out>.png (the overlay) too. Our own drawing of the UI, used only to check overlaps.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2                       # draw at 2x the screenshot
W, H = 591 * S, 1280 * S    # phone canvas
VID_H = 1152 * S            # video area height (comment bar below)
src, out = Path(sys.argv[1]), Path(sys.argv[2])
shot = Path(sys.argv[3]) if len(sys.argv) > 3 else None

F = "/System/Library/Fonts/SFNS.ttf"
f_bold = ImageFont.truetype(F, 17 * S)
f_bold.set_variation_by_axes([700]) if hasattr(f_bold, "set_variation_by_axes") else None
f_small = ImageFont.truetype(F, 15 * S)
f_count = ImageFont.truetype(F, 15 * S)
f_time = ImageFont.truetype(F, 18 * S)
f_cap = ImageFont.truetype(F, 16 * S)

ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
WH = (255, 255, 255, 255)
sh = (0, 0, 0, 110)


def txt(xy, s, font, fill=WH):
    x, y = xy
    d.text((x + S, y + S), s, font=font, fill=sh)
    d.text((x, y), s, font=font, fill=fill)


def P(*v):
    return [c * S for c in v]


# status bar and top row
txt(P(70, 6), "8:33", f_time)
d.rounded_rectangle(P(510, 12, 545, 28), radius=4 * S, outline=WH, width=2 * S)
d.rectangle(P(513, 15, 538, 25), fill=WH)
d.line(P(70, 98, 56, 112) + P(70, 126), fill=WH, width=3 * S)          # back chevron
d.line(P(556, 98, 556, 126), fill=WH, width=3 * S)
d.line(P(542, 112, 570, 112), fill=WH, width=3 * S)                     # +

# right column: heart, comment, repost, send, save, menu (centres and counts from the screenshot)
col = [(552, "heart", "2.1 M"), (660, "comment", "28.8K"), (772, "repost", "139K"), (882, "send", "456K"),
       (995, "save", "107K"), (1100, "menu", None)]
for y, kind, n in col:
    cx = 545
    if kind == "heart":
        d.ellipse(P(cx - 18, y - 16, cx, y + 2), fill=(237, 28, 36, 255))
        d.ellipse(P(cx, y - 16, cx + 18, y + 2), fill=(237, 28, 36, 255))
        d.polygon(P(cx - 18, y - 6, cx + 18, y - 6, cx, y + 16), fill=(237, 28, 36, 255))
    elif kind == "comment":
        d.ellipse(P(cx - 17, y - 17, cx + 17, y + 15), outline=WH, width=3 * S)
        d.polygon(P(cx + 8, y + 10, cx + 19, y + 19, cx + 14, y + 6), fill=WH)
    elif kind == "repost":
        d.rounded_rectangle(P(cx - 17, y - 12, cx + 17, y + 12), radius=7 * S, outline=WH, width=3 * S)
        d.line(P(cx - 8, y, cx - 1, y + 6, cx + 10, y - 7), fill=WH, width=3 * S)
    elif kind == "send":
        d.polygon(P(cx - 18, y - 14, cx + 18, y - 16, cx + 2, y + 18), outline=WH, width=3 * S)
        d.line(P(cx - 18, y - 14, cx - 2, y + 2), fill=WH, width=3 * S)
    elif kind == "save":
        d.line(P(cx - 13, y - 17, cx + 13, y - 17, cx + 13, y + 17, cx, y + 6, cx - 13, y + 17, cx - 13, y - 17),
               fill=WH, width=3 * S)
    else:
        for k, (a, b) in enumerate([(-16, 16), (-16, 16), (-16, 4)]):
            d.line(P(cx + a, y - 9 + 9 * k, cx + b, y - 9 + 9 * k), fill=WH, width=3 * S)
    if n:
        bw = d.textlength(n, font=f_count)
        txt((cx * S - bw / 2, (y + 26) * S), n, f_count)

# bottom-left: avatar, handle, AI content, caption
if shot and shot.exists():
    sc = Image.open(shot).convert("RGBA").crop((25, 1023, 79, 1077)).resize((54 * S, 54 * S))
    m = Image.new("L", sc.size, 0)
    ImageDraw.Draw(m).ellipse((0, 0, sc.size[0] - 1, sc.size[1] - 1), fill=255)
    ov.paste(sc, P(25, 1023), m)
else:
    d.ellipse(P(25, 1023, 79, 1077), fill=(200, 200, 200, 255))
txt(P(92, 1024), "sourabh.anime", f_bold)
txt(P(92, 1052), "AI content", f_small, (215, 215, 215, 230))
txt(P(24, 1100), "Is Diwali Nani phir aayi hai...", f_cap)

# comment bar under the video
d.rectangle((0, VID_H, W, H), fill=(14, 16, 20, 255))
d.rounded_rectangle(P(24, 1166, 568, 1238), radius=36 * S, fill=(36, 38, 44, 255))
txt(P(56, 1190), "Add comment...", f_cap, (230, 230, 230, 255))

png = out.with_suffix(".png")
ov.save(png)

# video: fill the area above the comment bar (cover), centred, then the overlay on top
vw = round(VID_H * 9 / 16)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-i", str(png), "-filter_complex",
                f"[0]scale={vw}:{VID_H},crop={W}:{VID_H}:{(vw - W) // 2}:0,pad={W}:{H}:0:0:black[v];"
                f"[v][1]overlay=0:0,scale=720:-2",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", str(out)], check=True)
print("wrote", out, "and", png)
