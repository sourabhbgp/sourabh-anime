# S1-29 (DOOR, morning: she opens the door). Pipeline pilot

Output: `render/cuts/S1-29.mp4` (1920x1080, 24 fps, 84 f). cutcheck: PASS on every row.
Alternate: `render/cuts/S1-29-twostep.mp4` (two head-tip drawings as the card says; gate FAIL on "planned swaps", see below).
Build: `prep.py`, `b1.py` to `b11.py` (in order, with `rb.py` for rembg), `dapple.py`, then `build.py --render`.
Working files are in `/tmp/s1lib/s29/` (crop-space pictures); layer files in `assets/`.

## Images: 4 used, budget 3 (+1 allowed extra). Quota 10% before, 11% after

| # | File | What | Used |
|---|---|---|---|
| 1 | `base-raw.png` | Base: Amma in the open doorway, squint, on the 1.5x crop of DOOR-M | yes (the one base drawing) |
| 2 | `stop-raw.png` | Stopped key as an edit of the base | NO: the whole saree was redrawn (flowers, pleats, pallu border moved) |
| 3 | `leaf-sheet-raw.png` | 3x2 sheet, 6 leaf states with her hand on the free edge | yes, all 6 |
| 4 | `head-sheet-raw.png` | EXTRA: 2x2 sheet of head and shoulders, head tipped 6, 12, 18 degrees | 12 degrees (main); 6 and 12 (alternate); 18 not used (eyes look down) |

Extra image, why: the card packs leaf states, step and head tip in one sheet; that is 10 or more cells of a tall
doorway, under 0.9x master scale per cell. Split so the head is drawn at 4x.

## Method per moving part

| Part | Method |
|---|---|
| Door | ONE fixed rectangle (the opening, plate px 2545,382 571x993), `rigid`. States L1 to L6 from the sheet (f15, 17, 19, 22, 25, 28), then `open` = the empty room (f31). Each cell registered on the door frame (scale 0.999 to 1.001, shift under 2.5 px) |
| Empty open room | No image: the base drawing's doorway with the figure filled row by row (`s29.rowfill`), toned to the sheet's room |
| Amma | Base drawing, matte = rembg OR difference matte. Scaled as a whole to 0.936 and placed to match her in leaf state L6 (the base came out 0.985 of the opening; now 0.91, 443 master px; card says about 437) |
| Step f56, f60, f64, stop f68 | The base LAYER scaled 1.03 about her feet and slid 18 master px down, in 3 held positions. No drawing, print identical |
| Head tip f74 | The base with only the head replaced above the neckline (registered on the shoulders, gate: 0.1 px, r 0.80) |
| Leaf shadows on the wall | Code (`dapple.py`): a soft multiply map cut from the plate's own sun patches, sliding 16,7 px over the cut |
| Dust | Kit. Bulb: as painted, no glow pulse (card: steady). Camera: S1-01's push, 1.012 to 1.073 |

## Eye check (10 questions, on `chk/door.jpg`, `chk/step.jpg`, `chk/strip.jpg`)
1 pass. 2 pass. 3 pass (plate and lota are the plate, untouched). 4 pass (hinge picture-right, leaf swings in, free
edge shorter, never over the verandah, never over her). 5 pass (no ring added, no hand on the frame). 6 pass. 7 pass.
8 see open issue 2. 9 see open issue 1. 10 pass (gate: 0 px outside the mattes).

## Open issues
1. f28 to f31: she changes from the sheet's drawing to the base drawing (pallu fall and flower places differ a little).
   One swap while the door still moves; visible on a frame step.
2. f31 to f55 her feet stand about 10 master px inside the room, above the sill line (as in the sheet). After the step
   the toes are on the outer sill edge.
3. Head tip is ONE drawing (12 degrees at f74), not two. With two (6 at f74, 12 at f80) the swaps change about 330 px
   on screen, under the gate's 400 px floor, so "planned swaps" fails. The two-drawing version is the alternate MP4.
