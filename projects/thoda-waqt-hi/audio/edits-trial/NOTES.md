# TIME HEALS TRIAL: HOOK1 with Trim A + Trim C, Repeat R1 (worker, 2026-11-18, `../../BUILD-BRIEF-HOOK1-TRIM.md`)

Result: **PASS.** Export `TIME-HEALS-TRIAL-export.mp4` (this folder; copy at `~/Desktop/TIME-HEALS-TRIAL.mp4`).
Nothing shared or posted, nothing committed. Numbers: `check-trial-master.json` (`check_trial_master.py`),
`check-trial.json` (`check_trial.py`, copy of `../edits-hook1/check_hook1.py` on the new times).

## 1. Master `anim/JOIN/thoda-waqt-TRIAL-30fps.mp4` (`build_trial_master.py`)

From the HOOK1 master (4323 frames), HOOK1 frame numbers:
- Trim A: frames 0-596 kept; new 597-605 = 9-frame dissolve of wide 597-605 into hands 678-686 (weights (k+1)/10);
  from new 606 = old 687.
- Trim C: 967-1011 removed; hard cut to the morning room at new frame 886 (29.533).
  **Last kept frame 966 checked at full size** (chin crops 960-971): the bead hangs at the chin in every frame, none is
  mid-fall, so the cut stays at 967 as planned (not moved).
- Sound cut with the picture: equal-power crossfade 0.2 s centred on the dissolve (new 19.95-20.15) and 0.1 s centred
  on the hard cut (29.483-29.583). Both cuts sit in rain only (-41 dB), levels flat across both.
- h264 High crf 14 (preset slow), yuv420p, 30 fps, AAC 48 kHz 320k. Copied to `~/Movies/edits-import/`.

| Check | Result | |
|---|---|---|
| Frames | 4197 (2:19.900), audio 139.904 s | PASS |
| Picture vs HOOK1 (every kept frame, mapped) | mean abs 0.11, max 0.44 (re-encode only); dissolve frames = expected blend (0.33-0.47) | PASS |
| Hard cuts | same list as HOOK1 mapped: 189, 510, 539, **886**, 1392, 1458, 1538, 2024, 2401, 4019 (step 53.7 at 886 vs 1.1 either side) | PASS |
| Dissolve | steps 4.5-4.7 for 597-606, 1.3 before, 0.8 after: smooth, no pop | PASS |
| Black / freeze | only the last frame (as HOOK1); freeze pairs 15 = HOOK1 15 | PASS |
| A/V sync (cross-correlation vs HOOK1) | new 20.2 = old 22.9: lag 0.000 ms (r 0.9996); 24.0=26.7: 0.000; 28.0=30.7: 0.000; after C 29.6=33.8: 0.000; 31.9=36.1 (first S2 sound): 0.000 (r 1.0); 60.0=64.2 and 130.0=134.2: 0.000 / 0.021 ms | PASS |
| Clicks at the cuts | A: 2nd-diff peak 0.3x the local 99.9 percentile; C: 1.29x (normal noise) | PASS |

## 2. Edits project "TIME HEALS TRIAL" (id 5393761A-110F-4A71-94EB-0A136C993DF4), saved, left open

"THODA WAQT POST" not opened. "TIME HEALS HOOK1" opened read-only twice (read elements and asset rows), closed, never
saved or edited.

**What happened, in order:**
1. Built first exactly as the brief said: new project, master imported, each song fresh from the library at 0,
   shortened on the right, slipped, moved, volume, fades (no left trims). Read-back matched the table below exactly.
   Its export **failed**: three ~20 ms ticks of Kadhal Rojave at full level at the C1a start (37.63, 37.70, 37.79;
   music layer -27 to -33 dB in 10 ms, peak -19 dBFS; HOOK1 there: -45). Two more exports were bit-identical
   (deterministic). Moving the silent lead 0.5 s earlier changed nothing. Cause: the fresh adds resolved Kadhal
   Rojave to a newly cached copy (asset C777278F; Dil Ki Khamoshi to 97291F10), while HOOK1 plays A82805F8 / 9FA920F5.
   The same fresh project also lost the Repeat's fade-out on export (tail -21 dB to 31.8 then a hard stop), although the
   element read back fade-out 1.4667. That project is renamed **"TRIAL fresh-add DO NOT USE (Kadhal ticks)"**
   (915A13AE), not deleted (your call).
