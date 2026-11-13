# Pilot s1-38-40: S1-38 then S1-40, the hard morning face cut (FACE method)

Result: `render/pilot-s1-38-40.mp4` (1920x1080, 24 fps, 266 frames = 4.5 s + 6.58 s, silent).
Comp: `video/s1-prod/s1-38-40/` (`build.py`, then the hyperframes render line in its header).

## Images (Codex): 10 made (7 in round 1, 3 in the fix round), quota 4.0% at the start, 5.0% now
| # | Image | Use |
|---|---|---|
| 1 | `CU-M.png` | Shared morning close-up plate (sunlit wall left, jamb, dim room). FACE-FRONT crop = x330..1166, y130..600, upscaled, soft focus = `BG-FF.png` |
| 2 | `FF-base.png` | The ONE head and body (smile), drawn into the plate. Plate came back near identical (wall 5, room 2.5, jamb 16 levels) |
| 3 to 5 | `sheet1/2/3.png` | 2x2 face sheets: blink half, blink shut, stiff in-between, stiff / sink in-between, level, drop in-between, dropped / eyes-low in-between, lowered, lowered+pressed, (spare: pressed with eyes shut, not used) |
| 6 | `sheet-hair.png` | 4 states of the free strands at picture right |
| 7 | `sheet-throat.png` | 4 states of the throat (swallow). Redrawn in the fix round on the new neck (old one in `old-r1/`) |
| 8 | `FF-base.png` (= `FF-base-r2.png`) | Fix round: the base with the pallu over her LEFT shoulder (picture right), blouse at picture left. Made from `FF-headonly.png` (the old head on the plate, old shoulders painted out) so the head is the same drawing: 0 px shift, the 12 face cells re-fitted, not redrawn |
| 9 | `sheet4.png` | Fix round: lips press in-betweens (quarter, half, three quarters, end). Used: half (`press_ib`) and end (`press_end`) |

