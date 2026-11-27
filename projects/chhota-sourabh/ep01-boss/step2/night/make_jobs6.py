import json
EP = "projects/chhota-sourabh/ep01-boss"
S = f"{EP}/step2/shots"
F = f"{EP}/board/frames"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1. Eyes dry, no tears. No text.")
MUM = ("Keep her exact outfit: the same blue nightie with the same small white flower print, the same cream dupatta "
       "with blue flowers over her shoulders, the same black hair claw clip in her bun, the same face (soft smile, "
       "eyes looking down-left at the boy), same gold bangle. The boy, the door and the room stay exactly as in image 1.")
IB = "(Image 2 shows the end pose; image 1 is the start pose. Draw the pose exactly halfway between them.)"
jobs = [
 {"id": "13-clean", "refs": [f"{F}/S1-13.png"], "out": f"{S}/13/raw/clean.png",
  "prompt": G.format(c="remove the boy's shadow from the floor completely: the lit floor, its tile lines, the warm light pool and the reflections continue smoothly where the shadow was, as if nobody stood in the doorway.")},
 {"id": "16-p3", "refs": [f"{S}/16/raw/mum-p23.png"], "out": f"{S}/16/raw/mum-a3.png",
  "prompt": G.format(c="the mother is one step further to picture-right, still walking in toward the door: her whole figure about 110 pixels further right than in image 1 (her right side cut by the frame edge), mid-stride, the other leg forward, arms swinging a little. " + MUM)},
 {"id": "16-p2", "refs": [f"{S}/16/raw/mum-p23.png"], "out": f"{S}/16/raw/mum-a2.png",
  "prompt": G.format(c="the mother is two steps further to picture-right, walking in toward the door: her whole figure about 220 pixels further right than in image 1, so about half of her body is cut off by the right frame edge, mid-stride. Her head and face are still fully in frame. " + MUM)},
 {"id": "16-p1", "refs": [f"{S}/16/raw/mum-p23.png"], "out": f"{S}/16/raw/mum-a1.png",
  "prompt": G.format(c="the mother is just entering from the right edge: her whole figure about 320 pixels further right than in image 1, so only her front third is in frame (face in profile-three-quarter at the edge, one shoulder, one arm, the front of the nightie), mid-stride. " + MUM)},
 {"id": "16-halfpeek", "refs": [f"{F}/S1-16.png", f"{S}/16/raw/boypeek2.png"], "out": f"{S}/16/raw/boyhalf.png",
  "prompt": G.format(c="the boy at the door only: his head and shoulder lean out past the door edge exactly HALFWAY between image 1 and image 2. Same face and expression, same hair, same clothes. The mother and the room stay exactly as in image 1. " + IB)},
 {"id": "17-mblink", "refs": [f"{F}/S1-17.png"], "out": f"{S}/17/raw/m-blink.png",
  "prompt": G.format(c="the mother's eyes only: closed in a soft blink, each eye one curved dark lash line with smooth skin where the eye was, her lips slightly parted as if mid-word, same brows, same smile. Her head, hair, clip and everything else exactly as in image 1. The boy is unchanged.")},
 {"id": "17-thalf", "refs": [f"{F}/S1-17.png", f"{S}/17/raw/tilt-closed.png"], "out": f"{S}/17/raw/t-half.png",
  "prompt": G.format(c="the mother's head is tilted exactly HALFWAY between image 1 and image 2 (same hair, same claw clip, same face), and her eyes are closed in a soft blink (curved lash lines), lips slightly parted. Her body, dupatta and the boy stay exactly as in image 1. " + IB)},
 {"id": "18-mid3", "refs": [f"{F}/S1-18.png"], "out": f"{S}/18/raw/mid3.png",
  "prompt": G.format(c="the boy's right arm (picture-left) is on its way up to scratch his head: elbow low and bent, close to his side, hand at shoulder-to-ear height just beside his head, the BACK of his hand toward the camera and his palm turned toward his head, fingers loosely curled (not spread, not waving). Where his hand was on his hair, draw his black spiky hair continuing exactly as the hair around it. His head shape, head angle, hair outline, ears and face stay exactly as in image 1. The mother is unchanged.")},
 {"id": "19-h0", "refs": [f"{S}/19/raw/h1.png"], "out": f"{S}/19/raw/h0.png",
  "prompt": G.format(c="the child's small hand is just entering from the bottom-left corner of the frame: only his four fingertips and the top of the palm show at the very bottom-left edge, the rest of his hand, his arm and sleeve are outside the frame. The mother's hand is unchanged. The floor and corridor continue where his arm was.")},
 {"id": "19-h01", "refs": [f"{S}/19/raw/h1.png"], "out": f"{S}/19/raw/h01.png",
  "prompt": G.format(c="the child's small hand comes in from the bottom-left corner but is only half as far into the frame as in image 1: the hand and wrist show near the bottom-left edge, only a little of the forearm, the sleeve is outside the frame. Same hand shape and open fingers reaching up. The mother's hand is unchanged. The floor and corridor continue where his arm was.")},
 {"id": "19-h12", "refs": [f"{S}/19/raw/h1.png", f"{S}/19/raw/h2.png"], "out": f"{S}/19/raw/h12.png",
  "prompt": G.format(c="the child's small hand and arm are exactly HALFWAY between image 1 and image 2 on their reach toward the mother's fingers. Five fingers, thumb on the upper side. The mother's hand is unchanged. " + IB)},
 {"id": "19-h23", "refs": [f"{S}/19/raw/h2.png", f"{S}/19/raw/h3.png"], "out": f"{S}/19/raw/h23.png",
  "prompt": G.format(c="the child's small hand and arm are exactly HALFWAY between image 1 and image 2 on their reach toward the mother's fingers. Five fingers, thumb on the upper side. The mother's hand is unchanged. " + IB)},
]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs6.json", "w"), indent=1)
