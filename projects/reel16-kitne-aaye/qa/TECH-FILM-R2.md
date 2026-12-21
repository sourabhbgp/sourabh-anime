FIX (no A; two B, both in the last picture, both small; the film can be shown as it is). Film `video/film/film-r2.mp4`, checked 2026-12-21. Film seconds (f = frame). Not played in real time; sound measured, not heard.
**Proven:** 130.20 s, 3906 f, 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo. -14.2 LUFS, true peak -1.1 dBTP. 0 flash frames, nothing black or frozen after 96.20. Dropout scan: the 11 known hook frames, and f3635 to 3638 = only the shake. **To 106.20 the same as r1:** picture at least 54 dB alike, sound within 0.1 dB until the new door scene begins.
## A, must
None.
## B, should fix
1. **122.2 to 123.3, the pull back is too fast, yes.** Even, no step or jump, but he shrinks 3.3 % every frame (2.7 times smaller per second), then almost stops at 123.8. He asked for "slowly". Fix: about 0.7 s more silence before the knees (S6-6 0.7 s longer; knees and theme move with it), which brings it to about 2.5 %. Without extra time it cannot get much slower.
2. **129.1 to 130.0, the last note does not die by itself:** it stays level (-38 dB) for half a second, then is faded out in 0.4 s. The calculated ring does not decay. Fix in `build_s6_r5.py` line 55: start the fade at about 129.0, curved, about 1.1 s long. No click, no cut at the end.
## C, leave
3. 124.57 to 124.60 (f3737 to 3738): his feet go from under him to behind him in one picture, the knees land where the toes were. Hidden by the speed. If touched: put the first kneeling drawing about 20 px lower.
4. 121.27 to 121.33 (f3638 to 3640): sleeve at the right edge, two drawings seen through each other for 3 frames. 5. 120.07 (f3601 to 3602): brows still change drawing in one frame, but in place; reads as a wince.
6. 119.40 to 120.03: hairline gap in the left rim of his glasses. 124.47 to 124.57: small grey scrap under his toes, picture right. Both only when zoomed.
7. 109.77 and 109.93 (f3293, f3298): the ball hand jumps up and down in one frame each; reads as a flick. The catch at 110.13 has no sound of its own; the voice covers it.
## r1 faults
B1 GONE: smile to flat over f3431 to 3436 in clean steps, never two mouths. B2 GONE as a snap (rest = C5): folds, bags, then the wet edge from f3607. B3 GONE: feet (214,176,143) between faces (220,174,141) and (207,175,150). C4 and C6 GONE: forehead lines stay, no orange speck.
## Good, do not break
- Joins 112.00, 116.00, 118.60 clean cuts, 121.20 runs through; no click or hole. New words: mouth opens and shuts within 2 frames, shut in the wait; ball hop on "Ek over", eyes back up before "mere saath?". Palm flat f3354 to 3359. Hands: thumb and four fingers, right sides, also in the wide picture.
- Same Papa, kurta, wall and light; colour only gets worse, all grey by 122.4 (slow, no step seen). Bounces f3486, 3505, 3519, 3529, 3536, sound within one frame. Knees touch f3738, sound 124.60; theme from 125.28 on the kneeling picture. Silence -55 to -57 dB: air, no hum above it, no dropout.
- SAFETY: nothing of the room, a body, a shadow, a reflection or a method; the dark brightened 8 times is empty on 8 frames, only a soft edge round the door frame. Safe zones clear for face, palm, ball and the kneeling figure.
