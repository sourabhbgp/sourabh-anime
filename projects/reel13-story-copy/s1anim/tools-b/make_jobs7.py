"""Agent B fix round 1c: shot 07's boy drawings re-run on the fixed base (shots/07/base.png)."""
import json
P = "projects/reel13-story-copy"
BASE = f"{P}/s1anim/shots/07/base.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (his steel tiffin box with burnt parathas on the red "
     "checked cloth, the desk, the window, the group of children on the right and the room stay identical). "
     "The small boy's right eye (picture-left) is golden yellow, his left eye brown. Eyes dry, no tears. No text.")
POSE = ("Image 2 is a rough motion sketch of the same shot: copy ONLY the pose of his right arm and hand from image 2, "
        "drawn sharp at image 1's quality, size and style. ")
C = lambda k: f"{P}/s1anim/shots/07/raw/hand-guide-c{k:02d}.png"
jobs = [
 {"id": "07-h-down2", "refs": [BASE, C(2)], "out": f"{P}/s1anim/shots/07/raw/h-down2.png", "prompt": G.format(c=POSE +
  "the lonely small boy alone at the left desk has lowered his right hand into his steel tiffin box: his fingers are "
  "just above the burnt parathas, picking up a small piece, his head still bowed, mouth closed. Only his right arm and "
  "hand change. Five fingers.")},
 {"id": "07-h-mid2", "refs": [BASE, C(5)], "out": f"{P}/s1anim/shots/07/raw/h-mid2.png", "prompt": G.format(c=POSE +
  "the lonely small boy alone at the left desk lifts a small dark burnt piece of paratha toward his mouth: his right "
  "hand is halfway between the tiffin box and his mouth, at the height of his chest, elbow bent, mouth closed. Only "
  "his right arm and hand change. Five fingers.")},
 {"id": "07-boy-blink2", "refs": [BASE], "out": f"{P}/s1anim/shots/07/raw/boy-blink2.png", "prompt": G.format(c=
  "the lonely small boy sitting alone at the left desk closes his eyes in a blink: both upper eyelids down, closed "
  "lash lines where his eyes are, eyebrows unchanged, his hand still at his mouth. Only his eyes change.")},
]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs7.json", "w"), indent=1)
