# Phase 1 placeholders for part 2 S2 and S3 (the art is not drawn yet). Writes clearly labelled 1440 x 2560 panels
# under the FINAL names into video/assets/img/p2/, plus the two placeholder screen masks (media/art/screens/ and
# video/assets/img/p2/<panel>-scr.png). The layout blocks (monitor, phone, slips, door lines) are drawn from the
# same tables make_s2.py and make_s3.py use, so the overlays can be checked against them in snapshots.
# Never overwrites a file that exists (real art) unless --force. Run:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/make_placeholders.py [--force]
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "s2")); sys.path.insert(0, str(HERE / "s3"))
import make_s2 as S2, make_s3 as S3

FORCE = "--force" in sys.argv
OUT = ROOT / "video/assets/img/p2"; SCR = ROOT / "media/art/screens"
OUT.mkdir(parents=True, exist_ok=True); SCR.mkdir(parents=True, exist_ok=True)
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
W, H = 1440, 2560

def font(n):
    try: return ImageFont.truetype(FONT, n)
    except OSError: return ImageFont.load_default()

def write(path, im):
    if path.exists() and not FORCE:
        print("skip (exists)", path.name); return
    im.save(path); print("wrote", path.relative_to(ROOT))

def base(name, what, tint=(28, 36, 64)):
    im = Image.new("RGB", (W, H), tint); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line([(x, 0), (x, H)], fill=(40, 50, 84), width=2)
    for y in range(0, H, 120): d.line([(0, y), (W, y)], fill=(40, 50, 84), width=2)
    d.rectangle([40, 40, W - 40, H - 40], outline=(255, 120, 120), width=10)
    d.text((W / 2, 300), "PLACEHOLDER", font=font(110), fill=(255, 120, 120), anchor="mm")
    d.text((W / 2, 440), name, font=font(84), fill=(240, 240, 255), anchor="mm")
    y = 2200
    for ln in what:
        d.text((W / 2, y), ln, font=font(46), fill=(200, 210, 240), anchor="mm"); y += 64
    return im, d

def person(d, x, y, hgt, col=(90, 110, 160)):   # crude standing figure: head + body block, his position
    r = hgt * 0.08
    d.ellipse([x - r, y - hgt / 2, x + r, y - hgt / 2 + 2 * r], fill=col)
    d.rounded_rectangle([x - r * 1.4, y - hgt / 2 + 2 * r, x + r * 1.4, y + hgt / 2], radius=30, fill=col)

def door_line(d, spots, col):
    for cx, cy, rx, ry, *_ in spots:
        d.rectangle([cx - rx * .8, cy - 5, cx + rx * .8, cy + 5], fill=col)
        d.rectangle([cx - rx * .8 - 20, cy - 900, cx + rx * .8 + 20, cy - 5], outline=(120, 100, 90), width=8)

# ---- S2
for panel, t0 in [(p, None) for p in S2.PANEL_H]:
    what = {"p2s2-walk": ["he steps in, head down, ~40% of frame", "monitor glows pale blue (mask)"],
            "p2s2-switch": ["at the desk, finger on the PC button", "monitor pale blue (mask), blue on his face"],
            "p2s2-reflect": ["over his shoulder: his face in the BLACK monitor", "desk: closed dome, phone FACE DOWN"],
            "p2s2-reflect-down": ["face-only edit: reflected eyes go DOWN", "room pixel-identical to p2s2-reflect"],
            "p2s2-door-look": ["dark room, he looks at the open door", "monitor black, lamp low"]}[panel]
    im, d = base(panel, what)
    if panel in S2.SCREEN:
        d.polygon(S2.SCREEN[panel], fill=(157, 184, 232))
    if panel.startswith("p2s2-reflect"):
        d.rectangle([300, 600, 1300, 1500], fill=(8, 10, 16), outline=(70, 70, 80), width=14)   # black monitor
        cx, cy = S2.ORIGIN["c"]
        if panel.endswith("down"):
            d.ellipse([cx - 170, cy - 160, cx + 170, cy + 240], outline=(110, 120, 150), width=10)
            d.line([(cx - 90, cy + 60), (cx - 20, cy + 70)], fill=(110, 120, 150), width=10)
            d.line([(cx + 20, cy + 70), (cx + 90, cy + 60)], fill=(110, 120, 150), width=10)
        else:
            d.ellipse([cx - 170, cy - 200, cx + 170, cy + 200], outline=(110, 120, 150), width=10)
            d.ellipse([cx - 90, cy - 40, cx - 40, cy + 10], fill=(110, 120, 150)); d.ellipse([cx + 40, cy - 40, cx + 90, cy + 10], fill=(110, 120, 150))
        px, py, hw, hh = S2.PHONE
        d.rounded_rectangle([px - hw, py - hh, px + hw, py + hh], radius=24, fill=(14, 14, 18))     # phone face down
        d.ellipse([560, 1900, 820, 2120], fill=(150, 155, 165))                                     # closed dome
        d.ellipse([0, 1300, 420, 2560], fill=(20, 24, 50))                                           # his shoulder
    else:
        person(d, *{"p2s2-walk": (560, 1500, 1000), "p2s2-switch": (620, 1450, 1250), "p2s2-door-look": (900, 1500, 1000)}[panel])
        if panel == "p2s2-door-look":
            d.rectangle([330, 700, 640, 1650], fill=(10, 12, 24), outline=(120, 100, 90), width=10)
    write(OUT / f"{panel}.png", im)

