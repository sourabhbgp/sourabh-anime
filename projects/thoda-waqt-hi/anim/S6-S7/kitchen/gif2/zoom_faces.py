"""4x zoom strip of every distinct face state used (gif2/frames24): faces-zoom.png."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent
S = 941 / 1080
HIM = ((275 + 106) * S, (700 + 122) * S); MUM = (850 * S, 826 * S)
# (frame, face, label): one frame per distinct state (him: P1 closed, ee, o, slight, D09 hold, D14, D16; her: P1, slight, ee, laugh)
SEL = [(224, HIM, "him closed"), (226, HIM, "him ee"), (233, HIM, "him o"), (241, HIM, "him slight"),
       (262, HIM, "him D09 hold"), (275, HIM, "him D14"), (285, HIM, "him D16"),
       (262, MUM, "her closed=P1"), (264, MUM, "her slight"), (268, MUM, "her ee"), (275, MUM, "her laugh")]
tw, th = 75, 60; Z = 4
out = Image.new("RGB", (tw * Z * 4, (th * Z + 20) * 3), (255, 255, 255)); d = ImageDraw.Draw(out)
for i, (f, (x, y), lab) in enumerate(SEL):
    im = Image.open(H / "frames24" / f"{f:04d}.png").convert("RGB")
    c = im.crop((int(x - tw / 2), int(y - th / 2), int(x + tw / 2), int(y + th / 2))).resize((tw * Z, th * Z), Image.NEAREST)
    X, Y = (i % 4) * tw * Z, (i // 4) * (th * Z + 20)
    out.paste(c, (X, Y + 20)); d.text((X + 4, Y + 4), f"{lab}  f{f}", fill=(0, 0, 0))
out.save(H / sys.argv[1] if len(sys.argv) > 1 else H / "faces-zoom.png")
