# Check G1 (night verandah row): S1-03, 04, 05, 14, 15, 16, 22

Independent checker, read-only, 2026-11-13. Frames are 0-based, pixel positions are in the 1920x1080 render.

**Result: 4 cuts FAIL (S1-03, S1-04, S1-05, S1-16), 3 cuts PASS (S1-14, S1-15, S1-22). 13 separate defects, 15 failed rows.**

Lengths against the plan: all seven exact (96, 84, 60, 60, 60, 60, 48 frames), 1920x1080, 24 fps. Swap frames are
where the notes say. No frozen or repeated neighbours.

## Failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | S1-03 | 9 | Her body is not on one registered drawing. Head centre goes about x 1450 (K1), 1300 (a1, a2), 1350 (c), 1410 (K2), 1350 (d1), 1260 (d2), 1250 (K3, e1): she lurches left, right, left by 60 to 150 px at swaps f8, f20, f30, f42. Feet hold, the torso does not | Second fail on this cut by the maker's own note: switch method. Draw the whole move from ONE approved key in one image (or GIF approach), then register on the hip and feet |
| 2 | S1-03 | 1 | K1 figure is clearly smaller than the other nine. Saree print and pallu border are different in every drawing | Same redraw as 1: one base drawing, arms and plate only change |
| 3 | S1-03 | 6 | Plates change size and jump. Her plate grows about 15 to 20% and moves about 40 px right and down at f20 (hand-held drawing to fixed disc). His plate is about 170 px wide in K1, 200 in a1, 175 in c, 205 in K2, 230 from d2; it goes left at f8 (a1) then back right at f14 and f20 | Fix both plate sizes to the final disc size in every drawing; the set plate must land where the disc is |
| 4 | S1-03 | 10 | Her mat's lower-left corner is not the master's under her arms. d1 (f42 to 48): the corner is gone, blurred cement and a stray strip of mat left of her hand (about x 940 to 1010, y 640). d2, K3, e1, K4 (f49 to 95): the corner is inset and the lower edge sits in a different place | Matte the figure only (arms, plate, body); the mat between and under the arms must be the TOP-N master |
| 5 | S1-03 | 5 | f0 to f41: his plate reads as standing on the bare cement by the step (flat, tight contact shadow, one hand on the rim, arm stretched out). Stage sheet: never a plate on bare floor | Keep his plate lifted against her body or over her mat until the carry, with a soft far shadow, both hands or a clear under-rim grip |
| 6 | S1-04 | 10 | L0 (f48 to 51): the mat's front rope edge is erased under the lower hand's shadow. The rope stops in a clean cut at about x 1470 and floor texture runs to the curled end at about x 1860 | Shadow as a multiply layer over the master mat; matte the hands only |
| 7 | S1-04 | 7 | The lower hand vanishes at f60 (L1 to L2) while it lies well inside the frame on the mat corner (x 1700 to 1900). It also jumps 150 to 250 px in one swap at f48 and f52 | Give the lower hand an exit: one drawing sliding out to the right edge, or keep it out of L1 and L2 the same way |
| 8 | S1-05 | 2 | The cut opens with her already seated cross-legged on the door end of her mat, hands on her own mat. S1-03 and S1-04 left her kneeling on the bare cement at the front edge with her hands at his plate and lota. Ledger: "kneeling, then seated"; plan: "hands withdraw". The kneel is never shown and the hands leave the wrong place | Either stage S1-03 with her kneeling ON her mat at her seat (then S1-05 matches), or open S1-05 on the S1-03 K4 body and draw the sit back |
| 9 | S1-05 | 10 | w1 (f0 to 4): a straight vertical matte edge at about x 1195, y 500 to 650. The mat weave changes at it | Matte to the hand outline; master mat everywhere else |
| 10 | S1-05 | 7 | Same edge clips her fingertips flat on both hands (f0 to 4) | Same fix as 9: widen the matte past the fingertips |
| 11 | S1-05 | 1 | Saree drape and print change at every swap (f5, f10, f14): the pallu border runs down her right side in w1 and w2, along the left of the lap in w3 and the seated base; lap flowers move | Redraw w1 to w3 as arms-only edits; paste only the arm regions over the seated base |
| 12 | S1-05 | 3 | f0 to about f25: his plate's steam sprite veils the lota and its body reads grey steel, not brass | Mask the steam off the lota or drift it away from the wall side |
| 13 | S1-16 | 10 | w1 used backwards (f32 to 35): the same straight matte edge and changed mat weave | As 9 |
| 14 | S1-16 | 7 | Fingertips clipped flat by that edge (f32 to 35) | As 10 |
| 15 | S1-16 | 1 | Drape and print change at every swap (f24, 28, 32, 36, 44, 50); in g3 the pallu border crosses her lap the other way | g3 to g5 as arm and plate edits on the seated base; body pasted from the base |

