# Brief: S3-07 handover with the VIDEO MODEL, hands only (worker "handvid", Opus). Never call the advisor. Do not commit.

Sourabh: the GIF-approach handover (`board/frames/S3-07h01..h10`, preview `anim/S3/work/handover-preview.mp4`) is SHAKY.
Use the video model for the hand movement ONLY; faces are never taken from the model.
Read `anim/S3/walk/REPORT.md` + its code (`walk_i2v.py`, `prep.py`, `composite.py`: AniSora V3.2 on Modal, the
recipe that worked today for the walk) and `anim/S1/clothmodel/REPORT.md` (first = last frame, crop not whole plate,
upscale, soft mask, frames re-timed on twos), and `anim/S3/HANDOVER-07.md` (the timing window 27.08 to 28.21, first
touch on the 27.6 sound, then the end pose holds).
## The clip
- FIRST frame = approved `board/frames/S3-07b.png` (A holds the glass out, his hands on his thighs).
- LAST frame = the new end pose `board/frames/S3-07c.png` (he holds the chai in both hands, A's hand back on his knee).
  (If 07c is not approved yet, still use it; tell me.)
- Crop: the region of both men's arms, hands, the glass and their laps (no heads if possible; if heads must be in the
  crop for context, they are discarded anyway), upscaled like the walk/cloth recipe. Prompt: a calm natural handover,
  the friend passes the small glass of chai, the boy takes it in both hands, the friend's hand goes back to his knee,
  steady camera, nothing else moves. 2 to 3 variants in one container (motion score, length 1.2 to 1.6 s). Budget: stop
  and report past $4 of Modal.
## Composite
Only arms/hands/glass from the clip through ONE fixed soft mask (union of the arm/hand areas over the move); faces,
hair, bodies outside the mask and the background = plate pixels (07b before the move, 07c after; the eyes swap inside the
existing blink at the start, per HANDOVER-07.md). Assert nothing changes outside the mask. Re-time the frames evenly
(on twos) so it is smooth, never jittery; no flicker of the glass or fingers between frames (check frame-to-frame).
## Checks
Hands at 4x on every kept frame (finger count, which hand, no extra hand, the glass one solid object in one place),
smoothness (no shake: measure frame-to-frame jitter of the glass position), sharpness equal to the plate.
Output `anim/S3/handover-video/` with a side-by-side compare (GIF version left, video right, at real timing) + phone
size + `REPORT.md`, and a frame list/hook the S3 builder can use (like the walk). Report in 3 lines, stop.
