"""Crops for the step 2 Codex edits (S1 + S2, builder2): each crop box is 9:16 in 941x1672 board px, upscaled to
941x1672 so Codex draws the small figures at full detail. Face crops for the mouth sheets at 1024.
Run: ../../H/py prep_crops.py"""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
FR = HERE.parents[2] / "board/frames"
PS = (941, 1672)
CROPS = {"C201": (180, 790, 620, 1572), "C204": (250, 480, 650, 1191), "C209": (240, 400, 860, 1502)}
FACES = {"m03b": ("S2-03b", (530, 380, 750, 600)), "m08a": ("S2-08a", (420, 540, 620, 740))}


def fr(n):
    im = Image.open(FR / f"{n}.png").convert("RGB")
    return im if im.size == PS else im.resize(PS, Image.LANCZOS)


if __name__ == "__main__":
    for c, frames in (("C201", ("S2-01a", "S2-01b")), ("C204", ("S2-04a", "S2-04b")), ("C209", ("S2-09a", "S2-09b"))):
        for n in frames:
            fr(n).crop(CROPS[c]).resize(PS, Image.LANCZOS).save(HERE / f"S2/work/{n}-{c}.png")
    for n in ("S2-03a", "S2-03b", "S2-07a", "S2-07b", "S2-08a", "S2-08b", "S2-08c"):
        fr(n).save(HERE / f"S2/work/{n}.png")
    for tag, (n, b) in FACES.items():
        f = fr(n).crop(b)
        f.save(HERE / f"S2/lipsync/{tag}/face.png")
        f.resize((1024, 1024), Image.LANCZOS).save(HERE / f"S2/lipsync/{tag}/face-1024.png")
    fr("S1-07c").save(HERE / "S1/work/S1-07c.png")
    print("ok")
