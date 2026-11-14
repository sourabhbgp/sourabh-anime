# CHECK hook v3 (film 02), continuity checker, 2026-11-14

Read-only check against `STAGE-SHEET.md` (kitchen rows) and `director/HOOK-LEDGER-v3.md`. Questions 1 to 10.
Items: 13 ledger files (F1, F2, IB23-2..8, F3, F4, F5, F6), 2 sheets (flow only), render `K2-silent.mp4` (54 frames).
Not reported, as briefed: pot and ladle on her LEFT in `HOOK-seq-1.png` panels 2 and 3.

## Fails (one line per item)

| # | Item | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | F1 `K1-call-e.png` | 3 | The ladle is in her LEFT hand. The arm reaching the pot comes from the pallu shoulder (her left); her right hand rests at her waist. Ledger: right hand, always. Across the cut to F2 the ladle changes hands and the reach flips from frame right to frame left. | redraw cut (pose) |
| 2 | F1 `K1-call-e.png` | 5, 6 | Through the arch: a corridor with a closed door, a second doorway and a framed picture, plus a bright cold-blue line under the door (pixel 11,100,201 at x 44, y 597), the only cold light in the frame. Stage sheet: the hall with the dining table, no corridor. The arch also differs from F6 (same camera), which has no door or blue line. | single-region edit (arch interior) |
| 3 | F6 `K5-main.png` | 1 | A grey/silver hair streak above her ear (about x 700, y 235). Master has no grey hair. Visible at full size without zoom. | single-region edit (hair) |
| 4 | F6 `K5-main.png` | 5 | Through the arch: a corridor-like passage (doorway, framed picture, side table with a plant), not the hall. Very dark (max brightness 38 of 255), low visibility. | single-region edit (plain dark arch), low priority |
| 5 | F2 camera: `F2.png`, `IB23-2..8`, `F3.png` (9 files, one cause) | 6 | The set is a mirror of `KITCHEN-N` and of F1/F6. Left to right here: window, hanging plant, dish rack, tins shelf, with the stove under the window. Master and F1: tins shelf, dish rack, hanging plant, window, with the stove under the tins shelf. Across the cut F1 to F2 the window jumps from right of the stove to left of it. The ledger facts for this camera (pot on her right at frame left, window behind her) do hold. | redraw cut (whole camera), or a creator ruling to accept the mirror |
| 6 | F4 `F4.png` | 3 | Ladle held in a full grip: three fingers wrapped round the handle, index along it, the loop end sticking out behind the little finger. Ledger: hanging loosely between thumb and two fingers. This is the action the shot points at. | single-region edit (hand) |
| 7 | `IB23-4.png` | 3 | Ladle hand is about 15 to 20 px HIGHER than in IB23-5, so the lift goes up, dips back, then jumps. Ledger: lifts step by step. | single-region edit (hand back to the IB23-3 height) |
| 8 | `IB23-8.png` | 3 | Ladle and hand sit about 25 px HIGHER than in F3, so the ladle overshoots and drops back on the last change. | single-region edit (hand between IB23-7 and F3) |
| 9 | `IB23-7.png` | 2 | Order reversal on the face: IB23-6 has lowered lids and eyes about 10 px lower than IB23-5; IB23-7 goes back up with the eyes more open; IB23-8 lowers again. Down, up, down. Ledger: drains step by step, head tilts down. | single-region edit (IB23-7 eyes and tilt between 6 and 8) |
| 10 | Stills `IB23-2..8` (7 files, one cause) | 9, 10 | Each is a full redraw, not an edit on the F2 plate: the head drifts 7 to 15 px against F2 (measured dx 15, 11, 8, 7, 12, 14, 14), the background changes everywhere (mean 2 to 7 levels in window, shelf, tiles, stove), and five files are 1671 px wide, not 1672. This is the cause of rows 11 and 12. | switch method: make the in-betweens as single-region edits of F2 (head and plate locked), not new drawings |
| 11 | Render `K2-silent.mp4`, frames 6 to 36 (all seven in-between states) | 9 | Ghost double lines where the shifted head is blended into the unshifted body (band about y 520 to 600): doubled blouse neckline, doubled collarbone lines, doubled pallu edge on her left shoulder, a faint second sleeve edge, a doubled bun edge on the left. Frames 0 to 5 and 37 to 53 are clean. | fixed by row 10; then no head shift is needed |
| 12 | Render `K2-silent.mp4`, frames 6 to 36 | 10 | The plate is not identical under the changes. The auto mask covers 35% of the frame, including the tins shelf, the jars, the dish rack and stove bits, and has holes inside her body. At each swap (frames 6, 10, 14, 18, 22, 27, 32, 37) the amber jar knob doubles, the steel tins get soft double edges, the dish-rack plates and glasses change (3 to 9 levels mean change per swap there; 0 expected). Outside the mask the plate is identical. | fixed by row 10, plus a matte limited to her figure and the ladle (background only from F2) |

