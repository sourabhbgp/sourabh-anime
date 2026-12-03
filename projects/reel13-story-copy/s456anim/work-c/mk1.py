"""Agent C wave 1: crops + Codex jobs (shots 41, 43)."""
import json, sys
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-c")
from cw import *
C = lambda n: str(WC / "crops" / f"{n}.png")
R = lambda n: str(WC / "raw" / f"{n}.png")
Fa = load(WC / "p/Fa.png")
crop(Fa, "bf", C("bf-a"))
crop(FR("01b"), "bf", C("bf-b"))
crop(FR("01b"), "by", C("by"))
crop(FR("01a"), "by", C("by-01a"))
crop(FR("01b"), "bh", C("bh"))
crop(FR("01c"), "bh", C("bh-c"))
crop(FR("03a"), "bf3", C("bf3"))
crop(FR("03b"), "bf3b", C("bf3b"))
crop(FR("03a"), "by3", C("by3"))
crop(FR("03a"), "bh3", C("bh3"))
crop(FR("03a"), "sit", C("sit-a"))
crop(FR("03b"), "sit", C("sit-b"))

ED = ("IN-PLACE EDIT of image 1, a close crop of a frame from our 2D anime film (clean ink outlines, flat cel colour). "
      "Return the SAME picture: same framing, same crop, same head position, size and tilt, same hair (every strand), "
      "face shape, ears, nose, skin colour, line art, warm sunny light and style. Everything else stays identical. Do "
      "not crop, zoom, shift or restyle anything. Matte, nothing shiny. No text. Change ONLY this: ")
BULLY = (" He is a chubby 12-year-old schoolboy, the class bully: thick black eyebrows, spiky black hair, round cheeks. ")
BOY = (" He is a thin 11-year-old boy. Keep his eye colours exactly: the eye on the PICTURE LEFT is GOLD-amber, the eye "
       "on the picture right is BROWN. Eyes dry, no tears, no red anywhere around the eyes, no blush. ")
MT = (" Small mouth, same lip line style; no tongue, no teeth except at most a thin line of upper teeth. His eyes, "
      "eyelids, eyebrows, nose, cheeks, chin outline and hair do not change.")
ET = " His mouth, nose, cheeks, face outline and hair do not change."
jobs = []
def J(i, prompt, refs, aspect="1:1"):
    jobs.append({"id": i, "prompt": prompt, "refs": refs, "out": R(i), "aspect": aspect})

# ---- 41 bully talking face (01a face on the 01b head): mouth set + blink
MB = {
    "closed": "his lips are CLOSED in a smug, lazy closed smile: one line, corners up a little",
    "slight": "his lips are only SLIGHTLY parted in a smug half smile: a thin dark gap between the lips, no teeth",
    "aa": "his mouth is open as saying 'aa' lazily: the lower lip and jaw dropped, dark inside, a thin line of upper "
          "teeth at most, corners still a little up (smug), the mouth about as wide as now",
    "ee": "his mouth is wide and NARROW as saying 'ee': lips stretched sideways in a smug grin, a thin dark gap, jaw "
          "almost closed",
    "o": "his mouth is a small round 'o', lips rounded and pushed slightly forward, dark inside, small",
}
for k, d in MB.items():
    J("bfa-m-" + k, ED + d + "." + BULLY + "He is teasing, cocky, smug." + MT, [C("bf-a")])
J("bfa-e-half", ED + "his eyes are HALF closed in a blink: both upper eyelids halfway down over the eyes, still smug."
  + BULLY + ET.replace("His mouth", "His smiling mouth, eyebrows"), [C("bf-a")])
J("bfa-e-closed", ED + "his eyes are CLOSED in a blink: both eyelids fully shut, curved closed lid lines with the "
  "lashes down." + BULLY + ET.replace("His mouth", "His smiling mouth, eyebrows"), [C("bf-a")])
# ---- 41 bully 01b smirk face: blink
J("bfb-e-half", ED + "his eyes are HALF closed in a slow smug blink: both upper eyelids lower, about halfway down over "
  "the eyes." + BULLY + ET.replace("His mouth", "His smirking mouth, eyebrows"), [C("bf-b")])
J("bfb-e-closed", ED + "his eyes are CLOSED in a slow smug blink: both eyelids fully shut, curved closed lid lines with "
  "the lashes down." + BULLY + ET.replace("His mouth", "His smirking mouth, eyebrows"), [C("bf-b")])
# ---- 41 boy face on the 01b head
J("by-e0", ED + "his eyes and eyebrows only: a calm, quiet, neutral look: eyebrows LEVEL and relaxed (not raised in "
  "the middle, not worried), upper eyelids a little more open than now, both irises looking down at the tin box in "
  "front of him." + BOY + ET, [C("by")])
