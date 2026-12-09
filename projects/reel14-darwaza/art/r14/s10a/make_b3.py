import json, sys
sys.path.insert(0, ".")
from common import *
from make_b2 import MOUTH
O = P + "art/r14/s10a/raw/"; OUT = P + "art/r14/s10a/out/"
KEEP = ("Keep EVERYTHING else exactly the same, pixel for pixel: the camera, framing, background, lamp, light, her head (its "
        "position, tilt and outline), hair and every loose strand, the bruise, ears, neck, clothes and pallu. ")
GUARD = ("Her age and lines stay exactly as image 1. Eyes dry, no tears, no red under the eyes. Same anime style, same line "
         "weight. No text.")
def FEAT(src, out, face):
    return {"id": out.split("/")[-1][:-4], "refs": [src], "out": out, "prompt":
            "EDIT image 1 (a close-up of an old woman with dementia at her door at dusk). Change ONLY her eyebrows, eyes and "
            "mouth (her features): " + face + " " + KEEP + GUARD}
def ARM(frac, out):
    return {"id": out.split("/")[-1][:-4], "refs": [OUT + "S10-11a.png", OUT + "S10-11b.png"], "out": out, "prompt":
            "EDIT image 1 (our film: an old mother at her open door at dusk and her grown son in a black coat). Image 1 is the "
            "START of a move and image 2 is its END. Draw ONE in-between drawing: change ONLY her RIGHT arm and hand (the near "
            "arm, the one that ends reaching out low and flat, palm down, toward him in image 2): " + frac + " Her hand stays "
            "complete with five bony fingers joined to the wrist, the arm joined to her right shoulder. Keep EVERYTHING else "
            "exactly as image 1, pixel for pixel: her head, face, eyes, smile, hair, her other hand at her chest on the pallu, "
            "her saree, feet, the man (all of him), the door, hall, steps, light, camera and framing. Same anime style. No text."}
jobs = [
 FEAT(OUT + "S10-09a.png", O + "S10-09i.png",
      "the in-between of a look rising: her eyes now look straight to picture left at about the height of a grown man's "
      "shoulder (half way between where they were and a tall man's face), iris fully visible, a little unsure; her smile "
      "fading to half: lips now closed, the mouth corners still a little up; eyebrows still lifted, now slightly puzzled."),
 FEAT(OUT + "S10-09a.png", O + "S10-09b.png",
      "she politely greets a stranger: eyes looking UP to picture left toward a tall man's face but landing a little PAST "
      "it, just beyond where his ear would be, a little unfocused, iris fully visible; eyebrows raised in mild puzzlement, "
      "the left brow a little higher; a small polite smile with the lips CLOSED, cheeks only slightly lifted; no teeth."),
 MOUTH(OUT + "S10-12a.png", "the door, the lamp, the lane", "a", O + "S10-12a-a.png", "Her raised hand and finger stay exactly. "),
 MOUTH(OUT + "S10-12a.png", "the door, the lamp, the lane", "o", O + "S10-12a-o.png", "Her raised hand and finger stay exactly. "),
 {"id": "S10-12a-f3", "refs": [OUT + "S10-12a.png"], "out": O + "S10-12a-f3.png", "prompt":
  "EDIT image 1 (a close-up of an old woman at her door at dusk, her right hand raised with one finger up). Change ONLY her "
  "raised right hand and forearm: the hand has DROPPED down; it now rests low at the bottom left of the frame in front of her "
  "chest, the fingers loosely holding and fiddling with the edge of the pallu cloth, only the hand and wrist visible at the "
  "bottom edge, the forearm going down out of the frame. Where the raised hand and finger were, show what is behind them: "
  "the maroon blouse, her neck and the pallu as they continue in image 1. " + KEEP + "Her face, eyes and mouth stay exactly "
  "as image 1. " + GUARD},
 MOUTH(OUT + "S10-11b.png", "the man (all of him), the door, the hall", "a", O + "S10-11b-a.png", "Her outstretched hand stays exactly. "),
 MOUTH(OUT + "S10-11b.png", "the man (all of him), the door, the hall", "o", O + "S10-11b-o.png", "Her outstretched hand stays exactly. "),
 ARM("ONE QUARTER of the way: the hand has just left her waist and lifts a little forward, the forearm starting to come up "
     "and out, elbow still bent, wrist soft.", O + "S10-11-a1.png"),
 ARM("HALF way: the forearm comes forward and out, elbow half straightened, the hand turning flat, palm down, low at her "
     "hip height, half way toward the end position of image 2.", O + "S10-11-a2.png"),
 ARM("THREE QUARTERS of the way: the arm nearly straight, reaching out low toward him, the hand flat, palm down, a little "
     "short of the end position of image 2.", O + "S10-11-a3.png"),
]
if __name__ == "__main__":
    json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-b3.json", "w"), indent=1)
