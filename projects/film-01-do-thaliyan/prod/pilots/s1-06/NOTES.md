# Pilot S1-06 (night side wide): notes

Result: `render/pilot-s1-06.mp4` (1920x1080, 24 fps, 108 frames, 4.5 s, silent). This is round 4. Round 2 fixed the
checker's 5 fails (`prod/pilots/check-s1-06.md`), round 3 the 2 small fails of its re-check and removed the hem loop,
round 4 removes the track and the parallax after Sourabh watched it. Composite: `video/s1-prod/s1-06/` (`build.py`, `core.js`,
`tpl/`). Check strips: `prod/pilots/s1-06/check/` (action, eyes, first-last).

Rounds 3 and 4 have NOT been through the independent checker. I checked the strips myself at full size.

## Round 4: no track, no parallax (Sourabh, 2026-11-13)
He watched round 3: "looks like the house is moving forward". The sideways track with a far layer at half rate read as
the house moving, not the camera. Now: ONE flat picture (the SIDE-N plate with its own outdoors, post included), one
slow centred push 1.00 to 1.05, linear over the whole cut. Amma drawings, timings, steam, moths, glow unchanged.
The far layer, its matte and `FAR-nopost.png` are deleted: nothing in this cut uses them.

## The 5 fails and what was done
| Fail | Fix |
|---|---|
| Q6 mats side by side (RED) | New SIDE-N master. Mats end to end in one row along the wall foot: door, a bare step, her mat, a hand's gap, his mat beyond hers, the post at its far end |
| Q3 lota on the seat side | Lota is brass, on his mat, between his plate and the wall |
| Q1 pallu cloth changes in the pull | KEY-B drawn first; all 8 other poses are in-place edits of KEY-B. Same border band and print in every drawing |
| Q10 jagged wall corner | Fixed in round 2 with a straight matte line; moot since round 4 (no layer split) |
| Q10 post slides | Post is part of the plate. No separate post or roof layer |

## Round 3: the re-check's 2 fails and the new rule
| Item | Fix |
|---|---|
| Q5 white streak under her eye reads as a tear | Painted out to skin in code on all 8 composed drawings (one cheek box per head drawing) and kept out of the eye patches. Dark round freckles stay |
| Q10 dark band and straight edges beside the post | Fixed in round 3 with a no-post far layer; moot since round 4 (no far layer at all) |
| New rule: no saree or hem movement without wind | Hem patches and their images removed. The pallu pull stays |

## Images (Codex): 41 in total (19 round 1, 21 round 2, 1 round 3); quota 5.0%
| # | Image | Use |
|---|---|---|
| 3 | SIDE-N, 3 steps in one chat | 1: row parallel to the front edge, his mat far from the wall (rejected). 2: row along the wall foot. 3: lota moved beside his plate. Step 3 is the master |
| 1 | KEY-B (hands in lap, head bowed) | In-place edit on the master |
| 8 | KEY-A, IB-1 to IB-4, HEAD-1, HEAD-2, KEY-S | Each an in-place edit of KEY-B |
| 3 | Eye look, half, shut from a 320 px head crop | Rejected: the head was redrawn bigger and more turned |
| 3 | Eye look, half, shut from a 150 px eye crop | Used. Registered at offset 0, scale 1.00 |
| 3 | Hem 2x2 sheet, then hem mid and out from a 180 px crop | Sheet rejected (mat edge moved); the two tight-crop edits registered exactly but are removed with the hem loop |
| 1 | FAR-nopost (round 3) | SIDE-N with the post removed, as the far layer. Deleted in round 4 |

Steam and moth sprites are the round 1 kit, unchanged.

## Method per moving part
| Part | Method |
|---|---|
| Plate | SIDE-N upscaled 2x once, post and outdoors included. One flat picture. It never changes |
| Parallax | None |
| Amma | One cel per drawing over the plate, per-drawing matte (character plus her wall shadow). Legs always from KEY-B; an arm drawing differs only in a fixed upper region, a head drawing only in a fixed head region |
| Pallu pull | KEY-A, IB-1 to IB-4, KEY-B: frames 0 to 17, held 6, 5, 2, 2, 2 |
| Head lift | HEAD-1 (15 to 17), HEAD-2 (18 to 20), settled from 21 |
| Eye turn, blink | Eye-only patch on the locked head: half-lid at 25, look from 26; blink half 65, shut 66 and 67, half 68. Brows never change |
| Breath | Amma layer up 1.7 px on screen and back over 4.2 s, from frame 21 |
| Hem loop | Removed (no wind in the scene) |
| Steam, moths | Drawn sprites; steam looped on fours with each drawing melting into the next; glow, dust, moth shadow in code |

Camera: centred push 1.00 to 1.05, linear, no track.

## What I learned for the other 38 cuts
- **Small-part edits need a tight crop.** A crop that shows the whole head lets the model re-pose it. A crop that shows
  only the part (150 to 180 px, upscaled) came back pixel-registered both times.
- **2x2 sheets do not hold a plate.** Three of four failed here (pallu, eyes, the round 2 hem). Single in-place edits held.
- **All poses from one drawing.** Edits of KEY-B kept the cloth; an edit of an edit changed it in round 1.
- **Skin is wall-coloured in this light.** The cel matte needs a sharp pass for ink outlines, or faces drop out.
- **Layout words beat a board panel.** The master only came right when the prompt said the row must recede with the wall.

## What the parallax test showed (for the plan)
- The plan's LAYERS method for this cut (track 4%, post 1.6x, far 0.5x) failed three ways: the post slid on the floor,
  the far layer showed its fill beside the post, and with both fixed the move still read as the house moving. On a
  wide where everything stands on one floor, a flat picture with a slow push is the safe default. S1-14 (same camera)
  should be the same: flat, a pull instead of a push.

## Open issues
- **Composition differs from the board panel.** The board draws the mat row level across the frame; the true floor plan
  makes it recede, so his seat and the post are smaller and further left-back. Amma is about 53% of frame height.
- **Her knee covers the right rim of her plate.** As drawn in KEY-B; the plate itself is the master's.
- **The streak comes from the drawings.** Every head edit redraws it, so each new Amma drawing needs the same paint-out,
  or the prompt needs a stronger line than "no white marks on the cheek" (that wording did not stop it).
- **Upscale:** the Real-ESRGAN anime model makes the painted wall slightly faceted at 2x. Not visible at film size.

## Timings measured (frames at 24 fps)
Pallu pull 0 to 17, head settled 21 (0.88 s), eyes on his seat 26 (1.08 s), hold 1.6 s, blink 65 to 68, hold 1.6 s
to 107. No repeated frame: the smallest frame-to-frame change is the camera move itself.
