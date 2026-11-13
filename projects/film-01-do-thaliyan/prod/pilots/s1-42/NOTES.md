# Pilot S1-42 (morning title wide, the end): notes

Output: `render/pilot-s1-42.mp4`, 1920x1080, 24 fps, 9.0 s (216 frames), silent. Build: `prod/pilots/s1-42/layers.py`
(layers), then `video/s1-prod/s1-42/build.py` (composition), then the HyperFrames render (23 s, 1 worker).

## Images: 17 Codex images (10 first pass, 7 fix round), quota 4.0% before, 5.0% after (logged in `codex-images.jsonl`)

| # | File | What | Used |
|---|---|---|---|
| 1, 2 | `END-M-wide.png`, `END-M-wide-b.png` | Set master, character-free, brass lota. b = same chat, plate and lota asked smaller | b is END-M |
| 3 | `END-M-mid-raw.png` | Nested redraw of the master crop 716,307 to 1672,845 | yes |
| 4 | `END-M-mw-raw.png` | Nested redraw of the crop 1000,440 to 1672,818, plate and lota at real size | yes |
| 5 | `MW-amma-raw.png` | Amma in the doorway, in-place edit on the MW plate (sheet + LOOK-A attached) | yes |
| 6, 7, 8 | `MW-hemH/A/B-raw.png` | Hem states: A swung, H drawn as the in-between of base and A, B a strong gust | H, A. B dropped (pallu flies over the door frame, too loud) |
| 9, 10 | `pump-up-raw.png`, `pump-down-raw.png` | Far pump woman, 2 arm states, edits on a 4x crop of the master | yes |

## Method per moving part

| Part | Method |
|---|---|
| Pull | ONE camera, log zoom 3.0 to 1.0, smoothstep over 7.5 s, about a fixed point (right end of the house, floor line), plus a 0.8% creep under the whole cut so nothing freezes after it lands |
| Nested plates | wide (2x Real-ESRGAN) < mid < MW. Each redraw registered into its outer plate by whole-image scale + shift (ECC, `nest.py`): fits were 0.02 to 0.16% scale, under 1 px shift. Colour: low-frequency match to the outer plate, exact toward the borders. Feathered left, top, bottom (43 and 26 px in master px). All three stay on screen, no dissolve |
| Amma | Only the doorway of the edit is pasted on the clean MW plate, one fixed feathered mask. Head, arms, feet never change |
| Saree hem | 3 drawn states (base, half, swung). Only the hem and the hanging pallu end are pasted (one fixed mask, feet excluded), registered on her upper body. Played in 5 gusts on fours with uneven rests |
| Pump woman | 2 states swapped every 0.5 s, only her region pasted on the master |
| Mist, smoke, bird | Kit code of `build_ek.py`: 2 mist bands over the gap, smoke thread over the far left house, bird from 5.5 s |
| Sun edge on the tin | Warm screen-blend gradient masked to the roof slope, growing through the cut |
| Title | `TITLE_*`, CSS and JS of `build_ek.py` unchanged; only the start time is this cut's (4.8 s) |

## Timings measured (render)

Zoom over cover-fit: 3.02 at 0 s, 2.86 at 1 s, 2.05 at 3 s, 1.39 at 4.8 s, 1.22 at 5.5 s, 1.00 at 7.5 s. Veil from 4.8 s,
title fully resolved 7.3 s, hairline 7.5 s, TWO PLATES 8.0 s, picture to black 7.8 to 9.0 s. Bird 5.5 to 9.0 s.
No two consecutive frames identical. Seam check at 8x local contrast: no plate edge in sky or ground.

## What worked

- Outside-in nesting: the model kept the composition of an enlarged crop almost pixel for pixel, so a whole-image
  scale + shift was enough. The plan's fallback (1.6 pull + hard cut) was not needed.
- In-place edits with the plate attached first: Amma came back on model (face, saree, bangles, two hands, two feet, dry eyes).
- "Draw the in-between of image 1 and image 2" gave a usable middle hem state first try.

## What failed, and the switch

- Plate and lota came out twice too big in the master (first draw, then the same-chat edit barely changed them). Second
  failure, so method switched: real scale was asked in the MW redraw, which always covers that area. The master's own
  big plate is never seen.
