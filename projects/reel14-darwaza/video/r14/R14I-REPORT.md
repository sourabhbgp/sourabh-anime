# r14i: `video/r14/darwaza-r14i.mp4` (= `~/Desktop/darwaza-r14i.mp4`), 2:32.67 (152.667 s, 4580 frames; r14h 2:48.63): ONE candidate, nothing approved by him yet
1. Opening (0:00 to scene 5) 52.70 > 36.73 s: **15.97 s shorter** (479 frames). Hook 0, scene 2 0, shoes 0.93 s, scene 3 10.93 s, scene 4 4.10 s.
2. Scene 3 is now only: her tease at the door (0:17.50), him at the cab window and the cab going, her smile and wet-eyed close-up (whole hold kept). Gone: trolley, hug ask, "flight chhoot jayegi / Pahunch ke phone karta hoon", feet touch, the empty-step shot, and (my call) her hurt close-up after the hug, which answered the hug.
3. Scene 4 is 7.43 s (target 6 to 7): porch look-up and its dissolve cut (hard cut from her wet face to the jet), jet 1.0 s, airport 2.6 s (line intact), chair 3.8 s (2.03 s of the after-line hold cut; her silent relief, the line, the hand lowering and the age flare kept).
4. Shoes: the standing legs trimmed to 0.4 s (they sat under the removed "flight" line); school-shoe push-in untouched. Hook and scene 2: no trim (no dead air worth it).
5. Proof (`SPLICE-r14i-cut.md`, PASS): from scene 5 to the end 3478 frames, 0 packets and 0 decoded frames differ (r14h shifted by 479); audio PCM identical before 13.0 s and identical shifted after 38.53 s. Whisper: every kept line 1.00 vs r14h. -14.0 LUFS, -1.8 dBTP.
6. Two cuts sit inside a held drawing under the push (shoes 0:16.67, chair 0:35.93): the frames before each get an eased extra zoom (1.3 % / 2.4 %) so the plate does not jump; the push runs a little faster for 1 s / 3 s there.
7. Score: one continuous mix, rejoined at 4 pitch-matched points (G#, B, D#, Sa), never on an attack. The shoes now carry the swell that played under the cut scene 3 shots (louder, rising) and it ducks into her tease.
8. Reads weak: her tease starts on the first frame of her shot (no beat on her before she speaks); the jet is only 1.0 s; the cab is first seen at the window, so "he leaves in a cab" rests on that one shot. 03b's hands sit low at her waist from the first frame: at phone size no leftover hug gesture (no redraw needed).
9. Not done: no blind QA score. Further cuts for scenes 5 to 10 are written, not built: about 7.4 s safe (lead: the scene 6 hook echo, 2.8 s), see `CUT-R14I-PLAN.md` "Further cuts".
10. LOOK FIRST (r14i time): 0:13.2-0:17.5 (shoes with the new music), 0:17.5 (cut to her tease), 0:29.3-0:31.0 (wet face > jet > airport), 0:32.9-0:36.7 (chair: faster push, cut at 0:35.93 into the hand lowering).

Plan and shot table: `video/r14/CUT-R14I-PLAN.md`. Cut strip (6 frames before to 12 after each new cut): `reviews/r14/r14i-cuts.png`.

## Files
- Picture: `video/r14/cut_r14i.py` (stream copy + 4 re-encoded GOPs, push match, log `r14i-push.json`), `video/r14/verify_r14i.py` (proof, strip, `SPLICE-r14i-cut.md`).
- Sound: `sound/r14/mix_r14i.py` > `reel-r14i.wav`, `reel-r14i.json`, stems `stems-r14i-{scene,music,voice}.wav` (the master stems for any next splice). `sound/r14/whisper_r14i.py` > `whisper-r14i.json`.
- Scratch renders deleted (`video/r14/work/cut-r14i/`). r14h untouched.
