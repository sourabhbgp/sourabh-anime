# Scene 3: in-betweens and body motion plan (after v5), 2026-11-17

Sourabh: "plan the in-betweens; use the video model for the walk (they can copy a walk, not faces); the friends laugh
and talk with no lip sync or hand motion; check all of it." Clock = v4 (`timing-shots-v4.json` + `audio/S3/timing.json`).

## 1. The walk (S3-06, 19.6 to 22.6): VIDEO MODEL, pilot first
Why it can work here: he is small in the wide (head about 70 plate px), head down, three-quarter back; the face drift
the model causes is not readable at that size. Method (Scene 1's AniSora recipe, `anim/S1/clothmodel/REPORT.md`):
- AniSora V3.2 on Modal, a CROP around his path (not the whole plate), upscaled, 2 to 3 s, 3 to 4 steps left to right
  toward the bench; first frame = the plate. If he drifts (outfit, cuffs, build), a last frame = an edit of the plate
  with him 3 steps further (first-last-frame).
- Composite: a CLEAN plate (him painted out of S3-06) + only the walking figure from the clip through a per-frame matte.
  The friends, the stall, the tree and the road stay the plate's pixels (the friends were drawn from real photos: the
  model never touches them). Shadow under his feet from the clip or drawn.
- Checks: feet plant (no sliding), mustard cuffs + denim jacket + black shorts + white flip-flops kept, no melting
  limbs, sharpness equal to the plate, no seam at the matte. Frames on twos if the motion comes in bursts.
- Then the joins: dissolve in on his first step; he arrives where S3-07 has him sitting (the next cut is on his sitting).

## 2. The friends (drawn, no video model on their faces)
| Shot | Sound | Motion |
|---|---|---|
| S3-06 wide (19.6 to 22.6) | their murmur from 19.9 | B (green) talks: small mouth flap (2 states) + his gesturing hand, 2 to 3 drawn hand poses swapped; A (red) nods once (head-only drawn pose) |
| S3-08a/b (29.1 to 34.1) | B's story, A's laugh burst 31.47 | B: lip flap on his story (4 mouth states, timed to his murmur stem), the open hand moving through 3 drawn poses; A: laugh in 2 to 3 drawn states (eyes shut, mouth wider, shoulders up) on the burst, settling after |
| S3-12 dusk (41.6 to 45.6) | murmur from 42.0 | B talks (mouth flap + hand), A answers once |
| S3-12 the chaiwala (all stall shots) | kettle | his pouring arm: 2 to 3 drawn states (only if it reads; else still) |
Method: Codex edits of the approved plate with ONLY the mouth/hand changed, pasted back through a small mask (faces of
the friends locked to their approved drawings), swaps on the sound. Each new drawing goes to Studio for his OK.

## 3. In-betweens on his moves (drawn, paste only the moving part)
| Move | Where | Plan |
|---|---|---|
| Mom's hands set the plate | S3-02a > 02b (5.95) | 1 to 2 drawings: hands lifting off, then gone |
| The glass slides | S3-07a (22.9) | the glass + A's hand travel along the plank in 2 to 3 drawings (after the arm fix) |
| His fingers close on the glass | S3-07b > 07c (27.6) | 1 drawing of the hand on its way |
| The phone goes down | S3-04 > S3-05 (15.76) | already a cut on the knock: only if it still jumps |
| His head goes down on his arms / under the blanket | S3-10, S3-11 | only if it jumps |
Rule (Scene 2's lesson): a clean cut on the action or inside a blink first; a drawn in-between only where needed, and
then only the moving part is pasted (faces and hair never redrawn).

## 4. The road (already in v5, M8 + M12)
The scooter with rider passes on its sound in S3-06 (20.05) and at dusk with the headlight in S3-12 (43.0). If more
traffic is wanted: a far auto-rickshaw across the far end of the road (no new sound needed under the street bed).
