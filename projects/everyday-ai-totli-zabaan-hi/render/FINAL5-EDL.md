# film-FINAL5 edit list

Source: `render/film-FINAL4.mp4` (5153 frames, 171.767 s). FINAL5: 4979 frames, 165.967 s picture, 165.974 s audio (I -15.3 LUFS, true peak -1.28 dBTP on the wav). Script `build/final5/make_final5.py`, numbers `build/final5/report.json`.

Every cut removes the same frames from picture and audio. Audio seams may sit a little off the picture cut (same length, so sync after it is exact).

| Cut | FINAL4 start | FINAL4 end | Length | What | Picture join | Audio seam (FINAL4) | Crossfade |
|---|---|---|---|---|---|---|---|
| C1a | 75.467 | 75.867 | 0.400 | cry: the pause before the first cry | no picture cut: the push and poses re-timed | 75.472 to 75.872 | 0.1 s equal power (chroma 0.984) |
| C1b | 76.500 | 77.267 | 0.767 | cry: the second cry "be.." with its gaps | no picture cut: re-timed (her blink starts on the seam) | 76.530 to 77.297 | 0.1 s equal power (chroma 0.953) |
| C2 | 85.200 | 86.900 | 1.700 | cry: the quiet after the take, before her wet blink into the stopped face | no picture cut: re-timed | 85.290 to 86.990 | 0.6 s equal power (chroma 0.91) |
| C3 | 89.133 | 90.133 | 1.000 | Scene 4 end wide and its second dip: one dip from her stopped face into the hallway | one dip: her stopped face goes to black, the hallway rises | 88.913 to 89.913 | 0.6 s equal power (chroma 0.972) |
| C4 | 94.767 | 96.133 | 1.367 | Scene 5: the empty doorway hold (two off-screen steps out) | same drawing, 2 frame blend | 94.767 to 96.133 | 0.12 s equal power (chroma 0.994) |
| C5 | 96.767 | 97.333 | 0.567 | Scene 5: him lying face down after the trip (the impact cuts to black, the torch click lights N5-05) | hard cut on the impact to black; the torch click lifts N5-05 (one dip) | 96.767 to 97.333 | 0.12 s equal power (chroma 0.992) |

Removed: 5.800 s. New length: 165.967 s (was 171.767).

Cry (her face, dip to dip): FINAL4 73.8 to 89.1 = 15.3 s; FINAL5 about 12.4 s. "Be..ta" and the blink into the stopped face are intact.

Notes
- The cry is about 12.4 s, not 10: every other second of it is a sounded syllable of the take (the cries, the b.. b.. b.. stutters, "Be", the held cry, "..ta"). C1b removes one whole cry ("be..", the second of four) gap to gap; the two "bai.." cries stay. Going further means cutting inside the word.
- Checks: every join frame by frame (C1a, C1b, C2 no visible step; C3 one dip, black 86.17 to 86.37; C4 same drawing; C5 impact to black 91.23 to 91.67, then N5-05 rises). blackdetect otherwise matches FINAL4 shifted (42.77, 97.30, 121.30, end). Audio: no click at any seam (second-difference peak at the seam 0.1 to 0.8 of the local 99.9th percentile), music seams chroma 0.91 to 0.98, levels move smoothly through each crossfade. MP4: I -15.3 LUFS, true peak -1.2 dBTP. Not heard in real time.
- In This Moment and Wounded handovers are untouched (no seam near 43 s or the Scene 6 to 7 bridge).
