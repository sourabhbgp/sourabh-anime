# Check S1-29 (wave 2 pipeline pilot), 2026-11-13

Read-only check against `prod/cards/S1-29.md`, `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` row S1-29,
`director/PRODUCTION-S1.md` (section 0, pilot notes) and `prod/masters/DOOR-M.png`.
Items: `render/cuts/S1-29.mp4` (A, one head-tip drawing) and `render/cuts/S1-29-twostep.mp4` (B, two).
Both are 1920x1080, 24 fps, 84 frames = 3.5 s (plan 84: pass). A and B are the same picture up to f73
(only encoder noise differs, mean under 1.4 levels); they differ in content only at f74 to f83.
Frame numbers are cut-local (f0 to f83). Pixels are screen px at 1920 wide unless said.

## Failed items (one line each)

| # | Cut, frames | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | A and B, f19 to f31 | Q1 | The saree is a different drawing in every leaf state L3, L4, L5, L6 and again in the base at f31: the pallu border changes width and angle, the flowers sit in other places, the pleats change, the pallu end hangs free only from f28. Five prints in 12 frames. The notes name only the f28 to f31 swap. | Draw her ONCE for this stretch (the base), and let the sheet carry only the leaf plus her picture-right arm and hand as a part edit over the base. Or hide her body behind the leaf until the leaf is past her. |
| 2 | A and B, f19 to f31 | Q7 | She travels about 65 px to picture right (body centre about x 1570 at f19 to about x 1636 at f31) over five drawings, and in every one both feet are flat, together, in the same pose. No foot ever leads. She slides to the middle of the doorway. | One of the states needs a real step (one foot ahead, weight on it), or she is drawn already at the middle from f19 and only the arm follows the leaf. |
| 3 | A and B, f31 to f55 | Q8 | Feet about 20 px above the sill line, on flat near-black: no floor inside the room, no contact shadow, nothing under her. She hangs in the dark. The card puts the feet ON the sill line (y about 665); the stage sheet asks a dim WARM room with a soft wedge of light on the floor. | Tone the open-room fill warmer and lighter at the bottom so a floor reads under her, add a small contact shadow under the feet, or place her on the sill from f31. |
| 4 | A and B, f56 to f68 | Q7 (card item 5) | The step is the whole figure, print and pose unchanged, moved down about 14 px and 1% bigger at f56, f60 and f64, each held 4 frames. Feet stay flat and together and end with the toes over the sill lip. See verdict (a). | See verdict (a). |
| 5 | A f74 to f83, B f80 to f83 | Q5 (card items 7 and 10) | In the 12 degree head the eyes are lowered and look DOWN to picture left (lids dropped, pupils low). The card says the eyes stay LEVEL at the joint and "no look down at the mats yet": the eyes drop inside S1-30. The 6 degree head (B, f74 to f79) is close to level. | Keep the 12 degree head but paste the base eyes and lids (features only, registered), or end the cut on the 6 degree head. |
| 6 | A and B, f31 to f83 | Q10 | A soft warm-brown halo sits around the loose hair and beside the neck at picture left: the base drawing's brown room left in the soft matte, now on a near-black room. Faint at 1x, clear at 3x. | Fix item 3 first (a warmer room hides most of it); otherwise decontaminate the hair edge of the matte. |

## Counts per question (2 renders, same picture to f73)

