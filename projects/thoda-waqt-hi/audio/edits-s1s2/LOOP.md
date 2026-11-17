# The Scene 1 loop and version E (worker loop3, 2026-11-18, `AUDIO-BRIEF-S1-LOOP.md`)

Listen: `end.html` (E on top). Loop alone: `loop-alone.wav` (3.00 s, from the reference recording, 10 ms edge fades).

## The loop: Dil Ki Khamoshi source 143.53 to 146.53 (3.00 s)

| Song s | Reel (B and E) | What plays |
|---|---|---|
| **143.53** (attack 143.549) | **34.56** | bass F struck: F minor (iv), melody F4 > F5 |
| 144.147 | 35.18 | second F minor beat (Eb5 > F5) |
| 144.757 / 145.369 | 35.79 / 36.40 | G (V), the loudest part (A/Bb on top) |
| 145.868 / 145.97 | 36.90 / 37.00 | leading note B, then **C minor (i) lands** |
| **146.53** (next attack 146.536) | **37.57** | one beat of C minor rings; the loop ends just before the next strike |

Why this is "the loop": it is the one cadence figure of the passage, iv > V > i, from the bass F attack to the
landing chord's one beat, 5 beats at 101 BPM (0.597 s each) = 2.99 s, attack to attack. It is exactly what plays
from his "0:34/0:35 to 0:37" on the B player (B cut 37.6 = song 146.567). Song key C minor (Cm on the landing, Eb and
Ab on top). Nothing earlier in the song repeats it (self-similarity of chroma and mel over 138.5 to 146: best match is
the sustained texture 0.5 s back, chroma 0.3), so the repeat has to be made, not found. Times from the reference wav,
aligned to the Edits export by sample cross-correlation (song = file + 123.2015, r 0.976); the export's own onsets
agree (144.148, 144.758, 145.364, 146.548).

Join: the copy's F strike lands where the original's next strike would be (146.536 > reel 37.58), so the meter
runs on (5-beat loop: the repeat's F falls on the bar's beat 2, inaudible in this rubato piano), the C minor's last
beat flows into F minor (i > iv, a common-tone move on C), one attack only.

## Version E in Edits ("THODA WAQT S1-S2 CHECK", left on E)

Found on D2 as CHECK.md lists it (P1, K1, K2 0.65, K3base, K3top1 = B + cry dips, unchanged). Changed:

