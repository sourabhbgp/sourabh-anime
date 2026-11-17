# Edits: "THODA WAQT FINAL (S1-S4 music)" (2026-11-17)

Built fresh in Edits (project id 7C4C94DF-6D5D-4C42-B4A3-DA3233202C3C) by worker "edits". Nothing exported, shared or
posted; no settings touched. Screenshot: `edits-final-timeline.png`. Playhead left at 0, Edits open.

Video: `anim/JOIN/thoda-waqt-S1-S4-30fps.mp4` (117.6 s; voices, sound, Simple Duet from Scene 3; no licensed music),
copied into Edits' sandbox tmp, main track, volume 1.0. Both songs added fresh from the Edits library (licensed,
available, full window). No licensed audio after 64.37 s.

Reel times used (JOINS.md, 30 fps): S1 > S2 match cut 36.433; S2 > S3 dissolve 64.017 to 64.717 (centre 64.367).
Scene 2 v12 beats (`audio/S2/timing-v12.json`) + 36.433: his head lift 44.80, head to shoulder 58.23.

## 2026-11-17, CURRENT part B: one continuous stretch, every copy on the same offset (supersedes the one-bar jump)

Sourabh heard the one-bar repeat at 0:30.3 ("starts again"). Rule now: part B = ONE continuous stretch of Dil Ki
Khamoshi, all copies on one offset (copies only shape volume).

Why the re-entry moved: from the song's hit (139.10) to its next section (fast part, 148.22) is 9.12 s, but part B
needs 11.7 s (re-entry 27.4 to tail end 39.1). Whole-bar options (build bar 2.42 s):

| Offset (src = reel + D) | Re-entry | Section change 148.22 | Under 31.5 to 36.4 | Verdict |
|---|---|---|---|---|
| D 111.383 (approved timing) | hit at 27.72 | 36.82, in the tail | build to the cut | fails: new section after the cut |
| **D 108.967 (one bar later)** | **hit at 30.13** | **39.25, after the tail ends (39.10)** | **build's loudest bars 143-145.5; its peak on the cut** | **chosen** |
| D 113.80 / 114.84 (earlier) | build downbeat at 27.3 / 27.5 | 34.4 / 33.4, mid-tear | fast section under the tear | fails: the "different music" moves under the tear |
| D 109.3, re-entry 27.4 | in the song's decay, then its own gap, then the hit at 29.8 | 38.9 | - | fails: starts, stops, starts |

