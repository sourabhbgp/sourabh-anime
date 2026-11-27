import json
EP = "projects/chhota-sourabh/ep01-boss"
S = f"{EP}/step2/shots"
F = f"{EP}/board/frames"
G = ("Image 1 is an approved frame of our anime short. Return the SAME image edited in place: identical camera, "
     "framing, crop, scale, colours, lighting, outlines, line style and every detail, except the one change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1. Eyes dry, no tears. No text.")
C = ("the mother's mouth only: a small soft rounded mouth as she says 'o', the opening small and relaxed (not pursed, "
     "not a kiss, not surprised), the corners of her lips still turned up in her warm playful smile. The mouth is the "
     "same size as her smile in image 1. Her eyes, eyelids, brows, cheeks, blush, nose, hair and head stay exactly as in "
     "image 1. The boy is unchanged.")
jobs = [
 {"id": "17-mo2", "refs": [f"{F}/S1-17.png"], "out": f"{S}/17/raw/m-o2.png", "prompt": G.format(c=C)},
 {"id": "17-to2", "refs": [f"{S}/17/raw/tilt-closed.png"], "out": f"{S}/17/raw/t-o2.png", "prompt": G.format(c=C)},
]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs7.json", "w"), indent=1)
