# Reel 14 Darwaza r7: own check (BUILD-R7-BRIEF.md)

`video/r7/hook-s4-r7.mp4`: 1080x1920, 30 fps, 1912 frames, **63.73 s** (r6 + 0.40 s: the flight shot is longer).
Build `build_r7.py`, check `check_r7.py hook-s4-r7` (outputs in `work/check-hook-s4-r7/`: camera.png, strips.jpg,
mouths.jpg, inbetweens.jpg, safezone.png). Sound `sound/r7/mix_r7.py --s2 6.733333 --s3 18.333333 --s4 46.6
--end 63.733333` with `s2/mix_s2_r7.py`, `s3/mix_s3_r7.py`, `s4/mix_s4_r7.py`, `score/build_score_v4.py`.
New frames: the latest Studio versions (board/frames) copied to `video/r7/src` and upscaled (upscale_art.sh): S3-01a,
S3-03a, S4-01a (braid), S4-02c-i1/i2, S4-03c-h1/h2/h3, S4-03b (features only, 0.2 % of pixels differ from 03a).

## QA r6 fixes

| # | Fix | Where (reel frames) |
|---|---|---|
| 1 | 00a > 00b dissolve gone; the walking shot hard cuts to the over-her-shoulder door shot; bolt starts on the cut, outside opens 0.05 s later. 00a still fades in over 7 frames on the EMPTY plate (214). S2-00b-up unused. | cut 237 (step 73.5, around 2.7) |
| 2 | Braid over her right shoulder in the three back views | S3-01a 668, S3-03a 870, S4-01a 1398 |
| 3 | 02c > i1 > i2 on twos > 02a on "Mummy!" | i1 1592, i2 1594, 02a 1596 (= "Mummy!" 53.20 s) |
| 4 | 03c > h1 > h2 > h3 on twos as she exhales (exhale 55.70 s), then h3 > 03a 12-frame dissolve (h3 and 03a registered: ECC shift < 0.2 px, only redrawn lines differ) | 1691-1696, dissolve 1697-1708 under "Khaana" (56.86 s) |
| 5 | 03a > 03b 12-frame features dissolve (no tilt) | 1742-1753, mid "daanto mat" |
| 8 | S3 > S4 dissolve 12 frames from her held face; leaves cross her face about 6 frames | 1398-1409 |
| 9 | Shot 1 jet fades out over the first 4 frames of 1 > 1b; 1b jet comes in as w^3 (faint until about 1518, solid after the lane ghost). One plane on screen. | 1508-1528 |
| 16 | S4-01a push anchor y 0.62 > 0.57. **Visible effect is negligible**: the push is only 1.00 > 1.04, so there is almost no room to reframe. Her head still sits where r6 had it (low, partly in the caption zone, see safezone.png). Lifting it needs a taller plate. | 1398-1528 |
| 17 | 1b solid 37 frames (1.23 s); scene 4 after the gust is 12 frames later, picture and sound together | solid 1529-1565, gust cut 1566 |

Sound (qa-r6-audio minors):
1. Thumps -6 dB (mix_s3_r7). In mix_r7: voice-only peak control (speech RMS + 12 dB, max 4.8 dB on consonants), then
   a glue compressor (2:1, 10/100 ms, threshold -9 dBFS, max 2.9 dB). The approved hook keeps r6's gain (4.3 dB) with no
   glue, crossfaded in 6.2-6.7. **After 6.7 s:** glued peak +0.9 dBFS (mark +1.1), limiter max 3.0 dB (mark 3), was 8.0.
2. P3 (score v4): enters from its measured attack (17.90), swell -10 > 0 dB over 1.5 s, held ga kept under the attack.
   Biggest 0.5 s move in 17.4-18.6 (100 ms RMS): **5.3 dB** (r6 15.3); 0.1 s step at the attack 4.2 dB (r6 13.1).
   It is 0.3 dB over the 5 dB mark. With 25 ms windows the bansuri's own flutter still shows 10.7.
3. Time jump: rise 2 peaks at 18.13 and falls 0 > -6 dB in one 2.5 s ramp. The LA duck has no look-ahead and ramps 7 dB
   over 20.20-20.55. Biggest 0.3 s fall in 19.3-20.33: **3.8 dB** (r6 11.0). Music 17.4 dB under LA.
   Score level kept at v3's (the level reference is measured on the v3 contour).

## Checks

- **Camera** (cam log, every frame): every shot after the hook pushes at 3.00e-4/frame. Long shots are capped at 1.04:
  the jump 1.85, 05cu 2.26, S4 shot 3 1.66. There is no pull, pan or speed change inside any shot. H4/H5 are the
  approved actions.
- **Joins** (38, stepped in strips.jpg): every hard cut is a single step with near-zero frames around it. The in-betweens
  step 2.7-5.4 (small moves, no pop). Dissolves are even (max/median 1.0-1.4). Nothing is frozen. Black only in the last
  3 frames (the designed fade).
- **New in-betweens, frame by frame** (inbetweens.jpg, half size):
  - Head: the head comes down in 3 steps, the phone hand follows, and the mouth opens only on 02a.
  - Hand: her right hand leaves the phone, goes to the collarbone, then lies flat on her chest. The left hand stays on
    the phone, and bangles are on both wrists.
  - h3 > 03a: the face changes under a locked head with no double face. Hair lines blur slightly for about 6 frames.
  - 03a > 03b: only the features change, and the tear line fades in.
  - Scene 2 cut: one frame of 00a, then 02a. No ghost.
- **Lip flap**:
  - 03b: 25 flips.
  - 04f/g: 14 flips.
  - S4 02a/b: 13 flips (1596-1643), closed in the gaps.
  - No mouth moves on the in-betweens.
- **Safe zone**: same as r6. No face, contact point, bell or plane sits under the UI except the back of her head in
  S4-01a (#16 above).
- **Loudness** (MP4 after AAC): -14.1 LUFS, true peak -1.8 dBTP, LRA 7.6 LU. Video and audio are both 63.733 s.
- **Whisper** (measure_r7, every line): mono and phone 1.00 on every line except the approved hook (0.75).
  Phone + noise:
  - LA 0.96
  - cab line 1.00 (r6 0.94)
  - phone line 0.90 (same as r6)
  - every other line 1.00
- **Line margins**: music 14.4-19.6 dB under every line, room 11.4+ dB under (S2 11.4, the rest 13.4+).

## Fix once

No check failed after the first full render, so nothing was re-rendered. Open for his eye: #16 (the anchor nudge
cannot lift her head), the P3 arrival at 5.3 dB (mark 5), and the short hair blur in the h3 > 03a dissolve.
