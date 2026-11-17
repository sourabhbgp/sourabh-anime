"""Walk pilot: the model's input crops. CROP (plate px, 640x640) covers his whole path from the left edge of the
picture to where the plate has him (front foot at x 372), head 790 to feet 1235, with the scooter in front; scaled
1.5 x to 960x960 so the model works above plate resolution. first = the clean plate (him painted out), last = the plate.
  python prep.py   (.venv-parler)"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
PLATE = HERE.parents[2] / "board" / "frames" / "S3-06.png"
CROP = (0, 690, 640, 1330)
MW = MH = 960

if __name__ == "__main__":
    for tag, src in (("clean", HERE / "in" / "S3-06-clean.png"), ("plate", PLATE)):
        Image.open(src).convert("RGB").crop(CROP).resize((MW, MH), Image.LANCZOS).save(HERE / "in" / f"{tag}-960.png")
    (HERE / "in" / "crop.json").write_text(json.dumps({"crop": CROP, "model": [MW, MH]}))
    print("ok")
