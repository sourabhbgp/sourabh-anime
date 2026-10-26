# Contact sheet per key for the live page: key head, m0-m3, closed blink, hair left/right (face area only, labelled order).
# Usage (repo root): python3 lab/expression-test-v4/make_sheets.py
import pathlib
from PIL import Image
F = pathlib.Path(__file__).parent / "art/face"
for k, key in (("k1", "src"), ("k2", "key"), ("k3", "src"), ("kh", "key"), ("k4", "src"), ("k5", "src")):
    names = [key, "m0", "m1", "m2", "m3", "e2", "hl", "hr"]
    ims = [Image.open(F / k / f"{n}.png").convert("RGB").crop((60, 40, 460, 500)).resize((200, 230)) for n in names if (F / k / f"{n}.png").exists()]
    sheet = Image.new("RGB", (200 * 4, 230 * ((len(ims) + 3) // 4)), "white")
    for i, im in enumerate(ims): sheet.paste(im, ((i % 4) * 200, (i // 4) * 230))
    sheet.save(F / f"sheet-{k}.png")
