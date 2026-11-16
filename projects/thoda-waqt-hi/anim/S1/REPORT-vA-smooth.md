# Thoda Waqt S1, version A: end trim, cry fix and smoothing (2026-11-16)

Worker report for `ANIM-BRIEF-S1-END-TRIM.md` (plus Sourabh's cry note) and `ANIM-BRIEF-S1-SMOOTH.md`.
Nothing committed. Version B files were not touched. In `watch.html`, only the version A section changed.

## Job 1: cut the last 2 s, and make his cry heard

### Audio (`audio/S1/trim_end_s1.py`, built from the approved round-6 stems)

- **Cut:** the scene now ends at **34.67 s** (was 36.67). The file ends at **39.67 s** (was 41.67).
- **What was removed:** scene time 34.67 to 36.67, from voice, rain and fx.
  - Voice and fx were silent there (checked in the script). His cry ends at about 32.0 and the puddle drop (33.07) at about 33.5, so both stay whole.
- **Rain:** joined with a 0.3 s equal-power crossfade. The level is even across it (-54 to -56 dB). The rain's move indoors (Scene 2's world) now falls on the new cut, as it did on the old one.
- **Music:** untouched in time, so its ring-out starts 2 s earlier.
  - The old end fades were taken out and replaced by one 2.5 s fade ending at 39.67.
  - The last struck note before the fade is at 36.98, so the music fades on that note's ring with no mid-note chop.
- **Master:** the same chain as round 6 (gain 11.42 dB, limiter at -1.9 dBFS).
  - Rebuilding round 6 from its stems with this chain matches the old final to -130 dB.
  - The new final is identical to round 6 up to 30 s (difference -130 dB).
- **Files:**
  - Kept until he approves: `S1-FINAL-snehithane-r6.wav` (and `S1-FINAL-nomusic-r6.wav`).
  - Overwritten: `S1-FINAL-snehithane.wav` and `.mp3`, `S1-FINAL-nomusic.wav`.
  - The no-music file is the main mix's stems cut at 34.67, with the same cry fix and a 50 ms end ramp.
  - The trimmed stems are in `stems-music-06-ref-snehithane-PRIVATE-trim/`.
- **Gates:**

| File | Clicks | Dropouts | Integrated loudness | True peak | Length |
|---|---|---|---|---|---|
| final | 0 | 0 | -17.0 LUFS (round 6: -16.7) | -1.9 dBFS | 39.670 s |
| no music | 0 | 0 | -14.4 LUFS | -1.9 dBFS | 34.670 s |

- **`timing.json`:** total 34.67, file_length 39.67, scene_end 34.67, hold_on_knees [27.77, 34.67]. New beats: his_cry 30.52, his_cry_exhale 31.4, his_cry_catch2 33.6, music_duck_under_cry.
- **`FINAL.md`:** one line added.

### His held-in cry (Sourabh: "his little crying voice, I can't hear it")

- **What the brief asked first did not work.** With the cry +5 dB and a 3 dB music duck, `cry_check.py` showed the music still 8 to 21 dB over the cry in the phone voice band. It would not be heard, so I went past the brief:
  - **Cry raised:** the catch (30.52) +6 dB. The breath-like exhale (31.4 to 32.1) +9 dB.
  - **New catch:** ONE more low catch at **33.6**, on the bowed-head view.
    - It is the unused second catch of the same take (`voice/cry.wav` 0.95 to 1.50 s), darkened the same way.
    - Its loudest 100 ms sits 1 dB under the first catch's. Still short, low and held in; no wailing.
  - **Music under the cry:** 3 dB lower overall under each cry piece (0.25 s ramps), and its 0.9 to 2.4 kHz band 8 dB lower more.
    - A first version cut 300 to 2200 Hz. That took 9 dB out of the melody and gained nothing, so I moved the dip up.
    - The melody below 1 kHz now keeps its level apart from the 3 dB duck.
- **Phone check** (voice-band levels in octave bands; the 1 to 2 kHz band carries the cry on a phone speaker):

