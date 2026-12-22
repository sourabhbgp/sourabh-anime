# Push hook v1 (2026-12-22): `hook-push-v1.mp4` (11.30 s, hook + 6 s of film), `hook-push-v1-alone.mp4` (5.30 s), `strip-v1.jpg`
**Weak spots first**
1. Not checked by anyone else: I looked at frames and measured, I have not heard the sound or watched it play. No fresh viewer, no independent checker yet.
2. "Not violent" is my reading only. His hand is on her arm from 1.70 to 1.93 (2 frames of touch, 5 of push), his eyes stay down on the book, the arm then goes limp. If it still feels hard, hold 1.70 longer.
3. The desk is about 90 px narrower than in approved picture 1. Pictures 1/2p and 2c had two different desks; I used 2c's for the whole shot so nothing jumps.
4. The landing is quick: eyes shut 3 frames, half open 2 (a little sleepy if paused), then wide. From 2.90 to 3.03 only the ball sits there, everything is still.
5. At 2.27 and 2.30 the plate and food change places across the cut (in the air, then on the floor).
6. The lips follow the cue times (open, round, closed), not measured against the voice sound by sound. A wide-open shout mouth was drawn and left out: it looked aggressive.
7. Small: the light patch on the floor has a slightly rough edge at 1.60 to 1.93; a dark green sliver of the book's cover shows beside the plate.
**What was built**
- Shot 1 (0 to 2.29): 14 whole drawings on one locked room; two tugs; 2p for the push, 2c for the grab. The plate is the same pixels, flat and full, until her fingers hook the rim (2.03). The old 2 is not used.
- Shot 2 (2.30): thud on the cut, plate flat by 2.70, food fixed, ball bounces and stops with its shadow. Shot 3 (3.03): slow push in, wet eyes, the lip trembles. Shot 4 (3.90): the hand trembles, his eyes go to her at 4.47 to 4.53, held to 5.10. Then 0.20 near black and film-r3 from 4.60.
- Moved by code, not drawn: ball, shadows, plate dropping in at 2.30 to 2.43, hand tremble, push in. I evened out a pale smudge on her top that is in picture 2p (the picture file is unchanged).
**Checks**
- Every drawing from 1.4 to 2.6 at full size (five fingers, feet, no doubles, plate), the ball in every frame 1.70 to 3.00. Faults found and fixed: ball stuck to her arm, rough plate rim, desk edge step.
- 3 frames each side of every cut, at small size: clean. 339 frames, 1080x1920, 30 fps, 0 flashes, no freeze over 0.4 s, black only 5.10 to 5.30. `dropout_scan` flags 28 frames: 25 are the trembling hand, 3 are inside the film part.
- Sound is r7 unchanged (match 0.9999), -12.7 LUFS, peak -1.6 dB. `video/film/` and `board/frames/` not changed. Drawings are not in Studio. Rebuild: `work/comp_ab.py`, `comp_cde.py`, `build.py`, `join.sh`.
