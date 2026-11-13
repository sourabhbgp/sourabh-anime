# S1-27 (ROOSTER, 36 f)

Start 2026-11-13 20:21. End 2026-11-13 20:45. Output `render/cuts/S1-27.mp4` (1920x1080, 24 fps, 36 f). cutcheck: PASS every row (`cutcheck.txt`).
Build: `prod/cuts/S1-32/prep.py` (plates + templates for all three cuts), `b1.py` (base on the plate, measure), `prep2.py`
(sheet templates), `b2.py` / `b2reg.py` (cells, registration check), `b3.py` (layer states), `build.py --render`.

## Images: 2 used, budget 2. Codex quota 12% before and after
| # | File | What | Used |
|---|---|---|---|
| 1 | `rooster-key-raw.png` | Rooster in the crow pose on the 3.4x crop (735,190)-(1185,490) | yes: the one body |
| 2 | `neck-sheet-raw.png` | 3x2 sheet pre-filled with the key: crow, crow tail 2, rest, up 1, up 2, down 1 | yes except up 2 |

## Method per moving part
- Focus: the crow (neck up, beak opens on f9 with the mix's crow at 77.385 s). KEY swaps (card); the GIF approach would need ~10
  images against a budget of 2.
- Rooster: ONE layer. Every state = the KEY drawing (body, legs, feet) with only the neck/head/tail pasted from its sheet cell
  through a feathered region where the cell differs (cells sat within 1 px of the template). Matte = rembg, largest part,
  toes faded into the plate's own straw (no drawn straw cap). Scaled 0.87 about the feet as a whole (baked) to the card
  size: crow 875-1048 x, 262-448 y master (card 870-1050, 270-455).
- Schedule: rest f0, up 1 f3, crow f9, crow tail 2 f15, crow f21, down 1 f27, rest f33.
- Kit (code, `kit27.py`, the library has no mist or birds): a soft mist band drifting 40 plate px over the far tree line,
  2 tiny far birds (2 wing states, flap on threes) crossing the sky. CAM: push 1.00 to 1.03 centred, linear.

## Gate vs card
- Card neck up = 3 drawings (f0, f3, f6) and down = 2 (f27, f30). The up 1 to up 2 swap (f6) and down 1 to up 1 swap (f30)
  were under the gate's on-screen floor (41/43 and 15/45 px), so up 2 is dropped (up 1 held f3 to f8) and down 1 is held
  f27 to f32. Picture: the rise reads in 2 steps; the beak still opens on f9.

## Eye check (10 questions, `chk-crops.jpg` 1:1 at f0 3 9 15 21 27 33 35, `chk-strip.jpg`)
1 pass. 2 pass (faces picture-left, tail right). 3 pass. 4 n/a. 5 pass (no hen, no flap, no straw flutter). 6 pass.
7 pass (legs joined, both feet on the straw). 8 pass (toes sink into the stack top). 9 pass (body locked, one head). 10 pass (gate 0 px).

## Open issues
1. The birds are tiny (far): barely seen at full screen; the mist band is subtle.
2. The rest pose tail is the sheet's (slightly different from the crow tail): reads as the tail settling.

## Round 1 (fixer, 2026-11-13, row 5 of `prod/cuts/check-F2F5.md`)
- Output `render/cuts/S1-27.mp4` (36 f). cutcheck PASS on every row (`cutcheck-r1.txt`). Build: `build.py --render`.
- The far bird now passes BEHIND the near neem leaves: a `leaves` layer above both birds = the plate's own pixels in
  the birds' path box (plate x 1440 to 1920, y 220 to 440), alpha = everything not sky (distance from the median sky
  colour, soft 25 levels, holes filled). Same pixels as the plate, so nothing changes but the order. Rooster untouched.
- Look: `chk-r1-birds.jpg` (3x, f0 7 13 16 19 22 25 30): the upper bird slips under the leaf tips about f7, is hidden
  at f13, comes out past the right leaf edge f16 to f22. Rooster focus 1:1 at f0 9 21 unchanged.
