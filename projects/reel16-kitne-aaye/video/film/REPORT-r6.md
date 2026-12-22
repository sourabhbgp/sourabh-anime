# Film r6 (2026-12-22): `film-r6.mp4`, 4253 frames, 141.77 s, 1080x1920, 30 fps, h264, aac; `film-r6.wav`, `cues-film-r6.json`
**Weak spots first**
1. **Nobody has watched or heard it play.** Stills and numbers only. Watch 70 to 82 and 117 to the end once on a phone.
2. **The door (123.60) is soft:** a clear 0.4 s wooden movement, but on a phone only about 4 dB over the piano and birds. Some will not notice it.
3. **Papa's mouth:** kneeling, on a phone, it is only about 3 px high (a grey mouth, the skin line is lost). From 131.6 to 132.8 the inside is a brighter red than just before.
4. **Mummy's hand** is the old one and looks a little large beside the slim arm.
**New against r5, only this:** her forearm 70.67 to 78.63 and 80.03 to 81.37 (`video/s4r7/`; 74.1 to 75.8 is the same shot, so it had to change too); his mouth 131.37 to the end (`video/s6fix-r6/`); the door, and the last piano theme +8 dB (`sound/s6-r8/`).
**Picture:** all 4253 frames compared. The 3662 frames outside the repaints are r5's (47 dB or better); the 591 repainted ones match their new clips (46 dB or better). Only the repainted frames were taken from the new clips. No new jump between frames; black only 5.10 to 5.30, as in r5.
**Sound:** the wav equals r5 sample for sample except 123.57 to 124.37 and 136.85 to 141.74. Offset 0 at 14 places. -14.4 LUFS (r5 -14.2: the louder ending now counts in the average, nothing was turned down), peak -1.1 in the mp4.
**Times:** all as in r5. `script/script-v16b.txt` = v16 with r6's scene times; no word changed. Rebuild: `work/join_film_r6.sh`, `make_cues_r6.py`; checks `check_picture_r6.py`, `check_sound_r6.py`.
