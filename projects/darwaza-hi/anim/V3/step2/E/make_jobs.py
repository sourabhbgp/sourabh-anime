"""builder3 Codex jobs, round 1 (E1-03, E3-01, E3-02, E3-03a2 mouths). E3-03b/b2/c/c2 wait for the redrawn layers.
Writes jobs-1.json. Run: python3 make_jobs.py; then from the repo root:
python3 scripts/codex_image.py --jobs projects/darwaza-hi/anim/V3/step2/E/jobs-1.json --max-parallel 4"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = "projects/darwaza-hi/anim/V3/step2/E"
KEEP = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, every object, the room, "
        "the light, the colours, the painted anime style and line quality of image 1. Do not move, zoom, crop or mirror "
        "anything. ")
MUM = ("She stays exactly the same woman as image 1: an old Indian mother, long loose grey and white hair, the same face, "
       "wrinkles, bruise and age. Hands have five fingers, natural size, the same thin gold bangles. ")
END = "No motion lines, no text, no numbers."
FLOOR = ("She lies on her side on the dark tiled floor of the hall at night after a fall, near the door, cool blue night "
         "light, a thin strip of light under the door. ")
SHAWL = ("She sits at the dining table at dusk, warm low sunlight, a maroon shawl over a faded pink saree, gold-rimmed glasses "
         "with one cracked lens, a healing bruise on her temple. ")


def mouth(tag, who, line):
    return dict(id=f"{tag}-mouths", aspect="1:1", out=f"{R}/lipsync/{tag}/mouths-grid.png",
                refs=[f"{R}/lipsync/{tag}/face-1024.png"],
                prompt=("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached "
                        "face crop, same size, same framing, separated by thin pure white gutters. Copy the picture EXACTLY "
                        "in every cell: the same head position and angle, the same eyes, eyebrows, hair strands, nose, ears, "
                        "glasses, skin colour and wrinkles, the background, the light, the same painted anime style, do not "
                        "simplify, do not move or resize anything. ONLY the lips and the jaw change. Her eyes stay OPEN "
                        f"exactly as in the original. {who} saying in Hindi: '{line}'. Cell 1 (top left): lips CLOSED, one "
                        "clean lip line, no teeth. Cell 2 (top right): lips slightly parted, a thin dark gap, a hint of upper "
                        "teeth. Cell 3 (bottom left): an open 'aa' sound, mouth clearly open, jaw lowered, upper teeth "
                        "visible. Cell 4 (bottom right): a rounded 'o' sound, lips pushed forward into a small round "
                        "opening, narrower than cell 3. Clearly different shapes. No tears. No text, no labels, no numbers."))


def edit(id_, out, refs, change):
    return dict(id=id_, aspect="9:16", out=f"{R}/edits/{out}.png", refs=[f"{R}/work/{r}.png" for r in refs],
                prompt=KEEP + "Change ONLY this: " + change + " " + MUM + END)


J = [
    mouth("e13", "An old mother lying hurt on the floor at night, weak, in pain, trying to call her son's name,",
          "S... Sau..."),
    mouth("e32", "An old mother smiling softly, tender, a little teasing, remembering her son,",
          "Tumne kaha tha na... aake pehnunga."),
    mouth("e33a", "An old mother laughing softly and warmly, eyes open,", "(a small soft laugh) ha... ha..."),
    edit("E1-03-blink", "e13-blink", ["E1-03b"], FLOOR + "her eyes are gently CLOSED in a slow tired blink: both upper "
         "eyelids fully down, lashes resting, brows exactly as image 1. Her mouth, face, hair, arm, hand and the floor "
         "exactly as image 1."),
    edit("E1-03-h1", "e13-h1", ["E1-03b", "E1-03c"], FLOOR + "her hand on the floor has just started to lift toward image "
         "2: the heel of the palm still resting on the tiles, the fingers peeling up a little off the floor, slightly "
         "curled, weak. The wrist and forearm a tiny bit higher than image 1. Her face, eyes, mouth, hair, bangles and the "
         "floor exactly as image 1."),
    edit("E1-03-h2", "e13-h2", ["E1-03b", "E1-03c"], FLOOR + "her hand has lifted off the floor, one third of the way from "
         "image 1 to image 2: the whole hand a few centimetres above the tiles, wrist raised, fingers loosely curled and "
         "starting to open, reaching weakly forward. A soft shadow of the hand on the tiles below it. Her face, eyes, "
         "mouth, hair, bangles and the floor exactly as image 1."),
    edit("E1-03-h3", "e13-h3", ["E1-03b", "E1-03c"], FLOOR + "her hand is two thirds of the way from image 1 to image 2: "
         "lifted clearly above the tiles and further forward, fingers opening and spreading toward the reach of image 2, "
         "trembling, weak. A soft shadow of the hand on the tiles. Her face, eyes, mouth, hair, bangles and the floor "
         "exactly as image 1."),
    edit("E3-01-s1", "e31-s1", ["E3-01a", "E3-01b"], "her palm has slid a little way down the mustard sweater's sleeve: one "
         "third of the way from where image 1 has the hand to where image 2 has it, fingers flat on the wool, the forearm "
         "following. The sweater, its folds and knit pattern, the chair, the shawl fringe and the light exactly as image 1."),
    edit("E3-01-s2", "e31-s2", ["E3-01a", "E3-01b"], "her palm has slid down the mustard sweater's sleeve two thirds of the "
         "way from where image 1 has the hand to where image 2 has it, fingers flat on the wool, the forearm following. "
         "The sweater, its folds and knit pattern, the chair, the shawl fringe and the light exactly as image 1."),
    edit("E3-01-s3", "e31-s3", ["E3-01a", "E3-01b"], "her hand and forearm are exactly where image 2 has them (the palm lower "
         "down the sleeve, the same angle of the wrist and arm as image 2), fingers flat on the wool. Everything else "
         "exactly as image 1: the sweater, its folds and knit pattern, the chair, the shawl and its fringe, the light."),
    edit("E3-02-p1", "e32-p1", ["E3-02b", "E3-02a"], SHAWL + "both her hands are halfway between image 2 and image 1: "
         "the fingers just lifting off the shoulders of the mustard sweater on the chair back in front of her, the "
         "palms a little above the wool, fingers relaxed and slightly curved. Her face, glasses, hair, shawl, the "
         "sweater and the room exactly as image 1."),
    edit("E3-02-p2", "e32-p2", ["E3-02b", "E3-02c"], SHAWL + "both her hands are halfway between image 1 and image 2: palms "
         "down, coming down onto the shoulders of the mustard sweater, almost touching the wool, lower than in image 1 "
         "and higher than in image 2. Her face, glasses, hair, shawl, the sweater and the room exactly as image 1."),
]
json.dump({"jobs": J}, open(HERE / "jobs-1.json", "w"), indent=1)
print(len(J), "jobs")
