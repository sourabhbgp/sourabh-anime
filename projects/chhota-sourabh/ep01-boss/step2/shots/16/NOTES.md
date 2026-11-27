# Shot 16: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
Mummy arrives in 2 poses + the plate: mum-p1 (a third cut by the right edge, mid-stride) 28.28, mum-p2 28.5, plate 28.75. He peeks out a little further from 28.75. Her lip sync 'Kya hua boss?' from the voice stem (open, wide, 'o' on boss), mouth = plate smile in silence.

## Fix round
Fix 2026-11-27: arrival is now one movement on twos: mum-p1 (4 frames), mum-p2, mum-p23 (new in-between, near her place, mid-stride), plate at 28.55. His peek uses the new boypeek2: head and shoulder clearly out past the door edge, from 28.75.

## Fix round 2
Fix round 2, 2026-11-27 (QA visual 16, tech #13): arrival = 4 walking poses on fours/threes, 28.28-28.73, then the plate. `arrive16.py`: each pose is a Codex drawing (mum-a1, a15, a3 from mum-p23; a4 from the plate) pasted in her zone, then the PLATE's own head (hair, face, claw clip: cut against a Codex clean background, raw/clean.png) pasted at the pose's bindi offset: one face drawing carried through and landing pixel-exact on the plate. Head x +207, +116, +79, +45 px. The framed picture stays plate pixels. Clip and dupatta present in every pose (clip out of frame in a1).

## Weak
The nightie print and dupatta folds are each pose's own drawing (they cannot be the plate's while the body moves), so the print changes between poses; at 3 to 5 frames each it reads as walking. The plate head is about 5 % larger than the Codex bodies' heads. a1 pose holds 5 frames, then 3, 3, 4. His peek (28.73) is still one swap: a Codex half-peek came out the same as the plate and was dropped. Before round 2: Arrival is fast (0.27 s); the codex in-betweens are not exact halfway poses, so the dress print still jumps a little between drawings. Earlier notes: Arrival is 3 hard swaps of ~0.23 s each: may read as steps, not a walk (as asked: no walk cycle). His peek is very small.

## Sequence
| from | img | patches |
|---|---|---|
| 28.28 | d01.png | mum-a1 + mum-a1-head |
| 28.43 | d02.png | mum-a15 + mum-a15-head |
| 28.53 | d03.png | mum-a3 + mum-a3-head |
| 28.63 | d04.png | mum-a4 + mum-a4-head |
| 28.73 | d05.png | boypeek2 |
| 28.90 | d06.png | boypeek2 + m-open |
| 29.03 | d07.png | boypeek2 + m-wide |
| 29.10 | d06.png | boypeek2 + m-open |
| 29.23 | d07.png | boypeek2 + m-wide |
| 29.30 | d06.png | boypeek2 + m-open |
| 29.37 | d07.png | boypeek2 + m-wide |
| 29.50 | d06.png | boypeek2 + m-open |
| 29.57 | d08.png | boypeek2 + m-o |
| 29.63 | d06.png | boypeek2 + m-open |
| 29.70 | d08.png | boypeek2 + m-o |
| 29.97 | d06.png | boypeek2 + m-open |
| 30.23 | d05.png | boypeek2 |
