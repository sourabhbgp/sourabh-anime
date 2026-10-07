# Copies the S6 / S7 v6 / S8 panels from media/art/<name>-hd.png into video/assets/img/p2/<name>.png (white gutter
# strips trimmed, back to 1440 wide), bakes the two code edits, and writes a LABELLED PLACEHOLDER for any panel whose
# art is missing (re-run after the art lands: real art always wins, placeholders are overwritten). Run from anywhere:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s6s8/make_art.py
# Code edits (deterministic):
#  - p2s6-desk: the monitor glass painted dark (S2 switched the PC off; the art drew it lit blue)
#  - p2s6-dome-sprite: the tilted dome cut out of p2s6-bump (alpha polygon, feathered), for S6 shot 7's fall over p2s6-open
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"; OUT.mkdir(parents=True, exist_ok=True)
# storyboard name -> art file actually delivered (the art agent's names)
PANELS = {
    "A1 p2s6-room": "p2s6-desk", "A2 p2s6-tiptoe": "p2s6-tiptoe", "A4 p2s6-set": "p2s6-setdown", "A3 p2s6-knock": "p2s6-knock",
    "E1 p2s6-knock-mid": "p2s6-knock-mid", "B1 p2s6-elbow": "p2s6-bump", "B2 p2s6-plate-open": "p2s6-open",
    "B3 p2s6-lid-floor": "p2s6-floor-dome", "E2 p2s6-freeze": "p2s6-freeze", "B4 p2s7-cover": "p2s6-recover",
    "E3 p2s7-door-v4-open": "p2s7-door-v4-open", "E4 p2s7-door-worry": "p2s7-door-worry", "E5 p2s7-door-down": "p2s7-door-down",
    "C1 p2s8-take": "p2s8-take", "E7 p2s8-take-b": "p2s8-take-b", "C2 p2s8-feed": "p2s8-bite", "C3 p2s8-return": "p2s8-feed",
    "C4 p2s8-laugh": "p2s8-laugh",
    # second pass (2026-10-07 after REVIEW-1): the set-down with his fingers under the plate rim, cool light; her view of
    # the floor with her door OPEN and warm light; S8 as four panels from ONE camera
    "A4b p2s6-set (v2)": "p2s6-setdown2", "B3b her-POV floor": "p2s6-floor-pov",
    # card section rebuild (card-rethink/PLAN.md option B, 2026-10-08)
    "give": "p2s7-give-v8", "give b": "p2s7-give-v8b", "hug": "p2s7-hug-v8", "hug b": "p2s7-hug-v8b",
    "quiet": "p2s8-two-quiet", "spoon held out": "p2s8-two-spoon",
    "pick": "p2s8-two-pick", "offer": "p2s8-two-offer", "look": "p2s8-two-look", "idea": "p2s8-two-idea",   # FINAL plan spoon beats
    "mic two-shot": "p2s8-two-mic", "ye kya two-shot": "p2s8-two-yekya", "ahem two-shot": "p2s8-two-ahem",   # same camera after the idea (no distance jump)
    "C1' two-shot take": "p2s8-two-take", "C2' two-shot bite": "p2s8-two-bite", "C3' two-shot feed": "p2s8-two-feed", "C4' two-shot laugh": "p2s8-two-laugh",
}
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

# panels in S7's over-the-shoulder camera get S7's ots2 crop (s7/make_s7.py CROP OTS2C), so they match p2s7-ots2-press-v4
CROPBOX = {}   # (2026-10-08, creator: the hug was cropped, her head and right side cut) the hug panels are shown WHOLE now
def cropbox(im, box):
    x, y, w = box; h = round(w * 16 / 9)
    return im.crop((x, y, x + w, y + h)).resize((1440, 2560), Image.LANCZOS)

def trim(im):
    a = np.asarray(im.convert("L")).astype(float)
    def edge(rows):
        k = 0
        for r in rows:
            if r.mean() > 225: k += 1
            else: break
        return k + (2 if k else 0)
    t, b, l, r = edge(a), edge(a[::-1]), edge(a.T), edge(a.T[::-1])
    im = im.crop((l, t, im.width - r, im.height - b))
    return im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS) if im.width != 1440 else im

