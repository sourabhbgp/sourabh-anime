# Build r8 (hook to scene 4): Sourabh's r7 notes + the r7 diagnosis, then STOP

Worker agent: never call the advisor. Time box 90 min. New names only (never overwrite r7): `video/r8/build_r8.py`,
`video/r8/hook-s4-r8.mp4`, `sound/r8/mix_r8.py`, `sound/s4/mix_s4_r8.py`. Read first: `video/r7/CHECK.md`,
`video/r7/diag/REPORT.md` (the item numbers below are its rows), `video/r7/build_r7.py`, `sound/r7/mix_r7.py`.
Rules that hold: one constant push RATE per shot (no speed change, pull or pan inside a shot); dissolves only for
time/place; never a face-over-face dissolve or a dissolve between two poses (cut or in-betweens); hard cuts where her
face changes size; safe zones (nothing important in the top bar, the right buttons, the caption zone).
All art below is APPROVED by Sourabh (2026-12-05). Copy the latest `board/frames` versions into `video/r8/src` and
upscale them the way r7 did (`upscale_art.sh`).

## Picture
1. **Young Mummy v2 (scene 2):** the 8 frames are re-landed and their build copies remade in `video/s2/src`
   (S2-00a-up, 00b-up, 01c, 01d, 02a, 02b, 02c, 02d). Make sure r8 reads the NEW files (check a pixel in 02a: pink
   saree, not blue nightie).
2. **Ghost fade (#7):** 00a starts already there under the white bloom (`S2.SEQ["A"] = [("S2-00a-up", 0, 0)]` or a hard
   cut at 214): no see-through Mummy over the shoe rack.
3. **Foot landing (#1, #9):** in `jump()`, b3 > `S2S3-b3r` (registered), then `S2S3-b4` (foot planted) after about
   8 frames; the honk cut stays where it is.
4. **Trolley walk (#1):** the 01a shot plays `S3-01a-w1` > `w2` > `w3` > `S3-01a` as whole-drawing swaps (hard swaps,
   no dissolves), each step about 8 to 10 frames (a real walking pace), ending on 01a; 01a then holds for the rest of
   the shot. No drawing of him held longer than about 1.2 s while his line plays.
5. **Hand touch (#5, #6):** 02c (hand on her slipper) about 12 frames only, then back to 02b (hand gone) to the cut.
   Gain-match 02c to 02b on the background (or paste only the hand/arm region) so the frame does not pop brighter.
6. **Cab and bag loading (#2, #4):** 03a > `S3-03a-v2`, with `S3-03a-v2-l1` > `l2` > `l3` spread across the shot
   (whole-drawing swaps, roughly even), so the far figure keeps moving. The slam cut stays on the slam.
7. **The blink (#3, the worst one):** 03b lip flap swaps ONLY the mouth: `S3-03b * (1-m) + gain * S3-03b-m-closed * m`,
   `m` = `S3.swapmask("S3-03b","S3-03b-m-closed", box)` with a tight box round her mouth, gain matched (about 0.99).
   Same for 04f/04g (#8): gain the 04g patch (about x1.015).
8. **Push rate:** `RATE` 3e-4 reads as no motion on a phone. Use ONE rate for every shot after the hook: 6e-4 per frame
   (about 1.8 %/s), CAP raised so long holds keep moving (up to 1.10 where the source resolution holds: check sharpness at
   full size; the -hd sources exist for this). Still constant inside every shot. The hook keeps its approved camera.
9. **Scene 4 shorter:** shot 1 (her watching the plane) 4 s > 2 s; shot 1b (plane in flight) about 1.3 s; so
   "Mummy, pahunch gaya!" comes about 2 s sooner. Keep her close-up hold at the end as it is.

## Sound
10. **New scene 4 line (approved):** the phone line is now "Aur haan, khaana bhi kha liya!" = `voice/s4/scene4-voice-r8.wav`
    with timings in `voice/s4/s4-r8.json` (take e, the page's pick; the airport "Mummy! Pahunch gaya!" is unchanged).
    New `sound/s4/mix_s4_r8.py` from mix_s4_r7 with the new voice and the 2 s shorter shot 1 (beds and the jet re-timed
    to the picture). Lip flap on the airport line stays matched.
11. Full mix `sound/r8/mix_r8.py` with the new scene offsets and end; re-time the score's scene 4 part
    (`sound/score/build_score_v4.py` > `build_score_v5.py` only if needed) so its phrases still sit on her shots; same
    loudness targets as r7 (see CHECK.md). Then mux.

## Check (yours, before replying)
- Re-run the r7 diagnosis measures on r8 and write `video/r8/CHECK.md`: every run of 6+ near-identical frames (mean
  abs diff < 0.3) with what it is; the per-frame luma/warmth curve (`video/r8/check/luma.png`) with NO 1-4 frame spikes
  or flicker (03b must be flat now); ECC < 2 px on every in-shot swap; the camera log constant per shot.
- Look at strips of every changed shot yourself at phone size (360 px): young Mummy, the walk, the hand, the cab/bag,
  03b, scene 4's start. Whisper the scene 4 line. Safe zone png.
- Copy the final to `~/Desktop/darwaza-r8.mp4`.
Reply: the path, length (s), and one line per item 1-11 (done / how). STOP.
