# Part 2: cut about 10 s (editor, 2026-10-08)

Plan only, nothing built. Watched `out/p2-full-v3.mp4` (170.10 s, joined 00:24 from S1 v13 d10, S2 v8d, S3 v7c, S4 v5c,
S5 v3c, S6 d11, S7 v8 d2, S8 v2 d1, S9 v6 d2): 2 fps contact sheets, scene cuts (ffmpeg, threshold 0.06), full-size
frames at each candidate, the voice line map from `out/join-tmp-v3/lines.json`, the shot tables in every `make_s*.py`.
Work files: scratchpad `trim10/`.

Scene starts in this file: S1 0.00, S2 13.30, S3 20.77, S4 35.17, S5 58.47, S6 79.57, S7 88.77, S8 131.37, S9 137.37, end
170.10. With the card section built to `card-rethink/PLAN.md` (S9 32.73 -> 40.93 s) the reel is **178.3 s**. Every cut
below is before 115.77 (the start of the card section) or in the last second, so the card section's new times, the hug,
"Khaana kha lo" and the awkward pause are untouched. All reel times are this file's.

## The pace finding (why most cuts drop whole shots)

Part 1 (the benchmark): 58 cuts in 140.8 s, median shot **2.0 s**, mean 2.4. Part 2 before the card section: median
**1.2 s**, mean 1.65. Part 2 already cuts faster than part 1. Shaving 0.2 s off every shot would make it feel rushed, the
opposite of "not rushed, not slow". So the list takes out whole shots that repeat something the viewer has already seen,
and trims only shots that are held well past their point. Six whole shots go. That brings part 2 closer to part 1's pace.

## A. Core set: 10.0 s (all low risk, the last one low to medium)

