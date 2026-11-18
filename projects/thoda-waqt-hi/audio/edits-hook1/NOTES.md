# TIME HEALS HOOK1: the POST songs on the new opening (worker, 2026-11-18, `../../EDITS-BRIEF-HOOK1.md`)

Result: **PASS.** Export `TIME-HEALS-HOOK1-export.mp4` (this folder). Nothing shared or posted, nothing committed.
Numbers: `check-hook1.json` (`check_hook1.py`, a copy of `../edits-final/check_post.py` with every time shifted by
-197/30 s, plus a null test against the POST export's music layer). Clip lists: `post-elements.json`, `hook1-elements.json`.

## Edits project "TIME HEALS HOOK1" (id 41142FC8-E613-44A5-9B53-64583B95D97A), saved, left open

"THODA WAQT POST" was opened read-only (11 elements read, nothing changed, closed without saving). New project, 30 fps:
video `anim/JOIN/thoda-waqt-HOOK1-30fps.mp4` (imported as `~/Movies/edits-import/thoda-waqt-HOOK1-30fps.mp4`, 0 to
144.100, 4323 frames). Each song added fresh from the library at 0, shortened on the RIGHT (trimEnd at its length),
slipped to its source in-point, moved, then volume and fades set. No left trims. Each new clip got its own track,
inserted under the video, so the track order is the same as POST (C1b on track 1 ... P1 on track 10).

Read back after the build (elements + exactElementValues), POST vs HOOK1:

| Clip | POST id | HOOK1 id | POST timeline | HOOK1 timeline | Source | Vol (bits) | Fades | Diff |
|---|---|---|---|---|---|---|---|---|
| P1 Dil Ki Khamoshi | 548D9D9D | 8F8577BE | 14.300-23.400 | 7.7333-16.8333 | 129.8333-138.9333 | 0.926 (3feda1cac083126f) | 1 / 1.5 | -6.566667 time, 0 else |
| K1 hit | 9C4CAEE9 | FF87C467 | 30.000-30.600 | 23.4333-24.0333 | 138.9667-139.5667 | 1.286 (3ff49374bc6a7efa) | 0.05 / 0.3 | same |
| K2 | F633B952 | 59231816 | 30.300-31.800 | 23.7333-25.2333 | 139.2667-140.7667 | 0.65 (3fe4cccccccccccd) | 0.3 / 0.7 | same |
| K3base | B45F47F8 | 3E2BEBDB | 31.100-33.9667 | 24.5333-27.4000 | 140.0667-142.9333 | 1.2 (3ff3333333333333) | 0.7 / 0.3 | same |
| K3top1 | EF790340 | EC3C7570 | 31.100-33.5333 | 24.5333-26.9667 | 140.0667-142.500 | 0.602 (3fe34395810624dd) | 0.7 / 0.3 | same |
| K3b ("Dil Ki Khamoshi 6") | 44C06546 | 964AAF26 | 33.6667-38.800 | 27.1000-32.2333 | 142.6333-147.7667 | 1.802 (3ffcd4fdf3b645a2) | 0.3 / **0.3** | same |
| Repeat | 3AC6972E | B4157672 | 38.7667-41.7667 | 32.2000-35.2000 | 143.500-146.500 | 0.64 (3fe47ae147ae147b) | 0.031667 / 1.466667 | same |
| Kadhal silent lead | 688399D8 | C4D685AE | 48.000-49.000 | 41.4333-42.4333 | 0-1 | 0.001 (3f50624dd2f1a9fc) | 0.375 / 0.125 | same |
| C1a Kadhal Rojave | 349E9D7F | 9430BF6B | 48.400-62.100 | 41.8333-55.5333 | 36.9-50.6 | 0.21 (3fcae147ae147ae1) | 3 / 1 | same |
| C1b | 82DC1D89 | 4DB133E5 | 61.100-68.2333 | 54.5333-61.6667 | 49.6-56.7333 | 0.35 (3fd6666666666666) | 1 / 3 | same |

Every start and end differs by exactly 6.566667 s (to 1e-9); source in/out, volume bits, fades and track position are
identical. Licensed audio 46.47 s (< 60). `licensedMusicStatus`: all 10 licensed, available, full window.
Edits quirk again: setFade 1.4667 is stored as 1.4666667 (exactly POST's value).
Export settings: resolution 1080x1920 + resolutionType HD + nineBySixteen, 30 fps, SDR, High (accepted on the first call).

## Export check (`TIME-HEALS-HOOK1-export.mp4`: HEVC 1080x1920 30 fps, 4323 frames, 2:24.100, AAC 44.1 kHz 126 kbps)

Times are HOOK1 times (POST time - 6.567). POST column = POST's own `check-post.json` (same code).

| Check | HOOK1 | POST | |
|---|---|---|---|
| Songs in | P1 -24.2 (swell -19.6), hit -22.4, build -16.6, peak bar -13.9, G/C -17.6, repeat on face -23.6, Kadhal bed -29.8 | -24.2 (-19.6), -22.5, -16.6, -13.9, -17.6, -23.6, -29.8 | PASS |
| Cry dips (phone band, song over cry) | 6.4 / 12.0 / 19.2 dB | 6.3 / 12.0 / 19.2 | PASS |
| Join at 32.20 (was 0:38.77) | 0 windows under -40 dB in 31.73-32.73; repeat strike 32.21 (= 38.78 - 6.567) | 0; 38.78 | PASS |
| S1 > S2 cut | picture change at frame 1012 = 33.733 (step 55.8 vs 1.6 / 1.7 either side), in the repeat | frame 1209, 55.9 | PASS |
| Kadhal entry (41.83) | lead peak -32.8 dBFS, loudest 45 ms window 41.33-42.83 = -42.0 dBFS: **no burst** (a burst is ~-5); fade-in -45.0 / -37.2 / -30.5 per s | -33.5; -45 / -37.2 / -30.5 | PASS |
| Kadhal rise | +5.2 dB | +5.2 | PASS |
| Gone before Simple Duet | out to -47.9 by 61.7; S2>S3 centre 61.67 to Duet's first cue 74.87: -47.0 dB rms (codec floor) | -47.2 | PASS |
| Null test after Scene 2 | export vs master 61.72 to end: residual -24.6 dB vs master (per 10 s -22.5 to -28.4) = song-free start (0.3-7.6: -23.1); AAC only | -24.4 | PASS |
| Voices over music | girl 23.2 dB (0.3-7.6, before P1), Mummy 30.2 dB | 22.9, 30.2 | PASS |
| Clicks at the 20 clip edges | 0.01 to 2.54; max 3.31 at 24.53 = the sound in our master POST had at 31.09 (3.67 there). P1 start 7.733: 1.9 at the exact edge (POST 1.86), spike 10 ms before the edge in both exports, masters 1.2 | max 3.67 | PASS |
| Loudness | -15.7 LUFS I, LRA 16.3, TP -1.4 dBTP (master -15.3 / 22.9 / -1.6) | -15.6 / 16.1 / -1.1 | PASS |
| Picture vs master | mean abs 0.5 to 1.8 at 10 sampled frames incl. the cut and the last frame (HEVC re-encode) | 0.5 to 1.9 | PASS |
| **Songs moved as a block** | HOOK1 music layer vs POST music layer at t + 6.566667 s: extra lag 0.0 samples, gain -0.02 dB. P1 corr 0.993 (residual -18.4 dB vs music), K + join 0.999 (-26.2), repeat 0.998 (-24.0), Kadhal 0.998 (-24.8); 7.7 to the S2>S3 centre -23.6 dB. Song-free spans (before P1, gap, after Kadhal, rest of film): both at the codec floor (-39 to -49 dBFS), residual = that floor | | PASS |
| HOOK1 master = FULL master shifted | sample-exact (lag 0.0001 samples after 6.566667 s), residual = AAC only | | PASS |

The 7.1 / 19.9 / 21.6 cry margins in `../edits-final/NOTES.md` come from `check_s1s2.py`'s wider windows; on
`check_post.py`'s windows POST itself reads 6.3 / 12.0 / 19.2, and HOOK1 matches it.

I cannot hear: Sourabh listens. The mix is the posted reel's, with the first 6.567 s of film and sound gone; every
song sits 6.567 s earlier, on the same picture. The film now opens on his plea, with no song until P1 at 7.73.