(15 rows: items 9 and 10, and 13 and 14, are one defect each counted under two questions. 13 separate defects.)

## Counts per question (failed rows)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 3 | 1 | 1 | 0 | 1 | 1 | 3 | 0 | 1 | 4 |

## Passed
- **S1-14:** Amma matches the colour sheet, seated at the door end, head bowed, no tears. Door open, one thin steam thread
  per plate, no moths, lota brass on the wall side. Clean outline, no halo, no drift across 60 frames.
- **S1-15:** thin steam, cold food melts in through the ellipse with no visible edge (f18, 30, 43, 59), lota and mat unchanged.
- **S1-22:** cold plate, lota, post, gap, nobody. One flat picture.
- All cuts: no cloth or hair flutter, no parallax, lota brass and on the wall side of his plate, his seat empty, door
  never in frame wrongly. Outside the figure blob the plate is stable at every swap (difference maps).
- Food turn is consistent: S1-03 end, S1-04 start and end, S1-05, S1-15, S1-16 and S1-22 agree on his plate's layout.

## Seen, not counted (outside the 10 questions or not this group's images)
- SIDE-N (S1-14) draws his plate in the un-turned layout; TOP and P2 show it turned. A master mismatch, already in the notes.
- S1-03 K1 opens with her plate already on her mat (the ledger says in her hands first). Already in the notes.
- S1-16 ends with the plate at her knees, more than the plan's small lift. Already in the notes.

## Files opened
- Facts: `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`, `director/PRODUCTION-S1.md`, `prod/cuts/G1-NOTES.md`.
- Full size: `prod/masters/TOP-N.png`, `prod/masters/P2-N.png`, `prod/pilots/s1-06/SIDE-N.png`, `prod/look/AMMA-colour-sheet.png`.
- Renders: all 468 frames of the seven MP4s extracted to `/private/tmp/dt-check-g1/`. Every frame measured for its step
  to the next; every swap looked at through a difference map (S1-03, 04, 05, 16) and 1:1 or larger crops on both sides.
  Full frames viewed: S1-03 f4, 11, 17, 25, 36, 45, 52, 58, 65, 84; S1-04 f7, 19, 49, 61, 79; S1-05 f2, 7, 12, 39;
  S1-14 f0, 59; S1-15 f0, 59; S1-16 f9; S1-22 f0.
- **Not opened one by one:** the 31 source stills in `prod/cuts/G1/` and `prod/cuts/S1-xx/`. Each drawing was checked as
  it appears in the render (1080p), not as its source PNG. S1-22 and S1-14 were not difference-mapped (single holds,
  uniform step).

# Re-check (after fix round 1)

Independent checker, read-only, 2026-11-13. Items: the 15 failed rows above, all 10 questions on the re-rendered
S1-03, S1-04, S1-05, S1-16, and whether S1-03, S1-05, S1-16 share one base drawing.

