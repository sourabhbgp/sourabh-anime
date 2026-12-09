"""bell-candidates.png (all drawn candidates, the pick marked) and before-after.png (r14l top, s10b bottom, then 1:1 crops)"""
from PIL import Image, ImageDraw
PKG = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14m/parts/s10b"
W = PKG + "/work"
# candidates
rows = [("round 2 (layout ref): D PICKED, E door on a wrong plane, F switch on the door frame", ["bellD", "bellE", "bellF"]),
        ("round 1: wall flat to camera, finger meets the button sideways (rejected)", ["bellA", "bellB", "bellC"])]
cw, ch = 470, 836
S = Image.new("RGB", (cw * 3, (ch + 40) * 2), "white")
d = ImageDraw.Draw(S)
for r, (lab, ids) in enumerate(rows):
    y = r * (ch + 40)
    d.text((8, y + 12), lab, fill="black")
    for i, n in enumerate(ids):
        im = Image.open(f"{PKG}/art/raw/{n}.png").convert("RGB").resize((cw, ch))
        S.paste(im, (cw * i, y + 40))
        d.text((cw * i + 8, y + 48), n + ("  PICKED, NEEDS HIS YES" if n == "bellD" else ""), fill="yellow")
        if n == "bellD":
            d.rectangle([cw * i, y + 40, cw * i + cw - 1, y + 40 + ch - 1], outline="red", width=6)
S.save(PKG + "/bell-candidates.png")
# before / after
fs = [2917, 2925, 2933, 2938, 2939, 2941, 2949, 2961]
w, h = 240, 427
B = Image.new("RGB", (w * len(fs), h * 2 + 30 + 400), "white")
d = ImageDraw.Draw(B)
for i, f in enumerate(fs):
    B.paste(Image.open(f"{W}/l14/f{f:04d}.png").resize((w, h)), (w * i, 0))
    B.paste(Image.open(f"{W}/fix/f{f:04d}.png").convert("RGB").resize((w, h)), (w * i, h))
    d.text((w * i + 6, 6), f"r14l {f}", fill="white"); d.text((w * i + 6, h + 6), f"s10b {f}", fill="white")
d.text((6, 2 * h + 8), "1:1 crops of s10b: face 2936 open / 2938 half / 2939 shut / 2941 half, hand 2917 and 2961", fill="black")
x = 0
for f in (2936, 2938, 2939, 2941):
    B.paste(Image.open(f"{W}/fix/f{f:04d}.png").convert("RGB").crop((560, 440, 800, 700)).resize((240, 260)), (x, 2 * h + 30)); x += 240
for f in (2917, 2961):
    B.paste(Image.open(f"{W}/fix/f{f:04d}.png").convert("RGB").crop((180, 720, 500, 1040)), (x, 2 * h + 30)); x += 320
B.save(PKG + "/before-after.png")
