import json
EP = "projects/chhota-sourabh/ep01-boss"
F = lambda n: f"{EP}/board/frames/S1-{n}.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else). Eyes dry, no tears. No text.")
KM = "Keep his eyes, brows, hair, face shape and expression exactly as they are; only the lips and mouth opening change."
MM = "Keep her eyes, brows, hair, face shape and her warm expression exactly as they are; only the lips and mouth opening change."
jobs = []
def J(shot, name, plate, change, refs=None):
    jobs.append({"id": f"{shot}-{name}", "prompt": G.format(c=change), "refs": refs or [F(plate)],
                 "out": f"{EP}/step2/shots/{shot}/raw/{name}.png"})
# 13 shadow
J("13", "lean", "13", "the boy's long shadow on the floor leans forward toward the far end of the corridor, as if the boy "
  "standing in the lit doorway behind the camera leans his upper body forward to peek: the shadow's head and shoulders "
  "reach about one head-length further up the floor (toward the far door), the shadow's torso a little longer and bent "
  "forward. The shadow's legs and feet stay exactly where they are. Same soft shadow edge and darkness.")
J("13", "leanhalf", "13", "the boy's long shadow on the floor leans forward a LITTLE toward the far end of the corridor: the "
  "shadow's head and shoulders reach about half a head-length further up the floor than now, torso slightly bent forward. "
  "The shadow's legs and feet stay exactly where they are. Same soft shadow edge and darkness.")
# 14 guide
jobs.append({"id": "14-guide", "aspect": "9:16", "refs": [F("14")], "out": f"{EP}/step2/shots/14/raw/guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked floor-level camera, same doorway, threshold strip, warm bedroom floor and dark blue corridor "
  "tiles, same child legs and black shorts). The cells, read left to right, top to bottom, animate ONE tentative step of "
  "the child's left foot (picture-left): cells 1-2 both feet flat on the warm floor behind the threshold strip, side by "
  "side; cells 3-5 the left foot lifts, heel first, knee bending a little; cells 6-9 the lifted foot moves forward and "
  "hovers over the metal threshold strip, toes reaching toward the dark corridor tile but not touching it; cells 10-11 it "
  "hovers, toes curl up in hesitation; cells 12-14 the foot pulls back; cells 15-16 the foot is set down flat beside the "
  "other foot again. The right foot stays planted the whole time. Five toes on each foot. No text, no numbers."})
# 15
J("15", "closed", "15", "his mouth (seen from behind in profile at the cheek) is closed: lips together, no open mouth visible. " + KM)
J("15", "leanopen", "15", "he leans a little further out past the door edge toward the dark corridor: his head and shoulders "
  "come forward and to the right by about 3 percent of the frame width, his small fingers grip the door edge tighter "
  "(fingers curled hard, knuckles showing); his mouth is a small open 'o' calling softly. His feet stay where they are.")
# 16
J("16", "boypeek", "16", "the little boy peeks out a little further from behind the door: his head and shoulders lean out "
  "toward the right (toward his mother) by about 3 percent of the frame width, his head tilted slightly out of the "
  "doorway, both hands still holding the door edge, same worried face looking up at her. His feet stay where they are. "
  "The mother is unchanged.")
J("16", "mum-p1", "16", "the mother has not fully arrived yet: she is still walking in from the right edge, so she sits "
  "further right, about 35 percent of her body cut off by the right frame edge, mid-stride, her body leaning slightly "
  "forward into the walk, her head turned to look at the boy with the same soft smile. Where she was, the blue wall and "
  "the doorway frame continue. The boy and the doorway are unchanged.")
J("16", "mum-p2", "16", "the mother is one step before her final place: she is about 10 percent of the frame width further "
  "right than now, mid-stride (one foot forward, her hanging hand swung slightly back), head turned to the boy with the "
  "same soft smile, a little of her right side cut by the frame edge. Where she was, the blue wall continues. The boy and "
  "the doorway are unchanged.")
for nm, c in [("m-open", "her lips part and her mouth opens a little as she speaks the vowel 'aa' (small dark opening, a hint of upper teeth), still a soft smiling mouth."),
              ("m-wide", "her mouth opens wider as she speaks 'aa' (jaw a little lower, upper teeth visible), still a warm amused mouth."),
              ("m-o", "her lips round into a small 'o' as she says 'oo' (small round opening)."),]:
    J("16", nm, "16", "the mother's mouth only: " + c + " " + MM)
# 16b
for nm, c in [("m-closed", "his mouth is closed: lips gently together, a small worried mouth, corners slightly down."),
              ("m-slight", "his lips are slightly parted: a small narrow dark gap, worried."),
              ("m-aa", "his mouth opens wide as when saying 'aa': jaw dropped, small dark opening with the tongue low, upper teeth just visible."),
              ("m-o", "his lips round into a small 'o' as when saying 'oo'."),
              ("m-ee", "his mouth is open in a wide flat shape as when saying 'ee': lips stretched sideways, upper teeth showing a little."),]:
    J("16b", nm, "16b", "the boy's mouth only: " + c + " " + KM)
