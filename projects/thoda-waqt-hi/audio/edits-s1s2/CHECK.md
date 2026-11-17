# Edits step 1: Scenes 1+2 with the Instagram songs, exported and checked (worker edits12, 2026-11-18)

Listen: http://localhost:8772/edits-s1s2/listen.html (exported video on top; switch export / our master / songs only).
Numbers: `check.json`, `envelope.json`, made by `check_s1s2.py`. Nothing shared or posted. FINAL project not changed
(opened read-only to copy its values, closed without edits).

## Result

**The export keeps both songs.** `S1S2-edits-export.mp4`: 1080x1920, 30 fps, 1942 frames (= the master cut),
64.733 s, **HEVC** (Edits' export is HEVC-only: "codec h264 is not supported"), AAC-LC 44.1 kHz stereo ~126 kbps.
Export settings: HD, 9:16, High, SDR, 30 fps. No "without music" popup.

Music present: export minus master (aligned 47.7 samples, gain -0.05 dB, fitted on 1 to 13 s): residual where no song
plays -41 to -55 dB (codec hiss only); with the songs -12 to -31 dB, i.e. 15 to 40 dB above that floor.

## What was built (project "THODA WAQT S1-S2 CHECK", id 3E2417C8-DD64-4A5D-A47A-D67E28682703, rename read back from home)

Video: `S1S2-master-cut-30fps.mp4` = `anim/JOIN/thoda-waqt-S1-S5-qafix-30fps.mp4` frames 0 to 1941 (0:00 to 1:04.733, the
S2 > S3 dissolve end), x264 crf 14, AAC 320k 48 kHz; copied to Edits' sandbox tmp. Project frame rate set 30.

**Licensed audio: 41.3 s (the FINAL stack would be 66.4 s).** What I changed, without changing what is heard: every
stack of in-sync copies (same source offset) became ONE chain of single clips that crossfade at exactly the old fade
ramps. Edits' volume and fades are linear in amplitude and in-sync copies add (EDITS-SONG-MAP calibration), so the
summed gain curve is the same line, point for point:

| Clip | Timeline | Source | Volume | Fade in / out | Replaces |
|---|---|---|---|---|---|
| P1 Dil Ki Khamoshi | 14.300 to 23.400 | 129.833 to 138.933 | 0.926 | 1.0 / 1.5 | P1 (same) |
| K1 hit | 30.000 to 30.600 | 138.967 to 139.567 | 1.286 | 0.05 / 0.3 | P2a (same) |
| K2 | 30.300 to 31.800 | 139.267 to 140.767 | 0.982 | 0.3 / 0.7 | P2b-1 + P2b-2 (0.609 + 0.373) |
| K3 | 31.100 to 37.000 | 140.067 to 145.967 | 1.802 | 0.7 / 0.5 | all four (0.982 + 0.553 + 0.267) |
| K4 | 36.500 to 37.800 | 145.467 to 146.767 | 1.193 | 0.5 / 0.3 | after P2b-1's fade (0.373 + 0.820) |
| K5 | 37.500 to 38.600 | 146.467 to 147.567 | 0.820 | 0.3 / 0.5 | P2c-1 + P2c-2 |
| K6 | 38.100 to 39.100 | 147.067 to 148.067 | 0.267 | 0.5 / 0.3 | P2c-2 tail |
| C1a Kadhal Rojave | 44.533 to 58.233 | 36.900 to 50.600 | 0.21 | 3 / 1 | C1 up to the lift |
| C1b | 57.233 to 64.367 | 49.600 to 56.733 | 0.35 | 1 / 3 | C1 + C2 (0.21 + 0.14) |

All Dil Ki Khamoshi clips on offset -108.967 (as FINAL). One difference: Edits snaps to the 30 fps project's frames, so
Kadhal Rojave starts at 44.533 (FINAL 44.517, a 60 fps project) and both its clips sit on offset +7.633 (FINAL +7.650):
its downbeat lands 17 ms before head to shoulder instead of on it. Inaudible; the two clips share one offset, so the
crossfade is in sync. All volumes read back exactly (one, K6, first read back 1.0 although the call said 0.267; set
again and read back 0.267 before export). `licensedMusicStatus`: all 9 clips licensed, available, full window.

## Checks (sound-mix rules)

| Check | Measured | Verdict |
|---|---|---|
| Songs in the file | music layer 15 to 40 dB over the codec floor where placed | ok |
| Music under the speech lines | none: girl 0:00.4 to 0:14.2 (5 lines), his line 0:06.7 to 0:09.9, Mummy 0:42.2 to 0:44.0 all sit where no song plays (margins 23 to 32 dB = speech over codec hiss) | ok |
| His cry under the Scene 1 song | cry 0:30.55 / 0:31.45 / 0:33.6: the song is **9.5 / 16.9 / 20.7 dB over the cry** (approved reference mix: 5.9 / 15.7 / 17.3) | **listen**: same design, 1 to 3.5 dB more song than approved (the +8.2 dB level match plus his earlier "louder") |
| S1 entry and first swell | silent to 14.3, -29 dB at 15.0, swell -18 dB at 16.0 | ok |
| Her leaving, decay, pause | swell -17.7 dB at 21.5, -50 dB by 23.0; 0:23.4 to 0:30.0 at the hiss floor (max -43.6) | ok |
| Return on the hit | -18.7 dB at 30.1 (the song's hit), dip to -31 at 30.3, rising from 31.1 | ok |
| Peak on the 36.43 match cut | loudest 100 ms at 36.1 (-11.9 dB); 35.9 to 36.5 mean -12.8 vs 33 to 35 mean -15.3; at the cut -13.6 | ok (peak 0.3 s before the cut, inside the song's peak bar) |
| Tail after the cut (dB vs the cut, every 0.2 s) | 0 / -1.4 / -5.9 / -4.2 / -6.7 / -8.4 / -10.3 / -13.4 / -12.2 / -12.9 / -15.0 / -18.0 / -33.5 / -37.4 / -48.3 | ok: the planned gain curve x the song's own easing bars (146 to 147.5); gone by 39.1 |
| Scene 2 entry on the head lift | from 44.53: -48 / -42 / -37 / -30 dB at 44.5 / 45.5 / 46.5 / 47.5 (3 s fade) | ok |
| Rise on head to shoulder | bed 0:50 to 0:57 -30.9 dB, lift 0:59 to 1:01 -25.6 dB: **+5.3 dB** (gain step +4.4 dB) | ok |
| Gone before the S2 > S3 dissolve end | -40 dB at 1:04.0, -55 at 1:04.3, -66 at 1:04.5 (silent from the dissolve centre 1:04.37) | ok; no Simple Duet in this cut (it enters later in Scene 3) |
| Clicks at every clip edge (25 edges, 14.3 to 64.37) | 2nd-difference spike within 10 ms of the edge vs the 99.5th percentile of the 0.5 s around it: 0.03 to 1.62 (no outlier) | ok, no click |
| Loudness | export -16.2 LUFS integrated, LRA 16.4, true peak -1.6 dBTP, sample peak -1.57 dBFS (master cut: -17.1 / 22.3 / -1.6) | ok, no clipping; under the -14 target (Edits has no limiter, so it stays where the songs put it) |

## Open

1. **Sourabh listens** on the page: mainly the cry under the song (0:30 to 0:34) and the whole S1 > S2 handoff.
2. Delivery format: the file is HEVC + AAC 126 kbps (Edits' fixed export). If H.264 is needed, transcode it with
   ffmpeg (copy the audio); not done here.
3. A 64.7 s video with 41.3 s of licensed clips (38.1 s of timeline covered by songs) exported WITH the songs, so the
   60 s rule is about licensed audio, not video length. Whether Edits counts clip seconds or covered seconds is still
   unknown (both are under 60 here); the full film's Scenes 1+2 need the merged chains above to stay safe.

---

# v2: the hold (+0.567 s) and the cry dips (worker hold57, 2026-11-18, `BUILD-BRIEF-S1-HOLD.md`)

Listen: http://localhost:8772/edits-s1s2/listen.html. Version buttons on top: **v2 WITH cry dips** (first), **v2 NO dips**,
v1. Each with export / our master / songs only. Numbers: `check-v2.json`, `check-v2-nodip.json` (and `check-v1.json`, v1
re-measured with the new cry and chord rows), `envelope-v2*.json`. Script: `check_s1s2.py --export F --tag T [--dip]`.

**Files.** `S1S2-edits-export-v2.mp4` (dips) and `S1S2-edits-export-v2-nodip.mp4`: HEVC 30 fps, 1959 frames, 65.300 s,
AAC 44.1 kHz. Picture = `S1S2-master-cut-v2-30fps.mp4` (new 30 fps master `anim/JOIN/thoda-waqt-FULL-30fps.mp4` frames 0
to 1958 = 0:00 to the new S2 > S3 dissolve end 1:05.300; x264 crf 14, AAC 320k) frame for frame (2.0 to 2.3, encode
noise); the cut is frame 1110 = 37.000 in both. Edits project "THODA WAQT S1-S2 CHECK" is **left in the DIP state**.

**What changed in Edits** (offset -108.967 for every Dil Ki Khamoshi clip, unchanged; all values read back):

| Clip | Timeline | Source | Volume | Fades | vs v1 |
|---|---|---|---|---|---|
| Video | 0 to 65.300 | new master cut v2 | 1 | | replaced (`replaceElementMedia`), right edge +0.567 |
| K2 | 30.300 to 31.800 | 139.267 to 140.767 | **0.65** (no-dip: 0.982) | 0.3 / 0.7 | dip 1 |
| K3base | 31.100 to **33.967** | 140.067 to 142.933 | **1.20** | 0.7 / 0.3 | dip 2 (no-dip: one K3 31.1 to 37.5, 1.802, 0.7 / 0.5) |
| K3top1 | 31.100 to 33.533 | 140.067 to 142.500 | 0.602 | 0.7 / 0.3 | dip 2 |
| K3b | 33.667 to 37.500 | 142.633 to 146.467 | **1.802** | 0.3 / 0.5 | dip 2 (see below) |
| K4 | **37.000 to 38.000** | 145.967 to 146.967 | 1.193 | 0.5 / 0.3 | AUDIO-QA table |
| K5 | **37.700** to 38.600 | 146.667 to 147.567 | 0.820 | 0.3 / 0.5 | AUDIO-QA table |
| K6 | 38.100 to 39.100 | 147.067 to 148.067 | 0.267 | 0.5 / 0.3 | unchanged |
| C1a Kadhal Rojave | **45.100 to 58.800** | 36.900 to 50.600 | 0.21 | 3 / 1 | +0.567, same source |
| C1b | **57.800 to 64.933** | 49.600 to 56.733 | 0.35 | 1 / 3 | +0.567, same source |

P1 and K1 unchanged. **One change from Fixes 2, same gain curve:** Fixes 2 had base 1.20 to 37.5 + top2 0.602 from 33.65.
Measured on the first dip export: a copy made by trimming a clip's LEFT edge plays 15 samples (0.31 ms) off its twin in
Edits, so base + top2 comb-filtered and the song's peak bar (34 to 37.5) came out 0.8 to 0.9 dB low (top1, trimmed on the
right only, sums exactly). Now the base ends at 33.967 and crossfades into one clip at 1.802 over 33.667 to 33.967:
1.2 + 0.602u, the designed curve, with no long stack. Edits snapped the split to frames (33.533 / 33.667, plan 33.55 /
33.65). **Licensed audio: 44.1 s dips, 41.3 s no-dip** (under 60). `licensedMusicStatus`: all clips licensed, available,
full window. Export: no popup; the songs are in (15 to 40 dB over the codec floor).

| Check | v2 dips | v2 no-dips | Result |
|---|---|---|---|
| Voices: girl 0:00.4 to 0:14.2, his line, Mummy 0:42.8 to 0:44.6 | 23 to 32 dB over the music (no song under any line) | same | PASS |
| Cry under the song, phone band 300 to 3400 Hz, song over cry | catch 1 (30.55) **7.1**, exhale (31.45) 19.9, catch 2 (33.6 to 34.05) **21.6** dB | 10.5 / 20.1 / 23.3 (= v1) | dips work: -3.4 dB at catch 1; -3.5 to -3.7 dB at 33.6 to 33.7, -1.7 over the whole catch-2 window. Same method on both (AUDIO-QA's 9.1 / 13.7 / 19.5 used other windows); his ear decides |
| Song level outside the dips | 0.0 dB vs no-dip 31.8 to 33.2 and 34.0 to 37.0; -0.3 / -0.4 dB in the tail | | PASS |
| S1 entry, her leaving, pause, return on the hit (30.1) | as v1 | as v1 | PASS |
| Peak and the cut | loudest 100 ms 36.1 (-12.0 dB), at the cut 37.0 -13.5 (1.5 dB under the peak, as AUDIO-QA expected) | 36.1 / -13.4 | PASS |
| **The chord on the cut** (best triad, 0.4 s windows) | Fm to 35.4, G (Gm/Dm/G with B, the leading note) to the window ending at 37.2, from 37.2 C / C minor held to 38.4; the 37.0 window reads C + Eb with Ab on top | same | PASS: the picture changes as the song resolves (K4 starts on source 145.967, the tonic downbeat) |
| Tail after the cut, dB vs the cut every 0.2 s | 0 / -4.4 / -8.3 / -8.6 / -12.0 / -12.9 / -13.0 / -16.2 / -20.2 / -24.4 / -35.5 / -50.8 | 0 / -3.9 / -7.9 / -8.7 / -11.4 / -12.6 / -12.6 / -14.7 / -19.7 / -24.4 / -34.9 / -50.9 | PASS: smooth, faster than AUDIO-QA's estimate (-12.6 at +1.0 vs -6.8); gone by 39.1 |
| Tail gone before 39.25 (the new F section) | 39.15 to 44.4 max -41.1 dB (codec floor, no song) | -41.1 | PASS |
| Scene 2 entry on the head lift (45.1, 3 s fade) | -47 / -42 / -37 / -29 dB at 45.07 / 46.07 / 47.07 / 48.07 | same | PASS |
| Rise on head to shoulder (58.8) | bed 50.6 to 57.6 -30.9 dB, lift 59.6 to 61.6 -25.6 dB: +5.3 dB | same | PASS (as v1) |
| Gone before the S2 > S3 dissolve end (65.3) | -52.6 at 64.87, -68.5 at 65.07; after 64.97 max -50 (codec floor) | same | PASS |
| Clicks at all 27 clip edges | spike vs local 99.5th pct 0.13 to 1.62 (v1 0.03 to 1.62) | same range | PASS |
| Loudness | -16.3 LUFS I, LRA 16.2, TP -1.7 dBTP | -16.1 / 16.5 / -1.6 | PASS with v1's note (under -14; Edits has no limiter) |

Not listened to by me (I can't hear). For him: the cry WITH vs WITHOUT dips at 0:30 to 0:34, and the hold at 0:36 to 0:38.

---

# Song-ending auditions A / B / C (worker end3, 2026-11-18, `AUDIO-BRIEF-S1-END-AUDITION.md`)

Listen: http://localhost:8772/edits-s1s2/end.html (three players, each starts at 0:26). Files `end-A.mp4` (= the v2 dip
export, the project was in that state), `end-B.mp4`, `end-C.mp4`: Edits exports, HEVC 30 fps, 1959 / 1977 / 1995 frames.
Masters: `make_end_cuts.py` -> `S1S2-master-cut-end{B,C}-30fps.mp4` (S1 v13 frames to the cut + the v2 cut from Scene 2's
frame 0; S1 sound rebuilt by `join_s1_s5.scene1_nomusic(new=cut)` through the FULL bus, rain to the cut; rebuilt A vs
v2 cut: lag 0, residual -26 dB = two AAC generations). Numbers: `check-end{A,B,C}.json`, `end-measure.json`
(`measure_end.py`). **Edits project left on B.**

| | A cut 37.0 | B cut 37.6 | C cut 38.2 |
|---|---|---|---|
| Song tail in Edits | K3b to 37.5 + K4/K5/K6 (v2) | K3b 33.667 to 39.100 (src 148.067), 1.802, fade out 1.5 from the cut; K4-K6 deleted | K3b to 38.600 (src 147.567), fade out 1.2 from 37.4 |
| C lands (chroma) | 37.0 | 37.0 | 37.0 |
| C rings before the cut | 0 | 0.6 s at full | 1.2 s (full to 37.4, then fading) |
| Song at the cut | -1.5 dB vs peak (36.1) | -3.2 dB vs the landing (own decay), -6.6 vs peak | -11.8 dB vs the landing, -15.2 vs peak |
| After the cut (vs landing) | -6 / -10 dB at +0.5 / +1 s | -6 / -11 dB at +0.5 / +1 s, -30 dB at 39.0 | -19 dB at +0.25, -30 dB at 38.6 |
| Song past 39.15 (new F section 39.25) | -41 dB (floor) | -41 dB | -41 dB |
| Scene 2 songs | 45.1 / 57.8 | +0.6: 45.7 / 58.4 | +1.2: 46.3 / 59.0 |
| Licensed audio | 44.1 s | 42.8 s | 42.3 s |
| Loudness I / TP | -16.3 / -1.7 | -16.2 / -1.2 | -16.2 / -1.2 |

All: voices clear (no song under any line), cry margins unchanged (7.0 / 19.8 / 21.6), Scene 2 entry and +5.3 dB lift
unchanged, no click (spike ratio max 1.95, at the C1a start under -47 dB), `licensedMusicStatus` all licensed. The triad
reads C / Cm held 37.2 to 38.4 window starts, then the turnaround. Picture: S1's push keeps tightening after 37.0, so in
B and C the head is a little bigger on the cut than S2-10's first frame (strip checked: no glitch).

---

# Echo auditions D1 / D2 (worker echo1, 2026-11-18, `AUDIO-BRIEF-S1-ECHO.md` + Sourabh: extra time goes to the cry face)

Listen: http://localhost:8772/edits-s1s2/end.html (D1, D2 on top). Files `end-D1.mp4` (2030 frames, 67.667 s), `end-D2.mp4`
(2039, 67.967 s), Edits exports. Masters: `make_echo_cuts.py` -> `S1S2-master-cut-endD{1,2}-30fps.mp4` (S1 v13 to the cut,
v2 cut's Scene 2 from its frame 0, so the morning keeps its length; rain run past 39.17 with a second splice from 7 s
back; builder = scene1_nomusic at cut 37.6, residual -240 dB). **Edits project left on D2.**

**Found moved by hand before any edit:** K3b (305D1C66) right edge at 39.767 / source 148.733 instead of B's 39.100 /
148.067 (would have played into the new F section from 39.25). Everything else matched B + dips (video 0 to 65.9;
P1, K1, K2 0.65, K3base, K3top1, C1a 45.7, C1b 58.4: timeline, source, volume, fades as in the tables).

| Clip | D1 | D2 |
|---|---|---|
| Video | 0 to 67.667 (endD1 master) | 0 to 67.967 (endD2 master) |
| K3b | 33.667 to **38.133**, src 142.633 to 147.100, 1.802, fades 0.3 / **0.567** (C full one beat to 37.567, then fades out before the turnaround) | same |
| **Echo** (new track) | **38.100 to 39.100, src 145.900 to 146.900** (the C landing, 35 frames = 2 beats after the original), **0.57** (-10 dB vs K3b), fades 0.032 / 0.6 | same |
| C1a / C1b | 47.467 / 60.167 (+2.367, same source) | 47.767 / 60.467 (+2.667) |
| Cut S1 > S2 | **39.367** (next downbeat after the landing) | **39.667** (S1 v13's last frame) |

Measured (music layer, dB vs the landing 37.0 to 37.3 at -15.4): original fades to -18.7 by 38.05; echo attack -7.2 at
38.15 (about 10 dB under the original's +2.4 attack), -25 at 38.9, gone (-44) at 39.1; after 39.15 only the codec floor
(-62), so no F section. Edge clicks: all clip edges 0.6 to 1.5; the 2.72 at 38.498 is a raindrop in our master (4.4 there
too). Cry margins 7.0 / 19.8 / 21.6 (unchanged), voices clear, -16.3 LUFS, TP -1.2. Licensed audio 42.8 s.
