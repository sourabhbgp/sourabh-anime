"""Handover (S3-07) video-model inputs: a plate crop of both men's arms, hands, the glass and laps (no heads),
scaled to 960x960 so the model works above plate resolution. first = S3-07b, last = S3-07c.
  python prep.py   (.venv-parler)"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FR = HERE.parents[2] / "board" / "frames"
CROP = (0, 880, 680, 1560)
MW = MH = 960

if __name__ == "__main__":
    for tag in ("S3-07b", "S3-07c"):
        Image.open(FR / f"{tag}.png").convert("RGB").crop(CROP).resize((MW, MH), Image.LANCZOS).save(HERE / "in" / f"{tag}-960.png")
    (HERE / "in" / "crop.json").write_text(json.dumps({"crop": CROP, "model": [MW, MH]}))
    print("ok")
