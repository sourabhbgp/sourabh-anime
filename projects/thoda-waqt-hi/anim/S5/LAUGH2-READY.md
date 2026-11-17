# S5 v4: second laugh + spatial voices + mouth check (worker s5laugh, 2026-11-17)

Page: http://127.0.0.1:8772/S5/listen-v4.html (v4 vs v3 players, change list, laugh chart, strips).
Files: `S5-v4.mp4` (304 f), `S5-v4-30fps.mp4` (381 f), `S4S5-join-v4.mp4` (416 f) by `build_s5_v4.py`, `join_v4.sh`.

- **Audio says** (`laugh2/envelopes.py`, `laugh2/chart.png`): second burst 11.24 to 12.16 is B ONLY. A's laugh ends
  10.62, his 10.26. So him and A hold the open laughing smile ("half", no flap) from 11.21 with B's burst to the end.
  Shoulders not moved (heads locked + no part warps); if that still reads frozen, the honest fix is a second soft laugh
  take for him and A on 11.2 (a voice change: his call).
- **Spatial voices** (`audio/S5/mix_s5.py` v4): A in-scene (was -8 dB "background", 3.2 kHz lowpass in S5-03): now his
  level, the same room as him; pans S5-02 +0.20, S5-03 +0.25 (foreground, lowpass 7 kHz only), S5-04 +0.05; laughs
  one room (wet -15), pans him -0.25 / A +0.05 / B +0.25; B's off-screen chuckle 0.60 > 0.30. bed, fx, music, s4tail
  stems bit-identical to v3; voice mono loss 0.13 dB; master peak -1.9 dBFS. "Tu aaya kar" is not a Scene 5 line.
- **Mouth check** (`laugh2/strips.py`, `laugh2/strips/*.jpg`, every 24 fps frame from the final mp4): eyes open in all,
  no seams. Fixed: A's S5-02 mouth held one "mid" 5.03-5.40 (lipflap on the mixed stem) > now from his own syllables
  (`A02`); his and A's open mouth lingered 0.1 s after their laughs > closed to the smile at 10.33 / 10.70.
- Null (`null_v4.py`): picture before S5-04 changes only on A's S5-02 mouth (5.08-5.53).