for panel, quad in S2.SCREEN.items():
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(quad, fill=255); m = m.filter(ImageFilter.GaussianBlur(6))
    write(SCR / f"{panel}-screen-mask.png", m)
    a = Image.new("RGBA", (W, H), (255, 255, 255, 0)); a.putalpha(m); write(OUT / f"{panel}-scr.png", a)   # CSS masks read ALPHA

# ---- S3
WHAT3 = {
    "p2s3-alm-palm": ["edit: almirah door CLOSED, palm flat on it", "head turned to her door (warm line)"],
    "p2s3-alm-open": ["almirah door OPEN, lifted on its hinge", "frozen, eyes on her door"],
    "p2s3-torch": ["crouched at the almirah, phone torch on", "pushes things aside"],
    "p2s3-ins-cards": ["INSERT: wedding cards, rubber band", "fingers lift a corner"],
    "p2s3-ins-paper": ["INSERT: gift paper folded flat", "fingertips slide the top sheet"],
    "p2s3-ins-bags": ["INSERT: polythene bags in triangles", "his hand pushes past"],
    "p2s3-boxes": ["INSERT: two identical maroon saree boxes", "BLANK slips: labels are our overlay"],
    "p2s3-take": ["his box on his chest, things on the lid", "Neha's box stays on the shelf"],
    "p2s3-door-ajar": ["wide hall from her door (warm line near right)", "his door far: almost shut, his face"],
    "p2s3-door-shut": ["edit: his door fully shut, cool line under it", "rest pixel-identical to door-ajar"],
}
for panel in S3.PANEL_H:
    im, d = base(panel, WHAT3[panel], (24, 30, 56))
    sid = next((s for s, p, *_ in S3.SHOTS if p == panel), None) or {"p2s3-alm-open": "a", "p2s3-door-shut": "h"}[panel]
    if sid in S3.HER_LINE: door_line(d, S3.HER_LINE[sid], (255, 190, 120))
    if sid == "a":
        d.rectangle([180, 900, 640, 2050], fill=(120, 126, 136), outline=(80, 84, 92), width=10)      # almirah
        if panel.endswith("open"):
            d.rectangle([200, 920, 620, 2030], fill=(40, 30, 40))
            for y in (1100, 1350, 1650): d.line([(200, y), (620, y)], fill=(120, 126, 136), width=10)
        person(d, 760, 1500, 1050)
    elif sid == "b":
        d.rectangle([150, 900, 900, 2050], fill=(40, 30, 40)); d.ellipse([500, 1150, 1050, 1550], fill=(200, 210, 230)); person(d, 1080, 1600, 900)
    elif sid in "cde":
        col = {"c": (170, 40, 50), "d": (200, 150, 170), "e": (210, 210, 220)}[sid]
        for i in range(5): d.rounded_rectangle([260 + i * 30, 1000 + i * 70, 1180 + i * 30, 1300 + i * 70], radius=16, fill=col, outline=(30, 30, 40), width=6)
    elif sid == "f":
        for _, q in S3.SLIPS["f"]:
            xs = [p[0] for p in q]; ys = [p[1] for p in q]
            d.rectangle([min(xs) - 50, min(ys) - 240, max(xs) + 50, max(ys) + 260], fill=(110, 30, 40), outline=(60, 15, 20), width=10)
        for _, q in S3.SLIPS["f"]: d.polygon(q, fill=(236, 230, 214))
        d.line([(0, 1350), (W, 1350)], fill=(240, 240, 240), width=6)                                   # the strings
    elif sid == "g":
        person(d, 700, 1500, 1050); d.rectangle([520, 1150, 880, 1420], fill=(110, 30, 40)); d.rectangle([150, 1800, 480, 2000], fill=(110, 30, 40))
    elif sid == "h":
        cx, cy = S3.HIS_LINE[0][:2]
        d.rectangle([cx - 90, cy - 520, cx + 90, cy], fill=(14, 16, 30), outline=(120, 100, 90), width=8)
        if panel.endswith("shut"): d.rectangle([cx - 60, cy - 4, cx + 60, cy + 4], fill=(170, 200, 255))
        else: d.rectangle([cx + 60, cy - 500, cx + 85, cy - 10], fill=(150, 170, 210)); d.ellipse([cx + 55, cy - 380, cx + 95, cy - 330], fill=(90, 110, 160))
    write(OUT / f"{panel}.png", im)
