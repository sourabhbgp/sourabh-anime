# Scene 1 audio: APPROVED by Sourabh (2026-11-16)

- **Final:** `S1-FINAL-snehithane.wav` = round 6 (voices: GIRL Srishti J, him Chinku take A1; rain at half; no muffle;
  short pauses; small held-in cry after the tear) + music option 6, "Snehithane (Reprised Version)" by Varun Sunil.
- **Timing master for the animation:** `timing.json` (scene 34.67 s; the music file rings out 5 s past the cut).
- **2026-11-16 end trim + cry (`trim_end_s1.py`, awaiting his OK; round 6 kept as `S1-FINAL-snehithane-r6.wav`):** last 2 s of the scene cut (34.67, music untouched in time, 2.5 s fade to 39.67); his held-in cry +6 dB (exhale +9), one more low catch at 33.6, music -3 dB and its 0.9 to 2.4 kHz -8 dB under each cry piece (`cry_check.py`).
- **Without music:** `S1-FINAL-nomusic.wav` (the same mix, for re-scoring).

## OPEN before posting: the music licence

The Varun Sunil reprise is NOT licensed to us and is NOT in Instagram's library (Edits search, 2026-11-16). Before
posting, one of:
1. Sourabh asks Varun Sunil for permission (credit in the caption); strictly the composition (A. R. Rahman,
   "Snehithane") also needs its publisher.
2. Instagram-only version in Edits with the licensed "Snehithane x Chupke Se Violin (Instrumental)" by Adharsh Arjun
   (closest licensed version; test project "Thoda Waqt S1 music test").
3. A free track from `music-cands/` (master and YouTube).

## 2026-11-17 voice direction (`space_s1.py`, AUDIO-BRIEF-S1-SPACE.md; awaiting his OK)

His note: "the girl sounds like she speaks from the back; her voice should come from her, far away, from her direction."
- **Out:** `S1-FINAL-space.wav` (+ `.mp3`), `S1-FINAL-space-nomusic.wav`, stems in `stems-S1-FINAL-space/`; video
  `anim/S1/S1-motion-v7-space.mp4` (+ 30 fps), top of `anim/S1/watch.html`. The approved `S1-FINAL-snehithane.wav` is untouched.
- **Only the five lines moved** (rebuilt from the takes with mix_s1's chain; old placement rebuilt to -44 dB residual
  first). Rain, fx, music, timing, cry, master gain 11.42 and limiter are the approved final's, sample for sample
  (difference 0 after 15 s).
- **Placement by shot:** line 1 (wide, she is tiny, left of centre) far: -7 dB, high-pass 200, low-pass 5.5 k, a short
  outdoor reflection 9 dB under, pan -0.32 (L/R -4 dB); line 2 close right (+0.30 over her shoulder with a -3.5 dB top
  shelf, gliding to +0.45 as the cut lands on his face); his line close -0.15; lines 4-5 off screen right +0.45. Was:
  every line close, 0.18 to 0.30 right, with the slap panned to the other side (the "from the back" feel).
- **Gates:** clicks 0, dropouts 0; mono fold-down loss 0.2 to 0.9 dB (per line 0.1 to 0.6); phone-band voice over rain
  12.6 dB on the far line (was 16.9), 15.7 to 20.7 on the rest. Integrated -17.8 LUFS (was -17.0: the far line),
  peak -1.9 dBFS. The cry was left centred (not a line; approved).
