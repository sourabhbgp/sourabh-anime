# S1-28 (PUMP, 48 f)

Start 2026-11-13 20:21. End 2026-11-13 20:45. Output `render/cuts/S1-28.mp4` (1920x1080, 24 fps, 48 f). cutcheck: PASS every row
WITH the woman layer marked `free` (`cutcheck.txt`). Without `free`: "one base" and "print" FAIL at f6, 18, 30, 42 (the two
drawings share little line art, r about 0.19). Build: `b1.py` (handle-free plate, the two states), `build.py --render`.

## Images: 3 used, budget 2 (+1 allowed extra). Codex quota 12% before and after
| # | File | What | Used |
|---|---|---|---|
| 1 | `woman-key-raw.png` | Pump woman (pilot S1-42 look), handle up, 2.3x crop (970,300)-(1630,740) | yes: UP state |
| 2 | `stroke-sheet-raw.png` | 2x2 sheet: up, mid, down, mid with water | NO: every cell redrew her saree (pallu border and skirt moved about 20 master px), even the kept cell |
| 3 | `down-edit-raw.png` | EXTRA: single in-place edit of image 1, handle down + full stream (card fallback 1) | yes: DOWN state |

Extra image, why: the sheet failed the card's fallback test (saree changed); fallback 1 = single in-place edits. Only one fits
the budget, so DOWN only, and the cut uses fallback 2 (up / down, 12 f each, with water).

## Method per moving part
- Focus: the pump stroke (handle down = water). The DOWN edit also redrew her body from the hips (skirt about 10 master px
  wider, pallu folds moved; feet and sandals identical). That is the second fail on this drawing: no third edit. The swap is a
  whole-figure swap, marked `free`. Picture: at full screen it reads as her bending into the push; the feet never move.
- Plate: `plate-nohandle.png` = the plate with the painted handle replaced (feathered band) by the DOWN edit's sky,
  tone matched plus a local low-frequency correction from the sky around the band. Each state carries its own handle up to
  the pivot bracket.
- Woman: ONE figure layer, states up / down: up f0, down f6, up f18, down f30, up f42 (down on the squeak frames f6, f30).
  Matte = rembg + difference, limited to the woman, the handle sweep and nothing of the pump, bucket or pad.
- Water: its own layer (not a figure), the full stream from the DOWN edit, on with the down drawing.
- Contact shadow: multiply layer under the sandals from the key drawing. Kit: mist band (`S1-27/kit27.py`), smoke thread
  (kit steam) above the house roof. CAM: creep 1.00 to 1.02 centred, linear.
- Library note: `s1comp` kit steam copies steam-0..3.png from `assets_from` when given; copied them into `assets/`.

## Eye check (10 questions, `chk-crops.jpg` 1:1 at f5 6 17 18, `chk-strip.jpg`)
1 pass (pilot woman, head covered, same size both states). 2 pass (left of the bucket, back to us). 3 pass (handle up/down,
water only on down, bucket in place). 4 pass (padlocked door as painted). 5 pass (no face, no braid, no flutter). 6 pass.
7 pass (both hands on the handle end, handle joined to the bracket). 8 pass (sandals on the pad). 9 see open issue 1.
10 pass (gate 0 px).

## Open issues
1. Saree folds and pallu border change between UP and DOWN (whole-figure redraw, feet hold). RED for the creator: fixing it
   needs more images (single in-place edits of the arms only, or the GIF approach) than the card allows.
2. Two states only (card fallback 2), no mid drawings: the stroke is a 12 f toggle.
3. Water appears and stops at once with the drawing (no thin-stream state).

## Round 1 (fixer, 2026-11-13, rows 1 to 3 of `prod/cuts/check-F2F5.md`)

