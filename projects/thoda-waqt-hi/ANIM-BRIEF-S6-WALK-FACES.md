# Brief: S6-01 walk: faces from the plates, not the model (worker "wface", Opus). Never call the advisor. Do not commit.
Sourabh's rule: from the video model ONLY the movement; NEVER a face. The approved walk (`anim/S6-S7/moves/walk/`,
seed 777, frames walk-00..20 + mattes + chart.json, REPORT.md) shows the MODEL's face in its early profile drawings.
Replace his head/face in EVERY walk drawing with the approved plate's head: `board/frames/S6-01a.png` (walking) and
`S6-01b.png` (at the gate), head-tracked (see `anim/S6-S7/moves/faces.py` and `moves/kitchen/kcomp.py` for the method),
matching size, position and angle; where the model turns his head to profile and no plate head fits, use the nearest
plate head at the closest angle, never the model's. Keep the body/legs/gate motion exactly as approved. Re-export
`moves/walk/compare-walk.mp4` (+ phone) and a 12 fps sheet `moves/walk/work/faces-sheet.png`; write the face source
per drawing in `moves/walk/REPORT.md`. Time box 20 min. Report in 2 lines. Another worker (kvid) is on the kitchen:
do not touch `moves/kitchen/`.
