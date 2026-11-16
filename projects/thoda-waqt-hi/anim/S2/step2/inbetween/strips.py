"""Strip per move: key A, each in-between, key B, cropped on the moving region, every drawing in order (full res crop).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S2/step2/inbetween/strips.py"""
import json
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
KEYS = HERE.parents[3] / "board" / "frames"
CROP = {"S2-11bc-head": (290, 620, 590, 940), "S2-14ab-hand": (380, 520, 800, 1180),
        "S2-14bc-touch": (160, 500, 720, 1270), "S2-16ab-lean": (0, 340, 941, 1500), "S2-16bc-lean": (0, 340, 941, 1500)}
mv = json.loads((HERE / "moves.json").read_text())
for name, box in CROP.items():
    m = mv[name]
    paths = [KEYS / f"{m['a']}.png"] + [HERE / s["image"] for s in m["swaps"]] + [KEYS / f"{m['b']}.png"]
    labels = [m["a"]] + [f"f{s['frame']} " + ",".join(f"{p['id'][-3:]}@{p.get('t')}" for p in s["parts"]) for s in m["swaps"]] + [f"{m['b']} f{m['b_from']}"]
    ims = [Image.open(p).convert("RGB").crop(box) for p in paths]
    w, h = ims[0].size
    sc = min(1.0, 2400 / (w * len(ims)))
    w2, h2 = int(w * sc), int(h * sc)
    W = Image.new("RGB", (len(ims) * (w2 + 8), h2 + 24), "white")
    d = ImageDraw.Draw(W)
    for i, (im, lb) in enumerate(zip(ims, labels)):
        W.paste(im.resize((w2, h2), Image.LANCZOS), (i * (w2 + 8), 24))
        d.text((i * (w2 + 8) + 4, 6), lb, fill="black")
    W.save(HERE / f"strip-{name}.jpg", quality=92)
    print(name, W.size)
