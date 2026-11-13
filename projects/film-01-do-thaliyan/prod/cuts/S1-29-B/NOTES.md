# S1-29-B (arm B: ONE-IMAGE key-frame sequence). A/B test against `prod/cuts/S1-29/`

Output: `render/cuts/S1-29-B.mp4` (1920x1080, 24 fps, 84 f). Project `video/s1-prod/s1-29-B/`.
Build order: `b1.py` (key frame + sheet template), `mkjob.py` + `jobs-1-sheet.json` (the one image), `b2.py` (cut and
register the cells), `rb.py` (rembg mattes of cells 6 to 10), `b3.py` (poses and leaf layers), `build.py --render`,
`look.py`. Working files in `/tmp/s1lib/s29b/`; layer files in `assets/`. No independent checker was run (brief: no
agents); the eye check below is the builder's own.

## Cost
| | Arm B | Arm A (its NOTES) |
|---|---|---|
| Codex images | **1** (budget 3 + 1) | 4 |
| Codex quota | 11% before, 11% after | 10% to 11% |
| Start to first render | 17:27:21 to 17:42:07 = **15 min** | not recorded |
| Start to final render | 17:48:21 = **21 min** (5 renders; 4 were my own compositing bugs, none needed a new image) | |

## The one image
`sheet-raw.png`, 3:2 (1536x1024), 5x2 cells of the doorway at 0.98x master, every cell PRE-FILLED with the key frame
(plate + warm open room + arm A's base figure moved 32 plate px down so the toes are on the sill). Refs: template,
closed door cell, the key bigger, `AMMA-colour-sheet.png`. Cells: 1 to 6 leaf at 90, 72, 50, 40, 31, 11 % of the
opening (asked 90, 72, 54, 38, 25, 9) with her fingers on the free edge in 2 to 5; 7 step begins (picture-left foot
forward); 8 weight forward (picture-right heel up); 9 head tipped about 6 deg; 10 about 12 deg.

Key: arm A's base (`prod/cuts/S1-29/assets/amma-base.png`) was used ONLY as the pre-fill. It is NOT in the film:
the model redrew her in every cell (a little slimmer, smaller head, other flower places), so the film's one figure
is the sheet's own (cell 6). Height 455 master px = 0.93 of the opening (card: about 437, 0.92).

## What the sheet did and did not hold (the honest A/B finding)
- Door frame: every cell registered at scale 0.998 to 0.999, shift under 1 px (cell 10: 3 px). Pre-fill works.
- Person, size, place: the same in all cells to 2 to 7 px. Good enough to register each cell on cell 6 by a
  whole-cell scale + shift on the torso (0.995 to 1.000, residual torso difference 8 to 12 levels).
- Saree print: the SAME design in every cell, but NOT pixel-identical: flowers sit 1 to 4 px apart between cells and
  the hem border is drawn afresh. So "one image keeps the print" is true to the eye on a contact sheet and false on a
  frame step. Used whole, the cells would repeat arm A's fail 1.
- So the comp is a hybrid: ONE figure file (cell 6) held from f15 to f83, and from the other cells only the part that
  changes: below the knees for the two step drawings, above the neck for the head, the leaf (plus fingers) as a layer
  OVER her. The print above the knees is one file, pixel for pixel, for the whole cut.
- Cell 10 (12 deg) came with the lids dropped and the eyes down (arm A's fail 5 again). Not used. The second head
  drawing (f80) is the 6 deg head turned 4.5 deg more as a whole about the neck, so the eyes are the 6 deg eyes.

## Arm A's 6 fails
| # | Arm A fail | Arm B |
|---|---|---|
| 1 | five saree prints f19 to f31 | One figure file under a leaf layer: the print cannot change. Gate print row f22 to f30: 0.0 to 0.1 px, r 0.98 to 1.00 |
| 2 | she slides to the middle | She stands in the middle from the start and never travels; the leaf uncovers her |
| 3 | feet above the sill on black | Toes on the sill's top edge, warm room with a lifted floor band, contact shadow layer |
| 4 | step = lowered cut-out | Two real drawings: f56 picture-left foot forward with the hem over it, f60 weight on it and the other heel up (plus 4 px dip), f64 both feet at the edge, 3% bigger, f68 settled |
| 5 | eyes down at 12 deg | Eyes of the 6 deg drawing on both head frames (see above) |
| 6 | brown halo at the hair | Sheet room and our room are the same brown; nothing at 3x (`chk/hair-3x.jpg`) |

## cutcheck (final render), rows
```
PASS format               1920x1080, 24 fps, 84 frames decoded (header says 84)
PASS length               84 frames = 3.500 s, plan 84
PASS black                black frames: none
PASS flash                one-frame luma spikes: none (largest luma step in the cut 1.0)
PASS duplicate            step ratio min 0.98 at f1 (picture moves)
PASS dropped              step ratio max 1.01 at f60
PASS planned swaps        planned 15, 17, 20, 22, 24, 27, 30, 56, 60, 64, 74, 80; seen in the whole picture (400 px up) 15, 17, 20, 22, 24, 27, 30, 56, 60, 64, 68, 74, 80; figure swaps, changed px near the figure / floor for its size: f15 4209/161; f56 559/172
PASS matte                amma:base holes 0 straight 28 cut 0; amma:sA holes 0 straight 31 cut 0; amma:sB holes 0 straight 28 cut 0; amma:t1 holes 0 straight 28 cut 0; amma:t2 holes 0 straight 28 cut 0
PASS registration         shift of the held line art at swaps beyond the camera move, px at 960 wide, and confidence (limit 1.0 px at r 0.30 up): f56 0.0 px r0.93; f60 0.5 px r0.96; f64 0.4 px r0.65; f74 0.1 px r0.80; f80 0.2 px r0.82
PASS one base             swaps where the two drawings share no line art (r under 0.30), so the new one is not an edit of the base: none
PASS centroid             gross backstop, judged where r is under 0.30: figure centroid jump / figure diagonal (limit 0.12): f56 0.005; f60 0.007; f64 0.005; f74 0.006; f80 0.002
PASS scale                gross backstop, judged where r is under 0.30: figure area ratio (limit 1.35): f56 1.01; f60 1.01; f64 1.04; f74 1.01; f80 1.00
PASS tone step            median colour step of the held figure at swaps (limit 4.0): f56 0.0; f60 0.0; f64 0.0; f74 0.0; f80 0.0
PASS held slide           a figure layer carried as a whole by over 1.5 px (at 960 wide) in one frame with its drawing held; a step is a part edit, not a slide: none
FAIL print                every swap of any layer with the character on screen before and after: shift and confidence of its held line art (limit 1.0 px, r 0.30 up): f17 apart; f20 apart; f22 0.0 px r0.98; f24 0.0 px r0.98; f27 0.0 px r0.99; f30 0.1 px r1.00; 
PASS plate outside mattes px unlike the plate away from every layer, kit zone, travelling multiply layers measured under (limit 150): f0 0; f15 0; f42 0; f56 0; f60 0; f64 0; f74 0; f80 0; f83 0
S1-29-B.mp4: FAIL
```
Gate says FAIL on one row, **print, f17 and f20 "apart"**. The picture disagrees and the picture wins: `amma` is one
held file (`amma-base.png`) from f15 to f55. At f15 she is fully behind the leaf, at f17 only a sliver shows, at f20
half of her: the gate finds too little shared visible area before and after the swap (under 200 px) and calls that a
new print. It is occlusion by the leaf layer, not a redraw. From f22 on, where she is visible on both sides, the same
row reads 0.0 to 0.1 px. Gate fix wanted: treat "hidden by a layer above" as not on screen.
Earlier in the session the gate also PASSED a render in which the whole leaf was missing (my bug: only the fingers
floated in the doorway). The gate does not know a planned rigid layer came out empty. Caught on the 1:1 crop.

## Eye check (`chk/door.jpg`, `chk/step.jpg`, `chk/head.jpg` at 1:1, zooms `*-2x/3x.jpg`, `chk/strip.jpg`)
1 pass (one figure; hem and feet redrawn on f56 to f63 only). 2 see deviations. 3 pass (plate, lota, mats are the
plate). 4 hinge picture-right, swings inward, free edge shorter, never over the verandah; see deviations for "covers
her". 5 pass (no hand on the frame, no tears, no flutter, nothing new on the floor; eyes not lowered). 6 pass. 7 step
is a step; fingers see below. 8 pass. 9 pass (head swaps on locked shoulders). 10 pass (gate: 0 px outside mattes).

## Deviations from the card and open points (for the checker and Sourabh)
1. **The leaf covers her** f15 to f24 (card item 4: "never covers her"; item 3: "appears in the gap at the
   picture-left edge"). Chosen on purpose: it is the check's own fix for fails 1 and 2 ("hide her body behind the
   leaf", "drawn already at the middle"), and it is what a door opened from inside does. If the card line stands, arm
   B needs her drawn at the left edge and a real walk to the middle: more whole-figure drawings, the print problem back.
2. Fingers: f17 they hold the edge about 45 master px left of where her hidden body is (a long reach, unseen); f20 to
   f24 the hand sits at her waist on the edge and reads right. f15 (90%) has no fingers. f27 the hand is already down.
3. Under the leaf we show the room floor, not her feet (she is behind the leaf). The sheet had drawn her feet under
   the door in cell 2; removed in code.
4. Leaf spacing is the model's (90, 72, 50, 40, 31, 11), timed f15, 17, 20, 22, 24, 27, open f30 to even the speed.
   6 states; open is 1 frame earlier than the card (f30, not f31).
5. Step is 6 master px down (card: about 10), 3% bigger: sized so the leading foot of the f56 drawing stays planted.
6. Second head drawing is a whole-head turn of the first, not a drawing. If a true 12 deg drawing with level eyes is
   wanted: one more image, head and shoulders at 4x (budget has 2 left).
7. Sharpness: the figure is drawn at 0.98x master (arm A's base: 1.4x). On screen (0.61 of plate px) it holds, but it
   is the softer figure of the two arms. A 2-image variant (door sheet + figure sheet at 2x) would fix that.
8. The key's head was large (about 1/5 of her height); the sheet's own figure is nearer the model sheet. Not a fail.

## Easier or harder than arm A
- Easier: 1 image instead of 4; no lost image; frame registration free (pre-fill); the step and the head tip came as
  real drawings in the same call; the leaf as a layer over ONE figure removed the print and slide fails by design.
- Harder: nothing in the sheet is pixel-identical, so every cell needs a second, local fit on the torso and a seam
  (knees, neck) placed between flower rows; the leaf has to be found per cell (colour test + measured edges; my
  detector needed 3 tries); low per-cell resolution; the model still drops the eyes at 12 deg.
- Rule that falls out: **one sheet for the drawings, one cell as the base, parts only from the rest.** Neither "use
  the cells whole" (arm B as briefed) nor "one image per pose" (arm A) holds the print.
- The shared library changed under me mid-run (`decontaminate` now returns two values). Its matte cut-back also made
  346 px of pinholes on this figure; I left it out (no halo here) and filled rembg pinholes under 200 px.

# Round 1 (fixer, 2026-11-13)

Output: `render/cuts/S1-29-B.mp4` (replaced). Build order: `r1a.py` (two templates from the one key), `mkjob_r1.py` +
`jobs-r1-sheets.json` (the images), `r1b.py` (cut, register, figure mattes), `r1c.py` (poses, leaf layers),
`build_r1.py --render`, `look_r1.py`. Working files `/tmp/s1lib/s29b/r1/`. No independent checker was run (brief: no
agents); the eye check is the builder's own.

## Cost
| | |
|---|---|
| Codex images | **2** (budget 1 + the 1 extra allowed). Extra image = the door sheet: 4 figure cells is all that fits at 1.5x, and the leaf states had to be drawn somewhere. Both ran at once, 81 s |
| Codex quota | 11% before, 11% after |
| Time | 18:14:09 start, 18:24:11 render + gate, 18:26 notes = **12 min**. One render, no rework |

## The two images (both from the same key frame, `refF-key.png`)
- `sheetF-raw.png`, 9:16, 2x2 cells of the doorway at **1.5x master**: 1 the key (arms down, squint), 2 step begins,
  3 weight forward, 4 head tipped. Cells pre-filled with the key frame (empty set + her).
- `sheetD-raw.png`, 1:1, 3x2 cells at 1.2x master, pre-filled with the EMPTY set, nobody in it: the leaf at 99, 84,
  63, 52, 31, 14 % of the opening (asked 90, 72, 56, 42, 24, 9), four fingers drawn on the free edge in cells 2 to 4.
- **Deviation from the brief:** it says pre-fill with the empty set. The door sheet does. The figure sheet is
  pre-filled with the key (her in every cell), because the part edits (hem and feet, head) only join if all four
  figures are the same drawing in the same place. It held: cells 2 to 4 sit on cell 1 at scale 1.000, under 1 px.

## Fixes
| Brief item | What was done | Result |
|---|---|---|
| 1 Sharpness | Figure drawn at 1.5x master, 443 master px tall, feet at master y 684 | Flowers are flowers, border motifs clear. Edge measure (Laplacian variance, f45): face A 3536, B 3939; print A 4976, B 6354. `chk/r1-sharp-A-vs-B-2x.jpg` (A left, B right) |
| 2 B1 two hands, flat forearm | No figure in the leaf cells and no arm part at all. Fingers on the edge f17 to f25 while the leaf hides her picture-right arm; at f26 the leaf is past the arm and it hangs at her side | One hand per side on every frame, no board. No forearm is seen during the hold (it is behind the leaf), so there is no drawn arm drop: the hand goes from the edge to her side in one swap |
| 3 B2 patch box | No hand patch. The fingers are part of the leaf drawing, cut by the difference from the empty set | No box at 3x (`chk/r1-hand-3x.jpg`) |
| 4 Keep | She never travels, door opened by her hand, step from two drawings (forward foot 10 master px lower, hem swings), head tip with level eyes. Leaf states f15, 17, 21, 23, 26, 29, **open at f31** | Kept |

Head: the sheet's drawn tip is the END state (f80). f74 is that same head turned 4 degrees back as a whole.

## cutcheck (`cutcheck-r1.txt`)
All rows PASS except **print: f17 and f21 "apart"**. Same disagreement as the first build and the picture wins: `amma`
is one held file from f15 to f55, at f17 she is fully behind the leaf and at f21 half of her is. The gate reads
occlusion as a new print. From f23 on the row reads 0.0 to 0.1 px. Not changed to suit the gate.

## Eye check (1:1 `chk/r1-door-a.jpg`, `r1-door-b.jpg`, `r1-step.jpg`, `r1-head.jpg`, `r1-hand.jpg`; 3x `r1-hand-3x.jpg`, `r1-doorbottom-3x.jpg`; `r1-strip.jpg`)
1 pass. 2 pass. 3 pass. 4 hinge picture-right, swings inward, free edge shorter, never over the verandah. 5 pass (no
hand on the frame, eyes not dropped). 6 pass. 7 pass with the open point below. 8 pass. 9 pass. 10 pass.

## Open points
1. **Gap under the leaf, f21 to f25.** The sheet drew the leaf's bottom rising toward the free edge (58 to 72 plate
   px above the sill). Under it we show the room floor, so her foot is cut by a straight vertical line below the
   leaf's bottom corner: half a foot at f21. Same construction the A/B check accepted, but the gap is no smaller.
   Clear at 3x, small at 1:1. A fix needs the leaf redrawn down to the floor (one image).
2. f17: the fist is on the edge with nobody seen (she is fully hidden). Reads as a hand opening the door.
3. f73 to f74 is the bigger of the two head changes (base head to the drawn head).
4. Old round-0 layer files in `assets/` were overwritten; `sheet-raw.png` and `b*.py` are no longer used.

# Round 2 (fixer, 2026-11-13, last round)

Output: `render/cuts/S1-29-B.mp4` (replaced). Build order: `r2.py` (reads the round-1 working files, writes
`/tmp/s1lib/s29b/r2/`), `build_r2.py --render`, `look_r2.py r2`. Code only. No checker agent was run (brief).

## Cost
| | |
|---|---|
| Codex images | **0** |
| Time | about 18:30 start, 18:38 render, gate and notes = **about 8 min**. One render. Three tries at the foot cut-out before it was clean (hem found by colour failed twice; cutting the foot by its skin colour worked) |

## Fixes
| Row | What was done | Result (1:1 `chk/r2-leafbottom.jpg` f21 to f25, `chk/r2-step.jpg` f56, 59, 60, 63, 64) |
|---|---|---|
| R1 foot cut under the leaf | In every leaf state (L1 to L6) the lowest 260 px of wood is stretched straight down, column by column (planks are vertical), to a flat bottom on the sill at plate y 1370, 2 px below her toes (1368). Stretch 1.04 to 1.44. The floor strip that used to be pasted under the leaf is gone | No gap under the leaf. At f21, f22 her foot now ends at the leaf's own free edge (wood in front of it), at f23 to f25 the one foot left of the leaf is whole and the other is behind wood. Nothing of her ends at an invisible line |
| R2 leading foot not planted | The leading foot of drawing sA is cut out below the hem (by skin colour) and put back behind the hem in BOTH step drawings, toes exactly where the picture-left foot of the standing drawing is at f64 (20 px toward picture right, 3 px up at f56, 8 px up at f60, plate px), toe width set to the f64 foot plus 4%. Same foot drawing, same plate place f56 to f63; the layer's own scale and slide are undone for it | Toes stay on one spot on the sill f56 to f64 while hem, body and the back foot move. No landing past the sill, no pull back. At f64 the foot drawing changes to the standing foot in the same place |

## cutcheck (`cutcheck-r2.txt`)
Same as round 1: all rows PASS except **print: f17 and f21 "apart"** (she is behind the leaf; the gate reads the
cover as a new print). Registration at the step: f56 0.0, f60 0.7, f64 0.6 px.

## Open points
1. The leaf bottom is now flat on the sill in all six states, 15 plate px (9 screen px) lower than the closed door of
   the plate at f14, and it no longer rises as the door swings in. True perspective would lift the free end; that is
   what opened the gap. Only f21 to f25 and f56 to f64 were looked at this round (brief), so f15 to f20 and f26 to
   f30 with the new leaf bottom were checked on the layer sheet only (`/tmp/s1lib/s29b/r2/chk-leaf.png`), not on the render.
2. The wood grain in the stretched strip is a little softer near the bottom at f21, f22.
3. The leading foot is the sA drawing: longer than the f64 foot (it points at us), so f63 to f64 is still a change of
   foot drawing, in place.
4. In sA the moved foot stands 20 px nearer the back foot than drawn; the two do not touch.

# Round 3 (Sourabh note, 2026-11-13)

Sourabh watched the round 2 render and rejected the door opening: the fist on the leaf's free edge (f17 to f25) does
not connect to her body, reads as a separate hand coming out, then she is suddenly there. Fix asked: stage it as wave 1
S1-01 (door swings in, no hand of hers on it, she is uncovered standing still, both arms down). Plus N1 of
`prod/cuts/check-S1-29-B-r2.md` (notch in the leaf's bottom edge).

Output: `render/cuts/S1-29-B.mp4` (replaced). Build order: `r3.py` (reads the round 1 door cells, writes
`/tmp/s1lib/s29b/r3/`), `build_r3.py --render` (poses from r2 unchanged, leaf states from r3), `look_r3.py`.
Code only, **0 images**. One render. No checker agent was run (brief); the eye check is the builder's own.

## Fixes
| Item | What was done | Result |
|---|---|---|
| No hand on the door | In leaf states L2, L3, L4 (f17 to f25) the four fingers are painted out: the strip of the leaf around them (wood, its free edge and its alpha, 130 px wide, D rows 566 to 670) is replaced by the same strip from about 105 px lower (planks are vertical), feathered 4 px at the top (the ring hangs 10 px above) and 8 px at the bottom. Nothing is drawn left of the free edge at those rows | The leaf is wood only on all six states. No finger, no skin at the edge at 3x (`chk/r3-edge-3x.jpg`). Ring and crossbar untouched |
| Arms down on every frame she shows | Nothing to change in the figure: `amma` is the arms-down base drawing (figure sheet cell 1) from f15 to f55, and the leaf layer no longer carries any part of her | f21, f22: her picture-left arm hangs at her side, the rest is behind wood. f23 to f25: same, more of her. f26 on: both arms down, both hands at her sides. No raised arm, no hand at the leaf edge on any frame |
| N1 notch in the leaf bottom | The wood's own bottom edge is found by colour (grey wood, not the brown shadow under it; round 2 had taken the shadow as wood on part of the leaf, which made the dark band and the step) and fitted as ONE straight line per state. Every column is stretched from 5 px above that line to the same flat bottom (D y 1010, plate y 1370), and the last 3 rows are darkened as the leaf's bottom edge line. A stray dark blob left of the free edge at the floor in L1 is cut | One straight bottom edge on the sill on f15 to f30, no step, no dark band (`chk/r3-bottom-3x.jpg`) |

Timing unchanged: leaf states f15, 17, 21, 23, 26, 29, open f31. She does not move until the step at f56.

## cutcheck (`cutcheck-r3.txt`)
Same as rounds 1 and 2: all rows PASS except **print: f17 and f21 "apart"** (she is behind the leaf; the gate reads
the cover as a new print; from f23 on the row reads 0.0 to 0.1 px). Step and head rows unchanged.

## Eye check, 1:1 on every frame f14 to f32 (`chk/r3-door-a.jpg` to `r3-door-e.jpg`), 3x `r3-bottom-3x.jpg`, `r3-edge-3x.jpg`
- f15 to f20: door only, swinging in, dark room in the gap, nobody and no hand.
- f21, f22: a sliver of her at the leaf's free edge: hair, sleeve, picture-left arm hanging down, saree, toes.
- f23 to f25: half of her, face clear, arm down. f26 to f28: all of her, both arms down. f29, f30: leaf nearly
  edge-on at the hinge. f31: open.
- Leaf bottom: straight, on the sill, the pale sill strip in view under it, on all states.

## Open points
1. She is first seen at f21 as a sliver and is whole by f26 (5 frames, about 0.2 s). She does not pop in: the leaf
   uncovers her. If the reveal still feels quick, the fix is timing only (hold L3 and L4 a frame or two longer), no drawing.
2. f21, f22: her toes show left of the leaf's bottom corner while the foot is behind wood (as in round 2, accepted there).
3. The repainted wood strip in L2 to L4 has a faint grain join at its top edge at 2x on the layer; not seen at 1:1 or 3x on the render.
4. The leaf bottom stays flat on the sill in all states (round 2 open point 1 stands): no perspective lift of the free end.

# Round 4 (door opening, Sourabh's approved staging, 2026-11-13)

Round 3 render kept as `render/cuts/S1-29-B-r3.mp4`. Output `render/cuts/S1-29-B.mp4` (replaced). Build order: `r4a.py`
(3-cell template), `jobs-r4-door.json` (image 1), `r4b.py` + `jobs-r4-inbetween.json` (image 2), `r4c.py` (cut,
2x, register, tone), `r4d.py` (arm patches), `build_r4.py --render`, `look_r4.py`. Working files `/tmp/s1lib/s29b/r4/`.
No checker agent was run (brief); the eye check is the builder's own.

## Cost
| | |
|---|---|
| Codex images | **2** (budget 2). Quota 11.0% before and after |
| Time | 19:07:49 start, 19:19:30 render + gate, 19:21 notes = **about 13 min**. One render |

## Method
- Every cell was PRE-FILLED with the film's own composite: empty open room + contact shadow + her approved base
  figure (`amma-base.png`, arms down) + the existing leaf state OVER her. So the leaf and her body were already right;
  the model only had to draw ONE arm, her picture-LEFT arm (her own RIGHT arm), gripping the brass ring on the free edge.
- Image 1 (`sheetR4-raw.png`, 16:9, 3 cells at 1.61x master): c1 leaf L4 (crack, face and picture-left shoulder in
  the gap, forearm across her waist to the ring), c2 leaf L5 (wider, arm across her front, elbow bent, pulling),
  c3 leaf L6 (let go, arm on its way down, hand away from the thigh). All three clean, one arm per side.
- Image 2 (`sheetR4b-raw.png`, 3:2, 2 cells at 1.79x): A leaf L3 (earlier crack, arm along the edge to the ring),
  C leaf L6 (still gripping, arm straight across). The model kept her OLD hanging arm in both as well (a third
  hand). A fixed in code: that area takes c1's pixels (saree there). C could not be fixed cleanly (the old upper arm
  stays too); after two tries it was DROPPED, not patched a third time.
- Comp: cells register on the door frame at scale 1.000 to 1.0005, under 1 px. The leaf in the cells matched the
  existing leaf states (diff near zero), so the leaf layer stays our file. A new `arm` layer OVER the leaf carries
  only the changed area of each cell (strong colour difference from the pre-fill: new arm and hand, old hanging arm
  gone; grown 12 px, feathered 5). Her body, face and print stay the one held `amma-base.png`.

## Timing
| f | leaf | her |
|---|---|---|
| 0 to 14 | shut | (unchanged) |
| 15, 16 | L1 (latch gives, a thin dark crack) | behind the leaf |
| 17 to 19 | L3 | arm A: shoulder, arm along the edge, hand on the ring |
| 20 to 22 | L4 | c1: face and shoulder in the gap, hand on the ring |
| 23 to 26 | L5 | c2: pulling, arm across her front, hand on the ring, other hand at her side |
| 27 to 29 | L6 | c3: let go, arm coming down |
| 30 | L6 | base, arms down |
| 31 on | open | unchanged from round 3 (checked: f31 to f83 differ from `-r3` only by encode noise, as f0 to f14) |

## cutcheck (`cutcheck-r4.txt`)
All rows PASS except **print: f17 "apart"**, the same occlusion false fail as rounds 1 to 3 (at f15, f16 she is
fully behind L1; the gate reads her first sight as a new print). f20 to f31 read 0.0 to 0.1 px. Not changed to suit
the gate.

## Eye check as a viewer (1:1 `chk/r4-door-a.jpg` to `r4-door-d.jpg` f14 to f32, 3x `chk/r4-hand-3x.jpg`)
- She visibly opens the door: from f17 her hand is on the ring and her arm runs from the sleeve to the hand; the leaf
  moves only while her hand is on it (f17 to f26); she lets go f27 and the arm comes down to her side by f30.
- Every hand is joined to its arm and body on every frame; one hand on the door at most; no hand on the frame.
- Q1 to Q10 of the continuity check: pass, with the open points below.

## Open points
1. f15, f16: the leaf moves to L1 (a dark crack about 35 screen px) before her hand shows. Two frames, nothing of
   her could fit in that gap; reads as the latch giving. If it still reads as "opens by itself", hold it shut to
   f16 and start at L3 on f17 (a bigger jump), or use one more image for a hand at L2 (her shoulder is behind the
   wood there, so the arm would have to reach out of the gap).
2. The door moves in holds (L3 3 f, L4 3 f, L5 4 f, L6 3 f): pull, pause, pull. No in-between leaf drawings.
3. Patch edges: at 3x a faint soft spot in the print near the pulling forearm on f23 to f26 (two drawings of the
   same saree blended in the 5 px feather). Not seen at 1:1.
4. c3's arm "on its way down" is close to hanging (hand a little away from the thigh): a short settle into f30.
5. Image 2's cell C (still gripping at L6) is unused; `sheetR4b-raw.png` keeps it.

## Round 4a (check F1, 2026-11-13)
Door, shadow, figure and leaf now start at f17 (leaf L1 dropped): f15 and f16 are the shut plate, the door's first movement is f17 with her hand on the ring. Only `build_r4.py` schedules changed. Previous render kept as `render/cuts/S1-29-B-r4a.mp4`; gate `cutcheck-r4a.txt`. Frame difference old to new: only f15 and f16 differ (over 29,000 px by more than 40 levels each; every other frame has none, only re-encode noise under 36 levels).

# Round 5 (smooth), 2026-11-13

Sourabh on round 4a: "better, right angle; make it smoother, draw in-between frames". Round 4a render kept as
`render/cuts/S1-29-B-r4b.mp4`. Output `render/cuts/S1-29-B.mp4` (replaced). No checker agent was run (brief); the eye
check is the builder's own.

Build order: `r5a.py` (new leaf states, body0, pre-fills, 3x2 sheet template, key strip `refR5-keys.png`),
`jobs-r5-smooth.json` (image 1, `sheetR5-raw.png`), `r5b.py` (crack drawings K1 to K3 from key A; also re-warps
leaf N5 and L7), `jobs-r5b-crack.json` (image 2, `sheetR5b-raw.png`, rejected), `r5c.py` (cut, 2x, register on her
head, tone), `r5d.py` (arm patches), `build_r5.py --render`, `look_r5.py`. Shared helpers `r5lib.py` (leaf warp: ONE
column map for all rows). Working files `/tmp/s1lib/s29b/r5/`.

## Cost
| | |
|---|---|
| Codex images | **2** (budget 2). Quota 11.0% before and after |
| Time | 19:32 start, 19:50 render + gate, notes 19:52 = **about 20 min**. Five renders (fix rounds, code only) |

## Timing (on twos, f14 to f30; f0 to f13 shut plate, f31 on unchanged)
| f | leaf (share open) | her arm | source |
|---|---|---|---|
| 14, 15 | K1 16% | fist on the ring, arm along the edge, hair and shoulder in the gap | key A slid with the edge (code) |
| 16, 17 | K2 25% | same | key A slid (code) |
| 18, 19 | K3 33% | same | key A slid (code) |
| 20, 21 | L3 41% | key A | round 4 |
| 22, 23 | L4 51% | key c1 | round 4 |
| 24, 25 | N5 64% | pulling across her waist, fist on the ring | image 1 cell 4 (new) |
| 26, 27 | L5 72% | key c2, gripping | round 4 |
| 28, 29 | L6 88% | just let go: arm still across, hand open a palm from the ring | image 1 cell 5 (new) |
| 30 | L7 93% | arm on its way down, open hand in front of the thigh | image 1 cell 6 (new) |
| 31 on | open | base, both arms down | unchanged |

Door share per drawing: 0, 16, 25, 33, 41, 51, 64, 72, 88, 93, 100. No leaf hold longer than 2 frames f14 to f31
(round 4: holds of 3 and 4). The let-go is ring, 2 in-betweens, side. Frame diff against `-r4b`: only f14 to f21,
f23 to f25, f27 to f30 changed; f0 to f13, f22, f26 and f31 to f83 are the same picture.

## Images
- Image 1 (`sheetR5-raw.png`, 1:1, 3x2 cells at 0.675 plate = 1.35x master, pre-filled with body0 + leaf state;
  refs: template, key strip A c1 c2 c3, AMMA colour sheet). Bottom row good (cells 4, 5, 6 used). Top row (crack)
  FAILED: the model widened all three gaps to about 35 to 40%, so no progression; not used.
- Image 2 (`sheetR5b-raw.png`, 16:9, 3 cells at 0.9 plate, pre-filled with the code crack drawings). Kept the leaf,
  but drew her whole face peeking in the gap, which vanishes again at key A (f20): a face pop. REJECTED; the code
  drawings are used.
- Used cells: the model redrew the saree print under the arm, so a difference mask took the whole body. Patches are
  hand-placed polygons of the arm only (from a 50 px grid), over body0 = the held base figure with the old hanging
  forearm painted out with c1's saree (as round 4). Left of the new upper arm (N5, N4) our own empty room covers the
  base's old upper arm (it showed as a tan block beside the elbow in the first render). On the leaf, the patch keeps
  only where the model differs strongly from our wood (fist, ring), so no model wood. Leaf N5 set to the model's own
  edge (422 DR px) so its fist sits on our ring. Face, print and size are the held base on every frame.

## cutcheck (`cutcheck-r5.txt`)
All rows PASS except **print: f16, f18, f20 "apart"**. This one is REAL, not the occlusion false fail of rounds 1 to 4:
in K1 to K3 her visible strip (hair, shoulder, arm, fist, saree, toes) is key A moved with the free edge, 139, 89,
44 plate px to picture-left, so from f14 to f20 she travels about 80 screen px to picture-right with the door, toes
included, then stands. f22 to f31 read 0.0 to 0.1 px. Not changed to suit the gate.

## Eye check as a viewer (1:1 `chk/r5-door-a.jpg` to `r5-door-e.jpg` f13 to f32; 3x and 4x zooms of f24, f28)
- From the first frame the door moves (f14) her fist is on the ring and the arm runs from the maroon sleeve to the
  fist; the door moves only while her hand is on it (f14 to f27); she lets go f28, the arm comes down f30, at her
  side f31. One continuous swing, no pause holds.
- Every hand joined to its arm and body on every frame f14 to f32; never more than two hands, one on the door at
  most; no extra arm (the tan block was fixed); no hand on the frame. Same face, bun, blouse, saree print throughout.

## Open points
1. **She slides with the door, f14 to f20** (the gate's print fail). It reads as her moving back with the door, but
   it is a sideways slide and her toes slide on the sill at the bottom of the gap. Without it the arm cannot be
   joined at a 16 to 33% gap (her shoulder is behind the leaf until about 25%). Options if Sourabh sees it: crop the
   strip above the knee and hide the feet behind the leaf (the leaf bottom), or start the first drawing at 25% and
   accept a bigger first step.
2. f13 to f14: the shut door's strong light streaks give way to the leaf states' fainter ones (as in round 4).
3. Faint soft spot left of the elbow at f24, f25, f28, f29 (feather of body0's saree bulge against our room), seen
   at 3x, not at 1:1.
4. The crack leaves K1 to K3 and N5, L7 are our leaf drawings stretched about the hinge (planks wider when nearly
   shut, which is right for perspective); not drawn.
5. `sheetR5-template.png` and `sheetR5b-template.png` are the files actually sent; `r5a.py` rewrites the first,
   `r5b.py --template` the second.

# Round 6 (GIF), 2026-11-13

Sourabh on round 5: the arm does not attach (arm across her body to the ring, forearm from behind the leaf); she is about
70, the door must open slowly, with weight. Method: the GIF approach. Round 5 render kept as `render/cuts/S1-29-B-r5.mp4`.
Output `render/cuts/S1-29-B.mp4` (replaced). No checker agent (brief); the eye check is the builder's own.

Build order: `jobs-r6-guide.json` (the guide, `sheetR6-guide.png`), `r6a.py` + `jobs-r6-edits.json` (13 edits G02 to G14),
`r6c.py` + `jobs-r6-early.json` (D1 to D5) and `r6c.py 2` + `jobs-r6-D2b.json` (D2b), `r6b.py [ids]` (register on the jambs),
rembg mattes (`rb.py`, for measuring), `r6e.py` (G14b), `r6d.py` (gif layer, one mask), `build_r6.py --render`.
Images in `prod/cuts/S1-29-B/r6/`, working files `/tmp/s1lib/s29b/r6/`.

## Step 1: can headless Codex make the guide? YES
One `codex_image.py` job (75 s), refs: shut door `refD-closed.png`, her approved standing drawing `refR4-open.png`, AMMA
colour sheet. Asked for ONE 4x4 sprite sheet (2:3, 1024x1536, cells 250x377). Result `sheetR6-guide.png`:
- Locked camera on the doorway in all 16 cells; door steps progress (about 0, 3, 8, 15, 22, 30, 38, 46, 60, 70, 80, 88, 94,
  then fully open); hinge picture-right, swings inward, never toward us.
- Arm joined to her shoulder in every cell: her RIGHT arm (picture-left) bent to the free edge in cells 3 to 10, a hand change
  in cell 11 (right hand back to her waist, LEFT arm out to the edge), left hand on the ring 12 and 13, let go 14, arm down 15, 16.
- Faults: she drifts from the left jamb to the middle over cells 4 to 9 (feet mostly hidden by the leaf), and the face
  changes a little cell to cell (it is only the motion guide).
- A real animated GIF was not tried: the tool returns one still PNG per call (`image_gen`), nothing in the result suggests
  it can return a GIF, so the second job was not spent. The sprite sheet replaces the Chrome GIF: no browser, no ChatGPT tab.

## Step 2: the drawings
| # | Source | Open | Pose | f |
|---|---|---|---|---|
| D1 | edit of our SHUT door (image 1), guide cell 2 | 5% | four fingertips round the free edge at the ring | 10 to 12 |
| D2b | pre-fill: our room + base figure moved 160 plate px left + our leaf K1 over her; guide cell 3 | 16% | right arm bent up in the gap, hand on the edge | 13 to 15 |
| D3 | same pre-fill, dx -140, leaf K2; guide 4 | 22% | right arm, elbow down, hand on the edge at chest | 16 to 18 |
| D4 | same, dx -120, leaf K3; guide 5 | 32% | pulling, a little hunched | 19 to 21 |
| D5 | same, dx -100, leaf L3; guide 6 | 42% | right forearm across her chest to the edge | 22 to 24 |
| G07 | edit of `refR4-open` (our open doorway with her), guide 7 | about 50% | forearm across her chest, hand on the edge | 25 to 27 |
| G08 | same, guide 8 | about 56% | same, feet together | 28 to 30 |
| G09 | guide 9 | about 65% | arm straight across, pushing | 31 to 33 |
| G10 | guide 10 | about 75% | arm across, nearly straight | 34, 35 |
| G11 | guide 11 | about 83% | hand change: right hand to her waist, left arm to the edge | 36, 37 |
| G12 | guide 12 | about 87% | left hand on the ring | 38, 39 |
| G13 | guide 13 | about 89% | left hand letting go of the ring | 40 to 42 |
| G14b | guide 14; leaf cleared to our open room (`r6e.py`) | open | left arm coming down | 43, 44 |
| base | unchanged | open | arms down, squint hold | 45 to 55 |

f0 to f9 shut plate; f45 to f83 identical to round 5 (frame diff: 0 px over 40 levels at f45, 50, 55, 56, 60, 64, 74, 80, 83;
encode noise only). The step (f56) and head tip (f74, f80) untouched; breath phase kept. Drawings held 2 to 3 frames, no
crossfades. Opening f10 to f43 = 1.4 s (round 5: f14 to f30, 0.7 s).

Comp: every drawing registered on our jambs (ECC affine, outside the opening): scale 0.998 to 1.000, shift under 1.7 px, jamb
difference 3 to 6 levels. Pasted through ONE fixed mask: the door opening, 2 px inside the jambs, feather 2.5 px. Gate:
0 px unlike the plate outside the mask on every checked frame. Room tone inside the drawings 34 to 46 (R) against our 35.

Rejected or replaced: the first G02 to G06 edits (from the open doorway) skipped the crack (about 20 to 33% at once) and drew
her up to 10% smaller (head top plate y 145 to 208 against 122): replaced by D1 to D5, which pin her size with the pre-fill.
D2 (first try, shut-door edit) drew her 40% smaller and 100 px lower: replaced by D2b (pre-fill). G14 drew the leaf wider than
G13 (a backswing): its leaf area takes our open room, her figure kept by matte + colour (two tries at the mask: the first cut
the pallu edge and left a blue fringe round the fingers, the second kept the leaf's orange light; the third is clean at 3x).

## Cost
| | |
|---|---|
| Codex images | **20**: 1 guide + 13 edits + 5 early redraws + 1 D2b (brief: about 12 plus 1 or 2). Quota 11.0% before and after |
| Time | 19:59:03 start, 20:01:49 guide, 20:12:43 first render, 20:17 final render, gate and notes = **about 18 min** |

## cutcheck (`cutcheck-r6.txt`)
All rows PASS except **print**, and this one is real: the 13 opening drawings are 13 drawings, not one figure under a leaf.
Shift of her line art at swaps: f25 13.3 px, f28 8.9, f34 3.5, f36 11.9, f40 3.4, f43 4.8; others under 1 px. Two causes:
she moves toward the middle as she pulls (feet planted in each held drawing, so it reads as small shuffling steps, not a
slide), and the print is redrawn per drawing (same design, flowers 2 to 10 px apart). f45 on: 0.0 to 0.6 px.

## Eye check as a viewer, 1:1 f8 to f56 (`/tmp/s1lib/s29b/r6/v1.jpg` to `v4.jpg`), 3x on f10, f16, f28, f43
- Arm joined to the shoulder on every frame: f10 only fingers in the crack (arm behind the wood); f13 to f35 her right arm from
  her own sleeve to the hand on the edge, the hand inside the gap; f36 the hand change; f38 to f42 left arm out to the ring;
  f43 coming down; f45 at her side. Never a forearm from behind the leaf, never a third hand, no hand on the frame.
- The door moves only while her hand is on it; slow, in 13 steps over 1.4 s, a small lean back and hunched shoulders while she pulls.
- One face (same old woman, grey bun, bindi, maroon blouse, bangles); same size from f13 on (head top within 3 plate px).
- Feet on the sill on every frame, no seam at the sill or the jambs.

## Open points
1. **Print boil and shuffle (gate fail above).** Same design, but flowers and her place change per drawing (most at f25, f36).
   It is the GIF approach's known cost (lab test: "hand boils slightly"). A fix would be round 5's way (one held figure,
   arm patches), which is what produced the joined-arm fail.
2. **Hand change at f36** (right hand lets go, left takes the edge). It came from the guide; it reads as an old woman
   shifting hands. If unwanted: two more edits with the right arm to the end.
3. **The leaf drawing changes at f25**: D1 to D5 use our leaf states (slanted top in perspective, no light streaks), G07 on
   the model's leaf (straighter top, light streaks). Visible as a small change of wood at the swap.
4. f43: faint tone step in the room right of her hand where our room meets the drawing's (about 2 levels), seen at 3x only.
5. f10 to f12: four fingers in the crack, arm unseen behind the wood (reads as her hand pulling from inside).

GIF DONE

# Round 6b (slower), 2026-11-13

Sourabh: the door opens too fast, wants 0.75x to 0.80x speed. Code-only retime of round 6 (no new images, same 13 drawings,
same order, no crossfades). Round 6 render kept as `render/cuts/S1-29-B-r6.mp4`; `render/cuts/S1-29-B.mp4` re-rendered.
Build: `build_r6.py` (GIF starts = 3 + round(1.28 x (old f - 10)); OPEN = 47).

| Drawing | start f | hold |
|---|---|---|
| shut door | 0 | 3 (f0 to f2) |
| D1 | 3 | 4 |
| D2b | 7 | 4 |
| D3 | 11 | 4 |
| D4 | 15 | 3 |
| D5 | 18 | 4 |
| G07 | 22 | 4 |
| G08 | 26 | 4 |
| G09 | 30 | 4 |
| G10 | 34 | 2 |
| G11 | 36 | 3 |
| G12 | 39 | 2 |
| G13 | 41 | 4 |
| G14b | 45 | 2 |
| base (squint hold) | 47 | 9 (f47 to f55) |

Opening f3 to f46 = 44 frames (was 35, f10 to f44), 1.83 s: 0.80x speed. f56 to f83 (step, head tip) unchanged; cut stays 84
frames. Frame difference against the round 6 render: 0 px over 40 levels at f0 to f2, f47 to f55 and f56 to f83 (mean diff
under 1.8 level, encode noise). cutcheck: all PASS except `print` (new prints at the drawing swaps f22, 26, 34, 36, 41, 45),
the same by-design failure family as round 6 (13 separate drawings); report in `cutcheck-r6b.txt`.

**The latch sound (mix v3 cue 81.05 s = f13) must move to about f1 at assembly.**

## Round 6b eyes (check-F4 row 1), 2026-11-13

The card asks for level eyes during the head tip; the tipped drawings t1, t2 had the eyes already down, so S1-30
looked down twice. `r6f.py` fits the base drawing's level eyes onto each tipped head (similarity: t1 scale 1.013, turn
-5.7 deg; t2 1.016, -9.9 deg; residual under 0.8 asset px) and pastes them through one feathered mask under the brows
(features only; brows, head, hair, body unchanged) as `amma-t1e.png`, `amma-t2e.png`; `build_r6.py` runs it and
schedules t1e (f74), t2e (f80). Old render kept as `render/cuts/S1-29-r6b.mp4`; `render/cuts/S1-29-B.mp4` and
`render/cuts/S1-29.mp4` re-rendered (same file). Frame difference against r6b: no pixel over 40 levels at f0 to f73;
f74 to f83 only, 161 to 174 px inside x 1567..1624, y 308..326 (her eyes). cutcheck `cutcheck-r6b-eyes.txt`: same as
round 6b (only the by-design `print` row fails, at the door drawings; f74 0.2 px, f80 0.1 px). Viewer check of the head at
4x f64, 73, 74, 79, 80, 83: irises visible, looking level to picture left on the lane.
