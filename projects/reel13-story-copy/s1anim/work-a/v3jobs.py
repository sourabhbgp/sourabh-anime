#!/usr/bin/env python3
"""Fix round 2 (v3) Codex batch A: 01 keys + open clips, 03 straps/food/mouths/bite notch, 06 base."""
import json
R = "projects/reel13-story-copy/"
A = R + "s1anim/work-a/"
BF = R + "board/frames/"
KEEP = ("Return the SAME picture: same framing and size, same camera, same line art, colours, light, texture, style "
        "and every object exactly where it is. Everything else stays pixel-identical. Do not crop, zoom, shift, "
        "recolour or restyle anything. No text.")
HEAD = "IN-PLACE EDIT of image 1, a frame from our anime film. "
jobs = []
def J(id, out, prompt, refs, aspect="9:16"):
    jobs.append({"id": id, "out": A + out, "prompt": prompt, "refs": refs, "aspect": aspect})

K0 = (HEAD + KEEP + " Change ONLY the two arms and hands. Replace them with the arms of a slim 11-year-old Indian "
      "schoolboy (warm brown skin like the hand in image 2, the same smooth anime skin and simple line art): BARE "
      "forearms that come down from the TOP edge of the frame (only the very end of a short beige cotton shirt sleeve "
      "may show at the top edge; no long sleeves, no grey cloth, no torn cuffs), and small child-sized hands with slim, "
      "short fingers and small nails, smaller than the hands now. His RIGHT hand is on the picture LEFT, his LEFT hand "
      "on the picture RIGHT, backs of the hands toward the camera, thumbs on the inner side. Each hand holds the steel "
      "lid by its SHORT SIDE: the fingers curl over the lid's side rim at the middle of that side, and the THUMB rests "
      "down on the small steel clip (latch) on the box's side wall just below the lid. Five fingers on each hand. The "
      "lid, the box, the clips, the food, the cloth and the desk do not change.")
for k in "ab":
    J(f"01-K0{k}", f"01/v3/K0{k}.png", K0, [BF + "S1-01a.png", A + "01/v3/ref-hand06.png"])
J("01-openclips", "01/v3/openclips.png",
  HEAD + KEEP + " Change ONLY the two small steel clips (latches) on the left and right side walls of the box: both "
  "are now OPEN, flipped down so each hangs straight down along the box's side wall, exactly like the open clip in "
  "image 2 (a short steel cylinder hanging vertically with its wire loop below it). The box, the food, the cloth and "
  "the desk do not change.", [A + "../shots/01/01-open.png", A + "01/v3/ref-01b-box.png"])
for k in "ab":
    J(f"03-straps{k}", f"03/v3/straps{k}.png",
      HEAD + KEEP + " Change ONLY this: REMOVE the navy blue backpack straps from the boy's shoulders and chest "
      "completely. There is no backpack: where the straps were, show his plain short-sleeved beige-grey school shirt "
      "continuing (same fabric, folds, colour and light as the rest of the shirt), and behind his back shoulder the "
      "blurred classroom background continuing. His face, hair, hands, the food and everything else do not change.",
      [BF + "S1-03a.png"])
    J(f"03-food{k}", f"03/v3/food{k}.png",
      HEAD + KEEP + " Change ONLY the food inside the open steel tiffin box on the desk (the box itself, its walls and "
      "rim do not change). Now the box holds what image 2 shows: on the left two big burnt parathas folded into half "
      "moons, lying one over the other, black charred crust with cracks and lighter golden edges; on the right a heap "
      "of yellow aloo sabzi cubes. The TOP paratha has ONE corner torn off: its pointed end nearest the boy's hand is "
      "missing, a ragged torn bread edge (the piece he is eating came from there). Same perspective, scale and light "
      "as the box in image 1. His face, his hand and the piece in his fingers, the lid on the left, the cloth and the "
      "desk do not change.", [BF + "S1-03a.png", A + "01/v3/ref-01b-box.png"])

MOUTH = {
 "closed": "his lips CLOSED: a calm, closed mouth, the lips gently together, a quiet sad boy",
 "slight": "his mouth SLIGHTLY open: the lips just parted, a small dark gap between them, no teeth",
 "aa": "his mouth OPEN saying 'aa' quietly: the lower lip and the jaw drop a little so the mouth opening is about "
       "twice as wide and twice as tall as it is now, a dark red-brown inside, NO teeth, no tongue; still a quiet sad "
       "boy, not a shout",
 "o": "his mouth in a small ROUND 'o' shape: lips pushed slightly forward around a small round dark opening, a "
      "little bigger than the mouth now, no teeth",
 "ee": "his mouth saying 'ee' quietly: a wider, flat, narrow open mouth stretched a little sideways, a thin dark "
       "opening, no teeth",
 "chew": "his mouth CHEWING with the lips closed: the lips pressed together and pushed a little to one side, the "
         "cheek near the mouth slightly fuller"}
for name, how in MOUTH.items():
    J(f"03-m-{name}", f"03/v3/m-{name}.png",
      "IN-PLACE EDIT of image 1, a close crop of a boy's face from our anime film (three-quarter view, looking down; "
      "his mouth is at the edge of his face). " + KEEP + " Change ONLY his mouth: " + how + ". The mouth stays at the "
      "same place on the face, drawn in the same simple anime line art and skin colour, with ONE clean mouth only: no "
      "old mouth line or second mouth left over. Eyes, brows, nose, cheek, chin outline, hair, shirt and background "
      "do not change.", [A + "03/v3/face-crop.png"], "1:1")

NOTCH = (HEAD + KEEP + " Change ONLY the piece of burnt paratha in the boy's fingers: he has just bitten it, so a clear "
         "round BITE is missing from its top edge (a curved notch about a third of the piece's width, with a soft "
         "torn bread edge and a few lighter crumbs on the edge). His fingers, hand, face and everything else do not "
         "change.")
for n in ("up", "d1", "d2"):
    J(f"03-notch-{n}", f"03/v3/notch-{n}.png", NOTCH, [A + f"03/v3/{n}-nomouth.png"])

for k in "ab":
    J(f"06-base{k}", f"06/v3/base{k}.png",
      HEAD + KEEP + " Change ONLY these two things. (1) REMOVE the boy's hand and arm completely and REMOVE the steel "
      "lid that lies behind the box: show what is behind them, the worn dark wooden desk and the red checked cotton "
      "cloth continuing (same weave, colour and light), the box's back and left walls and rims complete. (2) The steel "
      "lid now lies FLAT on the cloth at the TOP-LEFT of the picture, to the left of and behind the box, partly cut by "
      "the left and top edges of the frame: we see only its lower-right corner, the same worn rusty steel as the box, "
      "lying flat. The box, its walls, the torn burnt rotis, the aloo and the cloth in front do not change.",
      [A + "06/v2/torn-base.png"])
json.dump({"jobs": jobs}, open(A + "jobs-v3a.json".replace(A, "") if False else "jobs-v3a.json", "w"), indent=1)
print(len(jobs), "jobs")
