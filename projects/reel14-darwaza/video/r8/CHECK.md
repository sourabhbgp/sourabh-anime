# Reel 14 Darwaza r8: own check (BUILD-R8-BRIEF.md)

`video/r8/hook-s4-r8.mp4` (copy `~/Desktop/darwaza-r8.mp4`): 1080x1920, 30 fps, 1854 frames, **61.80 s** (r7 - 1.93 s, scene 4).
Build `build_r8.py`, check `check_r8.py hook-s4-r8` (log `check/check.log`; `check/luma.png`, `check/stats.json`,
`check/strip-*.jpg` at 360 px, `check/safezone.png`, `check/sharp-1.10.jpg`; strips/mouths/inbetweens in
`work/check-hook-s4-r8/`). Sound `sound/r8/mix_r8.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 61.8` with
`s4/mix_s4_r8.py`, `score/build_score_v5.py`; Whisper `sound/r8/measure_r8.py`.
New art (board/frames, approved 2026-12-05) in `video/r8/src`, upscaled with upscale_art.sh: S2S3-b3r, S2S3-b4,
S3-01a-w1/w2/w3, S3-03a-v2, S3-03a-v2-l1/l2/l3. Young Mummy v2 read from the remade `video/s2/src` copies.

## Items

| # | Done | Reel frames |
|---|---|---|
| 1 | Young Mummy v2: S2.load reads video/s2/src directly (the new copies); 02a shows the pink saree (strip-a, 237-300) | 202-470 |
| 2 | 00a from local 0 under the bloom, no empty-plate fade, no ghost over the shoe rack | 202-236 |
| 3 | b2 > b3r (hard cut on the step) > b4 8 frames later (foot planted), b4 held to the honk cut | 635, 643, cut 668 |
| 4 | w1 > w2 > w3 > 01a, hard swaps every 10 frames, 01a holds 1.73 s under Mummy's L1 (his LA ends before the shot) | 668/678/688/698 |
| 5 | 02c 12 frames (hand/arm-region patch, gain 0.994/0.996/0.992 per channel), then 02b (hand lifted) to the cut | 826-837, 838-869 |
| 6 | 03a-v2 > l1 > l2 > l3 every 18-19 frames (registered, same exposure); slam cut unchanged | 870/889/907/926, 944 |
| 7 | 03b: mouth-only patch (box 470-630 x 1235-1350 plate px, gain 0.998/1.004/1.019); 04g patch gain 1.001/1.013/1.008 | 1020-1100, 1101-1149 |
| 8 | 6e-4/frame after the hook, CAP 1.10; capped shots (constant inside): jump 4.6e-4, 05cu 5.65e-4, S4 shot 3 4.15e-4. Hook unchanged (3e-4) | camera table |
| 9 | S4 shot 1 0-70 (1 > 1b at 50-70), 1b solid 71-109 (1.3 s), gust cut 110 (was 168); "Mummy!" 1538 (r7 1596); her close hold unchanged | 1398-1853 |
| 10 | mix_s4_r8: "Aur haan, khaana bhi kha liya!" (take e) at 8.267-10.217 scene s; jet file +1.0 s so it peaks in shot 1; beds re-timed | 54.87-56.82 reel |
| 11 | score v5: one rest-to-rest skip (track 58.80 > 60.65) under his line; her room opens on the same track point as r7; the closing Sa splice sits under the phone line (no warning) | 52.07-52.23 |

## Checks (the r7 diagnosis measures, on r8)

- **Runs of 6+ near-identical frames** (mean abs diff < 0.3, 540x960 grey): **none** (r7: b3 0.21, 01a/03a 0.7 under the eye).
- **Luma/warmth** (`check/luma.png`): **no 1-4 frame spikes** (threshold 0.5 luma, 0.8 warmth). 03b max frame step
  0.20 luma, 0.04 warmth (r7: 1.4 / 4.4 sawtooth, 25 times). 04fg 0.41 / 0.36. 02b > 02c and back: steps 6.4 (the hand only).
- **ECC on every in-shot swap** (output px): all < 0.7 except b3r > b4 at 2.8 whole-frame, which is the leg moving
  (58 % of the frame static): background-masked ECC 0.06 px, source plates 0.0 px.
- **Camera log**: constant inside every shot (max step 0.01e-4); no pull, pan or speed change. Sharpness at 1.10 holds
  (`check/sharp-1.10.jpg`: S4 03b end, S4-01a, b4).
- **Joins**: every cut a single step; dissolves even (max/median 1.0-1.2). Black only in the last 3 frames.
- **Lip flap**: 03b 25 flips, 04f/g 14, S4 02a/b 11 (1538-1585, unchanged audio part A).
- **Safe zone**: same as r7; the back of her head in S4 shot 1 still sits low (r7 #16, open).
- **Loudness** (MP4 after AAC): -14.1 LUFS, true peak -1.7 dBTP, LRA 8.3. Video and audio 61.800 s. Limiter max
  2.8 dB after 6.7 s, glued peak +0.7 dBFS.
- **Whisper** (phone + noise): every line 0.94-1.00; the new phone line 1.00, and its transcript matches the script
  text exactly (1.00 clean, mono, phone, phone + noise). Hook 0.53: its audio is bit-identical to r7 (diff -119 dB)
  and the mix transcript identical; only the clean-stem reference transcript varied.
- **Mix**: new phone line 14.8 dB over the music, 28.4 over room. Its 100 ms music max step reads 11.0 (r7 5.5): the
  score's Sa swell entering at the v3 splice, same shape as r7, at -15 dB under the line.

## Open for his eye

01a still holds 1.73 s after the walk (the brief's walk ends on 01a), now with the 6e-4 push. The S4 shot-1 plane is
small at the top of the sky for 2 s.
