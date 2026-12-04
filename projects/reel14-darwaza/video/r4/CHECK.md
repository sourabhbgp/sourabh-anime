# r4 own check (BUILD-R4-BRIEF.md, 2026-12-04)

**Output: `video/r4/hook-s2-s3-r4b.mp4`**, 49.33 s (1480 frames, 1080x1920, 30 fps). The first render, `hook-s2-s3-r4.mp4`,
failed this check (5 near-frozen frames: see Fixes) and was deleted, so the fixed render has the new name, r4b.
- Picture: `build_r4.py`. Sound: `sound/hook/mix_hook_r4.py`, `sound/s2/mix_s2_r4.py`, `sound/s3/mix_s3_r4.py`,
  score `sound/score/build_score_v2.py` (score_v2.wav), reel mix `sound/r4/mix_r4.py` > `hook-s2-s3-r4.wav`.
- Check script: `check_r4.py`; sheets in `work/check-hook-s2-s3-r4b/` (strips.jpg, contact.jpg, safezone.png).

## Clock (reel s)
Hook 0-7.43 (+0.7 s still on H9f, 5.17-6.20) | scene 2 7.43: bell dead 12.43, +0.6 s silence, jump 13.43, 02d 14.03
held 2.0 s | shoes S2-04b 16.03 held 3.0 s | fade to S2S3-b1 19.03-20.03 | b2 21.03 + "Mummy, flight chhoot jayegi!"
21.13 | b3 on "flight" 21.87 | honk 22.98 | S3-01a 23.63 | "gale toh" 24.48 | 02f 26.33 (2.0 s) | feet 28.33 + "Pahunch
ke phone karta hoon" 28.48 | empty step 03a 30.33 (2.5 s) | SLAM 32.83: 03c > 03c-cu (2.2 s) | pull out to 03b, tease
35.33 | cab 04f 38.37, wide 04c 39.70 | "ungli" 05a 41.43 | 05b 42.43 > 05b-cu | 05c-cu 44.43, catch 45.63 | dissolve
to black 47.93-48.33 | black to 49.33.

## Results
1. **Frames:** no black frames except the planned end (1449-1479); no frozen frames (after the fix); every big
   frame change sits on a planned cut. Every transition was stepped at -3..+4 frames: hard cuts are a single step;
   the dissolves (04b > b1 30 f, b1 > b2 6 f, b2 > b3 4 f, 05a > 05b face, 05b-cu > 05c-cu, the catch) step evenly at
   0.6-8.5. The registered plates (04b/b1/b2 at 0 px offset, b3 0.8 px; 03b/03c; the cu crops) show no pop and no jump.
   The push-throughs to 03c-cu and 05b-cu zoom the wide onto the measured crop box (scale 0.404 / 0.418) and dissolve
   over 4 frames on the same framing, so there is no ghost. The pull-out from 03c-cu back to 03b
   runs 0.6 s (frames 1048-1067), with the features dissolve 03c > 03b inside it.
2. **Tease lip flap:** the same method as r3 (lipflap.py on her r4 voice stem, two mouths, open runs capped at 4
   frames). 38 of 71 frames are open, and the voice is 1.2 dB louder on the open frames. Stepping the mouth crop shows
   open and closed swapping with the syllables. A per-frame correlation measure came out weak (0.19 against the planned
   states, best voice lag -2 frames at 0.12), because the 03b and m-closed redraws differ slightly everywhere, not only
   at the mouth. It is not a proven sync failure. Look at it at full size.
3. **Safe zone** (`safezone.png`): no face touches red. Known, as approved: on b1/b2 the side-lying sneaker's toe sits
   in the right-button zone. That is an object, not a face; the push stays centred (fx 0.47) and never drifts right.
4. **Loudness** (the MP4, after AAC): -14.1 LUFS integrated, true peak -1.8 dBTP, LRA 10.5 LU. Music sits 16.5 dB
   under speech and 7.9 dB under the dialogue level in gaps (target 15-18 and about 8). Music dip table
   (`sound/r4/hook-s2-s3-r4.json`, 1 s windows against a 10 s median, 9-48 s): worst dip 3.7 dB at 26-27 s (under "gale toh",
   planned low). Ducks are 5 dB, starting 0.4 s before a line and releasing over 1.5 s. Gaps under 2 s stay
   ducked. The rises, 1 (shoes), 2 (the fade, the score alone), 3 (empty step > slam) and the swell (05c, upper Sa at
   45.95), sit 5-10 dB above the running level. The score's tail fades over the black.
5. **Length:** 49.33 s (plan 48.23 + 1.0 s black). Scene 2 12.0 s (with the jump's shoes), the time jump 4.6 s,
   scene 3 from 01a to black 24.7 s.

## Fixes made (one round)
- Frames 185-186 (end of the H9f still hold) and 482-484 (the start of the shoes push) were near-frozen: both
  eased camera curves were flat there. Fixed with a slow creep, pinned top-left, through the hold (+1.5 % to the
  bloom), and a mostly linear push on the jump shot.

## Notes for Sourabh (no redraws)
- The order works without new art. His "Mummy, flight chhoot jayegi!" is now off his feet in the hall (b2/b3), before
  she reaches the door. Her "gale toh" gets no verbal answer: 02f holds 2.0 s in silence, then he bends to her feet
  with "Pahunch ke phone karta hoon". That reads as dodging the hug, which fits the story.
- The breath catch on 05c is her own faint wet breath from the hook, 3 dB down.
- Scene 2 to the shoes is still a hard cut (as approved in r3). The tease starts 0.2 s before the pull-out to 03b
  ends.
