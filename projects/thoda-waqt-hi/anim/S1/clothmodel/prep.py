"""Cloth-model pilot: crop each plate around her hair and skirt and scale the crop to 720x1280 for the video model.
The crop is smaller than the plate (648x1152 plate px), so the model works ABOVE plate resolution (1.11 x) and its
pixels come back down onto the plate without getting soft.  Run with .venv-parler:  python prep.py"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parents[2] / "board" / "frames"
# plate px (x0, y0, x1, y1), 9:16
# "<plate>-hair": a tighter crop of the same plate for the hair alone (432x768 plate px = 1.67 x in the model)
CROPS = {"S1-01": (293, 262, 941, 1414), "S1-03ha": (260, 100, 908, 1252), "S1-01-hair": (420, 240, 852, 1008)}
MW, MH = 720, 1280

if __name__ == "__main__":
    for name, box in CROPS.items():
        im = Image.open(FRAMES / f"{name.replace('-hair', '')}.png").convert("RGB")
        assert (box[2] - box[0]) * 16 == (box[3] - box[1]) * 9, name
        im.crop(box).resize((MW, MH), Image.LANCZOS).save(HERE / "in" / f"{name}-720.png")
    (HERE / "in" / "crops.json").write_text(json.dumps(CROPS, indent=1))
    print("ok")
