# Brief: Scenes 6-7, the 5 MOVES with the video model (worker "moves67", Opus). Never call the advisor. Do not commit.

Sourabh: do everything for the final scenes in parallel. Worker "vid67" is syncing the picture to the approved audio
(`anim/S6-S7/build_s6s7.py`, `audio/S6-S7/timing.json`). You make the 5 moves that are now short dissolves (see
`anim/S6-S7/PREP.md` and vid67's notes): (1) his WALK through the gate (S6-01a > 01b), (2) his feet stepping out of the
flip-flops at the door (S6-02), (3) his TURN toward the kitchen (S6-04), (4) his reach for the kadhai and her LADLE
TAP (S7-01a > 01b), (5) Mother leaning her head onto his shoulder (S7-02/03a).
Method = what worked today: AniSora V3.2 on Modal, hands/body only, faces from the approved plates:
- the walk: `anim/S3/walk/` (clean plate + matte, his figure only, Scene 1's lane pixels untouched);
- the hand/body moves: `anim/S3/handover-video/` (first frame = approved start plate, last frame = approved end plate,
  a crop around the moving parts, upscaled, one fixed soft mask, frames on twos, jitter check).
Faces are NEVER taken from the model (eyes/mouth from the plates; the faces patch does lips/laughs). Budget: stop and
report past $8 of Modal in total. Time box: one try per move plus one retry; a move that fails twice stays a dissolve
(say so).
Deliver each move as frames + a chart + a hook the builder can call (like `anim/S3/walk/composite.py` and
`anim/S3/handover-video/`), in `anim/S6-S7/moves/<move>/`, with a side-by-side compare (dissolve vs move) and a
REPORT.md. Tell vid67 (via the orchestrator) nothing; just write `anim/S6-S7/moves/READY.md` listing the hooks when done.
Report in 4 lines.
