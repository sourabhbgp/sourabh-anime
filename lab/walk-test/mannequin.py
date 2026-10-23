# Walk test: grey mannequins for the 4 walk steps (side view, walking toward picture-left), drawn to pose-501's
# proportions. They are the pose reference for klein. Usage (repo root): python3 lab/walk-test/mannequin.py
import math, pathlib
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).parent
W, H, T, S = 768, 1344, 300, 290          # canvas, thigh and shin length (px)
def limb(p, ang, ln):                      # angle in degrees from straight down; + = toward picture-left (forward)
    a = math.radians(ang); return (p[0] - ln * math.sin(a), p[1] + ln * math.cos(a))
# step: hip drop, front thigh, front knee bend, back thigh, back knee bend, front arm, back arm
STEPS = {"c1-contact": (0, 28, 2, -26, 8, -22, 24),
         "c2-down": (22, 18, 18, -22, 40, -14, 16),
         "c3-passing": (6, 0, 0, 30, 80, 0, 0),
         "c4-up": (-14, -14, 4, 30, 20, 16, -18)}
for name, (drop, ft, fk, bt, bk, fa, ba) in STEPS.items():
    im = Image.new("RGB", (W, H), (226, 226, 226)); d = ImageDraw.Draw(im)
    hip = (390, 730 + drop); sh = (400, 300 + drop); head = (395, 165 + drop)
    def leg(th, kn, col):
        knee = limb(hip, th, T); foot = limb(knee, th - kn, S)
        toe = (foot[0] - 70, foot[1] + 4)
        for a, b in ((hip, knee), (knee, foot), (foot, toe)): d.line([a, b], fill=col, width=46, joint="curve")
        for p in (knee, foot): d.ellipse([p[0] - 23, p[1] - 23, p[0] + 23, p[1] + 23], fill=col)
    def arm(ang, col):
        el = limb(sh, ang, 200); ha = limb(el, ang + 15, 190)
        d.line([sh, el, ha], fill=col, width=36, joint="curve"); d.ellipse([ha[0] - 22, ha[1] - 22, ha[0] + 22, ha[1] + 22], fill=col)
    far, near = (150, 150, 150), (90, 90, 90)
    arm(ba, far); leg(bt, bk, far)                      # far side limbs, lighter
    d.line([hip, sh], fill=near, width=120); d.ellipse([head[0] - 85, head[1] - 105, head[0] + 85, head[1] + 105], fill=near)
    leg(ft, fk, near); arm(fa, near)                    # near side limbs, darker
    im.save(HERE / "art" / f"{name}.png")
print("ok")