Trade-off: the pause after her exit is ~6.6 s (23.4 to 30.0) instead of the approved ~4 s, and the music comes back ON
the song's hit at 0:30.13, 0.24 s before the tear lands (30.37), instead of at 0:27.7. Everything else holds: no
repeat, no jump, no new section audible, the build's strongest bars under the tear, the peak on the cut, the approved
tail curve (copies' gains and fades unchanged).

| Clip | Timeline | Source in to out | Volume | Fades |
|---|---|---|---|---|
| P2a (hit) | 30.000 to 30.600 | 138.967 to 139.567 | 1.286 | 0.05 / 0.3 |
| P2b-1 | 30.300 to 37.000 | 139.267 to 145.967 | 0.609 | 0.3 / 0.5 |
| P2b-2 | 30.300 to 37.800 | 139.267 to 146.767 | 0.373 | 0.3 / 0.3 |
| P2c-1 | 31.100 to 38.600 | 140.067 to 147.567 | 0.553 | 0.7 / 0.5 |
| P2c-2 | 31.100 to 39.100 | 140.067 to 148.067 | 0.267 | 0.7 / 0.3 |

All five read back on offset +108.967 (timeline - source = -108.967). Part B = song 138.967 to 148.067 continuous.
Where things fall: song's hit 139.10 at 0:30.13; bar lines 141.12 / 142.34 / 143.54 / 144.76 / 145.96 / 147.16 at
32.15 / 33.37 / 34.57 / 35.79 / 36.99 / 38.19; peak 145.0-145.5 at 36.0-36.5 (on the cut 36.433 = song 145.40); next
section 148.22 at 39.25, never heard. If Sourabh wants the pause shorter, D 109.3 brings the hit to 0:29.8 with the
section change at 38.9 (tail about -21 dB there).

## 2026-11-17, latest: part B re-slipped one bar so no new section plays after the cut

Sourabh heard a "different kind of music" start with Scene 2. Cause: with part B at offset -111.383 the song's fast
section (Dil Ki Khamoshi beat grid: build 139.9 to 147.2 at 1.2 s marker spacing, fast part from 148.22 at 0.94 s;
Beats-panel envelope: the build peaks at 145.0 to 145.5, eases 146 to 147.5, new section from 148) began at reel 36.82,
0.39 s after the cut. (So after file ~22 the approved reference file is NOT a straight copy of the song: its correlation
there was weak, 0.35.)

Fix: P2a (re-entry with the hit at 27.72) unchanged. The four full-part copies slipped back exactly one bar (-2.417 s,
4 beats, beat-aligned at the existing 30.3 to 30.6 crossfade): offset now **-108.967**. The post-hit bar (song 139.3 to
142.0) is heard twice (27.9 to 30.6 and 30.3 to 33.0), a one-bar repeat inside the build.

| Copy | Timeline | Source in to out | Volume | Fades |
|---|---|---|---|---|
| P2b-1 | 30.300 to 37.000 | 139.267 to 145.967 | 0.609 | 0.3 / 0.5 |
| P2b-2 | 30.300 to 37.800 | 139.267 to 146.767 | 0.373 | 0.3 / 0.3 |
| P2c-1 | 31.100 to 38.600 | 140.067 to 147.567 | 0.553 | 0.7 / 0.5 |
| P2c-2 | 31.100 to 39.100 | 140.067 to 148.067 | 0.267 | 0.7 / 0.3 |

Where things fall now (read back with beatMarkers on P2c-2): song bar lines 141.12 / 142.34 / 143.54 / 144.76 at reel
32.15 / 33.37 / 34.57 / 35.79; the build's loudest bars (143 to 145.5) under 32.0 to 36.5, its peak 145.0 to 145.5 at
36.0 to 36.5 = ON the cut; the cut 36.433 = song 145.40; the phrase eases (146 to 147.5) under the tail 37.0 to 38.5;
last marker of the old phrase 147.16 at 38.19; the new section 148.22 would be at reel **39.25**, after the tail ends
(39.10, song 148.07): never heard. Tail gains and fades unchanged (the approved-tail fit above). Meter 0:30.5 to 0:40.5,
full mix: peak 0.83 (no clipping).

## 2026-11-17, latest: match-cut tail copied from the APPROVED reference (supersedes the 1.5 s handoff below)

Sourabh: the 1.5 s fade ended the music as Scene 2 started. Target = the approved music stem's tail (reel time, dB vs
its loudest point): 36.5 0, 37.0 -3.2, 37.5 -4.0, 38.0 -7.1, 38.5 -11.4, 39.0 -23.7, 39.5 silent. Built with the full
part as FOUR in-sync copies (offset -111.383, sum 1.80 before the cut, nothing starts or stops at the cut), each held
at full and then fading late (copies fitted by least squares on the measured linear fade law):

| Copy | Timeline | Volume | Fade in / out | Fade runs |
|---|---|---|---|---|
| P2b-1 | 30.300 to 37.000 | 0.609 | 0.3 / 0.5 | 36.5 to 37.0 |
| P2b-2 | 30.300 to 37.800 | 0.373 | 0.3 / 0.3 | 37.5 to 37.8 |
| P2c-1 | 31.100 to 38.600 | 0.553 | 0.7 / 0.5 | 38.1 to 38.6 |
| P2c-2 | 31.100 to 39.100 | 0.267 | 0.7 / 0.3 | 38.8 to 39.1 |

(P2b group 0.982, P2c group 0.820: the rise before the cut changes by -0.2 / +0.2 dB only.)
Verified on our own tone (same stack, exported, measured every 0.1 s; no bump at the cut, 5 ms steps all 0.0):

| Time | 36.43 | 36.63 | 36.83 | 37.03 | 37.23 | 37.43 | 37.63 | 37.83 | 38.03 | 38.23 | 38.43 | 38.63 | 38.83 | 39.03 | 39.13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Target dB | 0.0 | -0.9 | -2.1 | -3.3 | -3.6 | -3.9 | -4.8 | -6.1 | -7.4 | -9.1 | -10.8 | -14.7 | -19.6 | -28.7 | -44 |
| Built dB | 0.0 | -0.9 | -2.3 | -3.6 | -3.6 | -3.6 | -5.1 | -6.8 | -6.8 | -8.8 | -11.6 | -16.6 | -18.2 | -31.9 | silent |

