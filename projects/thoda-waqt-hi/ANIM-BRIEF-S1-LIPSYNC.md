# Anim brief: Scene 1 lip sync on his line (shot 4, S1-03c and S1-03d)

Worker agent (lip sync). Never call the advisor. Do not commit. Load the skills `reel-art`, `reel-expression` and
`reel-qa` first. Work only in `projects/thoda-waqt-hi/anim/S1/` (new folder `lipsync/`) and `board/work/` for images.

## What and where

- His only line in Scene 1: "Tumne kaha tha... kabhi chhodkar nahi jaogi." `audio/S1/voice/03-him.wav`, placed at
  6.456 s in the scene (voice from 6.708, ends 10.136; `audio/S1/timing.json` is the timing master).
- On screen while he speaks: shot 4 = `board/frames/S1-03c.png` 6.35 to 8.70, an 8-frame blend to `S1-03d.png`, which
  holds to 9.70 (`anim/S1/S1-TIMING-vA.md`, shot 4). From 9.70 the shot is his hand (S1-03ha): no mouth there, so the
  words after 9.70 are not lip-synced. Her lines are all off screen (the camera is on him): no lip sync for her.
- Base video: motion v3 (`anim/S1/S1-motion-v3.mp4`, built by `motion/build_motion_v3.py`, which patches v2). Build v4
  the same way: a `motion/build_motion_v4.py` that only adds the mouths to shot 4. Rain, wind and push stay as they are.

## How he speaks (sets the mouth size)

Soft, low, steady, pain held in. Not crying and not trembling. Mouth openings are SMALL: closed, slightly parted,
a small "aa" and a small rounded "o". Never a wide-open mouth, never teeth bared, never a smile shape. The jaw barely
moves; the rest of the face (eyes, brows, wet hair, drips) stays exactly as on the plate.

## Method (existing tools; lessons from past reels)

1. Mouth drawings come from Codex image (`scripts/codex_image.py`), one FRESH chat per plate, off that plate's face
   crop (`scripts/align_mouths.py crop`). Ask for a 2x2 grid: closed (true closed lips, relaxed), slightly parted,
   small "aa", small "o". Give it the exact spoken words and the "soft, held-in" note. Head, eyes, hair locked: only
   lips and jaw change. Then `align_mouths.py cut` to aligned RGBA mouth patches (mouth area only, soft edge).
2. Mouth states per frame at 24 fps: `scripts/lipflap.py audio/S1/voice/03-him.wav 24` shifted by the line's start
   (6.456 s), with its rules (mouth leads the sound by one frame, closed in the pause after "tha...", each shape held
   at least 2 frames, never open more than 4). Map its states 0..3 to closed / slight / "aa" / "o" by the vowel heard
   ("Tumne", "jaogi" = rounded "o"; "kaha tha", "chhodkar" = "aa"); write the chart to `lipsync/states.json`.
3. Paste on the PLATE before the push/motion transform, so the mouth moves with the face. During the c to d blend
   (8.70, 8 frames) both plates carry the same mouth state.
4. Check, before anyone sees it: a strip of the mouth area for EVERY 2nd frame of shot 4 at full size
   (`lipsync/strip.png`), and look at all of it. Fail if: ghosting or a smeared closed mouth, a double lip line,
   skin tone patch edges, open shapes that look alike, an open mouth frozen in a pause, the mouth drifting off the face
   during the push. One fix round if needed (redraw the failing shape in a fresh chat), then report.

## Output and stop

- A short test first: `lipsync/S1-shot4-lipsync-test.mp4` = 5.9 to 10.2 s of the scene with the final audio, plus the
  mouth grids and `strip.png`. STOP there and report in 3 lines (what was drawn, strip result, file paths). The
  orchestrator shows it to Sourabh; the full v4 render comes only after his OK.
