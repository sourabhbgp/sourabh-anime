# Reel 14 Darwaza r9: own check (BUILD-R9-BRIEF.md)

`video/r9/hook-s7-r9.mp4` (copy `~/Desktop/darwaza-r9.mp4`): 1080x1920, 30 fps, 2928 frames, **97.60 s**.
Build `build_r9.py` (imports `build_r8.py` unchanged for the hook to scene 4), check `check_r9.py hook-s7-r9`
(`check/luma.png`, `check/stats.json`, `check/strip-*.jpg` at 360 px, `check/joins.jpg`, `check/safezone.png`).
Sound: `sound/s5/mix_s5_r9.py`, `sound/s6/mix_s6_r9.py`, `sound/s7/mix_s7_r9.py`, score `sound/score/build_score_v6.py`,
reel `sound/r9/mix_r9.py --s2 6.733333 --s3 18.333333 --s4 46.6 --s5 60.8 --s6 81.466667 --s7 88.666667 --end 97.6`,
Whisper `sound/r9/measure_r9.py` (`whisper-r9.json`). New art (board/frames, approved 2026-12-05): 13 S5 and 9 S7-H
drawings in `video/r9/src`, upscaled with `upscale_art.sh`.

## Clock

| Scene | Reel frames | Reel s | What |
|---|---|---|---|
| hook to scene 4 | 0-1823 | 0-60.77 | r8 exactly (same code path; audio diff vs r8 -62 dB over 0-60 s) |
| S4 > S5 | 1824-1853 | 60.80 | 30-frame time dissolve, S4-03b > S5-01 (registered at identity, ECC 0.16/-0.37 px) |
| scene 5 | 1824-2443 | 60.80-81.43 | shots at s5.json's frames: 1 waiting 0-65, 2 office 66-173, 3 his MCU 174-306, 4 her answer 307-463, 5 screen 464-505, 5>6 dissolve 506-529, 6 next evening to 595 |
| S5 > S6 | 2420-2443 | 80.67 | 24-frame time dissolve: S5-06 > the hook's first frame (H1b), its push already running |
| scene 6 | 2444-2659 | 81.47-88.63 | echo 0-62 = the reel hook's own frames 0-62 (H5 cut at 63), 63-86 = hook frames 95-118 (S1-H9fa-w, H9F camera); 87-215 = hook-v7c.mp4 frames 147-275 as built |
| scene 7 | 2660-2927 | 88.67-97.60 | HARD cut back to the floor: H0 0, Hi 18, H1 24 (lip flap), H1>H2 face 75-84, close-up 92 (lip flap), cu>H3-cu eye 193-204, hold to 237, 1.0 s to black |

## Checks

- **Runs of 6+ near-identical frames** (mean abs diff < 0.3, 540x960 grey): **none** in the whole reel.
- **Luma/warmth** (`check/luma.png`): **no 1-4 frame spikes**. Largest in-shot frame steps on the new shots: S5-2 3.1 luma
  (02a > 02b, the arm lifts the phone), S7-cu 3.9 (the open "aa" mouth), all others under 1.1. Scene 6's big steps are
  the hook's and v7c's own cuts.
- **ECC on every in-shot swap** (output px): all **< 0.7** (02a>02b 0.24, 02b>02c 0.23, 03i 0.39, 03c 0.68, 04c 0.41,
  H0>Hi 0.26, Hi>H1 0.51; mouth patches 0.06-0.66).
