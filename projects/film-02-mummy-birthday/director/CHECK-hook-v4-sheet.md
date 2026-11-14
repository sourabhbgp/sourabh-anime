# CHECK: film 02 hook v4 sequence sheet (SEQ2-b.png), 2026-11-14

Checked: 6 panels, Q1 to Q8, against STAGE-SHEET "Kitchen: floor plan", HOOK-LEDGER-v4, ARCH-clean-a, SIDE-clean,
K5-final and the three Mummy masters. Result: 4 panels pass, 2 fail.

## Fails (one line per item)

- **P4 (K3, HIP)**, Q3: the ladle is held in a closed fist, all four fingers wrapped round the handle and the handle end
  poking out above the fist. The ledger row says it hangs loosely between the thumb and two fingers. Everything else in
  the panel is right (right arm, faces frame right, milk drop, pot on the left burner, set). Fix: single-region edit,
  hand only.
- **P6 (K5, SIDE wide)**, Q6: not the same picture as K5-final. The wall clock shows hands at 12:00 (K5-final has no
  hands, the ledger says about 8 pm), and the whole frame is redrawn about 5 to 8% narrower to fit the panel (fridge
  and her body are slimmer than in K5-final). Her pose, place, ladle and splash are right. Fix: no redraw; use
  `K5-final.png` itself for K5 and treat the sheet's P6 as a reference only.

## Counts per question (fails / panels checked)

| Q | Fails | Note |
|---|---|---|
| 1 person matches master | 0 / 6 | face, bun, sage saree, maroon border and blouse, bare ears and neck, bindi, sindoor all right |
| 2 place and facing | 0 / 6 | see note on P1 below |
| 3 prop state | 1 / 6 | P4 grip |
| 4 door | 0 / 0 | no door in any panel (the arch is an open doorway) |
| 5 forbidden or missing | 0 / 6 | no jewellery, no son, no tears, no text, plain white milk |
| 6 same set and framing | 1 / 6 | P6 |
| 7 body possible | 0 / 6 | hands and feet zoomed: P1 both hands, P4 hand, P5 both feet (5 toes, right order), P6 hand and feet |
| 8 floor levels | 0 / 6 | feet on the tiles with contact shadows in P1, P5, P6 |

## Not fails, but the orchestrator should know

- **All six panels are 3:2 (619 x 411 px), not 16:9.** The prompt asked for 16:9. Any panel used as a real frame needs
  the sides added, and at this size none is a final frame.
- **P1 place:** at first look she seems to stand past the stove on the window side. Measured from her feet on the
  floor she is level with the stove's near (west) end and one step out from the counter, so it passes. She is still
  about half a step further east than in K5-final, and her right arm reaches sideways to the pot, not back. If P1 is
  redrawn for 16:9, write "nearer the camera than the stove" in the text.
- **The clock differs in the masters too:** SIDE-clean shows about 10:10, K5-final shows no hands, the ledger says
  about 8 pm. Pick one before more SIDE frames are drawn.
- **P2 and P3:** head size and tilt differ, as allowed. Both have two small light ticks on the near cheek (highlight
  marks, not blush or freckles). Eyes in P3 are dry.

## Files opened at full size

- `frames/A-hook-s1-s2/h5/v4/SEQ2-b.png` (whole sheet, then each of the 6 panels cropped at native size and 3x)
- `frames/A-hook-s1-s2/h5/v4/ARCH-clean-a.png`, `SIDE-clean.png`, `K5-final.png`
- `chars/mummy-face-D2.png`, `chars/expr-cells/1-delighted.png`, `chars/mummy-sheet-evening-d.png`
- Zooms (4x to 12x): P1 body, stove and feet; P1 face; P4 hand; P4 pot and stove; P5 feet; P6 clock and face; P6 body,
  hand, feet and ladle; K5-final clock and face; K5-final body, hand, feet and ladle; SIDE-clean clock
- Text: STAGE-SHEET.md (kitchen floor plan), HOOK-LEDGER-v4.md, `h5/v4/jobs-seq2.json` (the prompt)
