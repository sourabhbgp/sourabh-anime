# Fix: shot 03 lip sync (Sourabh: "the lip sync is completely off" on the boy in the chair), 2026-11-27

Do not call the advisor. Shot 03 (2.40 to 6.20 s, line "Mummy, aaj se is ghar ka boss main hoon!", words with times in
`audio/timing-A3.json` beat 02-boss). What is wrong now (`step2/shots/03/`): the mouth set is tiny and almost the same
shape in every drawing, two shapes show a fang, and at 4.87 the whole head is swapped for a chin-up head with an even
smaller mouth, so at phone size the mouth barely moves and the face jumps. It reads as no lip sync.

Redo shot 03's lip sync:
- Base = the approved board plate `board/frames/S1-03.png` (the big open-grin boss face). Keep the head LOCKED: no
  chin-up head swap; drop the feet kick too (keep it simple and clean).
- One new mouth set painted on that plate, at the SAME scale as the plate's own open grin (the mouth must read at
  phone size): closed (a smug closed smile), M/B (lips pressed), small open, wide "aa" (like the plate's grin), "ee"
  (wide, teeth), round "o". No fang, no teeth on the closed shapes. Only the mouth area changes (feathered paste).
- Timeline per syllable from the measured word times: "Mum-my" (M, aa, M, ee), "aaj" (aa, closed on j), "se" (ee),
  "is" (small open), "ghar" (aa), "ka" (aa), "boss" (o, then closed briefly), "main" (aa to ee), "hoon" (o), then the
  smug closed smile held to the end of the shot. Mouth closed in every gap over 0.12 s. Each drawing at least 2 frames
  (on twos), times rounded to whole frames at 30 fps. One blink in the 3.27 to 3.49 gap is welcome (lids only).
- Write it into `step2/shots/03/` (new seq.json; old drawings may stay but not be used), update NOTES.md, check every
  drawing at full size and the timeline against the voice stem. Reply with one line when done.