4. The room behind her is near black (the sheet's tone), darker than the base's warm brown.
5. The step is a held slide of the whole figure: the feet do not lift.
6. No cast shadow layer (she stands in the doorway; the base shows none worth a layer).
7. `stop-key-source.png` (crop space, 3344x1882 = master crop 557,150 to 1672,777) is the base as placed, for S1-36.
   The stopped key is this figure scaled 1.03 about the feet.

## What in METHOD.md did not work on this cut (pilot findings)
1. **Step 3 vs the card.** METHOD says the base is an edit of the whole master at plate size; the card says a 1.5x
   crop. `L.pose` only takes plate-size pictures. I worked in crop space and wrote `s29.to_plate` to bring layers to
   plate px. The library needs a crop argument (crop box in, plate-px layer out).
2. **No empty plate for an opened door.** The plate has the door closed, and step 3 needs an empty set to matte
   against. There was no budget for an empty open doorway, so it was made from the base by filling behind the figure.
   The card should name where the empty state comes from.
3. **Difference matte ate the dark hair bun** (dark hair on a dark room). rembg kept it. `prod/lib/py` has no rembg
   and `L.pose` cannot take a matte made outside, so `pose` was only usable for registration. Fix: let `pose` take
   `matte=` or make `prod/lib/py` load rembg.
4. **Step 4 "every other pose = an edit of the base" failed for a whole-figure move.** The stopped key (same pose, 3%
   bigger, 15 px lower) came back as a full redraw of the saree. One image lost. Rule to add: a pose where the whole
   figure moves or grows is a layer transform (scale, slide), never an image; images only for parts (head, arm).
5. **Nobody checked the figure's size.** The base was 7% too tall in the door and the sheet drew her at another size.
   Found only when the layers were measured. Add to step 3: measure figure height against the card before any
   dependent image is ordered, and put the height in the prompt as "head top at y, feet at y".
6. **Gate blind spot:** a layer with `scale` or `slide` is treated as its whole box, so the step (f56, 60, 64, 68) is
   not checked at all, and a sliding multiply layer (the dapple) removes the whole wall from "plate outside mattes".
7. **Gate floor too high for wides:** a real head swap on a figure 520 px tall changes under 400 px and reads as
   "missing". The floor should scale with the figure's size on screen.
8. **s1comp has no clip rectangle.** Worked here because the door states are files of exactly the rectangle; a figure
   that must stay behind a frame edge while it moves would need one.
9. **Sheets register well when the template is pre-filled.** Giving Codex the grid with the empty doorway already in
   every cell held the frame to 2 px. Worth writing into METHOD for every in-between sheet.
10. Tone: sheet cells came back with a much darker room than the base (gain 0.4). `L.tone` fits only outside the
    exclude box, so the inside of the doorway is not matched; the open state had to be toned to the sheet by hand.

## Round 1 (arm A fixer, 2026-11-13, 17:44 to 18:08 IST = 24 minutes)

Output: `render/cuts/S1-29.mp4` (1920x1080, 24 fps, 84 f). cutcheck: PASS on every row (`cutcheck-r1.txt`).
Build: `r1a.py`, `r1b.py`, `r1c.py`, then `build_r1.py --render`; look: `look.py` (`chk/door.jpg`, `chk/step.jpg`,
`chk/head.jpg`, `chk/strip.jpg`). Working files in `/tmp/s1lib/s29r1/`. Round 0 files are untouched and still build
the old version (`build.py`); `S1-29-twostep.mp4` is the old alternate.

### Images: 1 used, budget 2. Quota 11% before, 11% after

| # | File | What | Used |
|---|---|---|---|
| 5 | `step-sheet-raw.png` | 2x2 sheet of the base's lower body (cells pre-filled): the stride and the weight frame | yes, both cells, first try |

No image for the door, the room, the floor, the head or the eyes.

### What changed, per failed row of `check-S1-29.md`

| Row | Fix |
|---|---|
| 1 print (5 prints in 12 f) | The woman of the leaf sheet is not used any more. Layer order: plate, empty open room, the ONE base figure (on from f15), door leaf on top. The leaf is cut out of the 6 passed cells with alpha only on the leaf (what differs from the empty room and is not figure, closed to its convex outline, free edge and bottom cut to their straight lines; her fingers and saree at the edge painted out with the wood beside them). One print from f15 to f83 |
| 2 slide to the middle | She does not travel. She stands in the middle from f15, hidden behind the leaf at L1 and L2 (only her feet show under it), half seen at L3 (f19), whole from L4 (f22). Her four fingers stay on the free edge at L1 and L2 (f15 to f18), kept from the sheet, skin only |
| 3 no floor | The room is the base drawing's own warm brown room again (not the sheet's near black), with a soft warm lift on the floor toward the sill. The base is placed with the feet on the floor at the sill (feet bottom at master y 685; the painted sill is at 682 to 687, not 665 as the card says). A contact shadow under the feet is a multiply layer |
| 4 glide | A real step, 2 drawings, both part edits of the base (feet and hem band only, pasted under a soft line across the saree; everything above is the base, pixel for pixel): f56 stride (picture-left foot forward onto the sill, hem over it), f60 weight frame (front foot planted, back foot on its toes, layer 2 px down = the head dip), f64 the base at its new place (10 plate px lower, 1.5% bigger), settled by f67. Held slide row: PASS |
| 5 eyes | Two head drawings as verdict (b): 6 degrees at f74, 12 at f80. The 12 degree head carries the 6 degree head's eyes and lids, moved as a whole (scale 0.955, turn 6 degrees, from the two eye centres), soft ellipses. Eyes level at the joint |
| 6 halo | `L.decontaminate(..., deep=24)` on the base and both heads, and the room behind her is the brown the drawing was made on. Pinholes this opens in the hair are closed again at layer size (gate limit) |

