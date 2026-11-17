"""Scene 5 v2 face and hand crops: tight square crops of the approved plates, upscaled to 1024 for Codex edits.
boxes.json: name -> [plate, x0, y0, size] in plate px. Run: python3 crops.py"""
import json
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
FR = HERE.parents[2] / "board" / "frames"
BOXES = {
    "him02": ["S5-02", 170, 620, 280], "a02": ["S5-02", 480, 660, 280],
    "him04": ["S5-04", 60, 780, 280], "a04": ["S5-04", 390, 830, 300], "b04": ["S5-04", 660, 800, 280],
    "unc01": ["S5-01", 730, 760, 172], "unc02": ["S5-02", 450, 470, 240], "unc04": ["S5-04", 490, 520, 344],
}
if __name__ == "__main__":
    (HERE / "boxes.json").write_text(json.dumps(BOXES, indent=1))
    for k, (pl, x, y, s) in BOXES.items():
        im = Image.open(FR / f"{pl}.png").convert("RGB").crop((x, y, x + s, y + s))
        im.save(HERE / "crops" / f"{k}.png")
        im.resize((1024, 1024), Image.LANCZOS).save(HERE / "crops" / f"{k}-1024.png")
        print(k, im.size)
