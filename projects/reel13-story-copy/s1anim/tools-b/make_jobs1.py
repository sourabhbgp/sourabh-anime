"""Agent B round 1: mouth sets, blinks, motion guides, group drawings for shots 02, 04, 05, 07."""
import json
P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/S1-{n}.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else; the room, desks, tiffins, other people and their hands stay identical). Eyes dry, no tears. No text.")
BULLY = ("Keep the big boy's eyes, eyebrows, hair, head position, face shape and his smug look exactly as they are; only "
         "his lips and mouth opening change, drawn at the size of his face (a clear, readable mouth shape at phone size).")
BOY_EYE = "The small boy's right eye (picture-left) is golden yellow, his left eye (picture-right) is brown."
jobs = []


def J(shot, name, plate, change, refs=None, prompt=None):
    jobs.append({"id": f"{shot}-{name}", "prompt": prompt or G.format(c=change), "refs": refs or [F(plate)],
                 "out": f"{P}/s1anim/shots/{shot}/raw/{name}.png"})


MOUTHS = [
    ("m-slight", "the big boy's lips part a little as he starts a word: a small narrow dark gap between the lips, the "
                 "smug curve of the mouth kept."),
    ("m-aa", "the big boy's mouth opens wide as when saying 'aa': jaw clearly dropped, a tall dark open mouth with the "
             "tongue low and the upper teeth showing, the mouth corners still a little smug."),
    ("m-o", "the big boy's lips round into an 'o' as when saying 'oh' or 'oo': a round dark opening, lips pushed "
            "forward, clearly round."),
    ("m-ee", "the big boy's mouth is open in a wide flat shape as when saying 'ee' or 'hai': lips stretched sideways, "
             "upper and lower teeth showing with a thin dark gap."),
    ("m-mb", "the big boy's lips are pressed firmly together as when saying 'm' or 'b': a flat pressed line, a little "
             "shorter than his smile, no teeth."),
]
for plate, shot in [("02a", "02"), ("04a", "04")]:
    for nm, c in MOUTHS:
        J(shot, nm, plate, "the big boy's mouth only: " + c + " " + BULLY)

# 02 blinks
J("02", "bully-blink", "02a", "the big boy's eyes close in a blink: both upper eyelids come fully down, two curved closed "
  "lash lines in the same place as his eyes, his eyebrows and smug mouth unchanged. Only his eyes change.")
J("02", "boy-blink", "02a", "the small boy (left) closes his eyes in a blink: both upper eyelids fully down, two soft "
  "closed lash lines curving down in the same place as his eyes, eyebrows unchanged, still looking down at his tiffin. "
  "Only his eyes change; his hands and the food stay exactly as they are.")
# 02 hand to mouth guide
jobs.append({"id": "02-guide", "aspect": "9:16", "refs": [F("02a")], "out": f"{P}/s1anim/shots/02/raw/guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked camera, same two boys at their desks, same classroom). The cells, read left to right, top "
  "to bottom, animate ONE bite by the small thin boy on the left: cells 1-2 his right hand pinches a piece of burnt roti "
  "in the steel tiffin as in image 1; cells 3-6 his right hand lifts the piece up toward his mouth, elbow bending, "
  "wrist turning; cells 7-9 the piece is at his lips and he bites it, mouth a little open; cells 10-12 he chews with the "
  "mouth closed, the hand with the bitten (smaller) piece lowers; cells 13-16 the hand is back down over the tiffin. His "
  "head stays still, looking down at the food. His left hand stays flat on the desk. The big boy on the right does not "
  "move. Five fingers on each hand. No text, no numbers."})

# 04 blinks
J("04", "bully-blink", "04a", "the big boy's eyes close in a slow smug blink: both upper eyelids fully down, two curved "
  "closed lash lines in the same place as his eyes, his raised eyebrow and smug closed smile unchanged. Only his eyes "
  "change.")
J("04", "bully-half", "04a", "the big boy's eyes are half closed, halfway through a slow smug blink: upper eyelids "
  "lowered over the top half of each iris, eyebrows and smug closed smile unchanged. Only his eyes change.")
J("04", "boy-blink", "04a", "the small boy in the foreground (left, looking down) closes his eyes in a blink: both "
  "upper eyelids fully down, two soft closed lash lines curving down where his eyes are, eyebrows and mouth unchanged. "
  "Only his eyes change; his hair, face shape and hand stay exactly as they are.")

# 05 laugh mouths (head stays as image 1)
LAUGH = ("Keep the big boy's head position, tilt, squeezed laughing eyes, eyebrows, hair and face shape exactly as they "
         "are; only his mouth and jaw change.")
