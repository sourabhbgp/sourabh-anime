# Brief: kitchen motion, ALIGNED (worker "kalign", Opus). Never call the advisor. Do not commit.
Sourabh (20:55) rejected `anim/S6-S7/moves/kitchen/compare-kitchen.mp4`: "Frames are not aligned." What I see on the
drawing sheet (`moves/kitchen/frames/kitchen-*.png`): (1) the whole picture JUMPS in scale/position between the P1,
P2, P3 parts: the three approved plates (`anim/S6-S7/kitchen/frames/P1.png`, `P2.png`, `P3.png`) were drawn with
slightly different framing (counter height, people size, shelf position); (2) the model ran on a CROP
(150,500)-(1014,1364) and the composite seams show across his legs and the cabinets at the crop edge.

Fix, in this order (time box 25 min, speed matters; Sourabh is waiting):
1. REGISTER P2 and P3 to P1's camera: feature match on the static set (window, shelf, fridge, counter edge, stove)
   and fit scale + translation (+ small rotation) so the room lines up pixel for pixel with P1; check with a difference
   image (room near zero). Use opencv in a venv (`python3 -m venv /tmp/...; pip install opencv-python-headless`) or
   scikit-image. Fill any border gap from P1. Save `kitchen/frames/P2-reg.png`, `P3-reg.png`, + a flicker GIF P1/P2/P3
   to prove it.
2. Re-run the video model on the FULL FRAME (no crop): AniSora V3.2 on **H100 only**, P1 > P2-reg and P2-reg >
   P3-reg, portrait at the model's best full-frame size (e.g. 720x1280), 2 seeds each, all 4 clips in parallel
   containers, saved as they finish (code: `anim/S6-S7/moves/moves_i2v.py`, `moves/kitchen/prep_kitchen.py`,
   `kcomp.py`; the same prompt with the set + physics, `kitchen/PHYSICS-BLOCK.md`). Upscale to 1080x1920.
3. Composite: the room outside the people = P1 (now registered, so no jump); people + kadhai + ladle from the model;
   FACES only from the registered plates (head-tracked paste, `kcomp.py` method), mouths as the existing charts
   (`moves/kitchen/faces/`). No crop box, no seam anywhere.
4. Check: a 12 fps sheet of every drawing at full frame + a stabilised difference of the room (must not move), legs
   and cabinets with no seam, one right hand reach to bite, her hand on the ladle, her left hand on the counter top.
5. Deliver the same paths as before: `moves/kitchen/frames/` (replace), chart.json, hook, `compare-kitchen.mp4`
   (+ phone), REPORT.md (new section "aligned"). Budget $4 Modal. Report in 3 lines.
Worker build67 waits for `moves/kitchen/REPORT.md`'s "aligned" section before rendering v3: write it last.
