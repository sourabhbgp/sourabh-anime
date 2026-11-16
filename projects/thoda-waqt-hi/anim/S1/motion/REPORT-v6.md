# Scene 1 motion v6 (2026-11-16)

v6 is v5 (the approved FINAL) plus Sourabh's two fixes. `build_motion_v6.py` imports v5, then patches the blink and the
end timing. Outputs: `anim/S1/S1-motion-v6.mp4` (24 fps) and `S1-motion-v6-30fps.mp4`, top of `watch.html` as
"Scene 1 FINAL (v6): the angle change inside a blink".

## 1. The 6.35 angle change inside a blink

- **Four eyelid drawings.** Codex image edits of each plate's face crop (`anim/S1/blink/jobs-blink.json`, fresh chat
  each): S1-02a half and closed, S1-03c closed and half. Only the upper lids changed. Closed = a lash line, wet lashes,
  soft crease; half = the lower iris shows in its own colour (gold on picture left, brown on the right). No tears added.
- **Registration.** Codex kept the crop exactly in place: scale 1.000, shift 0 (`blink/align_blink.py`, `fits.json`).
- **Paste.** Only two feathered eye ellipses are pasted (`blink/S1-02a-*.png`, `S1-03c-*.png`, `boxes.json`). They go
  on the plate before the mouth, drips and camera, so they ride the push.
- **Timing (24 fps frames).**

  | Frame | Time | Picture |
  |---|---|---|
  | 150 | 6.25 | 02a open |
  | 151 | 6.29 | 02a half |
  | 152 | 6.33 | 02a closed |
  | | 6.35 | HARD cut, no dissolve |
  | 153, 154 | 6.38, 6.42 | 03c closed |
  | 155 | 6.46 | 03c half |
  | 156 | 6.50 | 03c open |

  His first word is at 6.71. At 30 fps the same windows give 1 half, 1 closed, 3 closed, 1 half.
- **Check, every frame 5.9 to 7.0 at full size** (`work/v6/frames-24/`, `blink-strip.png`, `cut-full.png`).
  - There is no double face.
  - The lids are clean, with no seam at the ellipse edge.
  - Across the cut the closed lash lines land within about 5 px of each other, and the camera push runs through.

## 2. Shot 14 holds the grip; the time comes out of shot 15

- **Shot 14.**
  - The grip ga to gb is a hard swap at 30.75, as in v5.
  - The gripped hands (gb, with the tear bead) then hold for 1.75 s.
  - The soft 0.26 s join to S1-08c4q now runs **32.50 to 32.76** (it was 30.85 to 31.11).
  - The push keeps v3's speed through the hold, ending at zoom 1.0616.
- **Shot 15.**
  - The face is held still with lips pressed.
  - The ONE catch open-close stays at 33.54 to 33.71.
  - The creep starts at 1.00 and still lands on 1.0189 at 34.67, with v3's slope at the cut (the Scene 2 match).
- **Tear 1.**
  - It forms at 32.78, after the face is fully in.
  - It starts halfway down the old wet tear line. The path is shortened instead of sped up, so the slide speed is v5's
    (0.75 s for half the line).
  - It pauses, runs along the jaw, swells at the chin and leaves the chin at **34.45**. It has fallen out by 34.67.
  - Tear 2 (38.3) is unchanged.
- **Check, every frame 30.0 to 34.7** (`work/v6/end-a.png`, `end-b.png`, `tear-strip2.png`, the phase table from
  `bead_track`).
  - The hold has no jump, and the bead stays on the hand.
  - The join shows no double face once it is done (32.76).
  - The catch shows at 33.58 to 33.67.
  - The tear moves at most 5 px a frame on the cheek and jaw.

## Checks on the files (`check_v6.py` -> `work/v6/checks.txt`)

- **Files.** 24 fps: 952 frames, 39.67 s. 30 fps: 1190 frames. Neither has a frozen stretch over 1 s or any black.
- **Encode.** The MP4 matches the full-size PNGs checked above in both windows (worst mean difference 2.58, encode
  noise).
- **Everything else is unchanged from v5.** Outside the two fixes, v6 against v5 has mean difference 1.44 over 850
  frames. The one high frame, 15.4 at 30.875, is v5 already starting its old join there while v6 still holds the hands.
- **The 30 fps blink** (`work/v6/blink30.png`) reads: open, half, closed | cut | closed x3, half, open.
