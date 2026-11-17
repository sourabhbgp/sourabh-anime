# S2 lean-smooth (worker s2lean, 2026-11-18): READY as a drop-in. v14 files untouched.

Brief: `ART-BRIEF-S2-LEAN.md` (Sourabh 01:32: his head going onto Mother's shoulder, film ~0:57-0:59, should be smoother).

Watch: `compare.mp4` (v14 | new, 1080x960, v14 sound, 3 passes: 1x, 1x, half speed), `compare-phone.mp4` (720x640),
`compare-zoom.mp4` (the two heads 1:1, half speed). Stills: `strip-v14.jpg`, `strip-new.jpg` (through the real builder).
Plot: `path-plot.png` (numbers `path.json`). Drop-in: `frames/LS-D1..D7.png` + `frames/chart.json` +
`build_slideshow_v15.py`. Rendered: `S2-slideshow-v15.mp4` and `S2-slideshow-v15-30fps.mp4` (here, not in `anim/S2/`).

## What changed (and what did not)
Only shot 7's pictures on v11 frames 585-598 = v12/v14 clock f521-534 at 24 fps (S2 21.71 to 22.29 s): 14 frames.
| | 585 | 587 | 589 | 591 | 593 | 595 | 597 | 599 |
|---|---|---|---|---|---|---|---|---|
| v14 | 16ab-lean-1 | 16b (held 8 fr) | | | | 16bc-lean-1 | 16bc-lean-2 | 16c + sobs |
| new | LS-D1 | LS-D2 | LS-D3 | LS-D4 | LS-D5 | LS-D6 | LS-D7 | 16c + sobs (v14's) |
All on twos, hard swaps, no retiming, same camera, same audio (`audio/S2/S2-FINAL-v14.wav`).
**His crying shoulders are not touched:** every frame from 599 on (16c + the sobs drawings) is v14's, bit for bit.

## Why v14 was not smooth (measured, hair centroid, plate px at 941 wide)
Five separate full drawings, each with its own body, saree and room. Head steps: **146** (585), 43 with the head going
UP 26 px (587, a zigzag), then **8 frames with no move**, 55, 51, 15.

## New path
One steady arc, no stall, no zigzag: **60** (585, the cut from 16a), 32, 31, 34, 40, 32, 44, 35. Longest hold 2 frames.

## How (the kitchen method, `hand-action` skill)
- ONE locked plate: `P599.png` = exactly what v14 shows on frame 599 (S2-16c + the first sobs drawing).
- Motion guide: `rough.py` puts his head (cut from one Codex drawing) on the locked plate at a set angle about his
  collar (-8, 0, 9, 18, 27, 35 degrees; 16a is -13, 16c 47) and swings her left forearm up about her fixed elbow. So the
  arc is steady by construction. `rough/R1..R6.png`.
- Each drawing = a Codex in-place clean-up of its rough ("keep the layout, fix only the paste faults"), two candidates
  each, picks b a a b b a (`jobs-clean.json`, log `draw/codex-images.jsonl`). LS-D7 = an in-place edit of P599 (head
  lifted 2 to 3 cm, her hand just off his hair; `chain.py` step 7).
- Composite (`compose.py`): per frame ONE drawing inside a tight zone (his head + neck + collar ring, her bare left arm,
  what the plate's head and forearm hide); every other pixel is P599's.

## Proof
- `frames/chart.json` "proof": outside the mattes every LS drawing equals P599, max difference **0**. Mattes are 6 to
  18% of the frame.
- Between neighbouring drawings: her face 0.00, his torso below the collar 0.00, the room 0.00, her saree right side 0.6
  (the edge of the arm matte).
- Through the real builder (`check.json`): frames 480-588 rendered both ways; **only f521-534 differ**, all others
  identical (difference 0.0), including the held 16a before and the sobs after.

## 3x check (hair, ear, neck, her shoulder/saree, hands)
- Hair: clean spikes on all seven, no halo, no second head. Ear visible and in place on D1-D3 and D7.
- Neck: joins the yellow collar on every drawing, no seam. The collar ring is redrawn with the head (its left end
  slides 72 px across the seven drawings, 13 / 19 / 18 / 10 / 11 / 0 px a step, one direction, no bob).
- Her saree, braid, blouse, face: the plate's own pixels. Her left hand: five fingers, thumb on the upper side, two
  bangles on every drawing.

## Different from the brief, on purpose
- Her left hand moves too (his chest > jaw > cheek > temple > hair). In v14 it also rose in steps; a still hand would
  have covered his face from the first frame.
- His face on D1-D3 is drawn by Codex, not pasted from an approved plate: the head is turned three-quarter toward her and
  no approved plate has that angle (v14's in-betweens were Codex faces too). Eyes cast down, almost closed, no tears.
- First try dropped: a backward chain of small in-place edits from P599. Step 2 jumped the head 100 px and moved his
  torso, so the body was no longer locked.

## Open (for Sourabh's eye)
- The cut at 585 (16a > LS-D1) is still ONE whole-drawing change, as in v14: his body tips toward her, her right arm
  goes round his back, her left hand comes off her lap. The head step there is 60 px (v14 146). Making that part smooth
  needs his torso and her arm animated too: a bigger job than this brief.
- Her hand crosses his face on D3 and D4 (4 frames).
- D1-D3 show her maroon right sleeve behind his neck; D7 shows a sliver of wall between his cheek and her neck.
- The last step (597 > 599) reads 35 px mostly because her hand settles over his hair; the head itself moves less.

## To swap in (builder)
`build_slideshow_v15.py` imports v14 and only replaces shot 7's plates and swaps from `frames/chart.json`. Either use the
two rendered files here, or move the builder to `anim/S2/` (change `HERE.parent` to `HERE` and the frames path to
`lean-smooth/frames`). From the repo root: `sh projects/thoda-waqt-hi/anim/S2/lean-smooth/render_v15.sh` (compare + both
fps, under `anim/RENDER.lock`). The full-film join then takes v15 in place of v14 (same length, same audio).
