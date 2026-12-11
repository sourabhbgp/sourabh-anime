"""qa/chart-<line>.png: voice level (dB), the aligned sounds, ElevenLabs' words, the mouth charted on every frame."""
import json, numpy as np, te, chart
from PIL import Image, ImageDraw
b = json.load(open(te.TE / "audio/beats.json")); ph = json.load(open(te.VIDEO / "phones.json")); ch = json.load(open(te.VIDEO / "charts.json"))
from lines import LINES
import align
x = chart.load(); e = chart.env(x)
rowsim = []
PX = 16                                     # px per frame
COL = {"C": (70, 70, 80), "S": (90, 130, 190), "E": (90, 190, 130), "A": (230, 110, 70), "O": (210, 180, 60)}
for ln, bl in zip(LINES, b["lines"]):
    f0, f1 = ln["region"]
    f0 -= 2
    W = (f1 - f0) * PX + 20
    im = Image.new("RGB", (max(W, 900), 150), (16, 16, 16)); d = ImageDraw.Draw(im)
    X = lambda t: (t * 30 - f0) * PX
    loud = np.percentile(e[int(bl["start"] * 100):int(bl["end"] * 100)], 92)
    for i in range(int(f0 / 30 * 100), int(f1 / 30 * 100) + 1):
        h = int(np.clip((e[i] - loud + 40) / 40, 0, 1.15) * 60)
        d.rectangle([X(i / 100), 110 - h, X(i / 100) + PX * .3 - 1, 110], fill=(80, 150, 100))
    d.line([0, 110 - int(60 * 8 / 40), im.size[0], 110 - int(60 * 8 / 40)], fill=(60, 60, 60))
    for p, q, s in ph[ln["id"]]:
        d.text((X(p) + 1, 112), s, fill=(255, 230, 150)); d.line([X(p), 48, X(p), 122], fill=(120, 110, 60))
    for w in bl["words"]:
        d.text((X(w["start"]), 14), w["roman"], fill=(160, 200, 255)); d.line([X(w["start"]), 14, X(w["start"]), 60], fill=(70, 100, 160))
    for k, s in ch[ln["shot"]].items():
        k = int(k)
        if f0 <= k < f1:
            d.rectangle([(k - f0) * PX, 126, (k - f0) * PX + PX - 2, 146], fill=COL.get(s, (200, 80, 200))); d.text(((k - f0) * PX + 4, 130), s, fill=(0, 0, 0))
    d.text((2, 2), f"{ln['id']} {ln['shot']} f{f0}", fill=(255, 255, 255))
    im.save(te.TE / f"qa/chart-{ln['id']}.png"); rowsim.append(im)
W = max(i.size[0] for i in rowsim)
for n in range(0, 16, 6):
    g = rowsim[n:n + 6]; o = Image.new("RGB", (max(i.size[0] for i in g), 150 * len(g)))
    for j, i in enumerate(g): o.paste(i, (0, 150 * j))
    o.save(f"/private/tmp/poora-te-plot{n // 6}.png")
