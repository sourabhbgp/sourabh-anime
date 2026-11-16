# Anim brief: natural eye blinks in Scene 1 and Scene 2 (him and Mom)

Worker. Never call the advisor. Do not commit. Load `reel-art`, `reel-expression`, `reel-qa`. Work in
`anim/blinks/` as PATCH modules (same way as `anim/S1/blink/`, which already did his 6.35 s angle-change blink).

## Sourabh (2026-11-17)
"Add an eye blink where it is needed, in Scene 1 and Scene 2, for both the son and Mom." Faces held still too long
with open eyes read as frozen pictures.

## Do
1. List every shot where a face's EYES are visible and held more than about 2 s: Scene 1 = `anim/S1/S1-motion-v10.mp4`
   (`anim/S1/S1-TIMING-vA.md`, `motion/REPORT-v10.md`); Scene 2 = `anim/S2/S2-slideshow-v9.mp4` (`anim/S2/S2-TIMING.md`;
   note a v10 is being built that drops S2-14c: plan for S2-16a holding that beat). Write `anim/blinks/PLAN.md`: shot,
   whose eyes, when the blinks go.
2. Rules: a natural blink about every 3 to 5 s on a long hold (not regular like a clock), 4 to 6 frames (open, half,
   closed 1 to 2 frames, half, open), never on a word's key syllable, never inside a planned stillness: Scene 1's
   stunned beat after "Ab mann badal gaya" and his eye close-ups S1-04ea/en stay unblinking if that is the point (say
   so); Scene 2's S2-12 eyes-filling shot has at most ONE slow blink (as planned there, the water line wobbles); Mom
   blinks when she looks at him (S2-13a/b at the door, S2-14, S2-16a/b/c). A blink can carry a feeling (a slow blink
   = taking it in).
3. Draw half-closed and closed LIDS for each plate that needs them (Codex image EDITS of the face crop, LIDS ONLY:
   head, hair, brows, mouth, tears, everything else locked; wet lashes where wet; eye colours: his gold eye = his
   right eye = picture left). Check each at full size against its plate (no ghost, no drift).
4. Build: Scene 1 = `anim/S1/motion/build_motion_v11.py` = v10 + the blinks (only eyes change), render
   `anim/S1/S1-motion-v11.mp4` (+30 fps), top of `anim/S1/watch.html`. Scene 2 = a patch module + README for the S2
   builder (it merges into v10/v11); do not render Scene 2 yourself.
5. Strip every blink frame by frame; no freeze over 1 s. Report in 3 lines, stop.
