"""Scene 3a/3b + floor step 2, Codex batch 1 (in-place edits and the S3-03b mouth sheet). Run: ../../../H/py make_jobs.py"""
import json
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FR = ROOT / "projects/darwaza-hi/board/frames"
rel = lambda p: str(Path(p).resolve().relative_to(ROOT))
Image.open(FR / "S3-03b.png").convert("RGB").resize((941, 1672)).crop((425, 320, 725, 620)).resize((1024, 1024), Image.LANCZOS).save(HERE / "lips/S3-03b-face.png")
WHO = ("She stays exactly the same old Indian woman of about 60 (grey hair, maroon-brown shawl over a faded rose saree, two thin gold bangles), the same size and age. "
       "Eyes dry, no tears. Do not simplify. No text.")
KEEP = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, every object, the room, the light, and the anime style and line quality of image 1. "
        "Do not move, zoom, crop or mirror anything. ")
J = []
def job(id_, refs, prompt, out=None, aspect="9:16"):
    J.append(dict(id=id_, aspect=aspect, out=rel(out or HERE / f"e/{id_}.png"), refs=[rel(r) for r in refs], prompt=prompt))
# SLOW 2: her shoulders at the bell
job("A2-ab", [FR / "S3-A2a.png", FR / "S3-A2b.png"], KEEP + "Image 2 is the next key of the same shot. Change ONLY the woman, to the pose exactly halfway between image 1 and image 2: her hands on the table edge, her shoulders lifted HALF as far as in image 2, her head as image 1. " + WHO)
job("A2-bc1", [FR / "S3-A2b.png", FR / "S3-A2c.png"], KEEP + "Image 2 is the next key of the same shot. Change ONLY the woman, to the pose one third of the way from image 1 to image 2: her shoulders starting to sink back down, her hands starting to slide back off the table edge. " + WHO)
job("A2-bc2", [FR / "S3-A2b.png", FR / "S3-A2c.png"], KEEP + "Image 2 is the next key of the same shot. Change ONLY the woman, to the pose two thirds of the way from image 1 to image 2: her shoulders almost sunk as in image 2, her hands sliding off the table edge, nearly as in image 2. " + WHO)
# S3-A3: the foot pushes the box in; the door closes
job("A3-m1", [FR / "S3-A3a.png", FR / "S3-A3b.png"], KEEP + "Image 2 is a later key of the same shot (the door shut, the box where it stops). Change ONLY the cardboard box and her foot: the box has slid one third of the way from where it is in image 1 toward where it stands in image 2, her foot in the worn chappal right behind it, still pushing; the door stays open exactly as image 1, her saree hem and the lane outside as image 1. The box keeps its size and shape and sits flat on the floor. No text.")
job("A3-m2", [FR / "S3-A3a.png", FR / "S3-A3b.png"], KEEP + "Image 2 is a later key of the same shot (the door shut, the box where it stops). Change ONLY the cardboard box and her foot: the box now stands exactly where it stands in image 2, her foot in the worn chappal drawing back toward the doorway; the door stays open exactly as image 1, her saree hem and the lane outside as image 1. The box keeps its size and shape and sits flat on the floor. No text.")
job("A3-door", [FR / "S3-A3b.png", FR / "S3-A3a.png"], KEEP + "Image 2 is an earlier key of the same shot (the door open). Change ONLY the door: it is half closed, swinging shut, halfway between image 2 and image 1, a narrow wedge of the night lane and street light showing through the gap; nobody visible in the gap. The box stays exactly where it is in image 1. No text.")
# S3-03: lip sync sheet and the comb move
job("S3-03b-mouths", [HERE / "lips/S3-03b-face.png"], ("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached face crop, same size, same framing, separated by thin pure white gutters. "
    "Copy the picture EXACTLY in every cell: the same head position and angle, the same eyes and eyebrows, the gold oval glasses, the bindi, nose, wrinkles, grey hair strands, earring, skin colour, the background, the warm lamp light, same anime cel style, do not simplify, do not move or resize anything. ONLY the lips and the jaw change. "
    "She is a tired old mother, softly wondering aloud to herself with a small wakening hope: 'Kahin... khud toh nahi aa raha?'. Cell 1 (top left): lips CLOSED, relaxed, one clean lip line, no teeth. Cell 2 (top right): lips slightly parted, a thin dark gap. "
    "Cell 3 (bottom left): an open 'aa' sound, mouth open, jaw lowered, upper teeth visible, about as open as normal soft speech. Cell 4 (bottom right): a rounded 'o' sound, lips pushed forward into a small round opening. Clearly different shapes. Eyes open, dry, no tears. No text, no labels, no numbers."), out=HERE / "lips/S3-03b-grid.png", aspect="1:1")
job("S3-03-bc", [FR / "S3-03b.png", FR / "S3-03c.png"], KEEP + "Image 2 is the next key of the same shot. Change ONLY her arms and hands, to the pose halfway between image 1 and image 2: her left hand has just set the phone down flat on the table, her right hand is rising toward her hair holding the black comb, at the height of her chin; her face and head exactly as image 1. " + WHO)
# S3-04: the wipe and the plate landing
job("S3-04-wipe", [FR / "S3-04c.png"], KEEP + "Change ONLY her hand: it is at the START of a wiping stroke, a hand's width higher and further back on the mustard sweater's shoulder than in image 1, palm flat on the wool, fingers together. The sweater, the table and her sleeve as image 1. " + WHO)
job("S3-04-mid", [FR / "S3-04a.png", FR / "S3-04b.png"], KEEP + "Image 2 is the next key of the same shot. Change ONLY her hands and the steel plate with its small bowl: halfway between image 1 and image 2, the plate lowering toward the table, a finger's height above the wood, held the same way. No text.")
# S3-05: the blink before the sink, the sink in-betweens
job("S3-05-blink", [FR / "S3-05a.png"], KEEP + "Change ONLY her eyes: both gently CLOSED in a blink, upper lids down, lash lines curved down, brows exactly as image 1. Mouth as image 1. " + WHO)
job("S3-05-s1", [FR / "S3-05a.png", FR / "H-01a.png"], KEEP + "Image 2 is a later key of the same shot (later in the evening, colder light). Keep the warm gold light of image 1. Change ONLY her posture, one third of the way from image 1 to image 2: her back starting to sink, shoulders dropping a little, head lowering a little, the face slowly losing its hope. " + WHO)
job("S3-05-s2", [FR / "S3-05a.png", FR / "H-01a.png"], KEEP + "Image 2 is a later key of the same shot (later in the evening, colder light). Keep the warm gold light of image 1. Change ONLY her posture, two thirds of the way from image 1 to image 2: her back sinking, shoulders down, head lowered almost as in image 2, the face nearly as hopeless as image 2. " + WHO)
# S3-07: her fingers open toward the light
job("S3-07-fing", [FR / "H-07.png", FR / "S3-07f.png"], KEEP + "Image 2 is a later key of the same shot. Change ONLY the fingers of her outstretched hand on the floor: halfway between image 1 (curled) and image 2 (open toward the light), fingers half uncurled. Her arm, wrist, bangles, the glasses, the strip of light and the foot shadows exactly as image 1. No text.")
json.dump({"jobs": J}, open(HERE / "jobs-1.json", "w"), indent=1)
print(len(J))
