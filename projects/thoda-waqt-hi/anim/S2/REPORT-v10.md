# Scene 2 v10 (2026-11-17)

v10 is v9 with the QA-v9 decisions, Sourabh's 14c/16a fix and the blinks patch. Builder `build_slideshow_v10.py`,
numbers in `timing-shots-v10.json`. 17 picture changes, mid-blend 6%.

## Picture

| Spot | v10 |
|---|---|
| Door half-open (shot 2) | ONE hard swap 11a > 11b at 5.00, on the creak. No dissolve, no Mother seen through the door (`work/check10/s-doorhalf.jpg`) |
| Head lift | The in-betweens are dropped: ONE hard step 11b > 11c at 7.79, then the cut on the action into his eyes (`s-head.jpg`) |
| Door full-open (shot 4) | ONE face, 13b's, for the whole shot. See note 1 below (`s-doorfull.jpg`) |
| Hand rise | 14a, then r40 (19.25, 3 frames), then 14b from 19.375. r50 is dropped (`s-hand.jpg`) |
| 14c | Dropped, with its in-betweens. 14b cuts to S2-16a with an 8-frame soft cut at 20.17 (`s-join.jpg`). See note 2 below |
| Lean | Part 1 is a clean cut on the action 16a > 16b at 24.458, on head_to_shoulder (l40/l50 dropped). Part 2 is as v9: l50 24.792, l85 24.875, 16c 24.958 (`s-lean.jpg`) |
| Kept | The sobs, the lip flap, the window layer, the match cut (frames 0 to 88 identical to v9) |
| Blinks | `anim/blinks/S2`: `s2_blinks.install(globals())`, 10 blinks; only the eyes change. The 13a blink now sits on 13b's face: the eyes line up exactly (zero offset) and the lid mask stops below the brows (`work/check10/blink13.jpg`) |

**Note 1, the door full-open.**
- `work/door10.py` builds the plates in `plates/door10/`. 13a gets 13b's head in a feathered ellipse; a1 and a2 are
  13b's figure with only the door leaf from the drawn in-betweens.
- The leaf narrows 264 > 167 > 88 > 0 px: a1 at 14.125 (3 frames), a2 at 14.25 (2 frames), 13b at 14.333.

**Note 2, the cut to 16a.**
- It is a CLOSER camera, not a slide: 16a comes in about 1.34 times bigger, framed on the pair, not registered head on
  head. Shot 6 pushes 1.06 to 1.14; shot 7 runs 1.18 to 1.30.
- Her rising hand lands on his shoulder across the cut (fingers_let_go 20.26). 16a then holds through the swallow 22.71.

## Sound: `audio/S2/S2-FINAL-v10.wav`

- `mix_s2_v10.py` rebuilds only the fx stem, from my `foley_v10.py`. Same clips and levels; `foley.py` is untouched.
  The same code with `foley.py` reproduces stems-A/fx.wav (residual -97 dB).
- Voice, room (no rain), Scene 1's 3 s ring-out and the scratch reprise are unchanged.

Sync table, measured on the new fx stem:

| Cue | Sound | Picture |
|---|---|---|
| Half-door creak | 5.00 to 5.24 | hard swap at 5.00 |
| Turn cloth | 7.54 to 8.19, peak 7.95 (was 8.27 to 8.60) | head-lift swap at 7.79 |
| Door-full hinge (trimmed) and bangle | 13.94 to 14.33, peak 14.10 (were 14.50 to 14.79 and 14.66) | swing 14.125 to 14.333 |
| First step in | 15.00 (was 14.71, on her standing still) | the soft cut away (14.89 to 15.23) |
| Bed creak | the second creak is gone; only the sari settling remains, to 17.59 | the silence stays clear after it |
| Hand bangle | 19.29 | r40 at 19.25 |
| Swallow | 22.71 | the 16a hold |
| Lean cloth | 3 dB down (peak -31.4) | body on the cut 24.46, peak on part 2 (24.81) |
| Catches | unchanged, on the sobs | |

## Checks

- No frozen stretch over 1 s and no black in the 24 and 30 fps files or the rebuilt `S1S2-join.mp4`.
- Every changed spot was checked frame by frame (`work/check10/`). There are no ghosts, and her hands have five
  fingers in every frame.

## v10b (2026-11-17): no scratch music

v10b is v10's picture, re-muxed (video stream copied) with `audio/S2/S2-FINAL-v10b.wav`, made by
`mix_s2_v10.py --no-reprise`. The scratch reprise is removed because Scene 2's final music is an Edits track placed at
the end.

- Scene 1's music still fades over 3 s after the cut, then there is no music.
- Voices, room and every sound are as v10. The file is identical to v10 before 8.3 s.
- 24 and 30 fps files: the audio was checked against the wav (0.9997). No freeze and no black.
- `S1S2-join.mp4` is rebuilt with it.