J("by-mid", ED + "his eyes and eyebrows only: the inner ends of the eyebrows only a LITTLE raised (less worried than "
  "now) and the upper eyelids a little more open than now, both irises looking down at the tin box." + BOY + ET, [C("by")])
# ---- 41 boy hands: motion guide 01b -> 01c
J("bh-guide", "Image 1 is the START and image 2 the END of one small hand move in our 2D anime film (same locked "
  "camera). Draw a 3x2 grid sprite sheet (6 frames in reading order, thin white gutters, each cell the same framing "
  "as image 1): frame 1 = image 1; frame 2 = his fingers start to slide forward over the lid toward its front rim; "
  "frame 3 = fingertips reach the front rim of the lid; frame 4 = the fingers curl over the front rim and grip it, "
  "lid still CLOSED; frame 5 = the lid lifts a tiny crack (a thin dark gap at the front); frame 6 = image 2. Only his "
  "two hands and the lid move; the box, the checked cloth, his arms' size, his shirt and the desk never move. Thin "
  "boy's hands, five fingers each. No text.", [C("bh"), C("bh-c")], "3:2")
# ---- 43 bully smirk drops (03a face)
J("bf3-m-flat", ED + "his mouth only: the smirk is GONE: lips closed in a flat straight neutral line, no smile." + BULLY
  + MT, [C("bf3")])
J("bf3-m-press", ED + "his mouth and eyebrows only: he is annoyed and sulky: lips pressed tight together, mouth "
  "corners turned slightly DOWN; his eyebrows lowered and drawn together a little (a small frown). His eyes stay "
  "where they are, looking the same way." + BULLY + " His nose, cheeks, face outline and hair do not change.", [C("bf3")])
# ---- 43 bully 03b blink
J("bf3b-e-half", ED + "his eyes are HALF closed in a slow sulky blink: both upper eyelids halfway down." + BULLY
  + ET.replace("His mouth", "His sulky mouth, eyebrows"), [C("bf3b")])
J("bf3b-e-closed", ED + "his eyes are CLOSED in a blink: both eyelids fully shut, curved closed lid lines with the "
  "lashes down, sulky." + BULLY + ET.replace("His mouth", "His sulky mouth, eyebrows"), [C("bf3b")])
# ---- 43 boy blink + pinch
J("by3-e-half", ED + "his eyes are HALF closed in a slow blink: both upper eyelids lower, about halfway down over his "
  "downcast eyes." + BOY + ET.replace("His mouth", "His mouth, eyebrows"), [C("by3")])
J("by3-e-closed", ED + "his eyes are CLOSED in a blink: both eyelids fully shut, curved closed lid lines with the "
  "lashes down." + BOY + ET.replace("His mouth", "His mouth, eyebrows"), [C("by3")])
HB = (" Thin boy's hand, five fingers, same size and skin colour. The paratha, the potato sabzi, the steel box, the "
      "lid, the checked cloth, his shirt and his other hand do not change. ")
J("bh3-d1", ED + "his right hand (on the picture left) only: the hand is LOWER, down at the paratha in the box: his "
  "thumb and fingers pinch a small torn piece of paratha that still touches the edge of the paratha (he is just "
  "picking it up), the wrist lower and a little closer to the box." + HB, [C("bh3")], "3:2")
J("bh3-d2", ED + "his right hand (on the picture left) only: the hand is a LITTLE lower than now (halfway between the "
  "paratha in the box and its current height), still pinching the same small piece of paratha between thumb and "
  "fingers." + HB, [C("bh3")], "3:2")
# ---- 43 sit-back guide
J("sit-guide", "Image 1 is the START and image 2 the END of one quick move in our 2D anime film (same locked camera): "
  "the chubby boy on the right sits back up from leaning on his crossed arms and turns away to face forward, sulking. "
  "Draw a 2x2 grid sprite sheet (4 frames in reading order, thin white gutters, each cell the same framing as image "
  "1): frame 1 = image 1; frame 2 = one third of the way: his torso rising off his arms, arms sliding back toward "
  "him, head starting to turn forward; frame 3 = two thirds: torso nearly upright, head almost facing forward, both "
  "hands coming to the sides of his tiffin stack; frame 4 = image 2. Same body size in every frame. The red, yellow "
  "and blue tiffin stack keeps ONE size. The desk, the background and the thin boy on the left never move. No text.",
  [C("sit-a"), C("sit-b")], "1:1")
json.dump({"jobs": jobs}, open(WC / "jobs1.json", "w"), indent=1)
print(len(jobs), "jobs")