- Every "in-place" edit redraws the whole picture a little (plate diff outside the door was not zero). Pasting the full
  edit would shimmer; only masked regions are used.
- First colour match left a faint rectangle in the sky; fixed by matching tone tightly near the plate borders.

## Open issues (for Sourabh)

1. Amma is drawn about 280 px tall and shown about 1.3x that in the first second: a little soft next to the plate.
   A sharper Amma needs a fourth, closer plate or a closer start crop.
2. The hem border print changes between states (geometric on base, floral on the two moved states). Reads as flutter at
   speed, visible on a frame step.
3. The redraws are crisper and more outlined than the soft master, so the house is more detailed than the far lane.
4. No parallax between the nested plates (they must be rigid to nest). The board's "three plates at different rates" is not done.
5. The milkman is not in the shot (the plan row does not list him; board P3 had him tiny).
6. Start frame is the whole house with Amma 47% of the height at 68% across, not the board P1 crop (Amma 62%, right edge). That is what 3.0 on this master gives.
7. The master is more front-on than the SIDE three quarter angle, and the door is inside the frame, not cut by its edge.
8. The pump woman is in frame only from about 6.4 s, under the veil.
9. Last frame is not full black (level 1.7 of 255), same as the animatic's title maths; the next black must follow directly.
10. (closed) The independent checker ran: 4 fails, fixed below.

## Fix round after the independent check (`prod/pilots/check-s1-42.md`: Q1, Q3, Q4, Q6 failed)

| Fail | Fix | Images |
|---|---|---|
| Q3 lota side, Q4 door leaf inside the doorway, Q6 no bare step before her mat | ONE combined edit of the MW plate (`MW-fix-raw.png`, then `MW-fix2-raw.png` in the same chat): both mats one step toward the post (about one door width of bare floor before the door), lota in front of the plate on the lane side, plain doorway. The whole edit is the new MW plate (`END-M-mw2-raw.png`), nested again into the mid plate | 2 |
| Q3 wet ring | Drawn twice wrong (first too big and on his seat, then not drawn at all). Second fail, method switched: a small damp ring darkened in code on the mat, wall side of the plate (`ring.py`) | 0 |
| Q1 hem border print | Amma base redrawn on the new plate with the sheet's flower border named for hem, front edge and pallu end (`MW2-amma-raw.png`); hem states redrawn from it | 1 + 4 |

- First new hem pair (`MW2-hemA/H`) threw the pallu end past the door frame, so the fixed mask cut it. Redrawn with only
  the bottom hem moving and the pallu still (`MW3-hemA/H`, used). The hem mask is now one box below the hands.
- The plate's colour field is the first MW plate's, filled across the doorway from its surroundings: a fresh fit was
  thrown off where the mid plate still shows the old doorway and mats.
- Outputs differ by a pixel in size (1669 to 1672 wide); `layers.py` pads them to the plate before registering.
- Re-render checks: no identical consecutive frames; hem strip frames 13 to 31, head, arms and feet locked; seam view
  at 8x on frame 110 clean.

Open issues 2 (border print) is closed. Still open: 1, 3 to 9. New: the wet ring is code, small and faint (about 18 px
wide in the first frame); the two moved hem states are close to each other, so the flutter is gentler than before; the
mid and wide plates still hold the old mat and lota layout under the MW plate (never on screen). The fix round has not
been re-checked by the independent checker.

## Change after Sourabh watched it (2026-11-13): no saree hem motion

He asked to remove the hem motion completely: no wind in this morning, and the flutter was not smooth. Amma now stays
on the base drawing for the whole cut (`HEM = [(0, 0)]` in `video/s1-prod/s1-42/build.py`); everything else is
unchanged. The two hem patches are still built by `layers.py` but never shown. Re-render checked: no identical
consecutive frames, and frames 0, 14, 18, 26, 50, 82, 130 (the old gust frames) all show the same base hem.
For the other cuts: the "saree hem loop" rows of the plan (S1-06, S1-42) should not be assumed; ask before drawing hem states.
The method table above still lists the hem loop as built in the first two passes; it is not in the film now.