J("05", "laugh-half", "05a", "the big boy's laughing mouth is half open (between two 'ha' sounds): a wide laughing mouth "
  "with about half the opening of image 1, upper teeth showing, a little tongue, corners still up. " + LAUGH)
J("05", "laugh-closed", "05a", "the big boy's laughing mouth is closed in a wide toothy grin (breath between laughs): "
  "upper and lower teeth together in a broad grin, corners pulled up high, no dark opening. " + LAUGH)
J("05", "boy-blink", "05a", "the small thin boy (left) closes his eyes in a blink: both upper eyelids fully down, two "
  "soft closed lash lines curving down where his eyes are, eyebrows and mouth unchanged. Only his eyes change; his hands "
  "and the food stay exactly as they are.")
jobs.append({"id": "05-turn-guide", "aspect": "9:16", "refs": [F("05a"), F("05b")],
  "out": f"{P}/s1anim/shots/05/raw/turn-guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked camera, same classroom, same two desks, same small boy on the left, same tiffin stack on the "
  "right desk). The cells, read left to right, top to bottom, animate the big boy on the right: cells 1-5 he laughs "
  "with his head thrown back, mouth wide open, eyes squeezed shut, shoulders shaking (as image 1); cells 6-12 still "
  "laughing he turns his upper body and head away from the camera, to the picture-right and back, until cells 13-16 "
  "he sits with his BACK to the camera, the back of his head and his white shirt seen from behind, his face turned away "
  "toward the front of the class with only a sliver of his cheek and grin visible (as image 2's big boy). He stays in "
  "his seat behind the tiffin stack. The small boy on the left keeps eating, head down, unchanged. No text, no numbers."})
jobs.append({"id": "05-hand-guide", "aspect": "9:16", "refs": [F("05a")], "out": f"{P}/s1anim/shots/05/raw/hand-guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked camera, same classroom, same two boys). The cells, read left to right, top to bottom, "
  "animate ONE bite by the small thin boy on the left: cells 1-3 his right hand holds the piece of burnt roti at his "
  "chest as in image 1; cells 4-7 the hand lifts the piece up to his mouth; cells 8-10 the piece is at his lips and he "
  "bites, mouth a little open; cells 11-13 he chews with his mouth closed and lowers the hand with the bitten (smaller) "
  "piece; cells 14-16 the hand rests at his chest again. His head stays still, eyes down. His left hand stays on the "
  "desk. The big laughing boy on the right does not move. Five fingers on each hand. No text, no numbers."})

# 07 group and boy
GROUP = ("Only the group of children at the right desk changes; the lonely boy on the left, the room, desks, the window "
         "and the floor stay exactly as in image 1. Each child keeps the same face, hair, clothes and place.")
J("07", "g-bob", "07a", "the group of children at the right desk lean in a little closer over the tiffins and their "
  "heads dip slightly forward and down (about a quarter of a head), all still smiling as they talk. " + GROUP)
J("07", "g-laugh", "07a", "the group of children at the right desk burst out laughing together: the big boy with the "
  "watch throws his head back a little with his mouth wide open laughing, the boy at the back and the boy in the blue "
  "turban laugh with mouths wide open and eyes squeezed into happy curves, the girl with the red bow laughs with her "
  "hand near her mouth, the curly-haired boy on the right laughs leaning back. " + GROUP)
J("07", "g-after", "07a", "the group of children at the right desk are just after a big laugh: heads a little back, "
  "broad grins with teeth, eyes open and happy, the big boy with the watch grinning wide. " + GROUP)
J("07", "boy-blink", "07a", "the lonely small boy sitting alone at the left desk closes his eyes in a blink: both "
  "upper eyelids down, closed lash lines where his eyes are, eyebrows unchanged, his hand still at his mouth. Only his "
  "eyes change. " + BOY_EYE)
jobs.append({"id": "07-hand-guide", "aspect": "9:16", "refs": [F("07a")], "out": f"{P}/s1anim/shots/07/raw/hand-guide.png",
  "prompt": "Motion guide sprite sheet: a 4x4 grid of 16 equal cells with thin white gutters. Every cell is image 1's "
  "exact shot (same locked wide camera, same classroom, same children). The cells, read left to right, top to bottom, "
  "animate ONE bite by the lonely small boy sitting alone at the left desk: cells 1-3 his right hand is lowered over "
  "his steel plate, picking a piece of roti; cells 4-7 the hand lifts the piece up to his mouth; cells 8-11 the piece "
  "is at his lips and he bites, as in image 1; cells 12-16 he chews, the hand lowers a little back toward the plate. "
  "His head stays still and bowed. The group of children on the right does not move. No text, no numbers."})

json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs},
          open(f"{P}/s1anim/tools-b/jobs1.json", "w"), indent=1)
print(len(jobs), "jobs")