Output: `render/cuts/S1-28.mp4` (1920x1080, 24 fps, 48 f). cutcheck: PASS on every row (`cutcheck-r1.txt`), woman layer
`free` (a new drawing per swap; print shuffle on the saree accepted by the orchestrator). Build, in order: `r1a.py`
(sheet template), `r1b.py` (guides), `r1c.py` (register + measure), `r1d.py` (plate fix), `r1e.py` (layers),
`build_r1.py --render`; look: `look_r1.py` (`chk-r1-focus.jpg` 1:1, `chk-r1-strip.jpg`). Working files `/tmp/s1lib/r28/`.
Round 0 files are untouched (`build.py`, `woman-up/down.png`, `water.png`, `down-edit-raw.png`, `stroke-sheet-raw.png`
are now unused: delete list for the orchestrator).

### Images: 8 used, budget 10. Codex quota 12% before, 12% after
| # | File | What | Used |
|---|---|---|---|
| 4 | `pump-sheet-raw.png` | GIF approach guide: 4x4 sprite sheet, two full strokes on the locked camera (template `pump-sheet-template.png` = the key's action region in all 16 cells) | yes, as the pose guide only; cells registered on the pump column to 1 to 2 px (`guide-NN.png`) |
| 5 to 11 | `edit-02..08-raw.png` | In-place edits of OUR key (image 1) with the sprite cell pasted at our place (image 2): handle 28 up, 14 up, level, 15 down, 5 down, 12 up, 28 up, water state per pose | 02 03 04 06 07 08 yes; 05 NO (its bottom pose reached 338 key px from the pivot, past any rigid handle; 06 is the bottom) |

### What changed, per failed row
| Row | Fix |
|---|---|
| 1 handle a different object | ONE handle: cut once from the key (bar = the key's own cross-section colour profile along the length, 34 plate px thick with outlines; end cap = the key's cap, her fingers replaced by the mirrored cap), 245 plate px pivot to cap. Every drawing gets the SAME pixels rotated about the hinge collar centre (2806, 899) only, under the woman and behind the collar. The edits' own handles are cut out of the woman matte (they ran 234 to 338 key px long). Angle per drawing = pivot to the middle of her hands: 40.2 (key), 29.8, 9.6, -2.8, -10.6 (bottom), 9.5, 27.0 degrees above level |
| 2 two stills flipping | 7 drawings per stroke on twos: key f0, 29.8 f2, 9.6 f4, level f6 (squeak), bottom f8 to f13, 9.5 f14, 27 f18, key f22 to f25; stroke 2 the same from f26 (bottom f32 to f37). Push down 8 f, return 14 f. Her arms, shoulders, back and head move with the handle; she bends from the hips at the bottom; feet and hem hold. Water is its own layer with 5 drawn states: trickle f4, thin f6, full with splash f8, thinning f14, last drops f18, dry f22 (same in stroke 2) |
| 3 sky smudge at the pivot | `plate-nohandle.png`: the grey stub of the old handle and its outline on the collar's top-left repainted from the sky beside it (every non-sky pixel in a small box outside the collar circle, normalized-convolution fill, 1.5 px feather). Round 0 file kept at `/tmp/s1lib/r28/plate-nohandle-r0.png`. A big rectangle fill was tried first and showed as a flat patch at 3x contrast: dropped |

### Eye check (10 questions, `chk-r1-focus.jpg` at 1:1 on f0 2 4 6 8 14 18 22, 3x crops of every grip)
1 pass (same woman, head covered, same size; saree print shuffles between drawings, accepted). 2 pass. 3 pass (one
handle, water only while pumping, bucket in place). 4 pass. 5 pass (no face, no flutter). 6 pass (pump, bucket, pad
are the plate). 7 pass (both hands on the handle end in every drawing; the bar runs through the middle of her hands).
8 pass (feet locked on the pad). 9 pass (one figure layer, no double). 10 pass (gate 0 px; collar clean at 1:1).

### Open points for the checker
1. In the drawings where she grips 40 px short of the end (f4 to f17) the cap end sits behind her arms and body; only
   the bar shows past her hands toward the pump.
2. Small sky notches 3 to 5 px wide at the lower thumb in a few grips (where the drawn bar sat under the thumb): seen
   only in 3x crops.
3. The bucket shows water only while it pours (each drawing's own bucket surface); between strokes it reads empty again.
