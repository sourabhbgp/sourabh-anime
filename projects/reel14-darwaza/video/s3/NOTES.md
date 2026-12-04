# Scene 3 rough r1 (2026-12-04, BUILD-S3-BRIEF.md)

- `scene3-r1.mp4` 13.97 s (419 f, 1080x1920, 30 fps) from `build_s3.py`; sound `sound/s3/mix_s3.py` > `scene3-r1.wav` (-14.1 LUFS, true peak -1.9 dBFS, as scene 2). No music. Not joined.
- Brief's order: 01a 0 | 02b 82 (his first word), 02c 112 (touch) | 02a 140 ("Pahunch") | 03a 160 ("hoon") | 03b 181 (on the slam; lip flap) | 4-f dissolve 270 to 04a/04b (lip flap), cab rolls from 319 | 6-f dissolve 362 ("ungli") to 05a, 6-f face-only change to 05b 383, hold 1.2 s. All other changes hard cuts; every shot an eased push 3-6 %.
- Tightened (15.17 > 13.97): pre-roll 0.80 > 0.50; his line 2's two inner pauses -0.08 s each; slam 0.40 after "hoon", her tease 0.30 after the slam; his breath sits under her last 0.25 s ("bajana!"); smile 0.30 before his line ends.
- Lip flap: scripts/lipflap.py on the mix's voice stems, two mouths (open on states 2-3, open runs capped at 4 f + 2 f closed).
- Cab: cut out of 04a/04b by `src/S3-04-cabmask.png` (`work/mask_cab.py`) and driven off RIGHT, not left as the plan said: the drawing's cab faces right (tail light at left), left would be reversing. 30 % of the width by the cut, his face still in frame.
- 05b: the redraw differs a little everywhere, so only her head box changes (feathered); no seam at full size.
- Check (`work/check_r1.py`): no black or frozen frames, picture changes only at the planned frames, no clicks (9 kHz spike test), one-frame-lead flap from the same stems.
- Open: 03a is 0.7 s and 02a 0.66 s (fast, by the 14 s target); the cab's shadow strip moves with it; the 3>4 / 4>5 dissolves ghost for 4-6 frames (by plan).

## r2 (BUILD-JOIN-H-S3-BRIEF.md, 2026-12-04)
- `scene3-r2.mp4` 16.00 s (480 f) from `build_s3_r2.py` + `sound/s3/mix_s3_r2.py` (r1 untouched); joined `hook-s2-s3-r1.mp4` 30.63 s (919 f) = hook-plus-s2-r3 frames 0-438 unchanged + scene3-r2 (`work/join_r1.py`; its frames 0-29 replace S2's last 30, S2's audio fades out equal-power under them, no double tail).
- Opening: 1.0 s dissolve S2-04 > S3-00 on build_s2_r3's exact camera (matches the approved frames to encode noise), push continues at S2's last speed; S3-00 alone to 1.80 s: sparrows in under the dissolve, cab idle from 0.6, wheel thumps 1.05/1.21 (2nd slice trimmed before a wheel tick), honks 1.42/1.58; hard cut to S3-01a, her line 0.25 s later.
- S3-03a 0.70 > 1.20 s. Dissolves into the cab and switch shots replaced by hard cuts (frames 332, 424); 05a > 05b face change kept. Crops pass the 9:16 checks (heads >= 22 % from top, no face in bottom 20 % / right 13 %): no change.
- Check (`work/check_r2.py` + 1 ms 9 kHz spike test): no black frames, no clicks; -14.1 LUFS, true peak -1.8 (scene) / -1.7 (joined); lip flap from the r2 voice stems as r1.
- Known: frame 333 (first after the cut into the cab shot) nearly equals 332 (push starts slow, mouth closed): one frame, not a visible stall.

## r3 (BUILD-JOIN-R2-BRIEF.md, 2026-12-04)
- `scene3-r3.mp4` 17.13 s (514 f) from `build_s3_r3.py` + `sound/s3/mix_s3_r3.py`; joined `hook-s2-s3-r2.mp4` 31.77 s (953 f) = hook-plus-s2-r3 frames 0-438 unchanged, HARD cut into the time-lapse (`work/join_r2.py`; S2's audio fades 0.6 s under it). r2 files untouched (scene3-r2.wav/json were rewritten once by an unedited copy of the r2 mix: same code, same output).
- Time-lapse 0-87 on S2-00-plate-up's camera, push 1.14 > 1.17 to the door: sun patches (`work/sunlayer_r3.py`: inpainted floor + movable layer) slide and fade, dusk, night, morning; 4 days, monsoon = day 3 (grey, rain-streak shadows); young > 48 plate inside day 2's night; dips at 0.83/1.33/1.73/2.13 s (3 a second max), darkest 36 % of the afternoon; cut to S3-01a on honk 2 (88).
- Sound: room tone, children (day 1), crickets (day 2, synth), rain (day 3, synth: no rain file in the repo), sparrows from day 4 into the lane; idle 2.2, wheels 2.45/2.61, honks 2.77/2.93.
- Cab: close 04f/04g (face-only swap) on the laugh 366, HARD cut to wide 04c on "Jab tak" 406; the cab (traced outline + its road shadow) drives off LEFT behind the gate from 412, gone by 454; 04e-plate only where the car was; voice and idle pan left.
- Check: no black/frozen frames, no clicks, -14.1 LUFS, true peak -1.9 (scene) / -1.7 (joined). Open: the inpainted floor leaves faint smudges under the patches; rain streaks also cross the ceiling.
