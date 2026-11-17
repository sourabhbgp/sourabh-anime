"""Scenes 6+7 face crops (Scene 5 v2 method, anim/S5/faces2): tight square crops of the approved plates, upscaled to
1024 for Codex in-place edits. boxes.json: face -> [plate, x0, y0, size] (plate px). Run: python3 crops.py"""
import json
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
FR = HERE.parents[2] / "board" / "frames"
BOXES = {
    "him63": ["S6-03", 215, 490, 200],     # "Mummy! Kahan ho?" (plate: open, calling)
    "him64a": ["S6-04a", 270, 370, 260],   # blink lids (smile swap inside the blink)
    "him64b": ["S6-04b", 270, 370, 260],
    "him64c": ["S6-04c", 600, 300, 280],   # blink lids: the turn b > c is a cut inside a blink (v1)
    "him71a": ["S7-01a", 315, 550, 170],   # "Dho liye!" (plate: open proud grin)
    "him71b": ["S7-01b", 360, 565, 170],   # caught grin > the laugh burst
    "mum71b": ["S7-01b", 620, 590, 160],   # "Chal hat!" (plate: mock-stern pressed smile)
    "him72a": ["S7-02a", 140, 570, 270],   # the laugh (plate: wide)
    "mum72a": ["S7-02a", 545, 620, 270],
    "him72b": ["S7-02b", 250, 620, 250],
    "mum72b": ["S7-02b", 480, 640, 250],
    "two73a": ["S7-03a", 340, 620, 200],   # both small, her head on his shoulder: laugh bob
}
if __name__ == "__main__":
    (HERE / "boxes.json").write_text(json.dumps(BOXES, indent=1))
    for k, (pl, x, y, s) in BOXES.items():
        im = Image.open(FR / f"{pl}.png").convert("RGB").crop((x, y, x + s, y + s))
        im.save(HERE / "crops" / f"{k}.png")
        im.resize((1024, 1024), Image.LANCZOS).save(HERE / "crops" / f"{k}-1024.png")
        print(k, im.size)