**Result: all 15 rows FIXED. 3 NEW fails: S1-03 (and S1-05's first drawing) Q7, S1-04 Q7, S1-16 Q10.
S1-14, S1-15, S1-22 are unchanged files (compared frame against frame) and still pass.**

Lengths unchanged and right: 96, 84, 60, 60 frames. No repeated neighbours. Swap frames are where the notes say.

## The 15 rows

| # | Cut | Q | Now |
|---|---|---|---|
| 1, 2 | S1-03 | 9, 1 | FIXED. Body, head, saree and print do not move or change at any swap (difference maps: only arms and plates light up) |
| 3 | S1-03 | 6 | FIXED. Both plates one size in every drawing; each lands where it was last held |
| 4 | S1-03 | 10 | FIXED. Her mat is the master everywhere, corners and edges whole |
| 5 | S1-03 | 5 | FIXED. His plate is held at her knee over her mat with her hand on the rim, then carried in both hands |
| 6 | S1-04 | 10 | FIXED. The mat's rope edge runs whole under the hands and their shadow (f48 to f60) |
| 7 | S1-04 | 7 | FIXED for the lower hand: it slides out past the right edge by f60 |
| 8 | S1-05 | 2 | FIXED. S1-03 ends and S1-05 opens on the same kneeling figure on her mat; hands come back from his plate |
| 9, 10, 13, 14 | S1-05, S1-16 | 10, 7 | FIXED. No straight matte edge, fingertips whole |
| 11, 15 | S1-05, S1-16 | 1 | FIXED. Drape and print identical on every drawing |
| 12 | S1-05 | 3 | FIXED. Steam is short and upright; the lota reads brass throughout |

## One base drawing: yes
S1-03, S1-05 and S1-16 show the same kneeling figure in the same place on the door half of her mat: same head, bun,
pallu border, lap flowers and feet. Inside each cut the body is pixel-stable at every swap. Across the three cuts I
compared by eye at 1:1 (the cameras differ in zoom, so not measured pixel against pixel).

## New failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| R1 | S1-03, S1-05 | 7 | S1-03 f62 to f95 (e1, K4) and S1-05 f0 to f4 (w1): both arms are stretched to about one and a half times her body length, with no upper arm and a ragged dark sleeve stub where the lower arm leaves the body. The torso does not lean, so the arms do all the reach (the builder's open issue 1) | Second fail on S1-03: change method for the far reach only. One more base drawing leaning forward (same saree, in-place edit of the base) for e1, K4 and w1, arms drawn at normal length from it |
| R2 | S1-04 | 7 | The upper hand vanishes at f64 while it is still well inside the frame beside the lota (about x 1550 to 1920). Same defect as old row 7, now on the other hand | Slide the upper hand out to the right edge as one layer, as was done for the lower hand |
| R3 | S1-16 | 10 | f42 to f47 (g4): a hole in the maroon sleeve at her far shoulder, the mat shows through (about x 1400, y 330) | Fill the arms-only mask for g4 at the shoulder |

## Counts per question (this re-check)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 |

## All 10 questions on the four cuts, otherwise no fails
- Q1: Amma from above matches the colour sheet (grey parting, bun, maroon blouse, print, green bangles).
- Q2: kneeling at the door half of her mat in S1-03, S1-05, S1-16; hands enter from the right in S1-04.
- Q3: plates full and hot with steam (S1-03, 04, 05), cold with no steam (S1-16); lota brass, on the wall side of his plate.
- Q5: no plate on bare floor, his seat empty. Q6, Q10: mats, lota and floor are the master at every swap.
- No cloth or hair flutter, no parallax.

## Seen, not counted
- S1-03 f0 to f41: his plate, held at her knee, hangs a little past her mat's front edge over the cement.
- S1-03 f49 to f61: his plate passes over the edge of her own plate as it is carried.
- S1-04: hands stay nearly still while the food turns; the lower hand jumps about 100 px at f48 before it slides.
- S1-05, S1-16 show her kneeling on her heels; S1-14 (SIDE) shows her cross-legged. S1-16's lift is small.

## Files opened
- `prod/cuts/G1-NOTES.md` (Fix round 1).
- Renders: all 300 frames of the four re-rendered MP4s extracted to `/private/tmp/dt-check-g1r/`, every frame measured
  for its step to the next and compared with the first check's frames. Difference maps across every swap of S1-03,
  S1-05, S1-16 and six swaps of S1-04. Crops at 1:1 or larger of all ten S1-03 drawings, all S1-05 and S1-16
  drawings, S1-04 f8 to f80 (12 frames) and f60 to f65.
- **Not opened:** the 44 new source stills and masks in `prod/cuts/G1/r2/`; checked as they appear in the renders.

# Re-check 2 (after fix round 2)

Independent checker, read-only, 2026-11-13. Items: R1, R2, R3 from the re-check above, and all 10 questions on the
re-rendered S1-03, S1-04, S1-05, S1-16.

**Result: R2 and R3 FIXED. R1 fixed for arm length, but the new lean drawing brings 2 NEW fails (Q7, Q10) on the same
frames. S1-04 and S1-16 PASS. S1-03 and S1-05 FAIL. RED for Sourabh: this is the third round on the far reach.**

Lengths unchanged and right: 96, 84, 60, 60 frames. No repeated neighbours. Changes against the last render are
where the notes say (S1-03 whole cut, S1-04 f58 to f63, S1-05 f0 to f13, S1-16 f24 to f59).

| # | Cut | Q | Now |
|---|---|---|---|
| R1 | S1-03, S1-05 | 7 | Arm length FIXED: on e1, K4 (S1-03 f62 to f95) and w1 (S1-05 f0 to f4) she leans from the hips and both arms are a normal length |
| R2 | S1-04 | 7 | FIXED. The upper hand slides out past the right edge over f58 to f64; nothing vanishes inside the frame. Plate alone from f66 |
| R3 | S1-16 | 10 | FIXED. g4 (f42 to f47) sleeve is whole at 3.4x, no mat showing through |

## New failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| R4 | S1-03, S1-05 | 7 | S1-03 f62 to f95 and S1-05 f0 to f4: three maroon sleeves. The lean body still has its own right sleeve drawn at her hip (a maroon oval), and the new lower arm comes out from under her chest with a second cuff beside it. She reads as having an extra upper arm | See below |
| R5 | S1-03, S1-05 | 10 | S1-03 f69 to f95 (K4): the lower arm's cuff has hard stair-step cut edges (about x 1185 to 1250, y 580 to 650). S1-05 f0 to f4 (w1): a grey-brown smear on the mat beside the lower cuff (about x 1150 to 1260, y 580 to 620) | See below |

Fix for R4 and R5 together (method change, not another patch): draw e1, K4 and w1 each as ONE whole figure in one
image from the lean base (arms included, in place on the master) and cut the whole figure with one mask, so there is
no join between a body and separately drawn arms. Only three drawings need it.

## Counts per question (this re-check)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |

## All 10 questions on the four cuts, otherwise no fails
- S1-03 f0 to f61, S1-05 f5 to f59, S1-16: the upright base is unchanged at every swap; plates one size; mats, lota
  and floor are the master. S1-04: both hands leave by sliding out; rope edge whole.
- Props, positions, steam and the never-list as in the last re-check. No flutter, no parallax.

## Seen, not counted
- The lean body is a second drawing: the pallu border and flowers sit differently on it than on the upright base, and
  the whole body changes in one frame (S1-03 f62, S1-05 f5) with her head moving about 70 px. Knees and feet hold.
  It reads as a pose change, with no in-between.
- Earlier "seen, not counted" items are unchanged.

## Files opened
- `prod/cuts/G1-NOTES.md` (Fix round 2).
- Renders: all 300 frames of the four MP4s extracted to `/private/tmp/dt-check-g1r2/`, every frame measured for its
  step to the next and compared with the last render. Crops: S1-03 f58 to f84 (six frames) and sleeves at 2x; S1-05
  f2 to f30 (six frames) and w1 at 2x; S1-04 f52 to f66 (nine frames); S1-16 all six drawings at 1:1, g4 at 3.4x;
  S1-03 overview of nine frames at 0.4x.
- **Not opened:** the 11 new source stills in `prod/cuts/G1/r3/`; checked as they appear in the renders. S1-03 f0 to
  f61 was seen at 0.4x only this round (same drawings as last round, checked then at 1:1).

# Re-check 3 (after fix round 3)

Independent checker, read-only, 2026-11-13. Items: R4 and R5 from re-check 2, and all 10 questions on the
re-rendered S1-03 and S1-05.

**Result: R4 and R5 FIXED. 1 NEW small fail (Q10) on the same three lean drawings: her lower foot is half cut away
by the figure mask. S1-03 and S1-05 do not pass yet. S1-04, S1-14, S1-15, S1-16, S1-22 pass.**

Lengths unchanged and right: 96 and 60 frames. No repeated neighbours. Only the lean frames changed against the last
render (S1-03 f62 to f95, S1-05 f0 to f4), compared frame against frame.

| # | Cut | Q | Now |
|---|---|---|---|
| R4 | S1-03, S1-05 | 7 | FIXED. Two arms and two sleeves on e1, K4 and w1; each is one whole drawing, no extra sleeve at her hip |
| R5 | S1-03, S1-05 | 10 | FIXED. Sleeve and cuff edges are clean ink lines at 1:1; no stair-step, no smear on the mat |

## New failed item

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| R6 | S1-03, S1-05 | 10 | S1-03 f62 to f95 and S1-05 f0 to f4: her LOWER foot (the one nearer the front edge, about x 1675 to 1730, y 490 to 545 in S1-03) is half transparent. The mat weave shows through it and its heel and toes are cut off in a blocky shape. The upper foot is whole. On the upright frames just before and after (S1-03 f61, S1-05 f5) both feet are whole, so the foot fades at the swap | Mask only, no new drawing: fill the three whole-figure masks (`fig-K4`, e1, w1) over the lower foot, or take both feet from the drawing's own outline |

## Counts per question (this re-check)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

## All 10 questions on the two cuts, otherwise no fails
- Right person; kneeling on the door half of her mat, leaning on the reach; both plates one size, full, hot, with
  steam; lota brass on the wall side; his seat empty; no plate on bare floor.
- Arms a normal length, hands on the rim (e1, K4) and just let go (w1). The three lean drawings share one body
  (the K4 to e1 swap changes forearms and plate only).
- Mats, lota and floor are the master outside the figure. No flutter, no parallax.

## Seen, not counted
- The body changes from the upright to the lean drawing in one frame (S1-03 f62, S1-05 f5) with no in-between; the
  saree border sits differently on the lean drawing. In the builder's notes, by design.
- Earlier "seen, not counted" items are unchanged.

## Files opened
- `prod/cuts/G1-NOTES.md` (Fix round 3).
- Renders: all 156 frames of the two MP4s extracted to `/private/tmp/dt-check-g1r3/`, every frame measured for its
  step to the next and compared with the last render. Crops: S1-03 f58, 61, 62, 65, 69, 84 and sleeves at 1.1x, feet
  f61, 65, 84 at 3.6x; S1-05 f2, 4, 5, 7, 12, 30, body f2 and f5 at 1:1, feet at 3.4x; difference maps at S1-03
  f55, f62, f69.
- **Not opened:** the 5 new source stills and masks in `prod/cuts/G1/r4/`; checked as they appear in the renders.
  S1-03 f0 to f61 and S1-05 f5 to f59 are identical to the last render and were not re-viewed.

# Re-check 4 (after fix round 4)

Independent checker, read-only, 2026-11-13. Items: R6 from re-check 3, and all 10 questions on the re-rendered
S1-03 and S1-05.

**Result: R6 FIXED. 0 failed items. S1-03 and S1-05 PASS. With this, all seven G1 cuts pass.**

Lengths unchanged and right: 96 and 60 frames. No repeated neighbours. Swap frames as before.

| # | Cut | Q | Now |
|---|---|---|---|
| R6 | S1-03, S1-05 | 10 | FIXED. Both feet are whole and opaque on every lean frame (S1-03 f62, f65, f69, f84, f95 and S1-05 f0, f2, f4 at about 3.5x). They are the same feet as on the upright frames either side (S1-03 f61, S1-05 f5), so nothing changes at the foot when the body swaps |

## All 10 questions on the two cuts: no fails
- Right person; kneeling on the door half of her mat, leaning on the far reach; two arms, two sleeves, normal length;
  hands on the plate rim, then just let go.
- Both plates one size, full and hot with steam; lota brass on the wall side of his plate; his seat empty; no plate
  on bare floor.
- Mats, lota and floor are the master outside the figure; figure edges are clean. No flutter, no parallax.

## Seen, not counted (unchanged)
- The body changes from the upright to the lean drawing in one frame (S1-03 f62, S1-05 f5) with no in-between; the
  saree border sits differently on the lean drawing.
- S1-03 f0 to f41: his plate, held at her knee, hangs a little past her mat's front edge.
- S1-05 and S1-16 show her on her heels, S1-14 cross-legged.

## Files opened
- `prod/cuts/G1-NOTES.md` (Fix round 4).
- Renders: all 156 frames of the two MP4s extracted to `/private/tmp/dt-check-g1r4/`, every frame measured for its
  step to the next and compared with the last render. Crops: feet at about 3.5x on S1-03 f61, 62, 65, 69, 84, 95 and
  S1-05 f0, 2, 4, 5; the whole figure on S1-03 f62, f84 and S1-05 f2, f5 at about 0.7x.
- **Not re-viewed at 1:1 this round:** arms and sleeves on the lean frames (checked at 1:1 in re-check 3; seen whole
  at 0.7x now). S1-03 f0 to f60 is identical to the last render.
