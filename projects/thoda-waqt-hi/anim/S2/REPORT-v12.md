# Scene 2 v12: the pause before his lean trimmed (worker "trim2", 2026-11-17)

Sourabh, on the S1-S4 join at 0:55: after Mom sits and puts her hand on his shoulder, the pause before his head goes to
her shoulder is too long. Plan: `TRIM-PROPOSAL.md` (orchestrator GO, as written).

**Outputs:** `S2-slideshow-v12.mp4` (24 fps, 674 frames, 28.08 s) and `S2-slideshow-v12-30fps.mp4` (842 frames, 28.10 s).
Builder: `build_slideshow_v12.py` (imports v11, which is untouched). Timing: `timing-shots-v12.json`. Audio:
`audio/S2/mix_s2_v12.py` gives `S2-FINAL-v12.wav`, `stems-v12/` and `timing-v12.json` (beats on the v12 clock).

## What changed

Four cuts on held drawings and room tone only, 2.667 s in total. Scene 2 goes from 30.763 s to 28.096 s.

| Cut | v11 span | Length | v12 at |
|---|---|---|---|
| C1 | 17.833 to 19.000 (S2-14a still, the silence) | 7/6 s | 17.833 |
| C2 | 20.833 to 21.333 (S2-16a, before his breath) | 3/6 s | 19.667 |
| C3 | 22.300 to 22.633 (S2-16a, breath to swallow) | 2/6 s | 20.633 |
| C4 | 23.400 to 24.067 (S2-16a, swallow to lean) | 4/6 s | 21.400 |

**On the v12 clock:** she sits 16.86, her hand lifts 18.10, lands 19.10, his breath 19.95, his swallow 20.71, the lean
21.79 (catches 22.45 and 23.25). From sitting down to the lean is **4.9 s (v11: 7.6 s).**

- **Picture:** each v12 frame is v11's `frame()` at the mapped time. Every cut is a multiple of 1/6 s, so each frame is
  a whole v11 frame at both 24 and 30 fps. Every plate, swap, blink, lip flap, sobs drawing and window layer is v11's.
- **Camera:** in shots 6 and 7 it runs on the v12 clock at v11's own speed, so nothing jumps or changes speed at a cut.
  Shot 6 ends at zoom 1.115 (v11 1.14), so the cut to 16a is about 1.37 times closer (v11 1.34). Shot 7 runs from 1.18
  to 1.283 (v11 1.30).
- **Sound:** v10b's stems (voice stems-A, room stems-norain, fx stems-v10, the ring-out) are cut at the same points
  with 60 ms equal-power splices inside the room bed, then go through the same master chain. The script asserts that
  voice, fx and ring are silent across every cut span and its splice.

## QA (reel-qa, scripted and frame by frame)

| Check | Result |
|---|---|
| Uncut stems through the v12 chain against S2-FINAL-v10b | residual -133 dB (the chain is identical) |
| v12 against v11, frames 0 to 17.8 s | max mean frame difference 0.49 (encode noise): identical |
| Frame step at each cut (24 / 30 fps) | 1.30, 0.94, 0.91, 0.91 / 1.04, 0.75, 0.77, 0.75. Each equals its neighbours (the push), so no pop |
| Steps that remain | only the designed ones: hand r40/14b 18.08 and 18.21, the 19.00 soft cut, the lean cut 21.79, then l50, l85, 16c |
| Splice clicks (largest sample step within ±50 ms) | 0.0004 to 0.0006 against the file's 99.9th percentile 0.040: none |
| Level across each splice | room bed within about 1 dB either side (equal power) |
| flicker_scan / dropout_scan | 0 flash / 0 suspect (674 frames) |
| blackdetect / freezedetect | none / none |
| Loudness | -19.9 LUFS, peak -1.8 dBFS (the scene's own master scale, as v11) |
| silencedetect -45 dB, 1 s | 10.99 to 12.04 (as v11) and 18.61 to 19.84: the room bed at about -54 dB under the held moment, not digital silence |
| Blinks | the two join blinks (16.70; 19.00, was 20.17) are untouched and stay inside their dissolves |
| Sobs shoulders | start after the lean as in v11 (all cuts come before 24.46 on the v11 clock) |

Joined reel: `anim/JOIN/REPORT.md` (re-run with v12).
