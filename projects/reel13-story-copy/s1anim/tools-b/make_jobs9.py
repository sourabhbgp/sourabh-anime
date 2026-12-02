"""Agent B fix round 2 batch A (2026-12-02): eyes down + lid (02, 05, 07), taller aa + lean key (02), sneer + torn
paratha (04), partial-turn key + head-level in-between (05), one more hand in-between (07)."""
import json
P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/S1-{n}.png"
SH = lambda s, n: f"{P}/s1anim/shots/{s}/{n}"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else; the room, desks, tiffins, other people and their hands stay identical). Eyes dry, no tears. No text.")
jobs = []


def J(id_, out, refs, prompt):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out})


DOWN = ("the small thin boy (black messy hair, grey-beige school shirt) looks DOWN at the food in his steel tin: "
        "his upper eyelids are lowered to about half, his pupils sit at the BOTTOM of his eyes looking down at his "
        "food, never at the viewer; the inner ends of his eyebrows lift very slightly (quietly hurt, not crying). "
        "His right eye (picture-left) stays golden yellow, his left eye (picture-right) stays brown. His head, hair, "
        "face shape, nose, mouth and hands do not change. ")
LID = ("Also add the tiffin's LID: a plain dull rectangular steel lid, the same worn steel and the same size as the "
       "tin's top, lying FLAT on the desk just to the LEFT of the small boy's tin, on the red checked cloth (partly "
       "on the cloth, a little in front), drawn small at this shot's scale with the same light and line style. ")
for v in "ab":
    J(f"02-down{v}", SH("02", f"raw/down{v}.png"), [F("02a")], G.format(c=DOWN + LID))
    J(f"05-down{v}", SH("05", f"raw/down{v}.png"), [F("05a")], G.format(c=DOWN + LID.replace(
        "just to the LEFT of", "at the front-left corner of the desk, to the LEFT of") +
        "If there is little room at the left, let the frame's left edge cut the lid. "))
    J(f"07-down{v}", SH("07", f"raw/down{v}.png"), [SH("07", "base.png")], G.format(c=DOWN.replace(
        "the small thin boy (black messy hair, grey-beige school shirt)", "the lonely small boy sitting alone at the "
        "left desk").replace("His head, hair", "His head bowed a little more, his hair") + LID))

BULLY = ("Keep the big boy's eyes, eyebrows, hair, head position, face shape, nose and line weight exactly as they "
         "are; only his lips and the mouth opening change. ")
AA3 = ("the big boy's mouth only: he says 'aa' in a sneering drawl: the mouth OPENS clearly TALLER than his closed "
       "smile, a dark open mouth (dark inside clearly visible) with his upper teeth showing as a white band, the lower "
       "lip dropped, one corner still curled up in a smirk; readable at phone size in this wide shot, but NOT a laugh "
       "and NOT a shout, no tongue. ")
for v in "ab":
    J(f"02-m-aa3{v}", SH("02", f"raw/m-aa3{v}.png"), [F("02a")], G.format(c=AA3 + BULLY))
LEAN = ("the big boy on the right leans in toward the small boy to mock his food: his head and shoulders lean a "
        "little toward the picture-left (about the width of an eye), his head tilts a little toward the small boy's "
        "tin, his eyes look down sideways at the small boy's burnt food, a closed smug smirk (mouth closed, one corner "
        "up). His forearms stay folded on the desk where they are, the black watch on the same wrist; same size, same "
        "white shirt, same hair. Only his head, neck and shoulders move, a small lean. ")
for v in "ab":
    J(f"02-lean{v}", SH("02", f"raw/lean{v}.png"), [F("02a")], G.format(c=LEAN))

SNEER = ("the big boy's mouth only: a wide smug SNEER: the lips pulled to one side, the corner on the picture-right "
         "curled up high into his cheek, the other corner lower, the upper teeth showing in a wide, low opening; cocky "
         "and mocking, NOT laughing, NOT an O shape, NOT a shout, no tongue. ")
