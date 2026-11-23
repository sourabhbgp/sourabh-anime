"""Hook step 2, Codex batch 1: guide templates, crops and jobs-1.json. Run: ../../../H/py make_jobs1.py"""
import json
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FR = ROOT / "projects/darwaza-hi/board/frames"
rel = lambda p: str(Path(p).resolve().relative_to(ROOT))

def L(n): return Image.open(FR / f"{n}.png").convert("RGB").resize((941, 1672), Image.LANCZOS)

# H-00 turn: 3x2 sheet of the head-and-shoulders crop (y 110 to 896), cell 1 = a, cell 6 = b
G = 12; CW, CH = 541, 452; Y0, Y1 = 110, 896
def sheet3x2(cells, size, cw, ch, oy=0):
    S = Image.new("RGB", size, "white")
    for i, c in enumerate(cells):
        x = G + (i % 3) * (cw + G); y = oy + G + (i // 3) * (ch + G)
        S.paste(c.resize((cw, ch), Image.LANCZOS) if c else Image.new("RGB", (cw, ch), (150, 150, 150)), (x, y))
    return S
a, b = L("H-00a").crop((0, Y0, 941, Y1)), L("H-00b").crop((0, Y0, 941, Y1))
a.save(HERE / "turn/crop-a.png"); b.save(HERE / "turn/crop-b.png")
sheet3x2([a, None, None, None, None, b], (1672, 941), CW, CH).save(HERE / "turn/template6.png")
# H-06 sink: 3x2 of full 9:16 frames on a 2:3 sheet
c6a, c6b = L("H-06a"), L("H-06b")
sheet3x2([c6a, None, None, None, None, c6b], (1024, 1536), 325, 578, oy=(1536 - 2 * 578 - 3 * G) // 2).save(HERE / "sink/template6.png")
# mouth crops (1024 square)
L("H-00b").crop((366, 240, 926, 800)).resize((1024, 1024), Image.LANCZOS).save(HERE / "lips/H-00b-face.png")
L("H-01b").crop((560, 270, 860, 570)).resize((1024, 1024), Image.LANCZOS).save(HERE / "lips/H-01b-face.png")

STYLE = "the anime style and line quality of image 1"
jobs = []
jobs.append(dict(id="H00-turn-guide", aspect="16:9", out=rel(HERE / "turn/guide6.png"),
    refs=[rel(HERE / "turn/template6.png"), rel(HERE / "turn/crop-a.png"), rel(HERE / "turn/crop-b.png")],
    prompt=("Image 1 is an animation sheet: a 3 by 2 grid of 6 cells, read left to right, top row then bottom row, with white gutters. "
            "Cell 1 is image 2 (the START pose), cell 6 is image 3 (the END pose). Redraw cells 2 to 5 as the smooth in-between frames from cell 1 to cell 6, "
            "keeping the exact same layout, cell borders and camera in every cell, the same room behind her (blue wall, framed photo, plant, the wooden door on picture-right, "
            "the pendant lamp at the top) and the same warm evening light and anime style. One action, close on an old Indian woman of about 60 with grey hair in a low bun, "
            "thin gold oval reading glasses, small maroon bindi, a maroon-brown shawl over a faded rose saree: a doorbell has rung. Cell 2: ONLY her eyes have lifted, "
            "looking up toward the door on picture-right; her head is still bowed exactly as cell 1, mouth still closed. Cell 3: her head has begun to lift and turn toward "
            "picture-right, about one third of the way to cell 6, brows starting to rise, lips just parting. Cell 4: halfway, head lifted and turned, brows up, mouth opening. "
            "Cell 5: almost cell 6, head nearly at its end angle, mouth open in a hopeful call. Her head size stays the same in every cell; her shoulders turn a little with the head. "
            "Eyes open in every cell, no blink. Eyes dry, no tears. No motion lines, no text, no numbers, no labels.")))
FACE = ("Copy the picture EXACTLY in every cell: the same head position and angle, the same eyes and eyebrows, the gold oval glasses, the bindi, nose, wrinkles, "
        "grey hair strands, earring, skin colour, the background behind her, the light, same anime cel style, do not simplify, do not move or resize anything. ONLY the lips and the jaw change.")
CELLS = ("Cell 1 (top left): lips CLOSED, relaxed, one clean lip line, no teeth, mouth corners neutral. Cell 2 (top right): lips slightly parted, a thin dark gap, "
         "a hint of upper teeth. Cell 3 (bottom left): an open 'aa' sound, mouth clearly open, jaw lowered, upper teeth visible, tongue low, about as open as the original. "
         "Cell 4 (bottom right): a rounded 'o' sound, lips pushed forward into a round opening, narrower than cell 3, a little less tall. Clearly different shapes. "
         "Eyes open, dry, no tears. No text, no labels, no numbers.")
jobs.append(dict(id="H00b-mouths", aspect="1:1", out=rel(HERE / "lips/H-00b-grid.png"), refs=[rel(HERE / "lips/H-00b-face.png")],
    prompt=("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached face crop, same size, same framing, separated by thin pure white gutters. "
            + FACE + " She is an old, tired mother who has just heard the doorbell and calls her son's name toward the door in desperate hope: 'Sourabh?'. Her brows stay raised "
            "in hope in every cell. " + CELLS)))
jobs.append(dict(id="H01b-mouths", aspect="1:1", out=rel(HERE / "lips/H-01b-grid.png"), refs=[rel(HERE / "lips/H-01b-face.png")],
    prompt=("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached face crop, same size, same framing, separated by thin pure white gutters. "
            + FACE + " She is an old, tired mother rising from her chair, calling toward the door in desperate hope: 'Aayi beta, aayi!'. Her brows stay raised in hope in every cell. " + CELLS)))
jobs.append(dict(id="H02-empty", aspect="9:16", out=rel(HERE / "run/empty.png"), refs=[rel(FR / "H-02a.png")],
    prompt=("Edit image 1 in place. Remove the running woman completely, together with her reflection and shadow on the glossy tiles, and continue the hall naturally where she was: "
            "the tiles, their reflections of the lamp and the walls, the far wall and floor. Keep everything else identical: the same framing and size, the wooden chair leg and rail at the "
            "left edge, the long hall, walls, framed pictures, cane sofa, fan, pendant lamp, the shut front door with the thin warm strip under it, shelf, window, the light, and "
            + STYLE + ". Do not move, zoom, crop or mirror anything. No people, no text.")))
jobs.append(dict(id="H06-sink-guide", aspect="2:3", out=rel(HERE / "sink/guide6.png"),
    refs=[rel(HERE / "sink/template6.png"), rel(FR / "H-06a.png"), rel(FR / "H-06b.png")],
    prompt=("Image 1 is an animation sheet: a 3 by 2 grid of 6 cells, read left to right, top row then bottom row, white gutters. Cell 1 is image 2 (the START), cell 6 is image 3 (the END). "
            "Redraw cells 2 to 5 as the smooth in-between frames from cell 1 to cell 6, keeping the exact same layout and borders and, in every cell, the exact same camera, crop, wall, "
            "door frame on picture-right, key hook with keys, light switch, cracked plaster and blue hall behind: the background never moves. One action: an old Indian woman of about 60 "
            "(grey hair in a low bun, maroon-brown shawl, faded rose saree) has just struck her forehead on the wall at the edge of the door frame. Cell 2: her face still against the wall, "
            "eyes squeezed, mouth open in pain, her body starting to slide down; her gold glasses have flown a little further from her face, falling. Cell 3: she slides lower down the wall, "
            "her head tipping away from the wall toward us, eyes closing, the glasses lower, falling past her chin. Cell 4: lower still, her head turned more toward us, eyes closed, mouth "
            "slack, the glasses near her chest, falling. Cell 5: almost cell 6, her head and shoulders at nearly the cell 6 height, the glasses lower, near the cell 6 spot. Her head size "
            "stays the same in every cell; she only sinks downward and turns a little toward us. Small white flakes of plaster fall. Eyes dry, no tears, no blood. No motion lines, no text.")))
jobs.append(dict(id="H07-blink", aspect="9:16", out=rel(HERE / "h07/eyes-closed.png"), refs=[rel(FR / "H-07.png")],
    prompt=("Edit image 1 in place. Keep the whole picture identical: the same framing and size, the hall floor, the wall, the door and the warm strip of light under it with the two "
            "foot shadows, the parcel by her knees, the glasses on the floor, her body, shawl, saree, hands, hair, the bump on her forehead, the light, and " + STYLE + ". "
            "Do not move, zoom, crop or mirror anything. Change ONLY her eyes: both eyes gently CLOSED in a slow blink, the upper lids down, the lash lines curved down, brows exactly as "
            "image 1. Mouth exactly as image 1. Eyes dry, no tears. No text.")))
jobs.append(dict(id="H07-feet", aspect="9:16", out=rel(HERE / "h07/feet-shift.png"), refs=[rel(FR / "H-07.png")],
    prompt=("Edit image 1 in place. Keep the whole picture identical: the same framing and size, the woman lying on the floor exactly as she is, the parcel, the glasses, the wall, the "
            "door, the tiles, the light, and " + STYLE + ". Do not move, zoom, crop or mirror anything. Change ONLY the two dark foot shadows in the warm strip of light under the "
            "door: the person outside shifts their weight, so the LEFT shadow (nearer the hinge, picture-left) becomes a little shorter and narrower as that heel lifts, and the RIGHT "
            "shadow slides about a finger's width to the right. Everything else, including the strip of light, exactly as image 1. No text.")))
B4 = json.load(open(ROOT / "projects/darwaza-hi/anim/H/work/jobs-b4.json"))["jobs"]
for j in B4:
    k = j["id"].split("-")[-1]
    if k not in ("c02", "c03", "c04", "c05", "c06", "c07", "c08"):
        continue
    p = j["prompt"].replace("the woman of image 1 and image 3", "the woman of image 1").replace(" parcels,", "")
    jobs.append(dict(id=f"H02-run-{k}", aspect="9:16", out=rel(HERE / f"run/{k}.png"),
                     refs=[rel(FR / "H-02a.png"), j["refs"][1]], prompt=p))
json.dump({"jobs": jobs}, open(HERE / "jobs-1.json", "w"), indent=1)
print(len(jobs), "jobs")
