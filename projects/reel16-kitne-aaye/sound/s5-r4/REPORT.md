# Scene 5 with the push, sound r4 (2026-12-22). Hear `s5-r4.wav`; with its neighbours `s4end-s5-s6.wav` (cuts at 6.00 and 26.40)
1. **Weak: machine-checked only, nobody has heard it by ear.** The washing-up before the clang lies under two voices (heard for moments, at 1.45 and 2.0), so that it STOPS may pass unnoticed. That it starts again (5.41 to 6.24, up to 9 dB over piano and room) is clear. If the stop must be felt, it needs half a second without voice before the push.
2. **Weak:** "se" in "Jao yahan se!" is soft, as in the hook: read alone, one of two readings fails; with the line before it, it is right. A tagger calls his long breath at 6.35 a snort or a gasp (the old take, unchanged).
3. **Rice is left out:** the CC0 rice I tried was not recognised as grains on steel. From 7.70 to 11.29 there is only piano and room.
4. **Please decide:** I read "thud the same" as the hook's thud at its own level; only the clang is 5 dB down. The two small stumbling steps inside the push are kept, as in the plan; she leaves without steps.
5. **Length** 20.400 s = 612 frames, no cut moved. Times in `cues-s5-r4.json`: thud 2.34, CLANG 2.45, ball 2.73, his breath 3.50 to 4.25, rustle 5.21, breath out 6.34 to 7.34, sleeves 11.31, "Aapne bola tha" 13.34, "kisi ko nahi" 14.91, "Tum 'kisi' thodi ho" 16.45 to 17.88, palms 17.96.
6. **Levels:** -15.9 LUFS (scene 4: -15.7), peak -1.9. Hook voices 1 dB up, to scene 4's lines (-14.7 against about -14.6). The clang is now about as loud as the shout, no longer over it.
7. **From 13.10** voices and effects are r3's own, 3.50 s later, sample for sample. Piano is `music-for-s5.wav`, untouched.
8. **Room:** scene 4's recording runs on without a step, but it ends in this scene; it goes over to an earlier part of itself under "Aapne bola tha" (13.35 to 14.15).
9. **Checked:** all words in context read right, full and through a phone filter; no jump in piano or room at the joins; no click at the cuts. The file has no fade at its end, so a plain join with scene 6 works.
10. No voice call, 0 credits. Rebuild: `build_s5_r4.py`, `check_s5_r4.py`, `readback.py`, then `../s6-r7/build_s6_r7.py`, `join_s4_s5_s6.py`. Earlier tries in `check/`.
