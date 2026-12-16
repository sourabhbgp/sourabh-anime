# Reel 16 hook: two picture fixes, then the 5 s hook video

Never call the advisor. Load `studio`, `reel-art`, `reel-expression`, `continuity-check`, and the `reel` skill's parts on mouths and rendering. Spec:
`director/PLAN-HOOK.md` (timing table, what moves, the join, the end). Audio is FINAL: `sound/hook/hook-C.wav`, do not touch it. The SAFETY block binds.
Sourabh okayed H1 and H2 with exactly these two fixes (2026-12-15):

## 1. Fixes
- `H1-01`: her eyes are dark brown like `S0-sister`, not grey. Eyes only, keep the look down, the glassy shine and every other pixel.
- `H2-01`: camera closer. The phone and Papa's hand with the ball fill the frame, close together; no rug, no floor, as little empty table as possible.
  Phone about 40 % of the width, hand at least 28 %. Mummy's hands may stay partly in frame at left. First try a tighter crop or an extension of the
  present picture; if it goes soft or the gap stays large, redraw with H2-01 and the approved refs. Same table, clothes, ball, light as H1.

## 2. Animate (held drawings and layers, no video model, no warps)
- Split the phone to its own layer. It shivers and creeps on each buzz of the REAL audio (measure the buzz times in the wav); the glow pulses. "Result" in clean type.
- H1: her mouth follows the real take on a locked head (about 5 mouth drawings, features only, dry sad corners); eyes lift to Papa on "Papa...", wait, go back
  down to the phone; one blink in the wait. Papa: one slow blink, nothing else. Push 1.00 to 1.04, eased.
- H2: the words go on off screen. Nothing reaches. One slow breath in Papa, dust in the window light if it reads. Push 1.00 to 1.05 ending on hand and ball.
- Cut H1 to H2 where the real take starts "result" (about 1.8 to 1.9). Hard cut at 4.0 with the sound; then black with plain white "100 din pehle" to 5.0, in
  the safe box.
- 1080x1920, 30 fps, H.264, AAC. Output `video/hook/hook-r1.mp4`. New file name for every later render.

## 3. Check, then report
Frame strip of every mouth change against the sound; the whole clip at phone size; no jump in head, hair or bat when a mouth or eye changes; no seam round the phone;
hands correct; no black or repeated frames before 4.0; loudness unchanged; text inside the safe zone. Fix what fails.
Write `video/hook/REPORT.md` (max 15 lines, honest weak spots) and a contact sheet `video/hook/strip-r1.jpg` (about 12 frames with times). Reply only with the paths.
