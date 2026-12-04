# Scene 2 rough r1 (2026-12-04, BUILD-S2-BRIEF.md)

- `scene2-r1.mp4` 7.40 s (222 f, 1080x1920, 30 fps) from `build_s2.py`; `hook-plus-s2-r1.mp4` 11.20 s (336 f) = hook-short-r1 + scene 2.
- Picture as PLAN-scene2: 01c>01d dissolve 22-25, cut 54, 02a>02b dissolve 116-118, cut 135, 03a>03b cut 144, 03b>plate dissolve 150-153, 3>4 dissolve 160-163; eased pushes 4/5/6/6 %.
- Sound `sound/s2/mix_s2.py`: hook bell (fs-709948) brighter and closer, -3 dB under her line, dead by 4.803 + button click; 5 slipper steps 0.10-1.22; afternoon bed (sparrows fs-223659, far lane fs-689356, chirps fs-562250) through the walls until the door opens at 1.86; giggle + chuckle darker and panning inside from 5.60; last second room only.
- Loudness -14.1 LUFS, true peak -1.9 dBFS. Joined: bell stop at 8.600 (frame 258 = S2-03b).
- Check (`work/check_r1.py`): no black frames except the hook's 113, none frozen, cuts only where planned; the only sharp sample jumps are the first dong (0.52) and the chuckle peak (5.30), content not pops. Strip: `work/cuts-r1.jpg`.
- Open: the latch is built (switch click a fifth down + a palm knock), no real bolt recording on disk; the chuckle (s2.json gain +4.3) sits as loud as her line, maybe 3 dB too hot. The 01c>01d and 02a>02b dissolves show a ghost for 3-4 frames (by plan).

## r2 (FIX-HOOK-S2-R2-BRIEF.md, 2026-12-04)
- `hook-plus-s2-r2.mp4` 14.13 s (424 f) = `hook/hook-short-r2.mp4` 6.73 s (202 f, `build_short_r2.py`, mix `sound/hook/mix_hook_short_r2.py`) + `scene2-r2.mp4` 7.40 s (`build_s2_r2.py`, mix `sound/s2/mix_s2_r2.py`); r1 files untouched.
- Hook: r1 to the H5 hold, HARD CUT 95 (thud + 1.6 s) to H9f (nose strand painted out): fa 95, hand-region crossfades to fb 122-127, fc 149-154; plates padded 55 hd px on the left (mirror of fa's edge strip), crop pinned top-left, push 1.00 > 1.05 > 1.12 toward the door; soften + warm from 165, warm-white bloom from the light under the door 176-201; scene 2 opens out of it (frames 0-9) and grades bright > normal by 14. No black frame.
- Hook sound: identical to r1 until ~2.6 s; muffled bell stops at 4.18 before its dong; giggle peaks then fades far; hand slide 4.05; faint wet breath 4.75; room thins from 5.30 under a CC0 swell (fs-880769, rise in the hook, tail under scene 2's frame-0 bell). Masters fixed at r1's (4.70 / 7.40 dB).
- Scene 2: shot 1 = S2-01e > S2-01f HARD CUT 24 (side view, door left), push toward the door; 02a > 02b HARD CUT 117 ("Ungli"); chuckle -3 dB; latch = real bolt fs-715659 (CC0, click-slide-clunk, clunk on 1.80); steps cross right to left at one distance.
- Check (`work/check_r2.py`): no black, no frozen frames; bell stop on S2-03b (joined f346, 11.533 s: -24.6 > -40.5 dB); fingertips >= 58 px from the left edge on every H9f frame; -14.2 LUFS (r1 -14.1), peak -1.8.
- Known: the mirrored pad shows a sliver of the door handle at the very left edge late in the push; the fb > fc crossfade ghosts the hand for 6 frames (by brief).

## r3 (FIX-S2-MATCHCUT-BRIEF.md + Sourabh's notes, 2026-12-04)
- `hook-plus-s2-r3.mp4` 15.63 s (469 f) = `hook/hook-short-r3.mp4` 6.73 s (`build_short_r3.py`: r2 with the -w floor frames, no mirror pad; audio = hook-short-r2.wav) + `scene2-r3.mp4` 8.90 s (267 f, `build_s2_r3.py`, mix `sound/s2/mix_s2_r3.py`).
- Scene 2, hard cuts only: empty raised plate S2-00-plate-up 0 (out of the bloom, first ding) > 00a-up 15 > 00b-up 39 (bolt 1.62) > 02a 60 (line 2.20) > 02b 123 > 03a 141 > 03b 150 (bell dead 5.000) > 02c 162 (giggle 5.42) > 02d 180 (chuckle 6.15) > 04 210-266; shot A zoom 1.14 > 1.18 bottom-anchored (ceiling ~10 %, head top ~24 %), drifting to the door. S2-00-plate-w unused (dropped by Sourabh); "she swings him inside" skipped.
- Check (`work/check_r3.py`, strip `work/cuts-r3.jpg`): no black, no frozen frames; cuts only where planned; bell stop on S2-03b (joined f352, 11.733 s: -30.9 > -41.0 dB in 60 ms, the bell is quieter there than r2 since the last ding is 1.28 s earlier); fingertips >= 92 px from the left edge on every H9f frame; -14.2 LUFS (r2 -14.2), peak -1.6.
- Sample jumps only at content (scene dong 0.52, giggle 5.77, chuckle 6.40; hook thud 1.57).