## 2026-11-17 late: handoff, reference level match, Scene 2 on downbeats, final volumes

**Edits facts measured today:** the playback meter is the SAMPLE PEAK per channel (master file 0.805/0.813, Edits read
0.798/0.813), so Edits plays the master at unity. Edits has NO limiter: a clip pushed over full scale reads 1.000 and
clips. A clip that ends WITHOUT a fade keeps sounding ~35 ms past its end (an exported tone test showed a +4.4 dB, 30 ms
bump where a base clip ended and tails started), so never butt clips at a cut: let copies run through and fade instead.

**S1 > S2 handoff (fixed, verified):** the full part (30.3/31.1 to the cut) is five in-sync copies (offset -111.383,
sum 1.80) that all fade out FROM the cut 36.433 to staggered ends 36.6 / 37.0 / 37.0 / 37.4 / 37.9. Nothing starts or
stops at the cut. The same stack rebuilt on our own tone, exported and measured every 0.1 s after the cut:
0 / -2.5 / -4.5 / -6.1 / -8.1 / -10.6 / -12.6 / -13.6 / -14.9 / -16.7 / -19.0 / -21.3 / -24.1 / -28.3 / -36.4 dB, silent at
+1.5 s: an even ~20 dB/s fall, within 0.5 dB of the plan, no bump at the cut (5 ms steps: 0.0, -0.1, -0.2 ...).

**Level match vs the APPROVED references** (sample peak, reel dBFS; reference = approved stems + scene and reel master
gain 14.31 dB, checked: the master's own peaks equal the stems' at 0:16 / 0:21 / 0:33 within 0.3 dB). Edits music =
the song's own peak in a 1 s window (measured alone in a scratch project) x the summed clip gain. Balance = music peak
minus master peak at that moment.

| Moment | Reference music / balance | Edits before | Edits after fix | Note |
|---|---|---|---|---|
| 0:16 | -11.1 / -1.8 | -18.5 / -8.8 | -10.3 / -0.6 | +0.8 vs ref |
| 0:21 | -10.3 / +1.7 | -18.8 / -6.7 | -10.6 / +1.6 | -0.3 |
| 0:28 | -10.1 / +7.4 | -18.0 / +2.3 | -9.8 / +10.4 | +0.3 (master peak lower here than stems) |
| 0:33 | -4.3 / +14.2 | -11.8 / +6.8 | -3.6 / +15.0 | +0.7 |
| 0:36 | -5.2 / +25.0 | -12.7 / +10.5 | -4.5 / +18.7 | +0.7 |
| 0:49.4 her face | -21.2 / +18.2 | -19.2 / +20.3 | -16.2 / +23.3 | +5.0 (Sourabh: louder) |
| 0:52.4 her steps | -26.7 / -15.8 | -22.0 / -11.0 | -19.1 / -8.1 | +7.6 |
| 0:54.0 silence | -29.8 / -16.5 | -21.1 / -4.0 | -18.2 / -1.1 | +11.6 |
| 0:59.8 after head-shoulder | -24.1 / -6.4 | -13.3 / +4.4 | -10.4 / +7.3 | +13.7 |
| 1:02.3 settled | -14.1 / +27.2 | -18.7 / +22.6 | -15.8 / +25.5 | -1.7 (ours fades out for the dissolve) |

Scene 1 was 7.3 to 8.5 dB under the approved mix: raised +8.2 dB (= the match +0.6). Sourabh's extra "+3 dB" is
covered by the match (+7.6 over what he heard); more would clip: the full part peaks ~-1.6 dBFS with the master (meter
0.83 over 0:30.5 to 0:38). Scene 2: the scratch reprise reference is much quieter mid-scene than what Sourabh asked for
twice by ear ("too low" at 0.05, "a little low" at 0.15), so Scene 2 follows his ear: +3 dB over the last version.

**Scene 2 on downbeats:** Kadhal Rojave's downbeats come every 1.70 s. Both copies slipped +0.533 s (offset now +7.650):
downbeat source 50.58 lands ON head to shoulder 58.233; the entry moved to the downbeat 44.517 (0.28 s before the head
lift 44.80, under the 3 s fade). The lift C2 starts 57.233 with a 1 s fade, full on the 58.233 downbeat. Both fade out
61.37 to 64.37 (dissolve centre); Simple Duet (in the master) enters later.

