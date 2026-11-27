import json
EP = "projects/chhota-sourabh/ep01-boss"
S = f"{EP}/step2/shots"
F = lambda n: f"{EP}/board/frames/S1-{n}.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Image 2 is only a rough motion guide for the pose (ignore its framing, size and softness). "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else). No text.")
jobs = []
def J(shot, name, base, guide, change):
    jobs.append({"id": f"{shot}-{name}", "prompt": G.format(c=change), "refs": [base, guide],
                 "out": f"{S}/{shot}/raw/{name}.png"})
A19 = f"{S}/19/raw/alone.png"
J("19", "h1", A19, f"{S}/19/raw/cells/c05.png", "add the child's small hand and forearm entering from the bottom-left "
  "corner of the frame, pose as in image 2: navy sleeve with a yellow cuff at the very bottom-left edge, chubby small "
  "forearm rising diagonally, small hand open, palm up-forward, fingers loosely spread, still well below her fingertips "
  "(a wide gap of dark floor between them). Five fingers, thumb on the upper side. Her hand stays exactly as in image 1.")
J("19", "h2", A19, f"{S}/19/raw/cells/c07.png", "add the child's small hand and forearm reaching up from the bottom-left "
  "corner, pose as in image 2: navy sleeve with a yellow cuff at the bottom-left edge, chubby forearm rising "
  "diagonally, small open hand reaching up toward her index and middle fingertips, his fingertips a small gap below "
  "hers, not touching yet. Five fingers, thumb on the upper side. Her hand stays exactly as in image 1.")
J("19", "h3", A19, f"{S}/19/raw/cells/c09.png", "add the child's small hand and forearm reaching up from the bottom-left "
  "corner, pose as in image 2: navy sleeve with a yellow cuff at the bottom-left edge, his small open hand now touching "
  "the tips of her index and middle fingers from below, his fingers just starting to bend around them. Five fingers, "
  "thumb on the upper side. Her hand stays exactly as in image 1.")
J("19", "h4", F("19"), f"{S}/19/raw/cells/c11.png", "the child's small hand is only HALF closed around her two fingers: "
  "his fingers bent about halfway, wrapping loosely around her index and middle fingers, a little gap between his "
  "palm and her fingers, his hand slightly lower on her fingers. His arm and sleeve stay where they are. Her hand stays "
  "exactly as in image 1.")
J("19", "h6", F("19"), f"{S}/19/raw/cells/c16.png", "her fingers close a little around his small hand: her ring and little "
  "fingers curl in slightly and her thumb comes in toward his hand, a gentle holding. His hand and arm stay exactly as "
  "in image 1.")
P14 = F("14")
J("14", "a-flat", P14, f"{S}/14/raw/cells/c01.png", "his left foot (picture-left, the lifted one) is set down flat on the "
  "warm floor behind the metal threshold strip, side by side with the right foot, sole on the floor, toes relaxed, its "
  "soft contact shadow under it; the left leg straight like the right one. The right leg and foot stay exactly as they "
  "are. The blue corridor tiles and their reflections stay. Five toes.")
J("14", "b-heel", P14, f"{S}/14/raw/cells/c04.png", "his left foot (picture-left) is just starting to lift: heel raised "
  "off the warm floor, toes still touching the floor behind the metal threshold strip, knee bent a little. The right leg "
  "and foot stay exactly as they are. Five toes.")
J("14", "d-hover", P14, f"{S}/14/raw/cells/c08.png", "his left foot (picture-left) reaches further forward and hovers "
  "right above the metal threshold strip, toes pointing toward the dark blue corridor tile but not touching it, the "
  "foot a little lower and closer to camera than now, its soft shadow on the strip below it. The right leg and foot stay "
  "exactly as they are. Five toes.")
J("14", "e-curl", P14, f"{S}/14/raw/cells/c11.png", "his left foot (picture-left) hovers right above the metal threshold "
  "strip, toes pointing toward the dark blue corridor tile but not touching it, and his toes curl up and back in "
  "hesitation; the foot a little lower and closer to camera than now. The right leg and foot stay exactly as they are. "
  "Five toes.")
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs2.json", "w"), indent=1)
print(len(jobs))
