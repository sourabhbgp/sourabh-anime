from PIL import Image, ImageDraw
import numpy as np
W = "work/"
def fr(d, f): return Image.open(f"{W}{d}/f{f:04d}.png").convert("RGB")
blocks = []
def label(im, t):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 8 * len(t) + 8, 16), fill="black"); d.text((4, 2), t, fill="white"); return im
# 1 strips: every changed range, before (r14l) top, after bottom
for a, b, name in ((2917, 2962, "s10-3 bell (M4)"), (3443, 3584, "s10-11 doorway two-shot (M5, life)"),
                   (3584, 3732, "s10-12 close (M1-M3)"), (3768, 3870, "s10-14 bow (M5, ease in)"), (4093, 4243, "s10-17 last picture (M5, sobs)")):
    fs = list(np.linspace(a, b - 1, 12).astype(int))
    if a == 3768: fs = [3768, 3769, 3770, 3771, 3772, 3773, 3775, 3777, 3790, 3820, 3845, 3869]
    if a == 3584: fs = [3592, 3596, 3604, 3615, 3626, 3640, 3662, 3664, 3666, 3669, 3671, 3704]
    w, h = 135, 240
    S = Image.new("RGB", (w * 12, 2 * h + 20), "white"); ImageDraw.Draw(S).text((4, 3), f"{name}  r14l [{a},{b})  top: r14l  bottom: r14m s10", fill="black")
    for i, f in enumerate(fs):
        S.paste(label(fr("orig", f).resize((w, h)), str(f)), (i * w, 20)); S.paste(fr("fix", f).resize((w, h)), (i * w, 20 + h))
    blocks.append(S)
# 2 full-size crops (1:1), before left, after right
crops = [("bell hand on switch", 2930, (150, 450, 700, 1000)), ("bell blink", 2945, (300, 350, 650, 700)),
         ("s11 her blink", 3519, (150, 300, 650, 650)), ("s11 his blink", 3549, (500, 250, 900, 550)),
         ("s11 his hand to trolley", 3528, (600, 700, 1080, 1100)),
         ("s12 o", 3592, (330, 420, 830, 920)), ("s12 open", 3596, (330, 420, 830, 920)), ("s12 mid", 3606, (330, 420, 830, 920)),
         ("s12 closed b", 3631, (330, 420, 830, 920)), ("s12 finger down 1", 3662, (0, 300, 1080, 1500)),
         ("s12 finger down 2", 3664, (0, 300, 1080, 1500)), ("s12 hand to pallu", 3666, (0, 300, 1080, 1500)),
         ("s12 eyes shut", 3670, (330, 420, 830, 920)), ("s12 gaze down", 3671, (330, 420, 830, 920)),
         ("s12 o (Mujhe)", 3680, (330, 420, 830, 920)), ("s12 open (aa)", 3704, (330, 420, 830, 920)),
         ("s14 crouch", 3769, (250, 700, 1080, 1700)), ("s14 half kneel", 3771, (250, 700, 1080, 1700)),
         ("s11 shoes", 3530, (0, 1500, 400, 1800)), ("s14 shoes", 3830, (0, 1300, 400, 1500)), ("s17 shoes", 4150, (0, 1300, 400, 1500)),
         ("s17 heave", 4105, (250, 850, 900, 1450))]
for t, f, bx in crops:
    o, x = fr("orig", f).crop(bx), fr("fix", f).crop(bx)
    S = Image.new("RGB", (o.width * 2 + 10, o.height + 20), "white"); ImageDraw.Draw(S).text((4, 3), f"{t}  frame {f}  left r14l, right r14m (1:1)", fill="black")
    S.paste(o, (0, 20)); S.paste(x, (o.width + 10, 20)); blocks.append(S)
# pack: strips full width, crops two per row where they fit
Wd = max(b.width for b in blocks)
rows, cur, cw = [], [], 0
for b in blocks:
    if cur and cw + b.width > Wd: rows.append(cur); cur, cw = [], 0
    cur.append(b); cw += b.width
rows.append(cur)
H = sum(max(b.height for b in r) + 10 for r in rows)
O = Image.new("RGB", (Wd, H), "white"); y = 0
for r in rows:
    x = 0
    for b in r: O.paste(b, (x, y)); x += b.width
    y += max(b.height for b in r) + 10
O.save("before-after.png", optimize=True); print(O.size)