**Final clip table (all read back)**

| Clip | Timeline | Source | Volume | Fade in / out |
|---|---|---|---|---|
| P1 Dil Ki Khamoshi | 14.300 to 23.400 | 129.833 to 138.933 | 0.926 | 1.0 / 1.5 |
| P2a | 27.400 to 30.600 | 138.783 to 141.983 | 1.286 | 0.05 / 0.3 |
| P2b-1 | 30.300 to 36.600 | 141.683 to 147.983 | 0.332 | 0.3 / 0.167 |
| P2b-2 | 30.300 to 37.000 | 141.683 to 148.383 | 0.671 | 0.3 / 0.567 |
| P2c-1 | 31.100 to 37.000 | 142.483 to 148.383 | 0.062 | 0.7 / 0.567 |
| P2c-2 | 31.100 to 37.400 | 142.483 to 148.783 | 0.103 | 0.7 / 0.967 |
| P2c-3 | 31.100 to 37.900 | 142.483 to 149.283 | 0.632 | 0.7 / 1.467 |
| C1 Kadhal Rojave | 44.517 to 64.367 | 36.867 to 56.717 | 0.21 | 3 / 3 |
| C2 Kadhal Rojave lift | 57.233 to 64.367 | 49.583 to 56.717 | 0.14 | 1 / 3 |

Offsets (timeline - source): P1 -115.533; all P2 copies -111.383; C1/C2 +7.650.
(Supersedes the P1/P2 table and the Scene 2 volumes above.)

## Scene 1 = "Dil Ki Khamoshi" (alonesinghkdm, 3:24, Edits library) — 2026-11-17, replaces ALL Snehithane clips

Sourabh: the approved Scene 1 music (our private `S1/music-cands/11-ref-harrykehl-PRIVATE.wav`, 28.68 s, placed from
reel 11.82, plan `S1/music-plans/06-ref-snehithane-PRIVATE.json`) is a cut of this song. Matched without listening:

- **Our file** (librosa, .venv-parler): music 0 to 10.2, fade 10.2 to 13.2, DIGITAL silence 13.25 to 15.4, hard re-entry
  (onset 15.86), busy part to 28.68; ~99 BPM.
- **The song in Edits:** the beat grid shows a slow part 0 to 127, a build 127 to 147, a fast part 148 to 204. Popular
  starts 128.5 (the picker default), 1.5, 143.5. Its envelope was read from the Beats-panel waveform (32 screenshots
  across the whole song, 119.6 px/s, checked against the beat dots) and 0.5 s meter windows.
- **Cross-correlation of envelopes** (0.02 s step): file 0 to 10.2 = song **127.36** (r 0.82; next best place in the song
  0.41). File 15.5 to 22 = song **123.20** (r 0.89). File 22 to 28.6 is flat-loud, so it can't lock anything (r 0.35).
  The re-entry onset (file 15.86) lands on the song's own hit at 139.10.
- **The pause is NOT one clip's own gap.** The song's own drop-out is short: it decays from 137.4 and is near silent only
  138.1 to 139.05 (~1 s; meter windows at 141 to 148 all sound, no other gap). The reference reel stretched it by
  **4.16 s** (fade out + inserted silence). One clip from the default start 128.5 at reel 15.0 would give a ~1 s pause at
  24.6 to 25.6 and the peak at 25.6: 1.5 s early and 2 to 3 s too short against the approved shape. So two parts, the
  same song, with the gap between them, exactly as the approved file.