| # | Scene | Reel time | What goes | Saves | Why the story does not lose it | Risk | Re-render |
|---|---|---|---|---|---|---|---|
| 1 | S7 | 90.47-91.27 | `lf`, her POV of the dome on the tiles | 0.80 | **A duplicate.** It is almost the same image as S6's `fl` (85.07-85.97): same dome, same tiles, 5 s earlier. The dome also shows on the floor in her door wide right after it. Her worry face (`wo`, eyes drop at 1.10) cuts straight to the plate | low | S7 (v8 opening rows; every later S7 time -0.80, LEAD 5.29 -> 4.49), foley-v8, S7 music |
| 2 | S3 | 29.57-30.77 | inserts `d` (gift paper) and `e` (polythene triangles) | 1.20 | They set up props the story dropped in the card rework. The wedding-card insert `c` stays (ChatGPT's "shaadi card" needs it). Fewer 0.6 s inserts also answers the review's "S3 at about 1 s per shot" | low | S3 (SHOTS, foley rows d, e) |
| 3 | S3 | 25.77-26.67 | `k` hurry (he steps to the almirah, hand on the handle) | 0.90 | `l` (his eyes land on the almirah) cuts straight to `a` (the door easing open). A plain ellipsis, and the same camera as `l`, so no jump | low | S3 |
| 4 | S3 | 33.77-35.17 | `h`, his door far down the hall: ajar, closing, shut | 1.40 | He has just taken his box (`g`). The cut to S4 (untying it on his rug) already says "back in his room". The secrecy is in the torch and the tiptoe anyway | low (small loss of the "shuts himself in" note) | S3 (SHOTS, foley latch row) |
| 5 | S1 | 12.80-13.30 | half the 1.0 s HOLD after "Ek ghanta pehle..." on the PART 2 freeze | 0.50 | The title freeze has dead air. 0.46 s of hold after the word is still enough for the hard cut | low | S1 v13 (`DUR` HOLD 1.00 -> 0.50) |
| 6 | S1 | 10.56-11.15 | the gap between the two narrator files, 0.60 -> 0.35 (`NARR2_PAUSE`) | 0.25 | It is a gap between two separate takes, not inside a line. "Ek ghanta pehle" text still lands on the word (EKG_AT follows) | low | S1 v13 |
| 7 | S2 | about 14.0-14.5 | 0.50 of the numb hold on the reflection before "Kya karoon" (e1 0.70 to e2 2.82 -> 2.32) | 0.50 | The review called S2 near-still. The numb face still holds 1.6 s before the inner voice | low | S2 v8 (every e-swap and the voice -0.50) |
| 8 | S2 | 20.47-20.77 | the tail after e8 (gaze to the door) 0.72 -> 0.42 | 0.30 | The look to the door still reads before S3 | low | S2 v8 (DUR) |
| 9 | S4 | 35.17-36.97 | `u` untie 1.80 -> 1.30 | 0.50 | The storyboard's own trim order. String and lid sounds stay (move the lid row 1.40 -> 0.95) | low | S4 (SHOTS, foley) |
| 10 | S4 | 36.97-39.37 | `b` box insert 2.40 -> 1.80 (elephant swap 1.30 -> 0.95) | 0.60 | The boat and elephant are still seen. Held past its point | low | S4 |
| 11 | S4 | 47.37-48.27 | `pq` back to now 0.90 -> 0.60 | 0.30 | TRIM-PLAN #8. Only the grey-to-colour dip | low | S4 |
| 12 | S5 | 73.12-76.32 | montage: `cut` 1.50 -> 1.10, `da` (sun, heart) 1.70 -> 1.30 | 0.80 | Music only, no line. A making montage only gets livelier. The heart (0.85 into `da`) still lands | low | S5 v3 (SHOTS; montage music lift follows MONT) |
| 13 | S5 | 77.52-79.57 | `side`, the two cards side by side, 2.05 -> 1.40 | 0.65 | TRIM-PLAN #3. The payoff reads in 1.4 s, and the hard cut to S6 lands sooner | low | S5 v3 |
| 14 | S9 end | 169.70-170.10 (178.0-178.3 in the new reel) | end card tail after "Aur follow karo" (ends 169.11), 1.0 -> 0.6 | 0.40 | The follow pill is up from 168.5, so 1.2 s after the word. Instagram loops anyway | low | S9 (DUR -0.40; end fade, music tail fade 0.6 s) |
| 15 | S7 | 91.27-92.17 | `po`, her POV of the full plate | 0.90 | S6 `op`/`bp` (84.0-85.1) already show the uncovered plate, full kheer, both katli. The plate also sits in every door wide that follows. "Khaana kha liya, beta?" is a question either way | low to medium (her "he has not eaten" look is lost) | S7 (with #1: LEAD -1.70 in all) |
| | | | **Total** | **10.00** | | | |

Reel after the core set: 178.3 - 10.0 = **168.3 s (2:48.3)**.

## B. Optional extras (medium risk; use one if a core item is refused)

| # | Scene | Reel time | What goes | Saves | Note |
|---|---|---|---|---|---|
| 16 | S7 | 98.34-99.52 | her listening hold after "Abhi... nahi..." 1.18 -> 0.78 | 0.40 | Between two approved beats, not inside one. Her hurt still shows |
| 17 | S4 | 54.36-55.87 | his face `f` held after "Meri har ek cheez." 1.50 -> 1.00 | 0.50 | An emotional hold. Leave 1.0 s before the idea panel |
| 18 | S1 | 0.00-2.10 | the wide 1.40 -> 0.90 and the window 0.70 -> 0.40 before the clang (5.20) | 0.80 | The hook reaches the clang sooner. The hook is approved, so Sourabh decides. Clock ticks re-placed |
| 19 | S5 | 58.47-60.02 | headphones on 1.55 -> 1.15 | 0.40 | Keep all three poses (the headphones fix) |
| 20 | S7 | 92.17-93.37 | `ws`, worry softening 1.20 -> 0.90 (dissolve 3.70-4.20 -> 3.55-3.95) | 0.30 | Only if #15 is not taken |
| 21 | S6 | 82.47-83.97 | `kn`, his breath before the knock 1.50 -> 1.20 | 0.30 | Bump and clang times move -0.30; the clang-to-line gap (1.60, the hook's) stays |
| 22 | S4 | 36.97-39.37 | drop `b` entirely (instead of #10) | +1.80 | Untie cuts straight to the print lift. The boat and elephant then appear on the rug unexplained (harmless) |

## C. Not touched (and why)

- The card section from 115.77 on (PLAN.md times fixed), the song (continuous approved file), the S11 narrator (one
  approved take, pauses inside it).
- S7 dialogue gaps: the 1.0 s pause before "Arre" (creator asked), the 1.29 s concern hold before "Achha..." (creator
  asked). S6's freeze (her line, lamp, steps; the 1.60 clang-to-line gap matches the hook).
- S3 search shots `sb`/`sm`/`sd` and `sl` (the search and the one "lost" beat; there is only one lost beat in S3 v7).
- S4 photo, flashback, back of print, contrast and idea (`p` to `i`); S5 ChatGPT camera shots and `l2` (the smile).

## D. Music and the rebuild order

1. **Re-render** S1 v13, S2 v8, S3, S4, S5 v3, S7 (fold #1 and #15 into the same S7 build as the card rebuild: the card
   rows use section time `T(t) = SEC + t`, so they move with SEC and do not change), S9 (#14 with the S9 card build).
2. **Bed chain (`bedpos.py`)**: S2 and S3 count back from S4's pinned start, so cuts #2 to #4, #7 and #8 re-flow by
   themselves. Two traps: `_s2_dur()` still reads `make_s2v7.py` (point it at `make_s2v8.py`). And `S4_DUR = 23.30` is a
   constant: set it to the new S4 length (21.90 after #9 to #11). If it is left alone, S5's bed starts 1.4 s further into
   the file and there is a seam at the S4/S5 cut.
3. **S5**: `S5_SPAN` is pinned at 22.00 and a shorter S5 skips the rest inside the file (v3 already skips 0.90). After #12
   and #13 the skip grows to about 2.35 s. Put it under ChatGPT's line (speech covers the seam) or set `S5_SPAN` to the
   new length and let S6 start earlier in the file (S6 starts at p5end).
4. S7's bed (`music_v8`) and S9's tail fade (`music_v6`) are rebuilt with their scenes. Then `join_full_v2.sh` once (the
   music-join stems must match the new lengths, the v3 guard), then `join_full_v3.sh`.
5. Check after the join: the S3 bed has no cue on any dropped shot (it is one flat bed at -3 dB), so S3 is safe. Listen at
   S2/S3, S4/S5 and S5/S6 for a step.
