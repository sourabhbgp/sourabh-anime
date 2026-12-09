"""eyes-only drawings for the blink on bellD (crop box plate (720,505,1118,903)); run from the repo root"""
import json
P = "projects/reel14-darwaza/video/r14m/parts/s10b/art"
keep = ("Image 1 is a close crop of a finished anime frame: a 45-year-old man in right profile, grinning, eyes wet with tears. "
"Redraw image 1 EXACTLY the same: same framing and size, every line, the hair, the grey temple, the ear, the grin, the brows, "
"the wall behind, the colours and the warm lamp light all identical, nothing moved. Change ONLY his visible eye: ")
jobs = [
 {"id": "eyeHalf", "prompt": keep + "the upper eyelid comes halfway down over the golden eye (a blink in progress), the lashes lowered with it, the iris half hidden, the tear still glistening on the lower lid.", "out": f"{P}/raw/eyeHalf.png"},
 {"id": "eyeShut", "prompt": keep + "the eye is closed in a soft blink: a relaxed closed lid line curving gently down with the lashes, the tear still glistening at the corner of the closed eye. Not a squeezed crescent, not a frown; the brows and the grin stay exactly as they are.", "out": f"{P}/raw/eyeShut.png"},
]
for j in jobs:
    j.update(refs=[f"{P}/in/dface.png"], aspect="1:1")
json.dump({"jobs": jobs}, open(f"{P}/jobs-blink.json", "w"), indent=1)
