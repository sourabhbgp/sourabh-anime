# Pilot brief: his crying shoulders in Scene 2's last shot, with the video model (no face)

Worker (new method, Fable). Never call the advisor. Do not commit. Load `reel-expression`, `reel-qa`, `hair-wind` (method
notes only). Work in `anim/S2/sobs/`. GPU: Modal only (memory modal-training), stay well inside the free $30; log $.

## Sourabh (2026-11-17)
"No wind, so no saree or hair motion. When he cries, his shoulders move and vibrate. Find out how shoulders move when
someone cries, and use the model: his face is not shown, only the movement, so it can work."

## Shot
`board/frames/S2-16c.png` (his head on her shoulder, face hidden in it; her hand on his head, her arm round his back),
from about 25 s to the end (30.76) of Scene 2 (`anim/S2/S2-TIMING.md`, the v8 build `anim/S2/build_slideshow_v*.py`).
Audio beats (`audio/S2/timing.json`): head_to_shoulder 24.46, catch_1 25.11, catch_2 25.91, her_breath 26.66, the
settled hold to the end. He is strong: held-in crying, never big sobbing.

## 1. Research first (write `anim/S2/sobs/RESEARCH.md`, short, with sources)
How the body moves in suppressed / held-in crying: shoulder hitches on the catching inhale, the small shudder, chest and
upper back heave, timing (how fast up, how slow down), how much (amplitude), how the person being leaned on moves with
him (her hand and shoulder absorb it). Use web search; anime acting references welcome. Turn it into a motion spec:
two catches (at 25.11 and 25.91), each a quick small lift of both shoulders + a tremor, then slow breathing; amplitude in
px at 1080 wide.

## 2. Build with AniSora on Modal (the method that worked in Scene 1: `anim/S1/clothmodel/REPORT.md`, `cloth_i2v.py`)
- First frame = last frame = the plate; a crop around his shoulders/back (and her hand on his head, which moves with
  him), upscaled so it comes back sharp; prompt from your motion spec ("a young man crying silently into his mother's
  shoulder, his shoulders hitch up twice and tremble, then slow breaths; faces still; camera locked").
- Mask: ONLY his shoulders, upper back, neck and arm area (+ her hand on his head if it moves with him); faces, her face,
  saree, room stay the plate's pixels. No wind on cloth or hair.
- Retime the model's frames so the two hitches land on the catches; even spacing, no stutter.
- Compare video `sobs/S2-16c-compare.mp4` (left v8, right with the shoulders) at phone and full size.

## Judge yourself, then report
Does it read as held-in crying on a phone, with no warping of the faces, no jelly, no seam, sharpness equal to the
plate? Max about 4 tries or $6. Report in 4 lines (model setting, cost, pass/fail, files). Stop.