2. Rebuilt as the director's plan step 2 says: Edits' own duplicate of "TIME HEALS HOOK1" (shared media, HOOK1's
   cached assets), HOOK1 master deleted, TRIAL master imported (main track, 0 to 139.9), K1-K3b moved -2.7, the
   silent lead / C1a / C1b moved -4.2, the Repeat moved to 29.5 and **shortened on the right** at 31.8 (trimEnd).
   No left trims, no other edits; fades and volumes are HOOK1's own. Renamed "TIME HEALS TRIAL". This export is clean.

Read back after the build (elements + exactElementValues + getElement), HOOK1 vs TRIAL:

| Clip | id | HOOK1 timeline | TRIAL timeline | Shift | Source in/out | Vol (bits) | Fades |
|---|---|---|---|---|---|---|---|
| P1 Dil Ki Khamoshi | 8F8577BE | 7.7333-16.8333 | 7.7333-16.8333 | 0 | 129.8333-138.9333 | 0.926 (3feda1cac083126f) | 1 / 1.5 |
| K1 hit | FF87C467 | 23.4333-24.0333 | 20.7333-21.3333 | -2.7 | 138.9667-139.5667 | 1.286 (3ff49374bc6a7efa) | 0.05 / 0.3 |
| K2 | 59231816 | 23.7333-25.2333 | 21.0333-22.5333 | -2.7 | 139.2667-140.7667 | 0.65 (3fe4cccccccccccd) | 0.3 / 0.7 |
| K3base | 3E2BEBDB | 24.5333-27.4000 | 21.8333-24.7000 | -2.7 | 140.0667-142.9333 | 1.2 (3ff3333333333333) | 0.7 / 0.3 |
| K3top1 | EC3C7570 | 24.5333-26.9667 | 21.8333-24.2667 | -2.7 | 140.0667-142.5000 | 0.602 (3fe34395810624dd) | 0.7 / 0.3 |
| K3b | 964AAF26 | 27.1000-32.2333 | 24.4000-**29.5333** | -2.7 | 142.6333-147.7667 | 1.802 (3ffcd4fdf3b645a2) | 0.3 / 0.3 |
| Repeat (R1) | B4157672 | 32.2000-35.2000 | **29.5000-31.8000** | -2.7, right end -3.4 | 143.5000-**145.8000** | 0.64 (3fe47ae147ae147b) | 0.031667 / 1.466667 |
| Kadhal silent lead | C4D685AE | 41.4333-42.4333 | 37.2333-38.2333 | -4.2 | 0-1 | 0.001 (3f50624dd2f1a9fc) | 0.375 / 0.125 |
| C1a Kadhal Rojave | 9430BF6B | 41.8333-55.5333 | 37.6333-51.3333 | -4.2 | 36.9-50.6 | 0.21 (3fcae147ae147ae1) | 3 / 1 |
| C1b | 4DB133E5 | 54.5333-61.6667 | 50.3333-57.4667 | -4.2 | 49.6-56.7333 | 0.35 (3fd6666666666666) | 1 / 3 |

= the director's "After A + C" table exactly. Track order as HOOK1 (C1b track 1 ... P1 track 10). Licensed audio
45.77 s (< 60). `licensedMusicStatus`: all 10 licensed, available, full window (Kadhal on A82805F8, Dil on 9FA920F5).
Export settings: 1080x1920 + HD + nineBySixteen, 30 fps, SDR, High.

## 3. Export check (`TIME-HEALS-TRIAL-export.mp4`: HEVC 1080x1920 30 fps, 4197 frames, 2:19.900, AAC 44.1 kHz 126 kbps)

TRIAL times. HOOK1 column = `../edits-hook1/check-hook1.json` (same code at HOOK1 times).