| Cry piece | 1 to 2 kHz: cry / music / rain (dB) | Cry over music | Cry over rain | Before |
|---|---|---|---|---|
| catch 1 | -51 / -61 / -62 | +10 | +11 | cry -57, music -53 (cry 4 dB under) |
| exhale | -52 / -58 / -62 | +6 | +10 | cry -61, music -51 |
| catch 2 | -52 / -60 / -63 | +8 | +11 | (new) |

- **What still masks it:** in 500 to 1000 Hz the music melody stays 9 to 15 dB over the cry.
- **Short-term loudness at 30 to 34 s:** within 1 to 3 LU of round 6. The scene does not get louder.

### Picture (version A)

- The last shot's push (S1-08b to S1-08c) lands on the match frame at **34.17**, holds to 34.67, then holds under the ring-out to 39.67.
- **Shot before it shortened instead of rushing the push:** if the join stayed at 33.4, the push would run 2.6 times its old speed.
  - The join moved 33.4 to 32.4, so shot 14 (hands) is 1 s shorter. Its grip still finishes at 31.77, before the dissolve.
  - The push now runs 31.95 to 34.17 (2.2 s, 1.45 times the old speed).
- Re-rendered with the new audio (`S1-slideshow-vA.mp4`, 39.67 s, 952 frames).
- Checked frames: 31.5 hands, 32.4 dissolve, 32.9 bowed head, 34.17 match frame, held to the end.
- `S1-TIMING-vA.md` updated.

## Job 2: smoothing the joins (rules 1 to 7)

**Superseded the same day:** rules 1, 5 and 6 were wrong (`docs/research/smooth-shot-changes-2026-11-16.md`). Version A was rebuilt to its Part 3; this render is kept as `S1-slideshow-vA-long-dissolves.mp4`. The current numbers are in `S1-TIMING-vA.md`.

The previous render is kept as `S1-slideshow-vA-prev.mp4` (same audio and end trim). It is in `watch.html` under version A as "Version A before smoothing".

### 1. Longer dissolves

Every join is now 0.8 to 1.0 s (the first half was 0.45 s). Seen beats land on the new shot fully in: at most in the dissolve's last 0.1 s, where the mix is 96% done.

| Join | Dissolve | Span | Placed for |
|---|---|---|---|
| 2.0 | 0.9 | 1.55 to 2.45 | |
| 3.52 | 0.9 | 3.07 to 3.97 | 'Bhool jao' 3.872 |
| 6.35 | 0.9 | 5.90 to 6.80 | his line 6.708 |
| 9.7 | 0.8 | 9.30 to 10.10 | after his c to d swap |
| 11.1 | 0.8 | 10.70 to 11.50 | 'Kaha tha to?' 11.42 |
| 12.9 | 0.8 | 12.50 to 13.30 | 'Ab mann' 13.22 |
| 17.1 | 0.8 | 16.70 to 17.50 | her first step 17.47 |
| 18.6 | 0.8 | 18.20 to 19.00 | ends before the boot swap 19.04 |
| 20.15 | 0.8 | 19.75 to 20.55 | the drip 20.48 |
| 22.01 | 0.78 | 21.62 to 22.40 | between the swaps of shots 10 and 11 |
| 23.4 | 0.8 | 23.00 to 23.80 | |
| 24.445 | **0.25** | 24.32 to 24.57 | the fall, complete on the splash (kept) |
| 29.0 | 1.0 | 28.50 to 29.50 | |
| 32.4 | 0.9 | 31.95 to 32.85 | |

### 2. The camera keeps moving through the joins

- Every shot moves at one steady speed over its whole visible length, dissolves included. There is no ease at any join, so no stop-start at the cuts.
- Shot 13 (top view), which used to stop at its join, now keeps moving.
- Only two ease points: the scene's first 0.6 s eases in, and the last push eases out over its last 40% to land on the match frame.

### 3. Same direction

All 15 shots push in. The build checks it and refuses a pull-back. The pushes were already all inward.

### 4. Eye trace

- At each join, the outgoing shot's end crop and the incoming shot's start crop are both shifted, within the crop room, toward the middle of where the two subjects sit.
- To have room, incoming shots start at zoom 1.06 (was 1.00) and keep their push amount from there. Their end framing is 0.03 to 0.07 tighter than before; no heads or hands are cut.
- Jump between where the eye is before and after each join (screen %):

