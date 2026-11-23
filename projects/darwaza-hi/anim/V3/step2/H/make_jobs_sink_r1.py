"""Polish r1: the H-06 sink in-betweens redrawn on drawer2's new H-06a/H-06b (no plaster flakes, no airborne glasses
arc: the glasses fall straight down close to her cheek). Step 1: the guide (jobs-sink-r1a.json); step 2 after cutting
it: the full-size edits (jobs-sink-r1b.json). Run: ../../../H/py make_jobs_sink_r1.py a|b"""
import json, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FR = ROOT / "projects/darwaza-hi/board/frames"
rel = lambda p: str(Path(p).resolve().relative_to(ROOT))
D = HERE / "sink_r1"
G = 12
NOFX = ("No plaster flakes, no dust, no debris, no motion lines, no speed lines, no airborne arc: a quiet, real fall. "
        "Eyes dry, no tears, no blood. No text, no numbers, no labels.")
if sys.argv[1] == "a":
    def L(n): return Image.open(FR / f"{n}.png").convert("RGB").resize((941, 1672), Image.LANCZOS)
    S = Image.new("RGB", (1024, 1536), "white"); cw, ch = 325, 578; oy = (1536 - 2 * ch - 3 * G) // 2
    for i, c in enumerate([L("H-06a"), None, None, None, None, L("H-06b")]):
        x = G + (i % 3) * (cw + G); y = oy + G + (i // 3) * (ch + G)
        S.paste(c.resize((cw, ch), Image.LANCZOS) if c else Image.new("RGB", (cw, ch), (150, 150, 150)), (x, y))
    S.save(D / "template6.png")
    jobs = [dict(id="H06r1-guide", aspect="2:3", out=rel(D / "guide6.png"), refs=[rel(D / "template6.png"), rel(FR / "H-06a.png"), rel(FR / "H-06b.png")],
                 prompt=("Image 1 is an animation sheet: a 3 by 2 grid of 6 cells, read left to right, top row then bottom row, white gutters. Cell 1 is image 2 (the START), "
                         "cell 6 is image 3 (the END). Redraw cells 2 to 5 as the smooth in-between frames from cell 1 to cell 6, keeping the exact same layout and borders and, "
                         "in every cell, the exact same camera, crop, wall, door frame on picture-right, key hook with keys, light switch and blue hall behind: the background "
                         "never moves. One action: an old Indian woman of about 60 (grey hair in a low bun, maroon-brown shawl, faded rose saree) has just struck her forehead "
                         "on the wall at the edge of the door frame; she slides slowly down the wall, her head tipping toward us, eyes closing. Her gold glasses, already off "
                         "her face, fall STRAIGHT DOWN close to her cheek, a little lower in each cell, from where they are in cell 1 to where they are in cell 6. Her head "
                         "size stays the same in every cell. " + NOFX))]
    json.dump({"jobs": jobs}, open(HERE / "jobs-sink-r1a.json", "w"), indent=1)
else:
    KEEP = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, the plaster wall, the wooden door frame on picture-right, the key hook "
            "with keys, the light switch, the dark blue hall behind on picture-left with its small lamp, the light, and the anime style and line quality of image 1. "
            "Do not move, zoom, crop or mirror anything. Change ONLY the woman's body, head, face and the falling glasses, to exactly the pose of image 2 (image 2 is "
            "only a pose guide: do not copy its blur, softness, colours or background). She stays exactly the woman of image 1: an old Indian woman of about 60, grey "
            "hair in a low bun with loose strands, maroon-brown shawl over a faded rose saree, gold stud earrings; same face, wrinkles and age, same head size. ")
    S = {"s2": ("H-06a", "Her forehead is still at the wall, eyes squeezed shut, sliding down a little; the glasses fall straight down beside her cheek, exactly where they are in image 2."),
         "s3": ("H-06a", "Lower down the wall, her head tipping toward us, eyes closing; the glasses lower, falling straight down near her chin, exactly where they are in image 2."),
         "s4": ("H-06b", "A little higher than in image 1, head turned toward us, eyes closed, mouth slack; the glasses falling straight down, exactly where they are in image 2."),
         "s5": ("H-06b", "Almost as image 1, only slightly higher; the glasses falling, exactly where they are in image 2.")}
    jobs = [dict(id=f"H06r1-{k}", aspect="9:16", out=rel(D / f"{k}.png"), refs=[rel(FR / f"{b}.png"), rel(D / f"g/g0{int(k[1])}.png")],
                 prompt=KEEP + a + " " + NOFX) for k, (b, a) in S.items()]
    json.dump({"jobs": jobs}, open(HERE / "jobs-sink-r1b.json", "w"), indent=1)
print("ok")