### Eye check (10 questions on the four `chk/` files, 1:1)
1 pass (one print f15 to f83). 2 pass. 3 pass. 4 pass (hinge picture-right, swings in, free edge shorter, ring intact).
5 pass (eyes level at f80 to f83). 6 pass. 7 pass (step: two feet, five toes each). 8 pass (feet on the floor at
the sill, then on the sill). 9 pass. 10 pass (gate: 0 px outside the mattes).

### Open points for the checker and the orchestrator
1. **Gate against picture:** `"free": [17, 19]` is set in the spec. At L1 and L2 she is the same base drawing but
   hidden behind the leaf, so the print row cannot find her line art at f17 and reads "apart". The picture is right;
   the gate needs "hidden behind a rigid layer" as a case.
2. The step is small: the sill is only 5 master px deep, so the feet travel 5 master px (card: about 10) and she
   grows 1.5% (card: about 3%). More would put her feet on the stone in front of the sill.
3. Her opening hand is not a part edit of the base: the body is behind the leaf while the fingers are on its edge
   (f15 to f18), and from f19 both arms are down. No arm in-between was drawn (1 image left in the budget for it).
4. f17 to f18: a pale line about 2 px wide sits on the leaf's free edge between her chest and hip height (rest of
   the sheet's saree at the edge). Seen only on a frame step.
5. The base matte has a few px of lit sill beside the picture-left toes; soft, not seen at 1x.
6. `stop-key-source.png` (for S1-36) is still the round 0 placement. The round 1 figure is `/tmp/s1lib/s29r1/base-full.png`
   (crop space) before the step; after it, the same drawing 1.5% bigger about the feet and 5 master px lower.

### Method notes (for the A/B test)
- Re-using passed sheet cells as an alpha-only object layer cost 0 images but four passes of clean-up at the leaf
  edge (sliver, fist, ring, smear). A leaf sheet drawn on the EMPTY set from the start would have cost 1 image and none
  of that.
- rembg took the lit sill as figure on the stride cell; the difference matte with rembg only next to it was right.
- 6 renders in this round (about 1 minute each): one per gate or look finding.
