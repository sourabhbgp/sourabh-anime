"""Sobs pilot: crop S2-16c around the two of them (his head, shoulders, back, her hands and face for context) and
scale it 8/7 to 928x992 for the video model, so the model works above plate resolution and comes back sharp.
Run with .venv-parler:  python prep.py"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parents[2] / "board" / "frames"
PLATE = "S2-16c"
CROP = (0, 430, 812, 1298)        # plate px (x0, y0, x1, y1): 812 x 868
MW, MH = 928, 992                 # model px = crop x 8/7 (both multiples of 16; 920,576 px = the 720x1280 budget)

if __name__ == "__main__":
    im = Image.open(FRAMES / f"{PLATE}.png").convert("RGB")
    assert (CROP[2] - CROP[0]) * MH == (CROP[3] - CROP[1]) * MW
    im.crop(CROP).resize((MW, MH), Image.LANCZOS).save(HERE / "in" / f"{PLATE}-model.png")
    (HERE / "in" / "crop.json").write_text(json.dumps(dict(plate=PLATE, crop=CROP, model=[MW, MH]), indent=1))
    print("ok")
