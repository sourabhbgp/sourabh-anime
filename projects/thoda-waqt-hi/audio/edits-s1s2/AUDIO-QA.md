# Audio QA: Edits export Scenes 1+2 + the Scene 1 song ending (worker aqa12, 2026-11-18)

Report only: nothing in Edits, no renders, no commits. Files: `S1S2-edits-export.mp4` (30 fps), `S1S2-master-cut-30fps.mp4`,
`music-only.mp3` (export minus master), `CHECK.md` / `check.json`. Song beyond the export (source 148 to 152) read from
`S1/music-cands/11-ref-harrykehl-PRIVATE.wav`, which IS this recording: chroma match to the export's song 139.0 to 147.75
at offset song = file + 123.20, cosine 0.96 (0.83 at 0.2 s off). All times below at 30 fps; song time = reel + 108.967.

## Verdict on Sourabh's idea: YES, +0.567 s (17 frames at 30 fps), cut moves 36.433 to 37.000

**The song is cut one beat before it resolves.** Dil Ki Khamoshi around the cut (101 BPM, beat 0.59 s, bar 4 beats = 2.4 s;
beats 143.62 / 144.17 / 144.79 / 145.38 / 145.97 / 146.56; chord = strongest chroma per 0.1 s):

| Song s | Reel now | Harmony / event |
|---|---|---|
| 143.6 to 144.7 | 34.6 to 35.7 | F (iv) |
| 144.79 to 145.9 | 35.8 to 36.9 | **G (V), the dominant, loudest part (145.0 to 145.4 raw peak)** |
| 145.40 | **36.433 = the cut now** | still on G: the cut lands on the beat 145.38, mid-dominant |
| 145.88 / **145.97** | 36.91 / **37.00** | leading note B, then the **downbeat where C (i, the tonic) arrives**: the phrase resolves here |
| 146.0 to 147.15 | 37.0 to 38.2 | C held, decaying (raw -18 to -20 dB vs peak -12) |
| 147.15 to 148.1 | 38.2 to 39.1 | G/C turnaround, rising again |
| 148.22 to 148.3 | 39.25 | new fast section on F (the "different music" he rejected) |

Now the picture changes on the unresolved G and the C lands 0.57 s into the morning picture, already 3.6 dB down in the
tail. That is the "does not end properly" he hears: his 0.5 to 0.75 s guess is right.

