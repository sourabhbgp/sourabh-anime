# Darwaza r11: own check (BUILD-R11-BRIEF.md, 2026-12-08)

Video: `video/r11/darwaza-r11.mp4` (copy at `~/Desktop/darwaza-r11.mp4`). It is 162.5 s long (4875 frames at 30 fps), down from r10's 185.6 s, a saving of 23.1 s.
It has tier A of `video/r10/CUT-PLAN.md` only (A1 to A19, no tier B cuts). The edit list is in `video/r11/edl11.py`.
Build files: `video/r11/build_r11.py`, `sound/r11/mix_r11.py`, `sound/score/build_score_v8.py`, `video/r11/check_r11.py` and `sound/r11/measure_r11.py`.

## Clock: r10 > r11 per scene

| Scene | r10 start | r11 start | r10 length | r11 length | Saved | Cuts |
|---|---|---|---|---|---|---|
| Hook | 0.000 | 0.000 | 6.733 | 6.033 | 0.700 | A1 |
| S2 | 6.733 | 6.033 | 11.600 | 9.700 | 1.900 | A2 A3 A4 |
| S3 | 18.333 | 15.733 | 28.267 | 25.767 | 2.500 | A5 A6 A7 |
| S4 | 46.600 | 41.500 (warm dip; her shot 41.700) | 14.200 | 7.267 | 6.933 | A8 |
| S5 | 60.800 | 48.767 | 20.667 | 19.567 | 1.100 | A9 A10 |
| S6 | 81.467 | 68.333 | 7.200 | 5.933 | 1.267 | A11 A12 |
| S7 | 88.667 | 74.267 | 7.933 | 7.933 | 0 | (none) |
| S8 | 96.600 | 82.200 (warm dip; S8-02 82.400) | 15.500 | 11.933 | 3.567 | A13 A14 A15 |
| S9 | 112.100 | 94.133 | 20.100 | 19.167 | 0.933 | A16 |
| S10 | 132.200 | 113.300 | 53.400 | 49.200 | 4.200 | A17 A18 A19 |
| End | 185.600 | 162.500 | | | 23.100 | |

## Where r11 differs from the plan (160.9 s planned, 162.5 s built)
- **A1:** the soften and bloom start 21 frames earlier. The floor face and its camera are unchanged. The bloom swell moves 0.7 s earlier with the bloom.
- **A3:** saves 0.4 s, not 1.0 s. The switch close-up keeps 0.9 s, and the jump and hug follow it directly.
- **A6:** the honk stays on the 01a cut (I moved the sound window).
- **A7:** the audio is cut after "...ungli nahi hataunga!". The line plays whole over her close, during her first 1 s. Her mouth is closed there, smiling.
- **A8:** saves 6.933 s, which includes the 6-frame dip-out.
  - The new timing on her shot (7.07 s kept): line A "Mummy! Pahunch gaya!" at +0.4 s, now phone-band. Then her exhale, then her hand at +2.23 s. Line B at +2.57 s, then the tear on "kha liya!".
  - **Her relief hold after line B is about 2.8 s of solid picture. In r10 it was about 4.3 s.**
- **A11:** "aa rahi hoon!" now starts during the last 9 frames of the H1b > H1c dissolve. Her mouth is open through H1b and H1c, then it cuts to her feet.
- **A13:** saves 1.8 s. **A15:** 8 frames. **A16:** 0.933 s, with the walk phase kept and the 30-frame S8 > S9 cold dip kept.
- **A17 + A18:** the back shot is kept at 1.2 s. The reach is cut, the press stays, and the switch shot is 1.0 s. **A19:** shot 5 (her hurry down the hall) is removed.
- **Warm dips:** S3 05c > S4 chair (r11 1245-1256, colour RGB 192/118/72) and S7 close > S8-02 (r11 2466-2477, RGB 156/98/68). Each is 6 frames out on the push running on and 6 frames in. Neither is a cross dissolve.

## Sound
- **Scene 10 bell:** it carries on from the cut to her face (S10-09a) through "Ji... aap kaun?" as one faint far ring. The strike interval is still 1.24 s, low-passed at 1.5 kHz, with a hall tail. It sits 32 dB under her line, and the scene bus peaks 29.4 dB under it. The ring stops dead (10 ms) on S10-13b, where his hand slides off the switch. r11 time: 126.77 to 145.30 s.
- **Score v8:** v7 is rebuilt on the r10 clock and then cut along the picture. Every cut sits inside a bansuri rest or a stretch of silence. Its ends sit at -21 to -30 dB, with crossfades of 0.16 s (0.30 s at A8). Scene 8's memory theme is placed natively on the r11 clock: P1 enters 0.3 s into the warm dip, one rest-to-rest skip (3.567 s), a held Sa carries into P3, and P3 attacks 0.6 s before her gate hold, as in r10.
  - Each rise lands at its r10 offset from its picture beat: shoes, slam, 05c swell, the S8 memory theme, the sob (147.37), the last picture (157.5) and the fade (161.5).
  - Worst 0.25 s music hole: 12.6 dB (v7: 13.0). Worst 1 s dip: 4.9 dB (v7: 4.8).
- **Levels:** line levels and music-under-voice match r10 line by line. Every line sits 0.3 dB lower overall from the master gain.

## Checks
1. **Runs of 6+ near-identical frames:** none.
2. **Luma/warmth spikes:** one, warmth at 1250. That is the A8 warm dip's own peak (6 out, 6 in), by design. I looked at the strip and it reads as one soft warm breath.
3. **ECC across in-shot joins:**
   - A4 shoes push: -0.04/-0.18 px. A5 sneakers: 0.01/-0.10 px. A16 walk: -0.03/0.04 px. All with a step at the join equal to the median step.
   - A11's join is a cut (15.9 step); ECC is only a sanity check there (-0.36/0.10 px).
4. **Camera per shot:** 49 logged shots, each one constant push.
   - s4-3 and s8-2 show 0 steps during the dip, then one 6x step. That is a logging artifact: during dip frames the last logged view is the warm-colour reference render of the shot's first frame. The z values on either side are exactly 6 steps of that shot's rate (4.15e-4 x 6 = 24.9e-4 and 6e-4 x 6 = 36e-4), so the push is continuous.
   - Hook and s2 steps are as in r10.
5. **Strips:** 360 px strips of every changed join are in `check/join-*.jpg`, and I looked at them: A1 bloom, A7, A8 dip, A11, A13 dip and the others. The luma and warmth curves are in `check/luma.png`.
6. **A/V:** every non-zero offset outside single join frames is intended: A1 (the bloom runs with its sound), A7 (his line over her close, her mouth closed) and A11 (her line over the dissolve tail).
   - Lip flap on the moved lines: the scene 4 lines are off-screen phone voice, so there is no mouth. His A7 line is off screen. A11 is flagged above.
7. **Whisper** (`sound/r11/whisper-r11.json`, every line, mono / phone / phone + noise):
   - Every line is present.
   - A8's lines through the phone filter: "Mummy! Pahunch gaya!" 1.00 / 1.00 / 1.00 and "Aur haan, khaana bhi kha liya!" 1.00 / 1.00 / 1.00.
   - Low scores (the sobs at 0.5, the hook's "aa rahi hoon!" at 0.5-0.6, the S8 boy's laugh and "Suno!" through the phone) are the same lines whose voice and mix are unchanged from r10.
8. **Loudness (MP4):** -13.9 LUFS, true peak -1.7 dBTP, LRA 8.6. Both video and audio streams are 162.500 s.
