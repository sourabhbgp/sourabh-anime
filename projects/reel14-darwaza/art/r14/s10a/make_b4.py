import json, sys
sys.path.insert(0, ".")
from common import *
from make_b3 import FEAT
O = P + "art/r14/s10a/raw/"; OUT = P + "art/r14/s10a/out/"
LEFT = ("Both irises sit toward the LEFT corners of her eyes (toward the left edge of the picture, the side her face is turned "
        "to), never toward the right. ")
def FIN(frac, out):
    return {"id": out.split("/")[-1][:-4], "refs": [OUT + "S10-12a.png", OUT + "S10-12a-f3.png"], "out": out, "prompt":
            "EDIT image 1 (a close-up of an old woman at her door at dusk). Image 1 is the START of a move (her right hand raised, "
            "one finger up) and image 2 is its END (the hand dropped to the bottom left, holding the pallu edge). Draw ONE "
            "in-between drawing: change ONLY her right hand and forearm: " + frac + " Five bony fingers, joined to the wrist; "
            "the forearm comes up from the bottom left edge of the frame. Where the hand was in image 1, show the maroon blouse "
            "and her neck as in image 2. Keep EVERYTHING else exactly as image 1, pixel for pixel: her head, face, eyes, mouth, "
            "hair strands, bruise, the pallu, the background and lamp, the camera and framing. Same anime style. No text."}
jobs = [
 FEAT(OUT + "S10-09a.png", O + "S10-09i-v2.png",
      "the in-between of a look rising: her eyes now look to picture LEFT, level, at about the height of a grown man's "
      "shoulder (higher than before, lower than a tall man's face), iris fully visible, a little unsure. " + LEFT +
      "Her smile fading to half: lips now CLOSED, the mouth corners still a little up, no teeth; eyebrows still lifted, "
      "now slightly puzzled."),
 FEAT(OUT + "S10-09a.png", O + "S10-09b-v2.png",
      "she politely greets a stranger: her eyes look UP and to picture LEFT, toward where a tall man's face would be, but "
      "land a little PAST it (a little further left, beyond his ear), slightly unfocused, iris fully visible. " + LEFT +
      "Eyebrows raised in mild puzzlement, the left brow a little higher; a small polite smile with the lips CLOSED, cheeks "
      "only slightly lifted, no teeth."),
 FIN("ONE THIRD of the way down: the hand has started to fall, the finger curling, the wrist bending limp, the hand now at "
     "the height of her collarbone, lower than in image 1.", O + "S10-12a-f1.png"),
 FIN("TWO THIRDS of the way down: the hand falling near the bottom left, the fingers curled loosely, at the height of her "
     "chest, a little above where it ends in image 2.", O + "S10-12a-f2.png"),
 FEAT(OUT + "S10-12a-f3.png", O + "S10-12b-n.png",
      "a shy little laugh at nothing: her eyes lowered and looking down to picture RIGHT, toward the lane, lids lowered but "
      "the iris still visible (not closed); eyebrows soft and lifted; a shy closed-mouth smile, both corners up, cheeks "
      "lifted, lips together. Her lowered hand and the pallu stay exactly as image 1."),
]
if __name__ == "__main__":
    json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-b4.json", "w"), indent=1)
