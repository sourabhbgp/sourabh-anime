# Scene 3 FACES: patch for the S3 builder (v4)

Worker FACES of `ANIM-BRIEF-S3-STEP2.md`, built 2026-11-17 on the approved frames in `board/frames` and the v3 cut
(`build_slideshow_v2.py` picture, the S3 clock of `audio/S3/timing.json`). Only his face changes: the mouth on
S3-01b, the lids across the same-face picture changes, one slow tear on S3-10. No video model, no drawn in-betweens.

## Merge into the S3 build (v4)

In the v4 builder (a copy of `build_slideshow_v2.py` with the LAYERS code), after `plate()`, `render_shot()` and
any layer code that redefines them, before `main()`:

```python
sys.path.insert(0, str(PROJ / "anim/S3/faces"))
import s3_faces
s3_faces.install(globals())     # wraps plate() and render_shot(); paints the PLATE before the camera crop
```

The paint goes on the plate in plate px, so the push, the joins and every layer drawn in `render_shot` (phone glow,
rain shadows) sit on top of it as before. Nothing in the timing json changes; blinks are not counted as changes.
It works at 24 and 30 fps: everything is timed in 24 fps frames, 30 fps uses the covering 24 fps frame (`f24()`).
A builder made another way can call `s3_faces.paint(plate_name, t, pil_rgb)` (returns None when nothing changes).
If the cut moves, edit `EVENTS` (lids), `lipsync/states.json` (`make_states.py`) or the tear times in `s3_faces.py`.

## What it does (S3 clock)

| Time | Plate | What | Why |
|---|---|---|---|
| 2.875 to 5.425 (shot 2) | S3-01b | his closed mouth pasted on the whole shot; lip flap 3.42 to 4.58 | the plate's mouth is drawn open (teeth): it must never show in silence |
| 3.35 to 4.66 | S3-01b | "Haan maa, rakh do.": 0 closed, 1 slight, 2 small aa, 3 small o (`lipsync/states.json`, f75 on) | `scripts/lipflap.py` on `audio/S3/stems/voice.wav`; M of "maa" closes 3.58; "o" only on "do"; never open over 4 frames |
| 9.79 to 10.25 | S3-03 > S3-03c | eyes close on the wide (half 9.79), shut under the whole 8-frame soft cut (f236 to f244), open on the close: half 10.21, open 10.25 | same face, two drawings: no doubled eyes in the dissolve. They close on the last of her laugh and open on her "Sun na" (10.18) |
| 26.13 to 26.25 | S3-07a > 07b | natural blink (half, closed / closed, half), the HARD swap 26.20 inside it | his eyes lift to A while the lids are shut |
| 31.58 to 31.71 | S3-08a > 08b | the same, the HARD swap 31.64 inside it | the ONE smile arrives as his eyes open |
| 37.875 to 38.04 | S3-10 | one slower blink (half, closed x3, half) after the held breath 37.35 | the wet eye changes inside it: the tear spills over the lid |
| 37.80 to the cut | S3-10 | one small bead wells at the gold eye's lower lid (his right eye, picture-left) 37.80, slides from 38.06, slowly, straight down the cheek through the moonlight streak, clear of the hair strands; nearly at the end of its path at the cut 39.6 | Scene 1's tear method (`anim/S1/cryface/`): painted bead, highlight upper left, darker lower rim, faint wet trail; cool night colours |

