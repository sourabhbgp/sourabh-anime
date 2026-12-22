# Scenes 3 and 6 with their new lines (2026-12-22). Silent: `S3-r3.mp4`, `../s6bed-r3/S6-1-r3.mp4`; with sound: the same names + `-sound`
**Weak spots first**
1. **Not watched playing with sound by anyone;** lips were read as stills against the voice level of each frame, no independent QA.
2. **Scene 3, 6.90 to 7.13 (the f of "fail"):** the set has no f mouth, so his lips are simply shut for 7 frames.
3. **Scene 3, 6.73 to 6.77 (the m of "mein"):** lips shut for only 2 frames; quick, may read as a flicker.
4. **Bed, 6.80:** his lips open one frame (0.03 s) after the voice starts, because the last step of the returning smile is on that frame and had to stay.
5. **Scene 3:** the slow push is still 6 % in all, over 18 frames more, so shot 2 creeps a little slower; its first and last framing are as in round 2. Old weak spots of the shawl and the lean remain (`../s3r2/REPORT.md`).
**What was done** (no new drawings, `video/film/` untouched)
6. **Scene 3: 426 frames, 14.20 s, as the sound.** New lips from 4.33 to 7.97 on "Papa... agar entrance mein fail ho gaya toh?" from his four approved mouths; blink at 5.27 kept. From the end of the question every drawing comes exactly 18 frames later; the cut is at 11.60 (frame 348), LIPS and blink moved with it. Up to 4.17 the same drawings and camera as round 2.
7. **Bed: 300 frames, 10.00 s.** Both rounds rendered again and compared pixel for pixel: **292 of 300 frames identical.** The 8 others (205, 206, 214, 215, 220, 221, 225, 227; 6.83 to 7.57) differ only in one box of about 90 x 38 px, his mouth. "Subah baat karta hoon." is untouched.
**Checks:** lips frame by frame, 3 frames each side of both cuts in scene 3, no flash, no black, no exact repeat, h264 1080x1920 30 fps bt709.
**For the join:** scene 3 is 18 frames longer, so everything after it in the film moves 0.60 s; the bed keeps its length. Rebuild: `work/render.sh CACHE` (choose new output names, it never overwrites).
