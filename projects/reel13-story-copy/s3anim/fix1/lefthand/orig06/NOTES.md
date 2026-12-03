# 06 her hand finds his cheek, "Thank you, beta.", thumb stroke, his eyes close (31.67-37.37), Agent C
Built by `work-c/s06.py` (patches) and `work-c/seq06.py` (timeline); preview `work-c/prev-06.mp4`. 13 drawings,
18 entries, each with a `"beat"` label (word or action) so the lead can re-time after the pauses are shortened. Every
drawing is the NEW S3-06a edited in place (outside the mattes identical, asserted max diff 1); holds 2 frames or more.

## Plate fixed first (Sourabh's note)
`board/frames/S3-06a.png` now has her hand redrawn in place (only hand and wrist, Codex crop `work-c/raw/handA2.png`,
feathered patch): palm gently cupping his left cheek, four fingers along the side of his face to the ear, thumb near
the cheekbone, bangles and burn mark kept, five fingers. Anatomy checked: we see his LEFT side (his visible eye is the
brown one) and her right side faces camera, so the back of her right hand with the thumb on top is correct. The old
plate is in `art/s3/edits/pre-hand/S3-06a.png`. The build regenerates `hd/frames/S3-06a-hd.png` (newer mtime).

## What moves
- **Her right arm (GIF-method keys, in-place edits):** low (hanging by her waist) is a Codex clean of the arm and the
  base for the reach; mid1 (hand at collar height, drawn from mid2 so sleeve, upper arm and elbow match), mid2 (hand
  just below his jaw, searching), touch (fingertips at his ear and jaw), then the plate (palm on the cheek). Zones stop
  left of her braid (Codex moved the braid 10 px; kept the plate's) and avoid the bundle.
  low 31.667, mid1 31.933, mid2 32.233 (bangle clink 32.15), touch 32.567, cheek 32.967.
- **Maa mouth (head locked):** base = plate mouth replaced by a CLOSED warm smile over one lower-face zone; shapes
  (slight, aa, ee, o) are Codex edits of that closed base, threshold mattes (one line, no ghost, no tongue).
- **Thumb stroke:** thumb slides a little toward his nose 35.40, back 35.667.
- **The boy's eyes (dry, no tears):** half 35.60, closed 35.833, closed to the cut. His head is the plate.
- Her eyes stay the plate's cloudy white, looking past him.

## Lip chart ("Thank you, beta.", voice 34.00-34.95 on the current stem; shapes lead 1-2 frames)
| from | shape | sound |
|---|---|---|
| 31.667 | closed smile | silence while the hand rises |
| 33.933 | slight | "Th-" |
| 34.033 | aa | "-a(nk)" |
| 34.200 | slight | "-nk" |
| 34.267 | o | "you" |
| 34.400 | ee | "be-" |
| 34.533 | slight | "-t-" |
| 34.600 | aa | "-ta" |
| 34.733 | slight | tail |
| 34.833 | closed smile | held to the cut |
Re-timing: shift the mouth entries with the line; keep the hand entries before the line (the hand settles before she
speaks) and the thumb + eye-close after it.

## Weak
- The thumb stroke leaves a faint lighter trace where the plate thumb was (7 frames, hard to see at phone size).
- In the low drawing the burn mark sits near her elbow instead of above the wrist (8 frames).
- low to mid1 is a big arm change in 8 frames (hanging to reaching); mid1 makes it read as a rise, not a pop.
- The "o" mouth is small (one shape, 4 frames).

## Fix round 1 (2026-12-02, Part BOY; QA HALF1-V1 VISUAL #3)
The boy faces picture RIGHT in profile, so the visible eye is his RIGHT eye = GOLD (the note above was wrong). The
iris is recoloured gold in the plate `board/frames/S3-06a.png` and in every drawing here by `work-b/fix1/gold06.py`
(originals in `art/s3/edits/pre-gold06/`; closed-eye drawings untouched; re-runnable). **Any new or rebuilt 06 drawing
(e.g. the slower reach) must be run through it:** `python work-b/fix1/gold06.py shots/06/<new>.png` (or no args for all).