| Check | TRIAL | HOOK1 | |
|---|---|---|---|
| Songs in | P1 -24.2 (swell -19.6), hit -22.4, build -16.7, peak bar -13.9, G/C -17.6, Kadhal bed -29.8 | -24.2 (-19.6), -22.4, -16.6, -13.9, -17.6, -29.8 | PASS |
| Cry dips (song over cry, phone band) | 6.3 / 12.1 / 19.2 dB | 6.4 / 12.0 / 19.2 | PASS |
| Rain-only pause | 15.8 to the K hit: music layer -52.2 dB rms 17.03-20.68 | (was 7.6 s, now 4.9 s) | PASS |
| K hit | onset 20.78 (clip 20.733), level -22.4 | 23.43 | PASS |
| K3b end on the cut | K3b ends 29.5333 = picture cut frame 886 (29.533, step 54.8 vs 1.8 / 1.7); its 0.3 s fade -18.2 / -19.7 / -25.7 | | PASS |
| Join / Repeat | 0 windows under -40 dB in 29.03-30.03; repeat strike 29.51 (HOOK1 32.21 - 2.7); repeat -24.0 before its fade, -23.7 over the first 0.7 s of the room | 0; 32.21; -23.6 / -23.7 | PASS |
| Repeat gone before the first Scene 2 sound (31.9) | per 0.1 s 31.0-32.0: -26.1 -28.4 -28.9 -30.7 -34.4 -37.0 -41.3 -48.9 -62.3 -55.1; 31.85-31.95: -61.7 rms (floor) | | PASS |
| Kadhal entry (37.63) | lead peak -32.6 dBFS, loudest 45 ms window 37.13-38.63 **-42.0 dBFS: no burst**; fade-in -45.0 / -37.2 / -30.5 per s | -32.8; -42.0; same | PASS |
| Kadhal rise / out | +5.2 dB; out to -47.8 by 57.47 | +5.2; -47.9 | PASS |
| Gone before Simple Duet | S2>S3 centre 57.47 to Duet's first cue 70.67: -47.4 dB rms (codec floor) | -47.0 | PASS |
| Null test after Scene 2 vs TRIAL master | 57.52 to end: residual -24.6 dB vs master (per 10 s -22.5 to -28.5) = song-free start (0.3-7.6: -23.1); AAC only | -24.6 | PASS |
| Voices over music | girl 23.2 dB, Mummy 30.4 dB | 23.2, 30.2 | PASS |
| Clicks at the 19 clip edges | 0.01 to 3.42. Max 3.42 at 21.833 = the master sound HOOK1 had at 24.53 (3.31; master itself 5.05 there). P1 start 2.97: the spike 10 ms before the edge (7.7228), same size in all three exports (2nd-diff 0.126 TRIAL / 0.160 HOOK1 / 0.158 POST, -30 dB 5 ms), only the ratio moved | max 3.31 | PASS |
| Loudness | -15.6 LUFS I, LRA 15.8, TP -1.5 dBTP (master -15.3 / 22.3 / -1.6) | -15.7 / 16.3 / -1.4 | PASS |
| Picture vs master | mean abs 0.5 to 1.9 at 15 frames incl. the dissolve (597-606), the cut (884-887) and the last frame | 0.5 to 1.8 | PASS |
| Songs = HOOK1's songs at the new places | TRIAL music layer vs HOOK1 music layer piece by piece: P1 (offset 0) corr 0.997, gain -0.02 dB; K hit to K3b end (+2.7) 0.999, -0.01 dB; Repeat before its fade (+2.7) 0.998; Kadhal 37.2-57.5 (+4.2) 0.998, -0.01 dB; lag 0.00-0.01 samples everywhere. Song-free pieces both at the codec floor | | PASS |

## For Sourabh's ear

I cannot hear. Measured: the pause is now 4.9 s of rain (15.8 to 20.73), the hit lands 0.5 s after his hands are in,
the bowed head ends where the K3b phrase ends (29.53), and the Repeat's soft strike now sits on the cut into the
morning room and fades out by 31.8, before the first room sound at 31.9 (the R1 choice). That cut onto a chord is the
one place the director flagged to be heard, not read.
