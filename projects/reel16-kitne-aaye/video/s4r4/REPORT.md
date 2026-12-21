# Scene 4, round 4: the head is 20 frames (0.667 s) shorter
Files: `S4-r4.mp4` (505 frames, 16.833 s, silent), `sound/s4/s4-r4.wav`, `video/join/hook-to-s5-r3.mp4` (2886 frames, 96.20 s, was 96.867), `video/join/join-r3.sh`. Build: `work/build_r4.py`, `work/make.sh`, `sound/s4/build_s4_r4.py`.
- Cut 1, lead-in: r3 frames 0 to 5 (0.000 to 0.200). "Mummy..." now starts at 0.15 s (was 0.35).
- Cut 2, the wait: picture r3 frames 39 to 52, voice r3 1.200 to 1.667. The wait is 0.383 s (was 0.85). The question starts at 1.233 (was 1.90).
- Film: scene 4 at 62.467 as before, scene 5 at 79.300 (was 79.967). Everything from the question on is 0.6667 s earlier.
- Push: this shot re-rendered with r3's camera, same speed, one even move. It starts 20 frames further in (about 1 % closer on frame 0); from new frame 33 each picture is r3's.
- Sound: words and takes untouched. Room, birds and children run on from scene 3 and cross over once in the wait (0.90 to 1.10). One needle click (r3 0.10) went out whole with the lead-in; no other needle touched.
## Checks
- Before scene 4: film pictures identical to r2, sound lag 0, residual -113 dB.
- After the shot: the 378 pictures of S4-r4 are bit-identical to S4-r3 (hash); in the film only encoder noise (mean 0.34 of 255). s4-r4.wav is sample-identical to r3 from 1.233 on, piano included; film sound lag 0 after the move.
- Splice: picture change 0.41 to 0.52 per frame there, 0.43 is the shot's median, so no jump. Biggest sample step in the crossover is below r3's own pause: no click. Room -38 to -44 dB, no hole.
- 3>4 and 4>5: no click (steps as in r2), scene 5's piano unbroken (lag 0 across the cut).
- Picture and sound both 96.200 s. Loudness -15.7 LUFS, peak -1.8 dBFS, both the same as r2. Strip of the shot looked at: mouth shut across the splice, eyes and mouths in order.
## Weak
- Checked by numbers and stills, not by ear: hear the 0.38 s wait once. `cues-s4-r3.json` was not rewritten: from the question on, take 0.667 s off its times.
