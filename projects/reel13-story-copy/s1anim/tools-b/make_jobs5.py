"""Agent B fix round 1b: the boy's pick at the tin in shot 02 (edits of d05 = plate + h4)."""
import json
P = "projects/reel13-story-copy"
D05 = f"{P}/s1anim/shots/02/d05.png"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (his head, face, eyes, hair, shirt, left hand, the "
     "tin's shape and rim, the cloth, the big boy and the room stay identical). Five fingers on his right hand. The "
     "small boy's right eye (picture-left) stays golden yellow. Eyes dry, no tears. No text.")
jobs = [
 {"id": "02-pk1", "refs": [D05], "out": f"{P}/s1anim/shots/02/raw/pk1.png", "prompt": G.format(c=(
  "the small thin boy's right hand moves down a little into the steel tin: his fingertips press onto the burnt roti "
  "in the tin, picking at it to tear off a small piece; the hand is only slightly lower than in image 1. Small move."))},
 {"id": "02-pk2", "refs": [D05], "out": f"{P}/s1anim/shots/02/raw/pk2.png", "prompt": G.format(c=(
  "the small thin boy's right hand is lifted a little above the steel tin (just a few centimetres higher than in "
  "image 1), pinching a small torn piece of burnt roti between thumb and fingers. Small move."))},
]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open(f"{P}/s1anim/tools-b/jobs5.json", "w"), indent=1)
