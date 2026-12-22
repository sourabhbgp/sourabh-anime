# Film r5 (2026-12-22): `film-r5.mp4`, 4253 frames, 141.77 s, 1080x1920, 30 fps, h264, aac; `film-r5.wav`, `cues-film-r5.json`
**Weak spots first**
1. **Nobody has watched or heard it play.** Stills of the changed ranges and numbers only; no fresh viewer yet on the look up or the rice.
2. **The table, 6.10 to 7.23:** camera, light and steam run slower (down to 45 % of their speed) to make the rest; seen on stills, the slow steam may show if you look for it. The gold light comes up to 0.4 s later than before.
3. **The rice, 95.1 to 97.6:** reads as cleaning up at 540 px wide; on a phone the dal smear is small and faint. The plate now stands about 10 % from the right edge.
4. Not touched, still so: almost still for 0.3 s at 1.20 and 88.57 (only her mouth moves); the hook is the loudest part (-12.7 LUFS).
**"100 din pehle"** is whole and readable for 1.84 s now (5.43 to 7.27; r4 1.44): 34 new frames from the scene's own camera code in place of 22, never frozen (`video/s1r8/`). Colour and place at both seams match the old frames.
**Sound:** the piano enters at 5.30 as before; room, street and piano reach back 0.40 s in the same recording, so nothing is looped. All outside 5.30 to 6.30 is r4 sample for sample (after it 0.40 s later). No click, -14.2 LUFS, peak -1.1 in the mp4, offset 0 at 14 places.
**Picture:** all 4253 frames compared: frames 0 to 181, 216 to 1924 and 3233 to the end are r4's; the rest are the new clips `S1-00-rest`, `S4-r6`, `S5-r5`, each on its right frame (46 dB or better). 0 flash frames, black only 5.10 to 5.30; the dropout scan marks the same 71 frames as in r4.
**Times:** everything from the 82 sheet on is 0.40 s later than in r4. `script/script-v16.txt` has the same words, but its scene times are still r4's. Rebuild: `work/join_sound_r5.py`, `join_film_r5.sh`, `make_cues_r5.py`; checks `check_picture_r5.py`, `check_sound_r5.py`.