- **Camera log**: constant inside every new shot (max step 0.01e-4). S5 shots 2-6 and S7-1 at 6.00e-4; S7-cu capped
  (5.71e-4, +0.10 incl. the black). **S5-1 continues scene 4 shot 3's push** (4.15e-4, same anchor) so the 48 and 55
  faces stay locked through the dissolve; it ends at 1.115 (0.015 over the 1.10 cap, source still 1.19 px per output px).
  Shot 4 starts at 1.00 (the same plate and anchor as shot 1, about 9 % wider than shot 1's start; 1.094 at its end).
  The echo's H1 starts its 3e-4 push 24 frames early, under the dissolve (no stop). v7c keeps its own camera.
- **Joins**: every cut a single step (around max 1.1-1.5 on the new cuts); dissolves even (max/median 1.0-1.2).
- **Lip flap**: mouth-only patches, gain matched (03b 0.996, 04b, H1-m 0.993, cu-o 0.979-0.995): his line, her answer,
  "Beta...?" two mouths; her close-up three (closed / half / aa).
- **Safe zone** (`check/safezone.png`): every new face is left of the right buttons and above the caption zone.
- **Loudness** (MP4 after AAC): **-14.1 LUFS, true peak -1.7 dBTP**, LRA 7.3. Video and audio 97.600 s. Master gain 4.9 dB
  = r8's. Limiter after the hook: 8.0 dB at 83.05 s = the echo's THUD, which is the hook's own thud at the hook's gain
  (the echo audio is identical to the reel hook, diff -127 dB); everything else <= 3 dB.
- **Whisper** (new lines, mono mix transcript): every line reads right. Phone + noise: s5 beta 1.00, s5 mummy 1.00,
  s7 ungli 1.00, s5 phone 0.82 (already a phone voice; the mono mix reads it exactly), s6 boy 0.80 (v7c's own mix),
  s7 "Beta...?" 0.40 (one soft aged word: mono 1.00, phone 0.80). s6 hook = the reel hook's audio (0.6, as r8's 0.53).
- **Mix**: music 18 dB under speech; worst 1 s music dip 4.7 dB (under his ducked line). Music under her answer has a
  9.4 dB 100 ms step (a note attack in the alap, ducked -5).

## Sound

- Scene 5: her hall (fan 803447, lane birds 562250 through the window, one far scooter 828204 in the next-evening hold),
  his office (HVAC = 635732 low-passed 700 Hz, a distant keyboard from 348225 key clicks, buzz, lift 334219, two knocks
  787456 + glass ring, thumb, keypad end tone). Her first line is the phone voice in his shot (as scene 4).
- Scene 6: the hook r6 stems 0-2.9 s, then hook-v2.wav 4.9-9.2 s (v7c's mix) levelled to the hook master; both at the
  hook gain, no glue, no music; cut dead into scene 7.
- Scene 7: very low room (635732, a different position than the hook) from nothing over 0.4 s; her line 3.5 dB under the
  stem's normalised level (the aged clip normalised hot) so it sits with her other lines.
- Score v6: v5 unchanged to the end of scene 4; the closing Sa swell resolves under the S4 > S5 dissolve, a splice at its
  rest (track 95.0) into unused track 70.5 on for scene 5 (low under his office, up on her, +2 on the screen and the next
  evening); the phrase decays into the track's rest at the end of the S5-06 hold and fades (no hard stop), so the echo's
  bell lands in silence. No music in scene 6 or on the cut back. Scene 7: unused track 64.8-70.5 comes back softly under
  her smile (-40 > -6 over 2.7 s), lands in its rest at the hold's end, fades over the black.

## Calls I made (for his eye)

1. **Scene 6 > 7 is a HARD cut** (plan r3 and the brief's "cut back into silence"); the brief's dissolve list also names
   6 > 7. Easy to change.
2. **No pose dissolves**: the plan's 4-frame 02a>02b / 02b>02c and 6-frame 04b>04c dissolves are hard swaps (02b on the
   lift sound, 02c one frame before the first knock, so the colleague appears on the knock).
3. **S5 > S6**: a 24-frame dissolve from her waiting at 55 to her at 68 in the same chair (the hook's first frame), then
   the echo plays from its first frame with the bell.
4. S4-03b's hand on her chest vs S5-01's hand in her lap ghosts mid-dissolve (1838): the drawings differ there.
5. No curtain breath in S5-06 (the plan's optional code move).
