# The whole film, r4 (2026-12-22): `film-r4.mp4`, 4241 frames, 141.37 s (2:21.4), 1080x1920, 30 fps, h264, aac
**Weak spots first**
1. **Nobody has watched or heard it play.** I looked at stills (one a second, 3 frames each side of every join) and measured. No independent QA, no fresh viewer.
2. **71.4 to 72.5, Mummy scene:** when he looks up at her there is much white under his eyes; even in small stills it is near an eye roll.
3. **"100 din pehle" is whole and readable for only 1.4 s** (5.43 to 6.87), and it moves for the first part of that. It is the only thing that says we go back in time.
4. **The hook is the loudest part:** -12.7 LUFS, the scenes after it -14.1 to -14.4. As in the approved sound; loudest 3 s are 8.5 to 13 (-11.3).
5. **1.20 to 1.50 and again 88.17 to 88.47** (the same picture twice): almost still for 0.3 s, only her mouth moves.
6. **97.2, the rice:** the plate stands 3 % from the right edge, under Instagram's buttons (from the scene's report).
7. Read back by machine: "Sau din" is heard once as "sau do", "kaisi" as "kaise"; both takes are the approved ones.
**Joins (film seconds):** hook 0, scene 1 5.300, scene 2 30.500, scene 3 49.567, scene 4 63.767, scene 5 86.967 (`S5-r4.mp4`), bat 107.367, door 117.367, his face 123.167, ball 127.167, last face 129.767, black and white 132.367.
**Picture:** all 4241 frames compared with their own files: each on its right frame, 45 dB or better. No frame of the old phone. Black only 5.10 to 5.30 (planned). 0 flash frames. The dropout scan marks 71 frames: trembling hand, Mummy's knitting hand, a blink (8.5), the last shake; I looked only at the blink and at the first frames of the shake, the rest is from the scenes' reports.
**Sound:** `film-r4.wav`, -14.2 LUFS, peak -1.4 (in the mp4 -1.1). Offset 0 samples at 14 places, every scene included. One gain for all (+1.85 dB), limiter at most 1.2 dB. No click, gap or level jump at a join; the piano runs unbroken from 68.90 to the planned stop at 124.12. Old phone buzz out, the piano of scene 1 fades in after the hook.
**Quiet on purpose:** 124.1 to 136.4 only room air (about -58 dB), the ball and the knees; the theme is back at 136.47.
**Words:** 33 cues, 30 script lines. "Entrance" exactly three times (18.85, 53.92, 114.17), "result" never, in script and in the read-back.
**Text and list:** `script/script-v16.txt`, `cues-film-r4.json` (lines, sounds, 38 cuts, music). Scene 1's sound effects there are from its mix notes, not measured again.
**Rebuild:** `work/join_sound_r4.py`, `work/join_film_r4.sh`, `work/make_cues_r4.py`; checks `work/check_sound_r4.py`, `work/readback_r4.py`.
