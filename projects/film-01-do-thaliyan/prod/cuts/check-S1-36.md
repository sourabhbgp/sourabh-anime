# Check S1-36 (OTS: he looks back, she looks up), 2026-11-13

Read-only check. Item: `render/cuts/S1-36.mp4` (1920x1080, 24 fps, 60 frames = plan). Frame numbers are cut-local,
f0 to f59; pixel positions are on the 1920x1080 render.

**FAILS: 2** (both on the milkman's matte, both inside the FOCUS area). The drawings, the turn, Amma and the plate pass.

## Failed items
| Cut | Q | What I see | Fix |
|---|---|---|---|
| S1-36 f0 to f59 (all 60) | Q10 mask edge, FOCUS "every part joined" | A hard-edged rectangle of about 22 x 18 px is punched out of his collar, at the picture-left end of the collar just under the neck. The plate shows through it: dark with stripes at f0 to f36 (about x 223 to 247, y 815 to 835 at f0), and a bright ORANGE block of the post at f59 (about x 93 to 135, y 833 to 852). It is sharp while the rest of his layer is soft, and it rides with him the whole cut. `M-back-raw.png` has a clean, closed collar there, so it is the matte, not the drawing (it sits in the post band of the `nopost` row cut) | In the matte of the back drawing, fill that hole back to opaque (the collar pixels are in the drawing). Limit the `nopost` cut to rows above the collar line |
| S1-36 f24 to f59, worst f27 to f29 | Q10 mask edge, FOCUS "no part pasted that changes shape" | Straight horizontal slits of post colour cut into the picture-left edge of his hair. f24, f25: two orange dashes (about y 642 and y 685). f27 to f29: a comb of 4 to 5 flat-edged orange bars in the upper left of the hair (about x 115 to 150, y 545 to 560) plus two lower notches. f30 to f59: one flat-topped orange wedge in the hair edge (f34 about x 128 to 147, y 612 to 624; smaller, at the frame edge, by f59). Hair does not have ruler-straight horizontal edges; the head shape changes at the left on every state. NOTES lists only f27 as "slightly trimmed" | Do not cut the head states per row. Cut the post out of the BACK drawing once (or paint the post out of the crop before the edit), and take the head silhouette of each state from its own ink line; where the hair overlaps the post, keep the hair |

## FOCUS, as a viewer at full screen
- **His head turn: pass on the drawing, fail on the matte (above).** Steps f24, f27, f30, f33, each held 3 frames, as the
  card. Head top stays at the same height on all five states, the skull does not grow or shrink, ear and jaw stay in
  proportion: no size jump. Only head and neck change: the swap footprint at f24, f27, f30 and f33 stops at the
  collar; shoulders, kurta and gamchha are untouched. Neck meets the collar on every state. No double head at any swap.
- **Spacing of the turn: pass, with advice.** The ear travels about 27 px (f24 to f27), 60 px (f27 to f30), 25 px
  (f30 to f33). f24 is almost the back view, and eye, nose and moustache all arrive in one step at f30. It reads as
  "back, then face" more than as a turn. If a softer turn is wanted, one more drawing between f27 and f30 would do it.
- **Her head lift: pass.** One swap at f32. Footprint is head, neck and the top of the shoulders only; saree, arms,
  bangles and feet are the same pixels. Head size the same in both states, neck joined, thread necklace continuous,
  no ghost. State 1: head bowed to picture left and down, eyes on the plate, small closed smile. State 2: head up,
  eyes level to picture left, the same closed smile: the smile is on before, during and after the lift.
- **Amma against the end of S1-29: pass.** Same cream saree with red flowers and border, maroon blouse, pallu over her
  left shoulder (picture right) hanging at picture right, green bangles on both wrists, grey-streaked hair with the bun
  at picture right, bindi, both arms down, barefoot at the threshold. Lit from picture left.
- **Smile against S1-38: pass.** Closed lips, corners up, cheeks lifted, soft brows; eyeline picture left as S1-38.
- **Milkman against S1-37 and his sheet: pass.** Dark hair with the grey temple and fringe on his right side (the side
  we see in profile), grey moustache, thin face, grey-blue kurta with band collar, red and white check gamchha on the
  picture-LEFT shoulder from behind = his LEFT shoulder, on all 60 frames. Profile looks picture right, as V-FACE.

## The 10 questions
| Q | Result | Note |
|---|---|---|
| 1 right person, every part | pass | both, see FOCUS |
| 2 placed and facing | pass | he: left edge, from behind, turns to picture right. She: in the doorway, facing us |
| 3 props | pass | plate empty and clean at the right end of his mat, empty brass lota in FRONT of it, her mat bare, no food, no steam |
| 4 door | pass | open, leaf out of sight, dim opening |
| 5 forbidden / missing | pass | no walker, no hand on the frame, no tears, no flutter, his face never front on |
| 6 set and framing | pass | OTS master, one flat house, only his layer drifts (a real foreground object) |
| 7 body possible | pass | head stops at profile over a square back (the limit, not past it); her hands joined |
| 8 floor levels | pass | her toes just over the sill on the verandah, not sunk, not floating |
| 9 double head / ghost | pass | none at f24, f27, f30, f32, f33 |
| 10 plate identical, no seam | **FAIL x2** | plate itself steady: frame-to-frame change in the wall, roof and lane zones is flat across all 59 steps, no pop at any swap. The two fails are holes and slits in HIS matte |

Counts: Q1 0, Q2 0, Q3 0, Q4 0, Q5 0, Q6 0, Q7 0, Q8 0, Q9 0, Q10 2. Length 60 f = plan.

## Notes, not fails
- **Her size in the opening.** NOTES says she was matched to S1-29 (0.91 of the opening). Measured head top to sill:
  S1-29 last frame 0.91 (55 px of air under the lintel of a 610 px opening), S1-36 0.96 (25 px of a 635 px opening).
  That is the card's 0.95, not S1-29's 0.91. Different camera and S1-30 to S1-35 lie between, so it will not be seen;
  the NOTES line is wrong.
- **Bun side against S1-38.** Here (and in S1-29) her head turns to picture left and the bun shows at picture RIGHT.
  In the approved S1-38 her head is turned a little to picture right and the bun shows at picture LEFT (its NOTES
  say so). The eyeline (picture left) agrees. S1-37 sits between the two; say if S1-36 should follow S1-38 instead.
- **Wet ring.** Stage sheet line 15 puts a wet ring on his mat for OTS; the master has none and the card says not to
  add one. Open since `check-masters.md`.
- **Bicycle.** The card wants the handlebar end, bell and can low at the bottom edge; they are below the frame (NOTES
  says so). The ledger does not list them as must be seen.
- A faint straight horizontal step (3 to 6 levels) crosses the bamboo at about y 611, left of his head. It is there
  from f20 on, before the turn, so it is not from the head states. Hardly visible; look at it when the matte is redone.
- A dust mote drifts in the dark opening near her face (f30 about 1565, 325). Taste.

## Files opened
`render/cuts/S1-36.mp4` (all 60 frames extracted; f0 and f59 at full size; his head f22 to f36, f45, f59 at 1.2x, 2x
and 3x; her head f30 to f33 at 3x, whole figure f0, f31, f32, f59; change maps of the swaps at f24, f27, f30, f32, f33;
frame-to-frame change of every step by zone), `render/cuts/S1-29.mp4` (last frame), `render/cuts/S1-37.mp4` (first and
last frame), `render/pilot-s1-38-40.mp4` (every 12th frame, first frame at full size), `prod/cuts/S1-36/NOTES.md`,
`cutcheck.txt`, `b_spec.py`, `look.py`, `src/boxes.json`, `M-back-raw.png`, `prod/cards/S1-36.md`,
`prod/look/MILKMAN-colour-sheet.png`, `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`, `prod/masters/check-masters.md`
(OTS line), `prod/pilots/s1-38-40/NOTES.md`, `prod/cuts/check-S1-37.md`.
