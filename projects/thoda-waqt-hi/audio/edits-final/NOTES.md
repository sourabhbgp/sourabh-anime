# THODA WAQT POST: the whole film with the Instagram songs (worker final, 2026-11-18, `FINAL-BRIEF-EDITS-FULL.md`)

Listen: http://localhost:8772/edits-final/listen.html (export / our master / songs only). Nothing shared or posted.
Not committed (brief). Numbers: `check-post.json` (`check_post.py`), `check-POSTfinal.json` (the E3 check script
`edits-s1s2/check_s1s2.py` on this export), `compare-e3.json` (`compare_e3.py`, this export vs the approved `end-E3.mp4`).

## Edits project "THODA WAQT POST" (id 32318D4F-C90E-43DB-9E5F-68820C4A9B23), saved, left open

Video: `anim/JOIN/thoda-waqt-FULL-30fps.mp4` (the FINAL master, 4520 frames, 2:30.667), imported as
`~/Movies/edits-import/thoda-waqt-FULL-final-30fps.mp4`; project 30 fps. Songs added fresh from the library, each shortened
on the RIGHT, then slipped to its source in-point and moved (no left trims: hold57's stack rule). Element by element against
"THODA WAQT S1-S2 CHECK" (read there first, `../edits-s1s2/E3-edits-inventory.txt`): **all 10 song clips identical** in
timeline start/end, source in/out, volume (same float bits) and fades. FINAL project not opened.

| POST id | = CHECK id | Clip | Timeline | Source | Vol | Fades |
|---|---|---|---|---|---|---|
| 548D9D9D | 4A14213C | P1 Dil Ki Khamoshi | 14.300-23.400 | 129.833-138.933 | 0.926 | 1.0 / 1.5 |
| 9C4CAEE9 | B4FF4BE5 | K1 hit | 30.000-30.600 | 138.967-139.567 | 1.286 | 0.05 / 0.3 |
| F633B952 | B85C54E2 | K2 | 30.300-31.800 | 139.267-140.767 | 0.65 | 0.3 / 0.7 |
| B45F47F8 | DF8FA3F1 | K3base | 31.100-33.967 | 140.067-142.933 | 1.2 | 0.7 / 0.3 |
| EF790340 | 68114735 | K3top1 | 31.100-33.533 | 140.067-142.500 | 0.602 | 0.7 / 0.3 |
| 44C06546 | 305D1C66 | K3b | 33.667-38.800 | 142.633-147.767 | 1.802 | 0.3 / 0.033 |
| 3AC6972E | 8329889E | Repeat (loop) | 38.767-41.767 | 143.500-146.500 | 0.64 | 0.0317 / 1.4667 |
| 688399D8 | 5C9D5335 | Kadhal silent lead | 48.000-49.000 | 0-1 | 0.001 | 0.375 / 0.125 |
| 349E9D7F | 05ABC37B | C1a Kadhal Rojave | 48.400-62.100 | 36.9-50.6 | 0.21 | 3 / 1 |
| 82DC1D89 | 5B786C8A | C1b | 61.100-68.233 | 49.6-56.733 | 0.35 | 1 / 3 |

Licensed audio 46.5 s (< 60). `licensedMusicStatus`: all 10 licensed, available, full window. Edits quirk: `setFade` turned
1.4666667 into 1.465; 1.4667 is stored as 1.4666667 (frame snap). Export: FHD 1080x1920, 30 fps, SDR, High (the first export
went out at Edits' 2K default because the settings call was rejected; redone at FHD, the 2K file deleted). Export settings
need `resolution` "1080x1920" + `resolutionType` "HD" + `aspectRatio` "nineBySixteen" together.

## Export check (`THODA-WAQT-POST-export.mp4`: HEVC 1080x1920 30 fps, 4520 frames, 2:30.667, AAC 44.1 kHz 126 kbps)

| Check | Measured | |
|---|---|---|
| Same as the approved E3 (Scenes 1+2, export vs `end-E3.mp4`) | level 0.0 dB different in every part (S1 lines, P1, K, repeat + cut, gap, Kadhal); residual -18 to -30 dB = AAC | PASS |
| Songs in | P1 -24 dB (swell -19.6), K hit -22.5, build -16.6, peak bar -13.9, G/C -16.1, repeat on his face -23.6, Kadhal bed -29.8 | PASS |
| Cry dips (phone band, song over cry) | 7.1 / 19.9 / 21.6 dB (E3 approved 7.0 / 19.8 / 21.6) | PASS |
| Loop + repeat | 0 of 100 10 ms windows under -40 dB in 38.3-39.3 (no pause); repeat strikes 38.79 (on the beat) | PASS |
| The cut | picture change at frame 1209 = 40.300 (step 55.9 vs 1.6 / 1.7 either side), in the repeat; repeat gone by 41.8 | PASS |
| Kadhal entry | lead 47.9-48.6 peak -33.5 dBFS (no 45 ms burst; burst would be ~-5); fade in -45 / -37 / -31 dB per second | PASS |
| Kadhal rise | bed 53.9-60.9 -29.8, lift 62.9-64.9 -24.6: +5.2 dB (E3/v2 +5.3) | PASS |
| Gone before Simple Duet | out to -47.9 by 68.2; 68.28 to Simple Duet's first cue 81.43: music layer -47.2 dB rms (codec floor), no overlap | PASS |
| Null test after Scene 2 | export vs master 68.28 to the end: residual -24.4 dB vs the master (per 10 s -22 to -29) = the same as the song-free start (1-14 s: -22.7); i.e. AAC only | PASS |
| Voices | girl 22.9 dB, Mummy 30.2 dB over the music layer; the two low rows (cry exhale 31.5, a breath 62.8) are identical in E3 | PASS |
| Clicks at the 20 clip edges | spike ratio 1.03 to 1.86, one 3.67 at 31.09 = a sound in our master (5.14 there, 3.68 in E3), not an edge | PASS |
| Loudness | -15.6 LUFS I, LRA 16.1, TP -1.1 dBTP (master -15.2 / 22.8 / -1.5); Edits has no limiter | PASS (note) |
| Picture vs master | mean abs 0.5 to 1.9 at sampled frames (HEVC re-encode) | PASS |

I cannot hear: Sourabh listens on the page.

## 2026-11-18 (day): join fix at 0:38.77 (Sourabh: "feels merged, not natural")
K3b (44C06546) fade-out 0.033 > **0.3 s** (ends 38.800 as before). The G/C chord was cut at full level (-12 dB) straight
into the repeat (-25 dB); now it eases to the repeat's level. He picked option B on a preview page. Re-exported
(FHD 30 fps SDR High) over `THODA-WAQT-POST-export.mp4`: vs the old export the ONLY change is 38.53-38.80 (null test);
Kadhal entry identical (no burst); all 10 clips licensed + available. Project saved.
Full re-check (`check_post.py` on the new export): 62 measured values, 60 identical to the approved export; changed only
the G/C chord average 37.9-38.77 (-16.1 > -17.6 dB, the intended fade) and the repeat strike 38.79 > 38.78 (10 ms window).
Cry dips, voices, Kadhal entry (no burst), Simple Duet, null test, loudness -15.6 LUFS, picture vs master and the S1 > S2
cut at frame 1209 all unchanged. Edits project read back by MCP: 11 elements = the table above except K3b fade-out 0.3.
