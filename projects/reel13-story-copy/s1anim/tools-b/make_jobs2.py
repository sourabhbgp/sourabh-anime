"""Agent B round 2: in-place edits of the plates from guide cells (02 hand, 05 hand + turn, 07 hand)."""
import json
import os
import numpy as np
from PIL import Image

P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/S1-{n}.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else; the room, desks, tiffins and the other people stay identical). Eyes dry, no tears. No text.")
EYE = "The small boy's right eye (picture-left) stays golden yellow, his left eye (picture-right) brown."


def cells(guide):
    """split a 4x4 guide by its white gutters; return list of 16 boxes."""
    a = np.asarray(Image.open(guide).convert("L"), np.float32)
    H, W = a.shape

    def cuts(prof, n, L):
        white = prof > 235
        out = [0]
        for k in range(1, n):
            c = int(L * k / n)
            lo, hi = c - L // 20, c + L // 20
            idx = [i for i in range(lo, hi) if white[i]]
            if idx:
                out += [min(idx), max(idx) + 1]
            else:
                out += [c, c]
        out.append(L)
        return [(out[2 * i], out[2 * i + 1]) for i in range(n)]
    xs = cuts(a.mean(axis=0), 4, W)
    ys = cuts(a.mean(axis=1), 4, H)
    return [(x0 + 2, y0 + 2, x1 - 2, y1 - 2) for (y0, y1) in ys for (x0, x1) in xs]


def cell(shot, guide, k):
    """save cell k (1-based) upscaled to 941x1672; return its path."""
    g = f"{P}/s1anim/shots/{shot}/raw/{guide}.png"
    b = cells(g)[k - 1]
    out = f"{P}/s1anim/shots/{shot}/raw/{guide}-c{k:02d}.png"
    Image.open(g).convert("RGB").crop(b).resize((941, 1672), Image.LANCZOS).save(out)
    return out


jobs = []


def J(shot, name, plate, change, refs):
    jobs.append({"id": f"{shot}-{name}", "prompt": G.format(c=change), "refs": [F(plate)] + refs,
                 "out": f"{P}/s1anim/shots/{shot}/raw/{name}.png"})


POSE = ("Image 2 is a rough motion sketch of the same shot: copy ONLY the pose of his right arm and hand from image 2, "
        "drawn sharp at image 1's quality, size and style. ")
HAND = ("Five fingers, his right hand (picture-left side of his body) is the one moving; thumb and fingers pinch the "
        "piece. His left hand, his head, hair, eyes and face stay exactly as in image 1. ")
# 02: boy eats once (plate: right hand pinches a piece of burnt roti in the tin)
J("02", "h1", "02a", POSE + "the small thin boy on the left lifts the piece of burnt roti up from the tin toward his "
  "mouth: his right hand is halfway up, about at the height of his collar, elbow bent, the burnt piece pinched between "
  "thumb and fingers. " + HAND + EYE, [cell("02", "guide", 5)])
J("02", "h2", "02a", POSE + "the small thin boy on the left bites the piece of burnt roti: his right hand holds the piece "
  "at his lips, the piece's edge just inside his slightly open mouth, elbow bent, head still bowed as in image 1. Only "
  "his right arm, hand, the piece and his mouth change. " + HAND.replace("his head, hair, eyes and face", "his head, hair and eyes") + EYE,
  [cell("02", "guide", 8)])
J("02", "h3", "02a", POSE + "the small thin boy on the left lowers his hand after a bite, chewing with his mouth closed: "
  "his right hand is halfway down at the height of his collar, holding the bitten, smaller piece of burnt roti (a "
  "bite-shaped gap in it). " + HAND + EYE, [cell("02", "guide", 11)])
J("02", "h4", "02a", "the small thin boy on the left has put his right hand back down over the steel tiffin exactly as in "
  "image 1, but the burnt piece he pinches is now smaller, with a bite-shaped gap on its upper edge. Only the piece in "
  "his fingers changes. Five fingers. " + EYE, [])