**Exact amount: the S1 > S2 cut at reel 37.000** (song 145.967 = the tonic downbeat, within 1 frame of both the beat
tracker 145.97 and Edits' marker 145.96). 30 fps master: +17 frames (+0.567 s). 24 fps master: 37.000 = frame 888, +13
frames (+0.542 s). Not 0.75 s: the cut would land 0.18 s after C sounds, so the music resolves under his face and the
picture arrives late. Not a bar (+2.4 s): the cut would land in the turnaround that pulls into the new F section.

**Picture and story: it helps.** Already rendered: `S1-motion-v13(-30fps).mp4` runs to 39.67 s and its push into his hair
keeps moving past 36.42 (frame differences 3.8 to 2.8 over 36.4 to 37.0, easing to rest), so no new drawing, no re-render
and no extra zoom needed: the "slow push" he asks for is the shot's own push. At 37.0 the framing is a touch tighter with
the head in about the same place as S2-10's first frame (frames 36.40 / 37.00 / S2 0 compared side by side): the match is
no worse. His last sob ends before 35.5, so the quiet held face after it grows from ~0.9 s to ~1.5 s (memory
emotion-held-frames: hold 1 to 2 s after an emotional beat lands; emotional-scene-pace-face: never rush the face;
story-over-length: length is no argument). Music on a picture change at its resolution reads as one move (smooth-music).
Trade-off, said plainly: the approved shape had the song's loudest point ON the cut; with the hold the peak sits 0.7 s
before it (on his face) and the cut gets the resolution, about 1.5 dB under the peak. I would take that.

**Edits tail after the hold** (the song must be gone before 148.22 = reel 39.25, so the tail shortens 2.67 to 2.1 s; K1, K2,
K6 unchanged; offset -108.967 for all):

| Clip | Timeline | Source | Volume | Fade in / out |
|---|---|---|---|---|
| K3 | 31.100 to **37.500** | 140.067 to 146.467 | 1.802 | 0.7 / 0.5 |
| K4 | **37.000 to 38.000** | 145.967 to 146.967 | 1.193 | 0.5 / 0.3 |
| K5 | **37.700** to 38.600 | 146.667 to 147.567 | 0.820 | 0.3 / 0.5 |
| K6 | 38.100 to 39.100 | 147.067 to 148.067 | 0.267 | 0.5 / 0.3 |

Gives (vs the cut): 0 dB on C, -3.6 at +0.5 held to +0.7, -6.8 at +1.0, -16.6 at +1.6, gone +2.1 (song 148.07): the tonic
rings under the first second of the morning and dies in the turnaround. Licensed seconds +0.27 (41.6 s).

**Knock-on (all small, nothing redrawn):**
1. Joins: `anim/JOIN/join_s1_s5.py` `S1_CUT = 36.42` to `37.0` (24 and 30 fps both land exactly on 37.000); rebuild
   join_s1_s5 / join_s1_s7 both fps. Every later time shifts +0.542 s (24 fps) / +0.567 s (30 fps): JOINS.md, plans,
   qa jsons, REPORT, the S2 > S3 dissolve centre 64.367 to 64.933 (30 fps).
2. S1 sound: `scene1_nomusic()` has `NEW = 36.42` for the rain splice and its fade (w_out): set to 37.0. Rain runs to
   39.67 in the stems; no voice or fx after 35.5, so the extra 0.57 s is rain only. Rain still stops on the cut (30 ms).
3. Edits: the S1S2 cut video replaced; K3 to K5 as above; Kadhal Rojave C1a / C1b move +0.567 s on the timeline with the
   SAME source ranges (entry 45.100, lift 57.800, end 64.933) so its downbeat still lands on head to shoulder.
4. Re-run the CHECK script (S1_CUT 37.0, new edges) and this QA's tail + cry rows on the new export.

## PASS / FAIL

| # | Check | Measured | Result |
|---|---|---|---|
| 1 | Voices on top | all 7 speech segments sit where no song plays: speech 23 to 32 dB over music (CHECK) | PASS |
| 2 | His cry vs the song (phone band 300 to 3400 Hz) | song over cry: 9.1 / 13.7 / 19.5 dB at 30.55 / 31.45 / 33.6; approved S1-FINAL mix 7.1 / 14.4 / 16.7 | **FAIL (minor, his ear decides)**: +2.0 and +2.8 dB more song at cries 1 and 3 (Edits cannot do the approved 0.9 to 2.4 kHz carve under each cry) |
| 3 | S1 entry and first swell | silent to 14.3, -29 dB at 15.0, swell 16.0 (CHECK) | PASS |
| 4 | Her leaving, decay, pause, return on the hit | swell 21.5, gone 23.0, 23.4 to 30.0 hiss floor, back on the song's hit 30.13 | PASS |
| 5 | **S1 > S2 handoff, musical** | cut 36.433 = song 145.40, on the dominant; tonic arrives 37.00 in Scene 2 | **FAIL: cut 1 beat before the resolution** (fix: the hold above) |
| 6 | S1 > S2 handoff, level | no bump at the cut; tail 0 / -1.4 / -5.9 ... gone 39.1 = song 148.07, before the F section 148.22 | PASS |
| 7 | Scene 2 song | in on the head lift (3 s fade), +5.3 dB lift on head to shoulder, gone at the dissolve centre | PASS |
| 8 | Clicks at all 25 clip edges | spike ratio 0.03 to 1.62 vs local 99.5th percentile (CHECK; not re-measured) | PASS |
| 9 | Loudness | -16.2 LUFS I, LRA 16.4, TP -1.6 dBTP, max short-term -11.8 LUFS | PASS with note: 2.2 LU under the -14 target; not fixable in Edits (no limiter, TP already -1.6). Leave it |
| 10 | Mono fold-down | mono -19.5 LUFS vs -19.2 expected for full correlation (0.3 dB loss); side -30.4 LUFS | PASS |
| 11 | Phone, lines | speech band margins as row 1; no song under any line | PASS |

## Fixes

1. **Row 5 (do first):** the +0.567 s hold and new tail above. Only after Sourabh's yes.
2. **Row 2 (only if he hears the cry lost):** in Edits, no EQ, so two local dips by copies on the same offset:
   - Cry 1: K2 volume 0.982 to **0.65** (sum at 30.55 1.03 to 0.75 = -2.8 dB; the build from 31.1 is untouched).
   - Cry 3: replace K3 by a base + split top: **K3base** 31.1 to 37.5, 1.20, fades 0.7 / 0.5; **K3top1** 31.1 to 33.55, 0.602,
     fades 0.7 / 0.3; **K3top2** 33.65 to 37.5, 0.602, fades 0.3 / 0.5 (sum 1.80 everywhere except a -3.5 dB dip 33.3 to
     33.9, centred on the 33.6 catch: the cue sheet's never-built dip). Licensed seconds about 48, still under 60.
   Not recommended instead: raising the cry in our master (the approved S1 voice level is confirmed; the extra song is
   Edits' doing, so fix it there).
3. Row 9: none. Delivery stays HEVC + AAC 126 kbps (Edits' fixed export).
