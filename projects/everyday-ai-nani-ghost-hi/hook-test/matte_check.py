"""matte-check.png (v4): each F cutout over mid-grey (top row, the harsh test) and as it renders in version A
(bottom row: F2 hands out, F3 head out, F4 at the cut).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/matte_check.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cues  # noqa: E402
import render_hook as R  # noqa: E402

TW, TH = 480, 726
segs, _ = cues.timeline()
hook = next(s for s in segs if s["kind"] == "hook")
c = hook["cues"]
sheet = Image.new("RGB", (TW * 3, TH * 2), (128, 128, 128))
d = ImageDraw.Draw(sheet)
for i, (n, t) in enumerate([("F2", c["F2"] + 0.2), ("F3", c["F3"] + 1.0), ("F4", c["rush"])]):
    im = Image.open(R.CUT / f"{n}-cut.png")
    bg = Image.new("RGBA", im.size, (128, 128, 128, 255))
    bg.alpha_composite(im)
    sheet.paste(bg.convert("RGB").resize((TW, TH)), (i * TW, 0))
    d.text((i * TW + 8, 8), f"{n} cutout over mid-grey", fill=(0, 0, 0))
    fi = round((hook["start"] + t) * R.FPS)
    fr = R.finish(R.compose_hook(c, round(t * R.FPS) / R.FPS, fi), fi)
    sheet.paste(Image.fromarray(fr).resize((TW, int(TW * 1920 / 1080))).crop((0, 0, TW, TH)), (i * TW, TH))
    d.text((i * TW + 8, TH + 8), f"{n} as rendered (t {t:.2f})", fill=(255, 255, 0))
out = R.P / "hook-test/matte-check.png"
sheet.save(out)
print(out)