J("16b", "e-blink", "16b", "the boy's eyes are closed in a soft blink: upper lids down, lash lines curved down, same "
  "brows. Mouth, face and hair exactly as in image 1.")
J("16b", "e-pleadbrows", "16b", "the boy's eyebrows: the inner ends rise higher and come together (pleading, hopeful worry); "
  "his eyes stay wide open looking up at the same spot. Mouth, face and hair exactly as in image 1.")
J("16b", "e-down", "16b", "the boy's eyes look down: irises lowered to the bottom of the eyes (looking at the floor, shy), "
  "upper lids a little lower; same brows. Mouth, face and hair exactly as in image 1.")
# 17
for nm, c in [("m-open", "her lips part, mouth a little open as she speaks (small dark opening, a hint of upper teeth), still a soft smiling mouth."),
              ("m-wide", "her mouth opens wider as she speaks 'aa' (jaw a little lower, upper teeth visible), warm teasing mouth."),
              ("m-o", "her lips round into a small 'o' as she says 'oo'."),]:
    J("17", nm, "17", "the mother's mouth only: " + c + " " + MM)
for nm, c in [("tilt-open", "her lips parted mid-word (small opening)"), ("tilt-o", "her lips rounded in a small 'o'"),
              ("tilt-closed", "her soft closed-lip smile as now")]:
    J("17", nm, "17", "the mother tilts her head a little to her left (picture-right), a playful teasing tilt of about 8 "
      f"degrees, same face and smile, {c}, eyes still on the boy. Her body, hands and dupatta stay exactly as they are; the boy is unchanged.")
J("17", "k-eyesdown", "17", "the boy's eyes look down: irises lowered toward the floor, shy and caught, same brows and "
  "mouth. The mother is unchanged.")
J("17", "k-blink", "17", "the boy's eyes are closed in a soft blink (lash lines curved down), same brows and mouth. The mother is unchanged.")
# 18
J("18", "k-caught", "18", "the boy has NOT yet put his hand on his head: his right arm (the raised one, picture-left) now "
  "hangs down relaxed by his side, his left hand still holds the hem of his shirt; his hair is unchanged and complete. "
  "His face: he looks up at his mother (irises toward her, picture-right), eyes wide open, brows up a little, mouth a "
  "small closed line (caught). His body, legs and feet stay where they are. The mother is unchanged.")
J("18", "k-mid", "18", "the boy's right hand (picture-left) is on its way up to his head: forearm raised, hand open at ear "
  "height beside his head, not yet touching his hair; his eyes slide away from his mother, looking down and to the side, "
  "small shy closed mouth. His hair is unchanged. His body, legs, feet and his left hand on the shirt hem stay where "
  "they are. The mother is unchanged.")
for nm, c in [("k-open", "his mouth opens a little as he speaks, a small open sheepish smile"),
              ("k-o", "his lips round into a small 'o' as he says 'o'"),
              ("k-slight", "his lips are just slightly parted in a sheepish smile")]:
    J("18", nm, "18", f"the boy's mouth only: {c}. " + KM + " The mother is unchanged.")
J("18", "m-smile", "18", "the mother's smile grows warmer: her closed-lip smile a little wider, cheeks lifted, lower "
  "eyelids pushed up slightly (eye crinkle) while her eyes stay open with irises visible, still looking at the boy. "
  "Her head, hair, body and hands stay exactly as they are. The boy is unchanged.")
J("18", "m-blink", "18", "the mother's eyes are closed in a soft blink (lash lines curved down), same smile. The boy is unchanged.")
# 19
J("19", "alone", "19", "remove the child's small hand and arm completely: only her hand hangs in the frame, relaxed, "
  "fingers loose and slightly apart, the parts of her fingers that were hidden behind his hand now drawn complete (five "
  "fingers, nails); the dark corridor floor and background continue where his arm and hand were.")
jobs.append({"id": "19-guide", "aspect": "9:16", "refs": [F("19")], "out": f"{EP}/step2/shots/19/raw/guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked camera, the mother's hand with gold bangle hanging at the same place, same blurred corridor and "
  "glowing doorway). The cells, read left to right, top to bottom, animate: cells 1-3 her hand hangs alone, no child hand "
  "in frame; cells 4-6 the child's small hand and forearm (navy sleeve with yellow cuff) enter from the bottom-left "
  "corner, reaching up; cells 7-9 his small open hand reaches up toward her index and middle fingers; cells 10-12 his "
  "fingers touch and begin to curl around her two fingers; cells 13-14 his small hand is curled round her index and middle "
  "fingers as in image 1; cells 15-16 her fingers close a little around his hand. Five fingers on every hand, thumb on the "
  "correct side. No text, no numbers."})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs1.json", "w"), indent=1, ensure_ascii=False)
print(len(jobs))