**Not done, on purpose (push back welcome):**
- **S3-07b > 07c (27.45): no blink.** The two drawings have the same face (0 px shift, 5.9 mean grey error = noise);
  only the hand and the glass change, so a blink there is an idle blink (as Scene 2's 14a > 14b).
- **Slow blink on S3-03c: off** (`SLOW_03C = False`, drawn and ready at 11.67 between "aaj" and "soch"). His eyes
  already open on her first word at 10.21; a second blink 1.5 s later on the same face dilutes it, and the brief
  allows it only "if it helps". Set `SLOW_03C = True` to try it.
- **S3-11: no tear.** Only his chin shows there, at another size; a tear would have to be invented in a new place.
  The S3-10 tear is still sliding at the cut, which reads as continuing.
- S3-05: no blink (no picture change there; REPORT-v2's 18.4 was an idle blink).

## Files

| File | What |
|---|---|
| `s3_faces.py` | the patch: `EVENTS`, the lip chart reader, the tear, `install(globals())`, `paint()` |
| `boxes.json` | face crop per plate, `[x, y, size]` in plate px |
| `lids/<plate>-him-<half or closed>.png` | RGBA lid patches at the face crop size; alpha = feathered eye mask (S3-03, 03c, 07a, 07b, 08a, 08b, 10) |
| `mouths/mouth0..3.png`, `mouths/box.json` | RGBA mouth patches (closed, slight, aa, o) for S3-01b at box (210, 450), 240 px |
| `lipsync/states.json`, `make_states.py`, `cut_mouths.py` | the chart and how it is made; the mouth cutter |
| `align_lids.py`, `fits.json` | fit of each lid edit to its crop (all scale 1.000, shift 0), eye boxes, tone match on a ring |
| `crops/`, `raw/`, `jobs-faces.json`, `raw/codex-images.jsonl` | the face crops, the 15 Codex edits (fresh chat per edit, 1:1), the jobs |
| `check_faces.py` | renders every changed frame on the v3 builder, patched next to unpatched, and the test clips |
| `work/strip-<fps>-<event>.jpg`, `test/T1..T5-*.mp4` | the checks (strips at 24 and 30 fps; clips at 24 fps with the music mix) |

## Checks

All on the real builder (`build_slideshow_v2.py`, v3's picture) with the patch installed, by `check_faces.py`:
- **Every changed frame, patched next to unpatched, at 24 and 30 fps** (`work/strip-24-*.jpg`, `work/strip-30-*.jpg`):
  lip (3.30 to 4.75), the 10.00 cut (both sides), 26.20, 31.64, the tear (37.70 to 39.60). The state on each frame is
  printed on it. At 30 fps every swap frame shows the right plate with the right lids (closed on both sides of
  each swap; never an open eye of the old drawing over the new one).
- **Nothing changes outside the face boxes:** 123 frames (24 fps) and 155 frames (30 fps) diffed against v3, 0 pixels
  changed outside the face or tear box (`work/outside.py`).
- **Lid edits:** all 14 fit their crop at scale 1.000, shift 0 (median error 1.9 to 3.6); tone matched on a ring;
  `work/look-<plate>-him.png` = open, half, closed at 3x. Same face, same hair strands; S3-10 keeps its wet lower lids
  closed; no tears added on the dry faces.
- **Mouths** (`work/mouth-check.png`, `mouth-check-zoom6.png` at 6x): registered at scale 1.0, shift 0; the mask was
  widened once (a ghost of the plate's open mouth corner showed at the first size: fixed). Small, flat, no smile, no
  teeth except a hint on "aa". Closed in every silent frame of the shot.
- **Tear** (`work/tear-zoom.png`, 2x crops on the output): wells on the lid 37.80, visible under the closed lid at
  37.96, on the rim 38.08, slides with a continuous faint wet line, about 8 x 11 px on the 1080 frame, still moving
  at the cut. It is a glint at full phone size, not readable at the 1/8 thumbnail (`work/phone-row.png`): small, as
  the brief asks. `BEAD` in `s3_faces.py` makes it bigger if wanted.
- **Clips** (24 fps, the v3 music mix): `test/T1-lip.mp4`, `T2-cut1000.mp4`, `T3-swap2620.mp4`, `T4-smile.mp4`,
  `T5-tear.mp4` (H.264 1080x1920 + AAC).
- Codex: 15 images, weekly limit at 40%.

## Known small points
- The aa and o mouths lower the jaw a hair: the chin outline steps by about 1 plate px where the patch meets the plate
  (visible only at 6x).
- 07a > 07b and 08a > 08b are a blink at natural speed (0.17 s) right on the swap: the swap now reads as the eyes
  reopening on the new look rather than a jump.
