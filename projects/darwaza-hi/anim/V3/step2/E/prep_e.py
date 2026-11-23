"""builder3 (E1, E2, E3) prep: work copies of the key frames for the Codex in-place edits, the E3-03c crop, the face
boxes for the mouth sheets. All plates 941x1672 (E3-02 frames are 941x1872: the build shows their centre 1672 rows, so
the work copies are that centre crop). Run: ../../../H/py prep_e.py"""
import json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FR = HERE.parents[3] / "board/frames"
PS = (941, 1672)
C3C = (120, 330, 660, 1290)            # E3-03c crop (9:16), upscaled to 941x1672 for the reach edit
FACES = {                              # tag: (frame, (x, y, size) in plate px, mouth centre in face px)
    "e13": ("E1-03b", (167, 669, 340), (170, 200)),
    "e32": ("E3-02b", (360, 380, 280), (135, 167)),
    "e33a": ("E3-03a2", (320, 470, 280), (140, 197)),
    "e33c": ("E3-03c2", (405, 470, 140), (70, 100)),
}


def fr(n):
    im = Image.open(FR / f"{n}.png").convert("RGB")
    if im.size == (941, 1872):
        im = im.crop((0, 100, 941, 1772))
    return im if im.size == PS else im.resize(PS, Image.LANCZOS)


if __name__ == "__main__":
    (HERE / "work").mkdir(exist_ok=True)
    for n in ("E1-03a", "E1-03b", "E1-03c", "E3-01a", "E3-01b", "E3-02a", "E3-02b", "E3-02c", "E3-03b", "E3-03b2"):
        fr(n).save(HERE / f"work/{n}.png")
    for n in ("E3-03c", "E3-03c2"):
        fr(n).crop(C3C).resize(PS, Image.LANCZOS).save(HERE / f"work/{n}-crop.png")
    for tag, (n, (x, y, s), m) in FACES.items():
        d = HERE / "lipsync" / tag
        d.mkdir(parents=True, exist_ok=True)
        f = fr(n).crop((x, y, x + s, y + s))
        f.save(d / "face.png")
        f.resize((1024, 1024), Image.LANCZOS).save(d / "face-1024.png")
        (d / "box.json").write_text(json.dumps({"panel": n, "box": [x, y, s], "mouth_guess": m}, indent=1))
    print("ok")
