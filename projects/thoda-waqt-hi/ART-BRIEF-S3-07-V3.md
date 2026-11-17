# Art brief: S3-07a NEW staging, drawn from scratch (worker "drawer07", Opus). Never call the advisor. Do not commit.

Load `reel-art`, `reel-expression`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Sourabh rejected the old S3-07 staging (friend too far away, the glass cannot be passed): "think from scratch; do not
use wrong references, else the wrong image will be created". So: NEVER use the old S3-07a/b/c frames (or anything
cut from them) as input or reference. Only these approved refs:
`board/frames/S0-stall.png`, `S0-stall-view.png` (the place), `S0-friends.png` (A = red tee, B = green henley; anime,
no moustaches), `S0-lead-jacket.png` (him: denim jacket open, mustard collar/cuffs, navy ringer tee, black shorts,
white flip-flops), face `refs/lead-s2-master.png`. Light and time: as `board/frames/S3-06.png` (about 5 pm, warm sun
from picture LEFT through the tree, dappled), which is the shot right before (he walks in from the left).

## The frame S3-07a (his approved choice: friend beside him, hand to hand)
- Camera: from the road side, at seated eye level, a little to the right of centre; MEDIUM two-shot, both from about the
  waist up (bench plank visible at the bottom). Vertical 9:16.
- HIM on the LEFT on the long wooden bench, sitting ON the plank (bottom on the top surface), shoulders low, head down,
  looking at his own loose hands on his thighs. Quiet, holding it in (not crying).
- FRIEND A (red tee) RIGHT next to him on the SAME bench, close (knees almost touching), body half-turned toward him,
  holding a small glass of chai (cutting chai tumbler, milky brown) out toward him at chest height with his near hand,
  elbow bent, natural arm length; warm, easy face, mid-line ("Tu aaya kar..."), mouth slightly open. The glass is
  clearly between them, close to his hands, in the light.
- B (green) behind them, on the blue plastic stool near the counter, smaller, softly out of focus, looking toward them.
- Behind: the stall counter (kettle with steam, jars, tumblers), the tarp edge at the top, the tree trunk at the left
  edge. Not visible: the road, the scooter.
- Heads at most ~45% of frame width together; adult proportions; his gold right eye (picture-left eye when facing us).
## Method
Fresh chat, one image via `scripts/codex_image.py` (not `--board`: the S3 gate waits on a scooter ref that is not in
this frame). Check at FULL size: hands (finger count, which hand), the glass upright and held, bench physics (nobody
inside the plank), outfits, faces vs refs. One retry max if a check fails; a second fail: report and stop.
Write it into the Studio slot `board/frames/S3-07a.png` (.json note first: "new staging v3: friend beside him, hand to
hand"; tmp + rename). Update the S3-07 rows in `board/S3-CAMERAS.md`. Draw ONLY 07a (b and c after his OK).
Report in 3 lines, stop.
