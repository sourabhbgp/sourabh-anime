# Song map: "Snehithane x Chupke Se Violin (Instrumental)", Adharsh Arjun (Edits, 2026-11-17)

Made in a scratch Edits project ("SCAN delete me", deleted after) by worker "edits", method of
`docs/research/edits-music-placement-2026-11-17.md` Step 1. Nothing recorded or exported; licensed audio only played in Edits.

- **Length 64.0 s; the music ends about 59 to 60 s** (outline falls 58 to 60, flat zero 61 to 64).
- **Tempo:** `beatMarkers` (density high shows every 2nd beat) gives a beat every 0.67 s (Edits 44.8 "bpm" = half of
  ~89.6; Shazam 89 BPM), a downbeat every 2 visible markers = **a bar of 4 beats, 2.60 to 2.78 s, mean 2.68 s**. Steady.
- **Popular segments vs bar lines:** 1.5 (0.4 s before the first downbeat 1.90: the pick-up), 16.5 (mid-bar: beat 3 of the
  bar from 15.30), 37.0 (0.35 s after the downbeat 36.65). None sits exactly on a bar line.

## Per-bar level (one-bar meter scan)

Each bar alone (clip trimmed to 2.6 s from its downbeat, volume 1.0, no fades, filler video muted), played through with a
12 s window so the meter's 2 to 4 s lag cannot cut it. Repeat reading of bar 1.90 gave the same numbers to 5 digits.
Value = Edits' playback meter, max of L/R (the meter reads RMS-like: a 0.125-peak sine reads 0.088).

| Bar | Downbeat (source s) | Meter | Outline (px, max 44) | Note |
|---|---|---|---|---|
| 0 | 0.00 (lead-in) | 0.43 | 32 to 40 | quiet pick-up |
| 1 | 1.90 | 0.64 | 37 to 42 | |
| 2 | 4.68 | 0.59 | 40 to 43 | |
| 3 | 7.28 | 0.56 | 37 to 41 | |
| 4 | 9.98 | 0.59 | 39 to 44 | |
| 5 | 12.66 | 0.53 | 36 to 41 | softest full bar (outline dip at 14 to 15) |
| 6 | 15.30 | 0.70 | 41 to 44 | first big bar (popular segment 16.5 inside it) |
| 7 | 17.98 | 0.62 | 39 to 43 | |
| 8 | 20.68 | 0.61 | 42 | |
| 9 | 23.32 | 0.64 | 42 | |
| 10 | 26.02 | 0.62 | 41 to 44 | |
| 11 | 28.66 | 0.65 | 39 to 42 | outline dip at 30 to 31 |
| 12 | 31.36 | 0.71 | 38 to 44 | |
| 13 | 34.00 | 0.68 | 38 to 42 | outline dip 35 to 37 (the breath before the peak) |
| 14 | **36.65** | **0.85** | 37 to 44 | **THE LOUDEST BAR** (section mark 37.0) |
| 15 | 39.32 | 0.67 | 37 to 44 | |
| 16 | 42.04 | 0.76 | 43 to 44 | second loudest |
| 17 | 44.66 | 0.72 | 43 to 44 | |
| 18 | 47.34 | 0.69 | 40 to 42 | |
| 19 | 49.98 | 0.72 | 41 to 44 | |
| 20 | 52.68 | 0.71 | 40 to 44 | |
| 21 | 55.32 | 0.75 | 43 to 44 | |
| 22 | 58.02 | 0.43 | 26 to 39 | the ending, fading |
| 23 | 60.76 | (not read) | 0 to 3 | silence |

Reading: the first half (0 to 31) sits at 0.53 to 0.65 with one bigger bar at 15.30; the second half (31 to 58) is
louder, 0.67 to 0.76, with one clear climax bar at 36.65 to 39.32 (+2 dB over its neighbours). The outline is at its
ceiling almost everywhere, so it only shows dips and the end; the meter scan is the useful map.

## Edits calibration (Step 0, own tone in "CAL delete me", exported and measured with ffmpeg, project deleted)

- **Volume law: linear amplitude.** 0.5 = -6.02 dB, 0.25 = -12.04, 0.1 = -20.00, 0.05 = -26.02, 2.0 = +6.02 (vs 1.0).
- **Fades: linear in amplitude** (2.5 s fade in: 0.015, 0.025 ... 0.125 in equal steps; 3 s fade out the same, reversed).
  The "hold then drop" look in the timeline outline is the drawing, not the sound.
- **Two in-sync copies crossfading (3 s out + 3 s in): flat sum, 1.00 +- 0.01.** No bulge, no dip.
- Side finding: an imported audio file added as music plays and exports at 1/8 (-18.06 dB) of its file level at volume
  1.0. Licensed library songs do not get this (their meter readings would be impossible otherwise). Only matters if we
  ever import our own music into Edits: raise it by 8x (+18 dB).
- Outline scale: tone clips at -18 dB draw too thin to give pixels per dB; not used.
