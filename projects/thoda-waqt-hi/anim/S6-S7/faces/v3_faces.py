"""build67 (v3): mouth states for the new kitchen finals P4 (two-shot laugh), P5 (head on shoulder), P6 (wide hold).
Crops from kitchen/plates/*.png (the 1080x1920 finals resized to plate 941x1672), Codex in-place edits, then fit.py +
composite.py as v1/v2. Mouths only, eyes OPEN and untouched, head locked. Run: python3 v3_faces.py -> jobs-v3.json"""
import json, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1]
import make_jobs as F   # noqa: E402 (rewrites jobs.json identically)
PL = HERE.parent / "kitchen" / "plates"
REL = "projects/thoda-waqt-hi/anim/S6-S7/faces"
BOXES = {"himP4": ["P4", 140, 300, 240], "mumP4": ["P4", 640, 300, 250],
         "himP5": ["P5", 110, 250, 210], "mumP5": ["P5", 320, 320, 230],
         "twoP6": ["P6", 220, 615, 240]}
EYES = " The eyes stay OPEN and bright exactly as drawn (never closed, never laughing crescents)."
WHO = {"him": "He is a young man laughing together with his mother. ", "mum": "She is a mother of about 40 to 45 laughing together with her son. "}
J = []
def job(i, crop, pre, txt):
    J.append(dict(id=i, out=f"{REL}/raw/{i}.png", refs=[f"{REL}/crops/{crop}-1024.png"], prompt=F.KEEP + pre + txt + EYES + F.LIPS))
WIDE = ("The laugh OPENS WIDER on a burst: the mouth open about half as tall as it is wide, the upper teeth along the top, "
        "the dark inside and a bit of tongue, both corners pulled wide up, the cheeks pushed up.")
HALF_FROM_SMILE = ("The closed smile OPENS into a laughing mouth: open about one third as tall as it is wide, the upper teeth "
                   "along the top, the dark inside below, both corners up, the cheeks pushed up.")
job("himP4-half", "himP4", F.MOUTH_CHEEKS, WHO["him"] + F.LAUGH_HALF)
job("himP4-smile", "himP4", F.MOUTH_CHEEKS, WHO["him"] + F.LAUGH_SMILE)
job("mumP4-half", "mumP4", F.MOUTH_CHEEKS, WHO["mum"] + F.LAUGH_HALF)
job("mumP4-smile", "mumP4", F.MOUTH_CHEEKS, WHO["mum"] + F.LAUGH_SMILE)
job("himP5-half", "himP5", F.MOUTH_CHEEKS, "He is a young man smiling down at his mother, her head on his shoulder. " + HALF_FROM_SMILE)
job("himP5-wide", "himP5", F.MOUTH_CHEEKS, "He is a young man laughing down at his mother, her head on his shoulder. " + WIDE)
job("mumP5-smile", "mumP5", F.MOUTH_CHEEKS, "She is a mother of about 40 to 45, her head resting on her son's shoulder. " + F.LAUGH_SMILE)
job("mumP5-wide", "mumP5", F.MOUTH_CHEEKS, "She is a mother of about 40 to 45 laughing, her head resting on her son's shoulder. " + WIDE)
job("twoP6-smile", "twoP6", "", "A young man and his mother, small in a wide shot, her head on his shoulder. ONLY HER mouth changes; "
    "his face, both pairs of eyes, the brows, heads and hair stay EXACTLY as they are. Her laughing mouth settles into a "
    "CLOSED happy smile: the lips together in one curved dark line, both corners up, cheeks high.")
if __name__ == "__main__":
    bx = json.loads((HERE / "boxes.json").read_text())
    for k, (pl, x, y, s) in BOXES.items():
        im = Image.open(PL / f"{pl}.png").convert("RGB").crop((x, y, x + s, y + s))
        im.save(HERE / "crops" / f"{k}.png")
        im.resize((1024, 1024), Image.LANCZOS).save(HERE / "crops" / f"{k}-1024.png")
        bx[k] = [pl, x, y, s]
    (HERE / "boxes.json").write_text(json.dumps(bx, indent=1))
    (HERE / "jobs-v3.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": J}, indent=1))
    print(len(J), "jobs")