| Q | Result | Note |
|---|---|---|
| 1 person, parts, print | FAIL 1 | Face, grey bun, maroon blouse at picture left, pallu on picture right, green bangles, dry eyes: right. Print: item 1 |
| 2 place, facing | pass | Gap at the picture-left edge, then middle of the opening, facing us, looking out to picture left, arms down from f28 |
| 3 props | pass | His plate empty, brass lota in front of it, both mats, her mat bare, no food, no steam, no wet ring added |
| 4 door | pass | Hinge picture right, leaf swings inward, free edge always shorter, gap at picture left, leaf never over the verandah or over her, door ring kept as painted. Ajar L1 + L2 = 4 f, not held. Open = plain opening. Her picture-right hand on the free edge f17 to f22 |
| 5 forbidden, missing | FAIL 1 | No hand on the frame, no tears, no hem or hair flutter, nothing new on the floor. Eyes: item 5 |
| 6 set, framing | pass | Whole DOOR-M. Camera measured on all 84 frames: zoom 1.012 to 1.082, even steps, no jitter, drift toward the door. The card says 1.073 at the end: 0.9% more push than S1-01, noted, not a fail |
| 7 body | FAIL 2 | Items 2 and 4. Hands joined, neck joins clean at f74 and f80 |
| 8 floor levels | FAIL 1 | Item 3. From f64 the toes rest on the sill lip: reads as standing |
| 9 double head, ghost | pass | Head swaps at f74 (A, B) and f80 (B) sit on locked shoulders, no ghost, no double head. No dissolve anywhere |
| 10 plate | FAIL 1 (small) | Plate under the camera is steady on every frame in roof, lane, post, mats, floor, right wall (residual flat, no step at any swap). Door rectangle: no seam. Leaf shadows stay on the wall, soft, no edge. Bulb steady. Halo: item 6 |

Length: 84 f against plan 84: pass. Timing against the card: closed f0 to f14, door f15 to f30, hold f31 to f55,
step f56, f60, f64, stop f68, head f74 (and f80 in B): as planned.

## Verdict (a): step or glide

A glide. Three equal moves at an even 4-frame beat, with nothing in the drawing changing (feet flat and together,
hem still, shoulders level, arms still), read as a cut-out being lowered in three ticks. Two things make it worse:
before the move she already stands on nothing (item 3), so "down" has no floor to read against and looks like
sinking, not coming forward; and the even beat is the "stairs" that PRODUCTION section 0 forbids.
What a step needs at this size: one drawing with one foot ahead on the sill and the hem swung over it, then the
other foot beside it, with a small head dip on the weight frame. That is a part edit (hem and feet only) of the
base, so the print holds. If there is no budget for it, use the card's fallback: no step, she stands on the sill
from f31 and only the head tips. That also removes item 3.

## Verdict (b): one head-tip drawing or two

B (two drawings) is better on screen. In A the head goes from level to 12 degrees in one frame and then sits for
10 frames: it reads as a pop, then a held pose. In B the 6 degree head is a true in-between (same hair, same
shoulders), the head is still going down at the cut, and S1-30 picks up a head "a little down" in motion. B also
keeps the eyes near level for 6 of its 10 frames (item 5). B's gate FAIL ("planned swaps" at f74 and f80) is the
gate's 400 px floor, not the picture: both swaps are plainly there on a frame step. Use B, with item 5 fixed on
its last drawing.

## Files opened

- `prod/cuts/BRIEF-check-wave.md`, `prod/cuts/S1-29/NOTES.md`, `prod/cards/S1-29.md`, `prod/cuts/S1-29/spec.json`
- `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` (rows S1-28 to S1-30), `director/PRODUCTION-S1.md` (section 0,
  rows S1-29, pilot notes), `video/s1-prod/s1-29/spec.json`, `video/s1-prod/s1-29-two/spec.json`,
  `video/s1-prod/s1-01/data.json` (camera), `render/cuts/S1-29-cutcheck.json`, `render/cuts/S1-29-twostep-cutcheck.json`
- `prod/masters/DOOR-M.png` (full size), `prod/cuts/S1-29/assets/plate.png` (measured against every frame)
- `render/cuts/S1-29.mp4`: all 84 frames extracted; full size f0, f45; door region at 1x for f14, f15, f16, f17,
  f19, f22, f25, f28, f30, f31, f32, f55, f56, f60, f64, f68, f73, f74, f83; feet at 3x f55, f64; head at 4x f73, f74;
  wall at 1x f0, f83; camera fit and plate residual on all 84 frames; frame-to-frame change on all 84
- `render/cuts/S1-29-twostep.mp4`: all 84 frames extracted and compared with A; door region at 1x f73, f74, f80,
  f83; head at 4x f74, f80
- Not opened at full size: the raw sheets (`base-raw.png`, `leaf-sheet-raw.png`, `head-sheet-raw.png`), `chk/*.jpg`.
  The check was made on the renders, where every used drawing appears.