## Counts per question (failed items)

| Q | Fails |
|---|---|
| 1 | 1 (F6) |
| 2 | 1 (IB23-7) |
| 3 | 4 (F1, F4, IB23-4, IB23-8) |
| 4 | 0 (no door in the kitchen) |
| 5 | 2 (F1, F6) |
| 6 | 10 (9 files of the F2 camera, one cause; F1 arch against F6) |
| 7 | 0 |
| 8 | 0 |
| 9 | 8 (7 stills, one cause; the render) |
| 10 | 8 (7 stills, one cause; the render) |

Clean on all questions: F5 `F5.png`. F2 and F3 fail only on the shared Q6 mirror.
Passed and worth knowing: no jewellery, bindi and sindoor present, eyes dry, pallu on her left shoulder, one ladle only,
pot on the burner nearest her with plain white milk, warm tube light and deep blue window in every frame, feet on the
floor with the right toe order in F1, F5, F6.

## Sheets (flow only)

- `HOOK-seq-1.png`: flow reads F1 to F6 in order. Panels 2 and 3 show the set the right way round (tins shelf left,
  window right); the full-size F2 and F3 flipped the picture to move the pot, which is where row 5 comes from, and
  panel 1 (F1) was not changed to match, which is row 1.
- `EXT-2to3.png`: same nine steps as the stills; it already shows the hand dip (panel 4 to 5) and the eye reversal
  (panel 6 to 7) of rows 7 and 9.

## Facts that disagree (not counted, for the orchestrator)

- Stage sheet: she "looks screen LEFT in every kitchen shot". Ledger F2/F3: she faces the arch camera; she looks screen
  RIGHT there. Ledger used.
- Stage sheet: `KITCHEN-N` is the view from the arch (arch on the camera wall). F1, F6 and the ledger put the arch on
  the left wall beside the fridge. Ledger used. With that arch, a true arch camera sees the window wall straight behind
  her and the counter running along frame left, which is the geometry a redraw of row 5 should use.
- `KITCHEN-N` has a cool white tube light; the ledger asks for warm. Ledger used.

## Files opened at full size

Masters: `chars/mummy-face-D2.png`, `chars/expr-cells/1-delighted.png`, `chars/mummy-sheet-evening-d.png`,
`set/KITCHEN-N.png`.
Frames (`frames/A-hook-s1-s2/h5/`): `K1-call-e.png`, `F2.png`, `F3.png`, `F4.png`, `F5.png`, `K5-main.png`,
`ib23/IB23-2.png` to `ib23/IB23-8.png` (7), `HOOK-seq-1.png`, `EXT-2to3.png`.
Crops at 2x to 7x: F1 upper body, arch, feet; F2 and F3 face, hand, pot; F4 hand; F5 feet; F6 upper body, hair, lower
body, arch.
Render: all 54 frames of `video/cuts/hook-v3/out/K2-silent.mp4` extracted with ffmpeg; frame-to-frame change measured
for every pair; every swap frame (6, 10, 14, 18, 22, 27, 32, 37) viewed as an amplified difference; frames 3, 8, 12, 16,
20, 24, 29, 34, 38, 53 viewed as crops (neck, shelf, ladle, face); the nine composited states rebuilt from
`k2_face.py` (read-only, in scratch) and viewed, two at full size; `out/k2_mask.png` viewed.

Totals: 13 ledger files + 2 sheets + 1 render checked; 12 fail rows; 22 images opened at full size (4 masters, 13
frames, 2 sheets, mask, 2 composited states) plus 54 video frames stepped.