def placeholder(sb, name):
    im = Image.new("RGB", (1440, 2560), (28, 36, 64)); d = ImageDraw.Draw(im)
    for x in range(0, 1440, 120): d.line([(x, 0), (x, 2560)], fill=(40, 50, 84), width=2)
    for y in range(0, 2560, 120): d.line([(0, y), (1440, y)], fill=(40, 50, 84), width=2)
    d.rectangle([40, 40, 1400, 2520], outline=(255, 120, 120), width=10)
    f = lambda n: ImageFont.truetype(FONT, n)
    d.text((720, 300), "PLACEHOLDER", font=f(110), fill=(255, 120, 120), anchor="mm")
    d.text((720, 440), name, font=f(84), fill=(240, 240, 255), anchor="mm")
    d.text((720, 560), f"storyboard {sb}", font=f(54), fill=(200, 210, 240), anchor="mm")
    return im

def dark_monitor(im):
    a = np.asarray(im).astype(float); h, w, _ = a.shape
    m = np.zeros((h, w), bool); y0, y1, x0 = round(1020 * h / 2529), round(1420 * h / 2529), 1280
    sub = a[y0:y1, x0:]; m[y0:y1, x0:] = (sub[..., 2] > 170) & (sub[..., 0] < 140) & (sub[..., 2] - sub[..., 0] > 80)
    mk = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
    glass = Image.new("RGB", im.size, (9, 11, 18))
    g = ImageDraw.Draw(glass); g.polygon([(1300, 1080 * h / 2529), (1440, 1050 * h / 2529), (1440, 1130 * h / 2529), (1300, 1200 * h / 2529)], fill=(20, 24, 36))
    return Image.composite(glass.filter(ImageFilter.GaussianBlur(20)), im, mk), int(m.sum())

def dome_sprite(bump):
    s = bump.height / 2573 * 1.287      # polygon measured on the 1119 px wide view of the 1440 x 2573 file
    poly = [(450, 790), (432, 725), (448, 698), (485, 688), (540, 690), (700, 648), (800, 652), (965, 722), (975, 760), (335, 1310), (300, 1295), (270, 1200),
            (285, 1060), (330, 965), (390, 925), (450, 880)]
    m = Image.new("L", bump.size, 0); ImageDraw.Draw(m).polygon([(x * s, y * s) for x, y in poly], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2.5)); rgba = bump.convert("RGBA"); rgba.putalpha(m)
    return rgba.crop(m.getbbox())

if __name__ == "__main__":
    missing = []
    for sb, name in PANELS.items():
        src = ART / f"{name}-hd.png"
        if src.exists():
            im = Image.open(src).convert("RGB")
            im = cropbox(im, CROPBOX[name]) if name in CROPBOX else trim(im)
            if name == "p2s6-desk":
                im, n = dark_monitor(im); print(f"  {name}: monitor glass darkened ({n} px)")
            im.save(OUT / f"{name}.png"); print("art        ", name, im.size)
        else:
            placeholder(sb, name).save(OUT / f"{name}.png"); missing.append(name); print("PLACEHOLDER", name)
    import shutil   # mouth sets of S8-camera panels used in S9 (her "Khaana kha lo, beta." on p2s8-two-offer)
    for ms in ("p2s8-two-offer",):
        src = ART / "mouths" / ms; dst = ROOT / "video/assets/img/mouths" / ms
        if all((src / f"mouth{k}.png").exists() for k in range(4)):
            dst.mkdir(parents=True, exist_ok=True); [shutil.copy(src / f"mouth{k}.png", dst / f"mouth{k}.png") for k in range(4)]; print("mouths      ", ms)
    b = ART / "p2s6-bump-hd.png"
    if b.exists():
        sp = dome_sprite(trim(Image.open(b).convert("RGB"))); sp.save(OUT / "p2s6-dome-sprite.png"); print("sprite      p2s6-dome-sprite", sp.size)
    print("missing:", missing or "none")
