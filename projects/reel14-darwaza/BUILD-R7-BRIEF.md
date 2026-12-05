# Reel 14 Darwaza r7 = r6 + QA r6 fixes, then STOP

Never call the advisor. Time box: 75 minutes. Start from `video/r6/build_r6.py`; new names only (`video/r7/build_r7.py`
> `video/r7/hook-s4-r7.mp4`). Read `reviews/qa-r6-visual.md` and `reviews/qa-r6-audio.md` fully. Same rules as r6
(one camera RATE, hard cuts where a face changes size or a pose changes, dissolves only for time/place, no face-over-face).
Use the LATEST Studio versions: S3-01a, S3-03a, S4-01a (braid), S4-02c-i1/i2, S4-03c-h1/h2/h3, S4-03b (features only).
Picture:
- #1 scene 2: drop the S2-00a-up > S2-00b-up dissolve; end the walking shot ~7.9 s (frame 237) and hard cut to the
  over-her-shoulder door shot with the bolt sound on the cut (S2-00b-up unused). Keep the mum fade-in at the shot start
  only if it is on an EMPTY plate (no ghost of two figures).
- #3 his head: 02c > i1 > i2 > 02a on twos, ending as "Mummy!" starts. #4 her hand: 03c > h1 > h2 > h3 on twos (~0.25 s)
  just after "Pahunch gaya" ends, then 03a with a 12-frame features dissolve on the face (hide the small head/braid
  difference inside it). #5: 03a > 03b as a 10-12 frame features dissolve.
- #8 S3 > S4: 12-frame dissolve starting on her held face (no leaves across her face for long). #9: fade the shot-1 jet
  out over the first 4 frames of the 1 > 1b dissolve, and keep 1b's jet solid only after the lane ghost is gone.
- #17: 1b solid for ~1.2 s. #16: nudge S4-01a's push anchor 5 % up.
- Everything else as r6.
Sound: fix the 3 minors of qa-r6-audio.md (trolley thumps vs limiter, the P3 step at the end of the shoes shot, the
time-jump swell pull-down before "Mummy, flight chhoot jayegi!"); keep everything else; rerun `mix_r6.py` logic as
`mix_r7.py` with the new offsets; Whisper every line.
Check (`video/r7/CHECK.md`): camera plot, every join stepped, the new in-betweens frame by frame, lip flap, safe zone,
loudness, length. Fix once. Reply: path, length, 5 lines of checks. STOP.
