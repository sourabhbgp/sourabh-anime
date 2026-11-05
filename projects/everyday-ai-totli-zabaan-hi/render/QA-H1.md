# QA film-H1.mp4: FAIL (2 major, 4 minor)

Clean: 1080x1920, 30 fps, H.264, AAC 48 kHz, 176.40 s, decodes with no errors. Flash 0, dropout 0. Black only at the designed dips (47.2, 49.9, 99.0, 112.9, 136.9) and the end fade. No freeze under speech (8.6 to 9.4 is a 0.8 s still in a pause). No digital silence. No clicks at 49.90, 112.90 or 136.90 (steps are below -46 dBFS and smaller than the bed). True peak -2.4 dBTP. Per scene: S1-2 -15.1, S4 -19.4, S5 -23.6 (soft by design), S6 -15.2, S7-8 -15.1 LUFS. Speech peaks match across scenes, so no scene jumps louder (S6 builds up from -37). Lip flap matches the lines: S1 6.8 to 8.5, tape toddler, young Mummy 122.2 to 131.1, "Bai.. bai" 160.7 to 162.3. Barefoot and no goggles all through S7-8. Tray state OK. No overlay text.

## Faults
1. MAJOR, continuity, 108.1 to 173.4: his watch and party stamp swap hands from cut to cut. Rule (DIRECTOR-S7-S8): watch on the left wrist, stamp on the back of the right hand. Correct at 115.5, 138.5, 145.5 and 161.5. Both on one hand at 108.1-109.5 (bag insert), 146.8-148.0 (plug insert, straight after the crouch where the plug hand has the stamp and no watch), 148-155 (sitting, asleep, morning) and 170.5-173.4 (hands insert, a left hand with the stamp). The stamp at 108.1-109.5 is also a star; everywhere else it is round.
   Fix: paint the watch out of the stamped right hand at 108.1-109.5, 146.8-148.0 and 148-155. Repaint the 108 star as the round stamp. At 170.5-173.4, either paint the stamp off his left hand or redraw that insert as his stamped right hand with no watch. Re-render S5 and S78, then rejoin.
2. MAJOR, ghosting, 163.9 to 164.4 (freeze-to-back crossfade): two heads and two bodies show for about 0.5 s and read as a glitch on a phone. Fix: hard cut on the sink-back sound (S78 frame 818), or crossfade in 4 frames or fewer.
3. MINOR, ghosting, 159.5 to 160.0 (wake-to-rise): a double figure. Fix: same as 2 (cut on the rise sound, S78 frame 685).
4. MINOR, ghosting, 172.9 to 173.4: a giant ghost watch and hand over the wide. Fix: shorten the 18-frame dissolve to 6 frames, or cut once the pull starts.
5. MINOR, loudness: whole film -16.8 LUFS integrated, against about -14. Fix: +1.3 dB on the whole mix (true peak goes to -1.1 dBTP), then re-encode the audio only.
6. MINOR, safe zone, 16.97 to 18.97 (phone POV insert): the lower half of his phone sits in the bottom 20 % under the caption. Fix: reframe the insert 180 px up (crop or offset), or scale it to 0.9 with the top anchored.

Sheets and crops: render/qa-H1/ (cs_*.jpg, cuts_g*.jpg, h1-h4.jpg, c123.png, c45.png, xf78.png, w3.png).
