# Art brief: his fall in one camera, GIF approach (version A, Scene 1)

Worker agent (art). Never call the advisor; if stuck, report and stop. Do not commit.
Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/s1-recut`, slot `S1-07fall` (cut R-FALL, read its note).

## Why

In version A, at 24.4 s, the fall is a quick 0.25 s dissolve from the low wide (S1-07b, knees softening) to the top
view of him already kneeling (S1-07t). Sourabh: make it smooth with in-between frames, GIF approach. New design: the
fall happens INSIDE the low wide camera (S1-07a plate): he goes from S1-07b down onto both knees in real drawings,
landing exactly on the knee splash (24.57 s in the audio); the change to the top view comes later as a slow dissolve
while he is still.

## Method (the GIF approach; memory `gif-approach`)

Recipe: `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/prod/lib/METHOD.md` (read only; do not switch
branches) and the lab test `lab/gif-test/` (REPORT.md). In short:
1. One `scripts/codex_image.py` job: a 4x4 sprite sheet of 16 frames of the move, from our plate (S1-07a with him
   as in S1-07b) to him on both knees, sitting back a little (the kneel of S1-07t / S1-08a, in this camera). Weight
   and timing: a slow give, then the drop, knees landing, a small settle. He holds it in: no flailing, arms hang and
   the hands come to the thighs.
2. Pick the clean frames (8 to 12 drawings). Then per frame a Codex in-place edit of the SHARP S1-07a plate ("change
   ONLY him, pose as image 2"), and composite only the region he moves through with one fixed feathered mask, so the
   lane, gate, light and puddle stay perfectly still. Pin his position (no drift of feet on the spot).
3. Timing chart (halves/thirds, `docs/research/inbetween-thirds-2026-11-16.md`): the move runs about 23.6 to 24.57 s
   (slow give, faster drop; land on 24.57), then 2 to 4 settle frames to about 24.9. Write the chart and the frame
   list to `projects/thoda-waqt-hi/anim/S1/fall/CHART.md`; frames in `anim/S1/fall/` as `f01.png ...` at full size;
   a preview `anim/S1/fall/fall-preview.mp4` (24 fps, the frames on their chart, with the audio 23.0 to 26.0 s of
   `audio/S1/S1-FINAL-snehithane.wav`).
4. Put a numbered contact sheet of the frames in the Studio slot `S1-07fall` (tmp + rename per CONTRACT; codex jobs
   with `board` set if you use codex_image to write it).
Self-check: feet stay planted until the knees go; the room never moves; his build, clothes and hair match the plate;
no frame flickers in shape. Close any ChatGPT tab you open. Report in 5 lines (frame count, preview path, anything
unsure). Then stop.