## Method per moving part
| Part | How |
|---|---|
| Background | `BG-FF.png` alone, own camera (55% of the character's push and drift = parallax). Leaf shadows = code, soft, multiply, on the background layer only |
| Head, hair, body | One drawing for both cuts (`CHAR-base-cut.png`), matte cut by difference from the plate (`matte.py`). Never swapped |
| Face | `register.py`: each sheet cell fitted WHOLE (scale + shift) on forehead lines, bindi, nose, ear. `build_patches.py`: three fixed feathered masks, UPPER (brows + eyes), LOWER (cheeks, folds, mouth, chin; the nose stays the base), EYES (under the brows, blink only). Tone matched low-frequency to the base. Patches only fade or swap in place |
| Blink | 4 drawn frames: half, shut, shut, half (hard swaps) |
| Stiffen, mouth sink, cheeks drop | Drawn swaps through the one in-between: state, in-between held 5 to 6 f, target (3 drawings per change) |
| Eyes lower | Drawn swaps: in-between held 3 f, then lowered |
| Lips press | Drawn swap, LOWER mask only: in-between (sheet 4, half) held 5 f, then the pressed drawing of the same sheet |
| Swallow | 3 throat drawings on held frames (3, 4, 3 f); the rest state is throat drawing 1, always on |
| Hair strand | 4 drawn states of the free strands with their own alpha; a gust = 5 held drawings (3, 3, 5, 4, 4 f), then rest. Never warped |
| Breath | Whole character layer: 1.6 px up over 2.6 s in S1-38, then held; 2.6 px down from 4.0 s in S1-40 |
| Camera | S1-38 1.00 to 1.08. S1-40 1.08 to 1.194 at 5.1 s, speed eased into a 0.5% creep to 1.20 |

## What worked
- 2x2 face sheets held the head well enough: no fallback to single edits needed.
- Fitting on stable landmarks only, then pasting features through fixed masks: no double head on any frame.
- Stacking by zone across sheets (eyes from one sheet, mouth from another) reads as one face.

## What failed, and the switch
| Failed | Switch |
|---|---|
| Whole-cell fit on "everything outside the features": the redrawn hair pulled it off (nose and bindi doubled) | Fit on forehead, bindi, nose, ear only |
| Nudging each patch to match the skin ring round its mask: fitted noise (shifts hit the limit) | Dropped; the whole-cell fit is used as is |
| Small eye ellipses for the blink: the lid shading was cut | Under-brow mask (brows stay from the state below) |
| Constant colour offset per patch: a tone band across the cheeks | Low-frequency tone match, measured away from eyes, brows, mouth |
| Crossfading the eyes down: a double iris for 4 frames | Hard drawn swaps for every eye move (as rule 0 says) |
| Crossfading stiffen, mouth sink and cheek drop through the in-between: two lid lines, two mouth lines, doubled folds at full size (caught by the checker, not by me at half size) | Hard drawn swaps for those too. Lips press too after the main checker's round (below) |
| Matte: soft bits of the redrawn jamb stuck between the loose strands, a dark smudge once the background slid | Fringe rule in `matte.py` (soft and not hair-dark = background, bun core protected) |

## Timings measured (frames in the render, 24 fps)
| Cut | Event | Frames | Seconds in cut |
|---|---|---|---|
| S1-38 | Smile | 0 to 64 | 0 to 2.7 |
| | Blink half, shut, shut, half | 65, 66, 67, 68 | 2.71 |
| | Stiffen: in-between at 69, stiff at 74 | 69 to 74 | 2.88 to 3.08 |
| | Hold | 74 to 107 | 1.4 s |
| S1-40 | Stiff | 108 to 136 | 0 to 1.2 |
| | Mouth sinks: in-between at 137, level at 143 | 137 to 143 | 1.21 to 1.46 |
| | Hold | to 182 | 1.6 s |
| | Cheeks drop, brows pull: in-between at 183, dropped at 189 | 183 to 189 | 3.12 to 3.38 |
| | Hold | to 203 | 0.6 s |
| | Eyes lower (swaps at 204 and 207) | 204 to 207 | 4.0 |
| | Lips press: in-between at 207, pressed at 212 | 207 to 212 | 4.13 to 4.33 |
| | Swallow | 230 to 239 | 5.08 to 5.5 |
| | Hair gusts | 16, 84, 116, 168, 246 | |
Frame-difference check (final render): the only face spikes are the drawn swaps 65, 66, 68, 69, 74, 183, 189, 204, 207.
The wall steps once, at 108: the leaf shadows jump 3 s of film time at the cut. Forehead, wall and saree have none on any
frame, the cut included. No two frames identical.

## Checks and the fix round
My own checker (`CHECK-r1.md`): 3 crossfade ghosts, fixed by drawn swaps. The main session's checker
(`../check-s1-38-40.md`) then failed 3 items; all three fixed here, NOT yet re-checked by it:
| Fail | Fix |
|---|---|
| Q9 lips press fade doubled the chin lines | Drawn swap through one in-between held 5 f (sheet 4), LOWER mask only. Frames 203 to 213 each one drawing |
| Q1 pallu on the wrong shoulder | Base redrawn from a head-only input (nothing wrong uploaded): pallu over her left shoulder, picture right. Head kept, so the face and hair cells were re-fitted; only the throat sheet was redrawn |
| Q10 strip of old plate riding on the shoulder | `matte.py`: from the background, step inward through anything that is not ink (16 px at most), body only: the matte now ends on the outline. Checked at 2x on frames 107 and 265, both shoulders |

## Open issues (honest)
- With hard swaps each muscle change is 3 drawings (state, in-between for 5 to 6 frames, target). No ghost, but it
  steps a little; two more in-betweens per change (one more sheet each) would make it fluid. Sourabh's call.
- Her head is turned a little to picture right while the eyes go left (as the board panel); the stage sheet only fixes
  the eyeline.
- The cut at frame 108 is invisible in this clip: both sides are the same framing and state because S1-39 is not in
  between. The leaf shadows run on film time, so they do step 3 s at the cut.
- S1-40 is 158 frames (6.58 s), not 6.6 s: 6.6 s is 158.4 frames.
- The new base shows more neck and lower shoulders than the board panel (the board had the saree shoulder high at
  picture left). The board panels S1-38 and S1-40 still show the old pallu side.
- The swallow is a short throat line rising about 15 px; clearer than round 1 (more neck in frame), still small.
- The throat patch crosses the hard chin-shadow edge: that edge is a little soft inside the patch (static, no shimmer).
- The pressed mouth is sheet 4's end drawing: a little less bunched at the chin than sheet 3's (kept in `cells/pressed.png`).
- The stiff smile is subtle against the living one (corners up, eyes duller, lids relaxed): the turn reads over the
  10 frames more than in a still.
- One thin strand over the picture-left brow end sits on the UPPER mask edge and softens a little on state changes.
- The throat drawing 1 adds a small throat line the base did not have (it is on from frame 0, so it never pops).
- CU-M shows the lintel at the top and the room floor: fine for these crops, FACE-LOW should pick its crop with care.
- Hair gust steps are drawn jumps of about 10 to 20 px at the tips, at the frame edge: quiet, but not fluid.

## No-wind version (2026-11-14)
Sourabh: no wind this morning, so the 5 hair gusts are removed (`GUSTS = {}` in `build.py`, nothing else changed). Old render kept as `render/pilot-s1-38-40-gusts.mp4`. Checked by frame difference: only the 95 gust frames (5 x 19) differ, all inside one small strip at picture right (the free strands); every other frame is identical. The assembly (`assemble.py`) has no S1-38 or S1-40 cut file yet, so there was no cut file to re-render.
