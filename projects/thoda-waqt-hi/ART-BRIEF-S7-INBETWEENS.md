# Brief: S7 kitchen reach > tap > bite as DRAWN IN-BETWEENS (worker "kib", Opus). Never call the advisor. Do not commit.
Sourabh (21:15) rejected the video-model kitchen motion (lip sync off, picture vibrating). He wants in-between
DRAWINGS between the approved keys; the motion does not need to be fluid. Keys (FINAL, approved):
`anim/S6-S7/kitchen/frames/P1.png` (palms up, "Dho liye!", she stirs), `P2.png` (right hand pinches, ladle taps his
right wrist, "Chal hat!"), `P3.png` (same right hand at his mouth, her hand on the ladle). Registered versions
`P2-reg.png`, `P3-reg.png` (same camera as P1) are in that folder if the previous worker saved them: use them, or
register P2/P3 to P1 yourself first (static set must line up pixel for pixel).
Read: `anim/S6-S7/kitchen/PHYSICS-BLOCK.md` (paste the set + contact rules into every prompt), NOTES-SOURABH-v2.md,
memories inbetween-method, gif-approach, head-locked-features-only, hands-full-size-check, hand-thumb-side-rule,
closeup-same-set-scale, cut-before-redraw; skills reel-art, continuity-check. Timing: `audio/S6-S7/timing.json`
(+ `timing-v3.json` if present): "Dho liye!" 9.4-10.37, reach 10.4, tap ~10.9, "Chal hat!" 11.0-11.99, bite 11.7.
1. Drawings: P1 > IB-r1 (his right hand leaving the palms-up pose, coming down toward the kadhai) > IB-r2 (hand at the
   kadhai, fingers closing on a potato; her ladle lifting) > P2 > IB-b1 (hand with the potato rising halfway, ladle
   going back into the kadhai) > P3. Four in-betweens. Each one an edit of the registered key before it, ONLY his right
   arm/hand and her ladle arm change; both heads, faces, bodies, legs, the set, light: pixel-identical to the key
   (paste them back from the key after drawing so nothing else moves). Fresh image job per drawing.
2. Check each at full size (hands: 5 fingers, thumb side, on surfaces; ladle in her hand; nothing through anything).
   Redraw a failed one as a NEW job.
3. Timing: held drawings, each 3-4 frames at 24 fps (on threes/fours), contacts on the sounds; P1 holds through
   "Dho liye!". Faces: the keys' own faces with the existing lip-sync mouth states (his "Dho liye!", her "Chal hat!"
   from `anim/S6-S7/REPORT-v2.md` charts / `moves/kitchen/faces/`), mouths only, head locked: no vibration anywhere
   (static set, static heads; only the drawn arm changes between drawings).
4. Put the 4 in-betweens + keys in order on `anim/S6-S7/kitchen/inbetweens.html` (:8771) and a short preview
   `anim/S6-S7/kitchen/kitchen-ib-preview.mp4` (9.0-12.6 with sound), report "in-betweens ready", STOP for his yes.
5. After his yes: deliver frames + chart + a hook for `build_s6s7.py` (`hook.install(B, only=["kitchen"])` style, as
   `moves/kitchen/` did) and tell nothing else; worker build67 renders. Report in 2 lines.
