import json, sys
sys.path.insert(0, ".")
from common import *
L = P + "art/r14/s10a/in/"; O = P + "art/r14/s10a/raw/"; OUT = P + "art/r14/s10a/out/"
def MOUTH(img, who, kind, out, extra=""):
    shape = ("OPEN for the vowel 'aa': the jaw dropped a little, lips apart showing a dark mouth with a hint of the upper teeth"
             if kind == "a" else "ROUNDED for the vowel 'oo': lips pushed into a small round open 'o', a little narrower than closed")
    return {"id": out.split("/")[-1][:-4], "refs": [img], "out": out, "prompt":
            "EDIT image 1 (a frame of our film). Keep EVERYTHING exactly the same, pixel for pixel: camera, framing, " + who +
            ", the head, its tilt and outline, the eyes, eyebrows, the bruise, the hair strands, hands, clothes, background, light "
            "and drawing style. Change ONLY her MOUTH: " + shape + ", the same bright smile-shaped expression around it (cheeks "
            "as they are). Her old thin lips, same lip colour and line weight. Nothing else moves. " + extra +
            "No tears added, no red, no teeth bared in a grin. Same anime drawing style: clean ink outlines, flat cel colour. "
            "No text, no labels, no logos, no watermark, no borders."}
jobs = [
 {"id": "S10-09a", "refs": [REF, L + "S10-09a-layout.png"], "out": O + "S10-09a-v2.png", "prompt":
  "Draw image 2's shot with the old woman of image 1 in it: a head-and-shoulders close-up of her at her front door at dusk. " + LAYOUT("the door frame, the wall lamp at the top right, the dusk lane and arches behind") +
  "She has just opened the door expecting her LITTLE boy home from school. Her face is turned three-quarter toward picture LEFT (as the head in image 2's layout faces), head tilted a little too far, as one tilts to a small child. FACE, pure innocent joy like close-up 2 of image 1: BOTH eyebrows raised high and soft, eyes wide open and bright, iris fully visible, looking DOWN and to picture LEFT at the height of a man's chest (where a little child's face would be), not up at any face; a big delighted child-like open smile, lips parted showing a few upper teeth, cheeks lifted. Nothing sly, coy or knowing: no side-eye, no smirk, no lowered brow. One loose white strand falls across her forehead near the bruise but does not cover it. The maroon blouse covers both shoulders. Her hands are not in the frame. " +
  CHAR + LOOK + AGE + BRUISE("the picture-right side of her forehead in this shot") + END},
 {"id": "S10-12a-v2", "resume": "01a256f7-b392-76e2-b674-7aee8b4f0457", "edit_last": 1, "out": O + "S10-12a-v2.png", "prompt":
  "Edit the last image. Change ONLY her blouse at her LEFT shoulder (picture right): the maroon short-sleeved blouse must cover BOTH shoulders, no bare shoulder: draw the blouse's short sleeve over her left shoulder and upper arm, the neckline only a little crooked, the pallu cloth sliding down over that sleeve. Everything else stays exactly the same, pixel for pixel: her face, expression, eyes, bruise, hair strands, raised hand and finger, the background, the lamp, the camera and framing. Same anime style. No text."},
 {"id": "S10-11b", "refs": [L + "S10-11a-key.png", REF], "out": O + "S10-11b.png", "prompt":
  "EDIT image 1 (a frame of our film: an old mother at her open front door at dusk and her grown son in a black coat). Keep EVERYTHING exactly the same, pixel for pixel: the camera, framing, the door, the hall, the steps, the light, the man (his face, hair, pose, hands, coat, scarf, suitcase) and her head, face, hair, bruise, body, saree and feet. Change ONLY her near arm (her RIGHT arm, the one hanging at her waist) and her eyes and smile: (1) her RIGHT arm now reaches out low in front of her toward the man, elbow nearly straight, the hand held out flat, palm DOWN, at about the height of his belt, showing how small a child was ('this small'); bony veined fingers, all five, joined to her wrist; (2) her eyes look DOWN at her own outstretched hand, iris visible; (3) she is laughing softly with the lips closed, cheeks lifted, a bright child-like smile. Her other hand stays at her chest fiddling with the pallu edge, exactly as image 1. She stays the old woman of image 2 (same age, same lines, same bruise). No tears. Same anime style. No text."},
 MOUTH(OUT + "S10-04.png", "the room, the chair, the stool", "a", O + "S10-04-a.png"),
 MOUTH(OUT + "S10-04.png", "the room, the chair, the stool", "o", O + "S10-04-o.png"),
]
if __name__ == "__main__": json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-b2.json", "w"), indent=1)