# 05: boy eats once (plate: right hand holds the piece at his chest)
J("05", "h1", "05a", POSE + "the small thin boy on the left lifts the piece of burnt roti from his chest toward his "
  "mouth: his right hand is at the height of his chin, elbow bent. " + HAND + EYE, [cell("05", "hand-guide", 6)])
J("05", "h2", "05a", POSE + "the small thin boy on the left bites the piece of burnt roti: his right hand holds the piece "
  "at his lips, the piece's edge just inside his slightly open mouth, head still bowed, eyes down. Only his right arm, "
  "hand, the piece and his mouth change. " + HAND.replace("his head, hair, eyes and face", "his head, hair and eyes") + EYE,
  [cell("05", "hand-guide", 9)])
J("05", "h3", "05a", "the small thin boy on the left holds the piece of burnt roti at his chest exactly as in image 1, "
  "chewing with his mouth closed, but the piece is now smaller with a bite-shaped gap on its upper edge. Only the piece "
  "in his fingers changes. Five fingers. " + EYE, [])
# 05: the big boy turns away while laughing (refs: plate, guide cell, and 05b for the final back pose)
TURN = ("Change ONLY the big boy on the right (his head, hair, face, shirt, arms and shoulders): {p} He stays sitting in "
        "the same seat behind the same tiffin stack, same size, same white short-sleeve school shirt, same black hair. "
        "The tiffin stack in front of him, the desk, the small boy on the left and the background children do not "
        "change. Image 2 is a rough motion sketch: copy only his pose from it, drawn sharp at image 1's quality and style.")
for nm, k, p in [
    ("t1", 6, "still laughing hard with his eyes squeezed shut and mouth wide open, his head thrown back, he has begun to "
              "turn his head and upper body away to the picture-right: his face is now in three-quarter view turned "
              "toward the picture-right, shoulders turned a little."),
    ("t2", 7, "still laughing with his mouth open, he turns further away: his head is in profile facing the picture-right "
              "and slightly away from us, we see his ear and the side of his laughing face, his upper body half turned "
              "away so we see more of his back."),
    ("t3", 8, "he has almost turned his back to us: we see the back and side of his head and his ear, only a sliver of "
              "his cheek, his upper body turned away from the camera toward the front of the class, the back of his "
              "white shirt showing."),
]:
    jobs.append({"id": f"05-{nm}", "refs": [F("05a"), cell("05", "turn-guide", k)],
                 "prompt": G.split("Change ONLY")[0] + TURN.format(p=p) + " No text.",
                 "out": f"{P}/s1anim/shots/05/raw/{nm}.png"})
jobs.append({"id": "05-t4", "refs": [F("05a"), F("05b")],
             "prompt": G.split("Change ONLY")[0] + TURN.format(p="he now sits with his BACK to the camera, turned toward "
             "the front of the class, exactly like the big boy in image 2: the back of his head and spiky hair, a "
             "sliver of his cheek and laughing grin at the picture-right, the back of his white shirt, his right "
             "forearm resting beside the tiffin stack.").replace("Image 2 is a rough motion sketch: copy only his pose "
             "from it", "Image 2 is another approved frame of the same scene: copy only his back pose from it") + " No text.",
             "out": f"{P}/s1anim/shots/05/raw/t4.png"})
# 07: lonely boy eats once (plate: hand at his mouth, biting)
J("07", "h-down", "07a", POSE + "the lonely small boy alone at the left desk has lowered his right hand to his steel "
  "plate: his hand is just above the plate picking up a piece of roti, his head still bowed over the plate, mouth "
  "closed. Only his right arm and hand change. Five fingers. " + EYE, [cell("07", "hand-guide", 2)])
J("07", "h-mid", "07a", POSE + "the lonely small boy alone at the left desk lifts a piece of roti toward his mouth: his "
  "right hand is halfway between the plate and his mouth, at the height of his chest, elbow bent, mouth closed. Only "
  "his right arm and hand change. Five fingers. " + EYE, [cell("07", "hand-guide", 5)])

json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs2.json", "w"), indent=1)
print(len(jobs), "jobs")