| Clip | E |
|---|---|
| Video | `S1S2-master-cut-endE-30fps.mp4` 0 to 67.367 (`make_loop_cut.py`: S1 v13 to **39.067** = frame 1172, rain run on as D2, Scene 2 from the v2 cut's frame 1110) |
| K3b 305D1C66 | 33.667 to **37.567**, src 142.633 to **146.533**, 1.802, fades 0.3 / **0.2** (C rings to just before the 146.536 strike) |
| **Repeat** 8329889E (was the D echo) | **37.533 to 40.533, src 143.500 to 146.500**, **0.64 (-9 dB vs 1.802)**, fades 0.032 / **1.467** (flat on his face to the cut, fades over the morning's first 1.47 s) |
| C1a / C1b (Kadhal Rojave) | **47.167 / 59.867** (B + 1.467, same source) |

Edits snaps source in-points to frames (143.513 asked, 143.500 given): the copy's F strike sits at 37.582, on the
export's measured strike (37.581).

Cut S1 > S2: **39.067** = B's 37.6 + 44 frames (half the 2.99 s loop is 44.9 frames) = the middle of the repeat
(loop mid 39.064). Scene 2 keeps its length; the whole cut runs 67.367 s (B 65.9 + 1.467).

## Measured on `end-E.mp4` (2021 frames, HEVC 30 fps; `check-endE.json`)

- Music layer: original F -16.0 / G -13.7 / C -16.0 dB; repeat F -25.0 / G -22.2 (**-9.0 / -8.5 dB**), -23.0 at
  39.07 to 39.5, -28.8, -36.8, gone by 40.53; 40.6 to 44 -58.6 (floor). Source never past 146.533: no F section (148.22).
- Clicks at every edge 0.45 to 1.38 (37.367, 37.533, 37.567, 39.067, 40.533 included). Picture: one change at 39.067
  (S1 frames moving 0.9/frame up to it).
- Voices 23.8 to 36.2 dB over music; cry margins 7.0 / 19.8 / 21.6 (as D2). -16.4 LUFS I, TP -1.2.
- Licensed audio 44.2 s, all clips licensed and available.

Edits note: it could no longer import from or export to the repo folder (EPERM, macOS permission); both went through
`~/Movies/edits-import/` (the master and `end-E.mp4`, then copied here).

---

# Version E2: the middle chord (worker loop4, 2026-11-18, `AUDIO-BRIEF-S1-LOOP2.md`)

Listen: `end.html` (E2 on top). Edits project left on E2. No E3 (below).

## What the song in Edits actually does after the C (measured, not the reference)

The brief's turnaround (G/C 147.15 to 148.1, then F at 148.22) is from the reference recording. A probe export with
K3b run on to 152 (`work-loop2/probe.py`, `probe_music.npy`) shows **Edits' version leaves the reference at song
147.72**: it drops ~10 dB, then modulates (Ebm 147.97, Eb7 148.6, Ab from 149.17). The reference instead returns to the
loop (its F at 148.304, bass match r 0.989; its next 3 s repeat the loop, chroma 0.87 to 0.96), but that is not the
track Edits plays, so that join cannot be made in Edits. (AUDIO-QA's match of the two only covered 139.0 to 147.75.)

What Edits' song has between the C landing and its next phrase: C 145.97, C 146.56, **C with G on top rising 147.15 to
147.70** (the connecting chord E skipped), a short breath, then its next phrase strikes at **147.959** (bass attack,
template r 0.78). Beats slow there (0.59 > 0.81 s): a ritardando into the new phrase.

## E2 in Edits

| Clip | E2 |
|---|---|
| Video | `S1S2-master-cut-endE2-30fps.mp4` 0 to 68.767 (`make_loop2_cut.py`; imported as `~/Movies/edits-import/S1S2-master-cut-endE2r-30fps.mp4`) |
| K3b 305D1C66 | 33.667 to **38.733**, src 142.633 to **147.700**, 1.802, fades 0.3 / **0.3** (C + the G/C chord, gone before the 147.72 drop) |
| Repeat 8329889E | **38.933 to 41.933**, src 143.500 to 146.500, 0.64 (-9 dB), fades 0.032 / 1.467 (fade starts on the cut) |
| C1a / C1b | **48.567 / 61.267** (E + 1.400, same source) |

Cut S1 > S2 **40.467** (frame 1214) = the repeat's F strike + 1.485 (half the loop, as E). S1 is 0.8 s longer than v13
(39.667): **frames 1190 to 1213 rendered by S1's own renderer** (`build_motion_v13.frame`), so the last shot's slow
creep push and the falling rain just keep running (render of v13's f1189 matches the file; frame steps 1.79 across
the seam vs 1.70 around it). Scene 2 keeps its length; whole cut 68.767 s (E + 1.4).

## Measured on `end-E2.mp4` (2063 frames, HEVC 30 fps; `check-endE2.json`, `work-loop2/verify2.py`)

- Original 37.0 to 38.4 = Edits' own song (corr 0.995); chords Fm > Gm > G > Cm held 37.3 to 38.6 > Fm from 38.8.
- Breath 38.7 to 38.9 (-37 / -61 dB, rain only); none of the Eb section (max -50 dB at 38.75 to 38.95).
- Repeat F strike 38.959, one attack (onset 0.65, nothing else above 0.25 in 38.4 to 39.3); song's own strike would be
  38.992 (33 ms). Repeat -9.1 dB vs the first pass; -22 to -25 on his face, fading after 40.47, gone by 41.9.
- Clicks at all 25 edges 0.03 to 1.54. Cry margins 7.0 / 19.8 / 21.6 (unchanged). Voices 23.8 to 36.5 dB over music.
  -16.4 LUFS I, TP -1.2. Licensed audio 45.4 s, all clips licensed and available.

**No E3.** The brief's other idea (repeat a beat earlier) would land F at 147.15 and drop the very G/C chord he is
missing; F on the strict beat (147.74) instead of the song's own late strike differs by 0.22 s, not clearly different.

---

# Version E3: E2 without the pause (worker gapqa, 2026-11-18, `AUDIO-BRIEF-E2-GAP.md`)

Listen: `end.html` (E3 on top, "E2 without the pause"). Edits project left on E3. Numbers: `check-endE3.json`,
`work-gap/gap_measure.py` (10 ms envelope vs the song's own continuation `work-loop2/probe_music.npy`).

## What the pause was (music layer, 10 ms windows, E2)

Edits' song plays the G/C chord at full right to **song 147.737 (reel 38.77)**, then changes section there: a hard
-15 dB step with Eb/Gb chroma from 147.74 (the Ebm modulation starts here, not at the 147.959 bass strike loop4 used).
147.74 is also the strict next beat (G/C onset 38.190 + 0.597 = 38.787). E2 instead: K3b's 0.3 s fade-out from 38.433
pulled the chord's loudest 0.15 s (song -11 dB at 38.62 to 38.77) down to -30 / -36, then **0.20 s of digital
silence** (38.733 to 38.933, -60 dB, 21 windows under -40 dB), then the repeat struck at 38.959, **0.17 s behind the
beat**. The song itself never goes silent between its phrases (its breath is -27 to -22 dB).

Extending K3b past 147.74 would bring in Ebm (Eb/Gb against the repeat's F minor), so the fix is to move the repeat.

## E3 in Edits

| Clip | E3 |
|---|---|
| Video | `S1S2-master-cut-endE3-30fps.mp4` 0 to 68.600 (`make_loop3_cut.py`, imported as `~/Movies/edits-import/S1S2-master-cut-endE3s-30fps.mp4`). Scene 1 frames 0..1189 from **`anim/S1/steps/S1-motion-v14-steps-30fps.mp4`** (approved footsteps fix, orchestrator; only ~16.8 to 19.8 s differ from v13), 1190..1208 from `build_motion_v13.frame` as E2, Scene 2 from the v2 cut's frame 1110 |
| K3b 305D1C66 | 33.667 to **38.800**, src 142.633 to **147.767**, 1.802, fades 0.3 / **0.033** (G/C at full to 38.767, one-frame crossfade into the repeat's attack) |
| Repeat 8329889E | **38.767 to 41.767**, src 143.500 to 146.500, 0.64, fades 0.032 / 1.467 (fade starts on the cut) |
| C1a Kadhal Rojave | **new element 05ABC37B** (duplicate of 1F9715EF, deleted), own track: **48.400** to 62.100, src 36.900, 0.21, 3 / 1 |
| C1a lead (new) 5C9D5335 | 48.000 to 49.000, src 0.0 to 1.0, **volume 0.001** (silent), see the Edits bug below |
| C1b | **61.100** (E2 - 0.167), same source |

Cut S1 > S2 **40.300** (frame 1209) = E2's 40.467 - 5 frames, the same place in the repeat (strike + 1.508).
Licensed audio 46.5 s (E2 45.4 + 0.07 K3b + 1.0 lead), all clips licensed and available.

**Edits bug found (new this session):** the first fresh read of the Kadhal Rojave asset in an export plays ~45 ms of
that song from about 3.4 s further on at full level (peak -5 dBFS, -10 dB RMS), whatever the clip's volume (only
volume 0 removes it) or fades. It followed C1a to every start time and track, survived duplicating the clip and
reopening the project; E/D2/E2 exports were clean at the same spot. A clip of the same asset that starts while another
is playing (C1b) is clean, and a lead clip read from source 0 (no seek) does not glitch. So the silent lead from
48.000 (src 0) keeps the asset's reader running when C1a starts at 48.400: no burst anywhere (music layer 47.9 to 48.6
at the codec floor, -58 to -45 dB, peak 0.02). **Keep the lead clip if this project is edited further, and check the
first Kadhal Rojave start in every export.**

## Measured on `end-E3.mp4` (2058 frames, HEVC 30 fps)

- Original 37.0 to 38.76 = Edits' own song (corr 0.996), G/C at full to 38.77 (E2 had it -14 dB down at 38.66).
- Join: 0 windows under -40 dB in 38.3 to 39.3 (E2: 21), 2 under -30 (one-frame crossfade at 38.77, -33 / -39 dB,
  where the song itself dips to -33). Repeat strike **38.792** (E2 shift -0.1667, r 0.997), on the beat (38.787).
  Repeat level unchanged (+0.0 dB vs E2), fades out after the cut, gone by 41.8; 41.8 to 48.3 max -39.6 (floor).
- Chords: Cm 37.4 to 38.6 > Fm from 38.8 (no Eb section). Clicks at all 26 edges 0.03 to 1.54 (E2 1.54 max).
- Cry margins 7.0 / 19.8 / 21.6, voices clear, -16.3 LUFS I, TP -1.2. Picture: S1 > S2 change at frame 1209;
  frames 500..600 match the v14-steps master (PSNR 39.7 dB vs 31.0 against v13).