| # | Role | Timeline in to out | Source in to out | Volume | Fade in / out |
|---|---|---|---|---|---|
| P1 | entry, her lines end, valley, her-leaving swell, the song's own decay | 14.000 to 23.400 | 129.533 to 138.933 | 0.36 | 1.0 / 1.5 |
| P2a | re-entry (song's hit 139.10 at 27.72), rise to the tear | 27.400 to 30.600 | 138.783 to 141.983 | 0.50 | 0.05 / 0.3 |
| P2b | base from the cry dip to the cut, fades 36.43 to 39.43 | 30.300 to 39.433 | 141.683 to 150.817 | 0.39 | 0.3 / 3 |
| P2c | lift to full under the tear (in sync with P2b) | 31.100 to 39.433 | 142.483 to 150.817 | 0.31 | 0.7 / 3 |

Offsets read back (timeline - source): P1 -115.533 (= the approved file's 0 at reel 11.82 -> song 127.35); P2a/b/c
-111.383 (all three; = file 15.5 at reel 27.32 -> song 138.70). Levels follow the approved plan's gain curve (env -17 dB
under part 1, -14 then a -2 dB dip at 30.4 to 30.6 under the first cry, -11 full from 31.8), mapped so the full part is
0.70 like before: P2a 0.50 (-14), P2a->P2b crossfade 30.3 to 30.6 to 0.39 (-16, the dip), P2c lifts to 0.70 by 31.8.
The approved plan's steep entry (silent to 13, -46 dB at 14, -17 at 15) is copied by starting P1 at 14.0 with a 1 s
fade. Fades out: the song decays by itself 21.86 to 23.4 plus P1's 1.5 s fade; after the match cut 3 s (36.43 to 39.43).

Expected on playback: silent to 14.0; in by 15; her-leaving swell ~20 to 21.5; the song's own decay 21.9 to 23.4;
silence 23.4 to 27.4 (rain only, ~4 s); the hit at 27.72; dip 30.4 to 30.6; full 31.8 to 36.43; gone 39.43.
Not verified by ear. The ~4 s pause is what the approved file has (file 11.2 to 15.5). If Sourabh wants it shorter,
move P2a/P2b/P2c together earlier (keep the offsets) or P1 later.

## Clips

(SUPERSEDED for Scene 1 by Dil Ki Khamoshi above; the Snehithane rows were deleted.) Scene 1 rebuilt 2026-11-17 to copy the APPROVED Scene 1 music shape exactly (Sourabh; `S1/MUSIC-CUE-SHEET.md`). The
first build (music low from 2.4 s under the dialogue) is gone. Edits has no volume keyframes, so the envelope is made of
copies of the same song part, in sync on the same source offset, at different volumes: their gains add, and their
fades crossfade from one level to the next.

| # | Role | Song | Timeline in to out | Source in to out | Volume | Fade in / out |
|---|---|---|---|---|---|---|
| C1 | S2 bed | Kadhal Rojave x Roja Jaaneman Violin, Adharsh Arjun | 44.800 to 64.367 | 36.617 to 56.183 | 0.15 | 3 / 3 |
| C2 | S2 lift (in sync) | same | 57.233 to 64.367 | 49.050 to 56.183 | 0.10 | 2 / 3 |

**2026-11-17, Sourabh listened: Scene 2 too low.** C1 0.05 to 0.15, C2 0.03 to 0.10 (bed+lift 0.25 at head to shoulder,
+4.4 dB over the bed). No dip needed for her line "Raat bhar soya nahi?": it is reel 42.13 to 43.95, and the music only
enters at 44.80 (on his head lift, after her line), so nothing plays under it.

Offsets read back from Edits after the beat slip: A copies timeline - source = +3.333 (all three); B copies = -2.883
(all four); C copies = +8.183.

### Beat placement (method doc Step 2, song map `EDITS-SONG-MAP.md`)

Volumes and fades unchanged; each part slipped as a whole (all copies the same amount) onto the song's downbeats.
- **Part A slipped -0.333 s:** the downbeat at source 12.66 lands on **15.99** (target 16.0). Bar lines now at 13.31,
  15.99, 18.63, 21.31, 24.01: entry inside the bar from 13.31, first peak on a bar line, the song's biggest early bar
  (source 15.30, 0.70) plays 18.63 to 21.31 under the rise to her-leaving peak, next bar line 21.31 on that peak.
- **Part B slipped +2.383 s:** the downbeat at source 39.32 lands on **36.437**, 3 ms after the match cut 36.433.
  Bar lines 28.48, 31.12, 33.77, 36.44. The fullest bars cover 31.5 to 36.5: source 34.00 (0.68) at 31.12 to 33.77,
  then **the song's loudest bar, source 36.65 (0.85), at 33.77 to 36.44, ending exactly on the cut**, so the climax of
  the song is the last thing before Scene 2 and a new bar starts with the picture. The re-entry at 27.5 is a pick-up
  inside the bar before 28.48. Chosen over the smaller slip (-0.28 s, putting 36.65 on the cut) because that one puts the
  loudest bar AFTER the cut, under the fade out, and leaves 31.5 to 36.5 on two average bars (0.71, 0.68).
- No hand beat markers from Sourabh were found on the clips (all markers "auto"); if he adds "main tune" / "biggest
  swell" markers, they replace these anchors.

**Scene 1 shape as built, with the MEASURED Edits curve** (Step 0: volume linear in amplitude, fades linear, in-sync
copies add with no bulge). Effective level = summed gain x the song's own bar level (song map), in dB vs the loudest
point (0.595 at 36.43); cue sheet target beside it.

| Reel time | Summed gain | Song bar | Effective dB | Cue sheet dB |
|---|---|---|---|---|
| 0 to 13.5 | 0 | | silent | silent |
| 14.0 | 0.070 | 0.59 | -23.2 | -37.6 |
| 15.0 | 0.210 | 0.59 | -13.6 | -11.9 |
| 16.0 | 0.500 | 0.53 | -7.0 | -6.9 (first peak) |
| 17.0 | 0.275 | 0.53 | -12.2 | -11.4 |
| 18.0 | 0.200 | 0.53 | -15.0 | -14.4 |
| 19.0 | 0.125 | 0.70 | -16.7 | -17.5 (valley) |
| 20.0 | 0.235 | 0.70 | -11.2 | -11.0 |
| 21.0 | 0.345 | 0.70 | -7.8 | -5.6 |
| 21.5 | 0.545 | 0.62 | -4.9 | -4.6 (her-leaving peak) |
| 22.0 | 0.39 | 0.62 | -8.0 | -15.1 |
| 22.5 | 0.25 | 0.62 | -12.7 | -22.6 |
| 23.0 | 0.06 | 0.62 | -23.7 | -27.6 |
| 24.0 | 0.02 | 0.62 | -33.3 | -41.2 (silent 24.5) |
| 24.5 to 27.5 | 0 | | silent | silent (the pause) |
| 28.0 | 0.275 | 0.65 | -10.4 | -7.3 |
| 29.0 | 0.385 | 0.71 | -6.8 | -6.4 |
| 29.5 to 30.0 | 0.440 | 0.71 | -5.6 | -4.0 |
| 30.5 | 0.220 | 0.71 | -11.6 | -10.0 (dip under the first cry) |
| 31.0 | 0.380 | 0.71 | -6.9 | -6.5 |
| 31.5 to 33.5 | 0.580 | 0.68 | -3.6 | -3.0 to -1.5 |
| 34.5 | 0.580 | 0.85 | -1.6 | -1.3 |
| 35.0 | 0.406 | 0.85 | -4.7 | -5.2 (breath) |
| 35.5 | 0.442 | 0.85 | -4.0 | -4.0 |
| 36.0 | 0.581 | 0.85 | -1.6 | -1.3 |
| 36.43 (cut) | 0.692 | 0.85 | 0.0 | 0.0 (loudest point on the cut) |
| 37.0 | 0.568 | 0.67 | -3.9 | -3.2 |
| 38.0 | 0.334 | 0.67 | -8.5 | -7.1 |
| 39.0 | 0.101 | 0.67 | -18.9 | -23.7 (gone 39.43) |

**Peak fix applied 2026-11-17 (orchestrator):** A1 0.35 to 0.50 (16.0 peak +3 dB), A3 0.275 to 0.42 and shortened to
end 23.0 with a 1.5 s fade out, so its fade starts right at the 21.5 peak (the noted "2 s fade on a 24.5 end" would
have started the fall later, not sooner). The rows 16 to 24 above are the new values (17 to 21: 17.0 -9.5, 18.0 -13.0,
19.0 -16.7, 20.0 -9.7, 21.0 -5.3). Now within about 1 dB of the cue sheet at every peak, the valley and the cut; the
fall after 21.5 is still a little slower than the cue (linear fades), gone by 24.5.

**Which parts of the song.** Part A = source 10.2 to 21.2 (the song's first half). Part B = source 30.4 to 42.3,
which holds the song's loudest bar (36.65 to 39.32). A and B never reuse the same notes.
Not done: the cue sheet's tiny dips under the cry pieces at 31.3 to 32.2 and 33.5 to 34.1 (a few dB).
- **Scene 2:** enters on his head lift (44.80, 3 s fade in), low under her face, the door, the silence and the hand. The
  lift adds 0.03 from 57.23, fully in by 59.23 (about +4 dB, the v2 design's size); the song's own marked section (source
  50.05) lands on head to shoulder (58.23). Both copies fade out 61.37 to 64.37, gone at the dissolve centre: Scene 3 opens
  with no music, and Simple Duet enters at Scene 3's own 13.2 s (from the master), so the two never overlap.

## Levels (Edits' playback meter, peak, video muted unless noted; licensed audio cannot be measured another way)

These S1 readings are from the FIRST build (now replaced). They gave the song's level by source region, which picked
the parts above. The rebuilt S1 has the same top gain (0.70) as the first build, so the no-clipping check still holds.

| Window (s) | Music peak | Note |
|---|---|---|
| 6 to 14 | 0.064 | first build, gain 0.10, source ~19 to 27: song peak ~0.64 |
| 14 to 22 | 0.59 | first build, gain to 0.70, source ~27 to 35: song peak ~0.83 (its loudest) |
| 22 to 35 | 0.47 to 0.53 | first build, gain 0.70, source ~35 to 48 |
| 48 to 55 | 0.029 (at 0.04) / 0.094 (at 0.08) | S2 bed; Kadhal Rojave reads louder than Snehithane, so S2 set to 0.05/0.03 (not v2's 0.08/0.05) to land near v2's measured 0.048 bed |
| 64.4 to 70 | 0 | nothing licensed after the dissolve centre |
| 24 to 34, full mix | 0.52 | no clipping |

The meter windows drift by a second or two (each call has overhead), so treat these as rough.

## Open / unsure

1. **Nobody has listened.** Levels were judged by the meter only. Sourabh should play 0:00 to 1:10.
2. **The cry dips:** the big dip under the first cry (30.4 to 30.6) is built in. The cue sheet's tiny dips at 31.3 to 32.2
   and 33.5 to 34.1 are not. If the cry gets buried there, lower B3 (0.36).
3. **Scene 2's part of Kadhal Rojave was never approved by ear.** It was picked by the song's own section marks (35, 50.05)
   so that 50.05 lands on head to shoulder.
4. **Two licensed songs in one reel:** Edits accepted both. Whether Instagram accepts both at posting is still open
   (HANDOFF). The warning triangles on the music tracks are Edits' licensed-music marks.
5. Project canvas is 9:16 at Edits' default 60 fps (master is 30 fps). Not changed.

## Listening checklist for Sourabh (method doc Step 4; Edits on the Mac, space bar, playhead at 0)

| # | Time | Listen for |
|---|---|---|
| 1 | 0:00 to 0:13.5 | no music at all under the five lines |
| 2 | 0:13.3 to 0:16.0 | the violin comes in inside a bar and its first downbeat lands at 0:16.0, on a clean note |
| 3 | 0:18.6 to 0:21.5 | the song's bigger bar under her walking away, swelling to 0:21.3 to 0:21.5; then out by 0:24.5 without a chop |
| 4 | 0:24.5 to 0:27.5 | only rain; the return at 0:27.5 feels like a pick-up into the bar at 0:28.5, not a jump |
| 5 | 0:31.1 to 0:36.4 | full under the tear, his cry still heard; the song's loudest bar from 0:33.8, ending ON the cut |
| 6 | 0:36.4 to 0:39.4 | a new bar starts with the morning picture and leaves in 3 s |

Answer each "ok", "early" or "late" (roughly how much): a beat is 0.67 s, a bar 2.68 s. Faster: play a song clip alone
and drop hand beat markers at "main tune starts" / "biggest swell"; the agent reads them and re-anchors.

**Stacks: never stack a left-trimmed copy (hold57, 2026-11-18, measured).** A copy whose LEFT edge was trimmed plays
15 samples (0.31 ms) off its in-sync twin, so a long stack of the two comb-filters (-0.8 to -0.9 dB on Dil Ki Khamoshi's
peak bar). Copies trimmed only on the right sum exactly. For a dip, end the base and crossfade into ONE clip at the summed
volume instead (details `edits-s1s2/CHECK.md`, v2).
