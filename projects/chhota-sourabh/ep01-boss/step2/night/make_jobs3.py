import json
EP = "projects/chhota-sourabh/ep01-boss"
S = f"{EP}/step2/shots"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1. Eyes dry, no tears. No text.")
MM = "Keep her eyes, brows, hair, head angle, face shape and her warm expression exactly as they are; only the lips and mouth opening change."
jobs = [
 {"id": "17-t-open", "refs": [f"{S}/17/raw/tilt-closed.png"], "out": f"{S}/17/raw/t-open.png",
  "prompt": G.format(c="the mother's mouth only: her lips part, mouth a little open as she speaks (small dark opening, a hint of upper teeth), still a soft smiling mouth. " + MM)},
 {"id": "17-t-o", "refs": [f"{S}/17/raw/tilt-closed.png"], "out": f"{S}/17/raw/t-o.png",
  "prompt": G.format(c="the mother's mouth only: her lips round into a small 'o' as she says 'oo' (small round opening). " + MM)},
 {"id": "15-leanclosed", "refs": [f"{S}/15/raw/leanopen.png"], "out": f"{S}/15/raw/leanclosed.png",
  "prompt": G.format(c="his mouth (seen from behind at the edge of his cheek) is closed: lips together, no open mouth visible. Keep his head, hair, body and hands exactly as they are.")},
 {"id": "13-tilthalf", "refs": [f"{EP}/board/frames/S1-13.png", f"{S}/13/raw/lean.png"], "out": f"{S}/13/raw/tilthalf.png",
  "prompt": G.format(c="the boy's long shadow on the floor is HALFWAY between image 1 and image 2: the shadow's head and upper body lean toward picture-right about half as much as in image 2. The shadow's legs and feet stay exactly where they are. Same soft shadow edge and darkness. (Image 2 is only a guide for the direction of the lean.)")},
]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs3.json", "w"), indent=1)
