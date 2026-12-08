# Reel 14 Darwaza r14: the sneaker shot FROM SCRATCH (his rejection of the patched b1/b2), then STOP

Never call the advisor. Time box 90 min. Load `reel-art`, `continuity-check`, `cinematic`, `reel-direction`.
Codex image via `scripts/codex_image.py` (see `art/r14/NOTES.md` from the last agent for how it was called).

## His note (2026-12-08 22:44, on `board/reviews/r14-shoes.png`, the patched S2S3-b1/b2)
"Zoom in closely: everything is very tilted, the physics of the shoes is not right, his leg looks too thin. Do not use
the previous frame. Think from scratch instead of correcting a wrong image." So: NO edit of S2S3-b1/b2/b3r/b4 and no
paste onto them. New drawings, whole frames. (The patched b1/b2 in `video/r14/art/` are rejected: move them to
`art/r14/rejected/`.)

## The beat (keep the story, new pictures)
Years have passed (the hall-ageing dissolves before it). The SAME spot as scene 2's school shoes (S2-04b: inside the
front door, floor height, toes to the door). His grown-up white sneakers wait there; he steps into them and leaves with
the trolley under "Mummy, flight chhoot jayegi!". Read `director/EMOTION-PACING.md` and HANDOFF.md lines 139-146 for
timing and the safe zones. The next shot is S3-01a (he pulls the trolley out of the door, 0:19): same sneakers, jeans.

## Shot design (mine; improve it if you find better, say why)
- Camera: S2-04b's place and height (scene 8 reuses this camera too), LEVEL: horizon and door verticals straight, no
  dutch tilt, a calm floor-height three-quarter view. Every object obeys gravity: soles flat on the tile with contact
  shadows, nothing leaning, both shoes the same size at the same depth.
- K1: the sneakers alone, a neat pair standing upright side by side, toes to the open door, laces loose and open
  (ready to wear), on the exact spot where S2-04b's school shoes stood (so the dissolve S2-04b > K1 reads "the shoes
  grew"). No shoe lying on its side.
- K2: his feet in them, both standing flat, laces tied, adult man of AVERAGE build (lead-average-build memory): real
  ankle and calf width inside straight-leg dark-blue jeans that fall on the shoe collar (not skinny, not baggy); the
  trolley's wheels set down beside his right foot, the trolley whole down to the floor (top may be cut by the frame).
- K3: one foot lifting toward the door (heel up, toe still down), trolley tilted on its wheels to roll: the step out.
  K2 > K3 is a cut on the action, no foot-insertion motion (hard motion = re-stage, his rule).
- Same sneaker model as S3-01a (white, dark grey laces). Same light and tile as S2-04b. Look: same contrast as S2-04b
  (another agent is checking contrast across scenes; do not push it).

## Method (sequence-sheet-first memory)
1. One sequence image: K1, K2, K3 as 3 panels (S2-04b attached as the camera/place ref, S3-01a as the sneaker and
   jeans ref). Check it: level, gravity, leg width, same shoes in all three. One retry at most.
2. Each panel redrawn full size 9:16 at the plate size of S2-04b, from its own cell + the refs, in the same chat.
3. Register K1 to S2-04b (door, tile lines) so the dissolve does not swim; K2/K3 registered to K1 (only feet, legs,
   trolley differ).
Ids `S2S3-c1`, `S2S3-c2`, `S2S3-c3` (new ids, the old b* stay as history): `board/frames/<id>.png` (needs_approval)
and `video/r14/art/<id>.png`; konte.json your ids only (re-read, tmp + rename).
Sheet `board/reviews/r14-shoes-v2.png`: S2-04b | c1 | c2 | c3 at 360 px, plus c2 at full size 1:1, labelled. Zoom
every shoe and leg at full size yourself before the sheet (tilt, soles flat, laces, leg width). Reply: sheet path,
ids, what you could not get. STOP (no build).