SNEER2 = ("the big boy's mouth only: a smaller smug sneer while talking: lips parted on the picture-right side only, "
          "showing a short strip of upper teeth there, that corner curled up, the rest of the mouth closed; sly, "
          "mocking, small, no O shape. ")
TORN = ("the food in the small boy's steel tin at the bottom of the frame: the top burnt paratha in the tin now has "
        "ONE corner torn off (a ragged torn edge where a small piece is missing, the piece he holds in his hand). His "
        "hand, the piece he holds, the tin, the yellow sabzi and the cloth do not change. ")
for v in "ab":
    J(f"04-sneer{v}", SH("04", f"raw/sneer{v}.png"), [F("04a")], G.format(c=SNEER + BULLY))
    J(f"04-sneer2{v}", SH("04", f"raw/sneer2{v}.png"), [F("04a")], G.format(c=SNEER2 + BULLY))
    J(f"04-torn{v}", SH("04", f"raw/torn{v}.png"), [F("04a")], G.format(c=TORN))

SIZE = ("He keeps EXACTLY his size from image 1: his head the same size, the top of his hair no higher, his shoulders "
        "no wider; he stays seated on the same bench behind the same red, yellow and blue tiffin stack, which stays in "
        "front of him unchanged. Same white short-sleeve school shirt (same white), same black spiky hair, same grey "
        "shorts, white socks and white sneakers. ")
KEEP05 = ("The small boy on the left, his food, the desks, the background children, the chalkboard and the room do "
          "not change at all. ")
B05 = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
       "framing, crop, scale, colours, lighting, outlines and line style. Change ONLY the big boy on the right: {p} "
       + SIZE + KEEP05 + "Every part of his body must be anatomically possible. No text.")
TURN = ("he twists round on his bench to laugh with the children behind him, a natural PARTIAL turn of the whole "
        "body: his hips twist on the bench, his upper body turns about 45 degrees toward the picture-right so his "
        "left shoulder goes back and we see a little of his back; his head turns further and looks back over his "
        "left shoulder toward the back of the class, so we see the side and back of his head, his ear and the line of "
        "his cheek with the corner of a closed grin; his right forearm (picture-left) still rests on the desk beside "
        "the tiffin stack with the black digital watch on that wrist; his left arm (picture-right) has come off the "
        "desk, the hand resting on his left thigh / the bench. UNDER the desk his knees and feet have swung out toward "
        "the aisle on the picture-right, feet pointing to the right and a little back, so legs, hips, chest and head "
        "all turn together. NOT a full back view; NOT an upper body turned backwards over forward-facing legs. ")
I0 = ("he has just finished laughing: his head comes back DOWN to level from the thrown-back laugh, still facing the "
      "camera, eyes squeezed happily, a broad CLOSED-mouth grin (lips closed); his body, arms, hands, legs and feet "
      "stay exactly as in image 1. Only his head and neck change. ")
for v in "ab":
    J(f"05-T{v}", SH("05", f"raw/T{v}.png"), [F("05a")], B05.format(p=TURN))
    J(f"05-i0{v}", SH("05", f"raw/i0{v}.png"), [F("05a")], B05.format(p=I0))

J("07-h-low", SH("07", "raw/h-low.png"), [SH("07", "raw/ref-hdown.png"), SH("07", "base.png")], G.format(c=(
  "the lonely small boy alone at the left desk lifts his right hand a little out of his steel tiffin box, holding a "
  "small dark burnt piece of paratha between thumb and fingers: the hand just above the box rim, a third of the way "
  "from the box to his mouth (image 2 shows the end pose, hand at his mouth: this drawing is between image 1 and "
  "image 2, much closer to image 1). Only his right forearm and hand change. Five fingers. Head bowed, mouth closed.")))
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs9.json", "w"), indent=1)
print(len(jobs), "jobs")