| Join | 2.0 | 3.52 | 6.35 | 9.7 | 11.1 | 12.9 | 17.1 | 18.6 | 20.15 | 22.01 | 23.4 | 24.445 | 29.0 | 32.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Before | 25 | 12 | 14 | 44 | 32 | 28 | 19 | 8 | 34 | 44 | 1 | 36 | 19 | 27 |
| After | 19 | 2 | 3 | 32 | 23 | 17 | 3 | 1 | 23 | 31 | 0 | 27 | 8 | 20 |

- Subject screen positions per join (out and in) are in `S1-TIMING-vA.md` and in `timing-shots-vA.json` (`eye_trace`).

### 5. Clean mixing

- **Not full linear light.** I measured mean brightness (0 to 255) across each join with each mixing method:
  - plain sRGB mixing never dips or flashes (at most 0.6), but its middles are flat;
  - true linear light lifted the middle of a dissolve by up to 5.6, which reads as a soft flash.
- **Used:** a light space of gamma 1.6, which keeps most of the clean middle (setting `MIX` in the build).
- **Result on the encoded render:**

| Join | 2.0 | 3.52 | 6.35 | 9.7 | 11.1 | 12.9 | 17.1 | 18.6 | 20.15 | 22.01 | 23.4 | 24.445 | 29.0 | 32.4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lift over the brighter end | 0.0 | 2.1 | 1.9 | 0.0 | 0.2 | 1.7 | 0.5 | 1.2 | 0.2 | 0.0 | 1.0 | 1.3 | 2.9 | 2.5 |

- At no join does the picture go more than 0.6 under the darker end (the worst is 23.4).
- Largest frame-to-frame brightness step in the film: 2.0 (12.67 s, inside a dissolve). The previous render's was 2.6.

### 6. Pose swaps

- 14 frames everywhere (shot 14's grip: 16), placed off the joins. The build checks that no swap overlaps a join.
- The fall's a to b is 12 frames (23.82 to 24.32), with knees_give 24.17 inside it.

### 7. Checks done

- A 9-frame strip across every join (all 14 read as clean mixes, no dark middle).
- The brightness curve of the whole film, before and after.
- Subject positions per join.

## Joins that could not be made fully smooth, and why

- **The fall, 24.445:** the dissolve stays 0.25 s and the fall swap 12 frames.
  - The top view must be fully in on the knee splash 24.57 (his earlier note).
  - A 0.8 s dissolve would overlap the knees-give swap. There is no room for 14 frames plus a long join between 23.8 and 24.57.
- **Face to hand (9.7, 11.1, 20.15, 22.01) and the fall:** the eye still jumps 23 to 32% of the screen.
  - The subjects are far apart on the plates (face high, hand low).
  - At zooms of 1.06 to 1.26 the crop can move them only about 6 to 10%.
  - Closing the gap would need zooms near 1.5, which would soften the art and change the approved framing.
- **Join 22.01** is 0.78 s, not 0.8. It is squeezed between shot 10's hand-close swap (centred on 'her gone' 21.32) and shot 11's gaze-drop swap.
- **Joins 3.52 and 11.1:** shots 2 and 5 are fully clear of a dissolve for only about 0.6 s, because both of their joins had to be placed for line starts.

## Files

- **Audio:** `audio/S1/trim_end_s1.py` (new), `audio/S1/cry_check.py` (new), `S1-FINAL-snehithane.wav/.mp3`, `S1-FINAL-nomusic.wav`, `S1-FINAL-snehithane-r6.wav`, `S1-FINAL-nomusic-r6.wav`, `timing.json`, `FINAL.md`.
- **Picture:** `anim/S1/build_slideshow_vA.py`, `S1-slideshow-vA.mp4`, `S1-slideshow-vA-prev.mp4`, `timing-shots-vA.json`, `S1-TIMING-vA.md`, `watch.html` (version A section only).
- **Note:** running `mix_s1.py` again would overwrite `timing.json` and the finals with the untrimmed round-6 mix. After any `mix_s1.py` run, run `trim_end_s1.py` again.
