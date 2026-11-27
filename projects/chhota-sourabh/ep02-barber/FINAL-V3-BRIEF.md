# Builder brief: final v3, one more look-at-the-brush shot before the pickup

Do not call the advisor. Work in `final/` (its build scripts, `timing.json`, `CHECK.md`). Load `reel-art`,
`continuity-check`.

## Sourabh (2026-11-28)
"Add 1 or 2 more seconds, from a different angle, where he is looking at the brush, before the barber picks it up.
See the reference video." In `reference/ref-reel.mp4` at 5.5 to 7.4 s (and again 15.2 to 19.1): a WIDE from the
counter, the brush big in the foreground, the customer behind it staring at it while the barber keeps cutting. That
held, quiet look is what our cut is missing between "his eyes slide to the brush" and the barber's pickup.

## Do
- Insert about 1.8 s just before the pickup: the wide with the brush in front of him, `board/frames/S1-03Wr1.png`
  (brush centre-front on the counter, the boy behind it looking down at it, the barber whole, cutting, not looking at
  him). If a closer variant reads better, the close "from the brush" `board/frames/S1-03r1.png` may follow it for
  about 1 s (your call, total added 1.5 to 2.5 s).
- Match continuity: re-do the cut hair on his face in that frame to the approved clustered map (in-place edit, hair
  only; save under `final/frames/`); his expression quiet hope, eyes open on the brush, no smile, nothing on his lip.
  Blind-check the frame ("what is the boy looking at, how does he feel?").
- Motion: a slow push in toward the brush and his face; scissors snips continue softly (the barber is busy).
  Dissolve or soft cut in, so it joins the brush insert and the pickup smoothly.
- Shift every later cue in `timing.json` (`music_in` moves too). Rebuild `final/out/final-v3-nomusic.mp4` and the
  sheet. Do not mix music (still waiting for Sourabh's song pick). Reply with one line.
