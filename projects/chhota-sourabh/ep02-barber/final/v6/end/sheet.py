"""v6-end look sheets: haired faces at full crop size (look/faces6.jpg) and at phone size."""
import json
from PIL import Image, ImageDraw
C = json.load(open("final/v6/end/clean/crops.json"))
ks = ["FA", "FA-happy", "FA-sad", "FC-down", "FD-up", "S1-03Wr1", "S1-03r1", "S1-08r2", "S1-08r2-blow"]
S = 520
sh = Image.new("RGB", (S * 3, S * 3), "white")
for i, k in enumerate(ks):
    p = f"final/v6/frames/{k}.png" if k.startswith("S1") else f"betrayal-test/v2/reg6/{k}.png"
    b = C["S1-08r2" if k.endswith("blow") else k][1]
    im = Image.open(p).convert("RGB").crop(tuple(b)).resize((S, S), Image.LANCZOS)
    sh.paste(im, ((i % 3) * S, (i // 3) * S)); ImageDraw.Draw(sh).text(((i % 3) * S + 6, (i // 3) * S + 6), k, fill="red")
sh.save("final/v6/end/look/faces6.jpg", quality=90)
