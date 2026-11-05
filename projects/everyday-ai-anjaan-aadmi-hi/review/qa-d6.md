# QA, draft 6 (out/draft-6.mp4)

Build: `video/build_v3.py` on `out/audio-v15.wav`, beats `media/voice/v15/beats`, timing `media/voice/v15/timing.json`.
All 7 beats sit in the mix at their timing.json start (cross-correlation, within 1 ms). Lip-flap states come from the v15 beat wavs.

## Technical checks (final render)
| Check | Result |
|---|---|
| Duration | 26.770 s (803 video frames = 26.767 s, audio 26.770 s) |
| Black frames (blackdetect d=0.03, pix_th=0.10) | 0 |
| flicker_scan.py | 0 flash frames |
| dropout_scan.py | 0 suspect frames |
| Loudness | -14.0 LUFS integrated, true peak -1.9 dBFS |

## Timing (word starts measured on the v15 waveforms)
- New 04-maaf take: "Arre" 10.99-11.52, "Maaf" 11.895, "kijiyega" 12.36, "bhaisaab" 12.795 (b closure, release 12.81), "Din mein" 13.66-14.50, "kabhi dekha nahi na" 14.75-15.89.
- Cuts: shot 8 at 328 (10.933, 1.7 frames before "Arre"), shot 9 at 356 (11.867), shot 10 at 384 (12.800), shot 11 at 410 (13.667),
  shot 11R (R-v1, reaction) at 477 (15.900, right after "na"; paper dip 16.02 plays over it), shot 12 at 510 (17.000, 1.8 frames before "Aap" 17.06).
- Shots 1-7 back on draft 4's (v8) frames: 3 at 94, 4 at 200, 5 at 224, 6 at 243, 7 at 262. Shot 3 push ends at 6.667.
- From Papa's line on, draft 5 + 1.32 s, on the nearest frame: 13 at 564, 14 at 631, 15 at 655, 16 at 672, 17 at 784.
- Blink in shot 12: no room after the cut (1.8 frames before "Aap"), so it is a 3-frame blink at 520-522 (17.333-17.433), in the gap after "Aap" (17.32-17.43).

## Papa redraw (shots 15-17)
- K-v3: 2 Codex tries. Whole-plate review at thumbnail size failed both (it said the moustache was heavier and blacker, the frames heavier and the smile weak).
  A same-scale head comparison (review/d6/review-faces.md) ranked try 1 closest and said it was acceptable as the same man. Try 2 looked younger and wide-eyed. Try 1 is used as K-v3.png. Try 2 is kept as K-v3-try2.png.
- K2-v2: made from F-v1 + K-v3. Try 1 had crossed legs and is kept as K2-v2-try1.png. Try 2 passed (same frame, legs uncrossed, hair not bald). Try 2 is used.
- K-v3 mouths: made like K-v2's (crop, Codex 2x2, tools/fit.py --stache, moustache kept as plate pixels). All 4 passed. mouth3 is a little stretched.
- In the film review, Papa in still-f515 (shot 12) and still-f700 (shot 16) reads as the same man at phone size.

## Review pass (claude_review.py, review/d6/review-d6-raw.md)
Inputs: 9 frame sheets around the changes (Mummy's cuts, 11R, shot 12 and the blink, 12->13, swaps 14-17) and 4 half-res stills.
- Clean: no broken frames; every cut lands as intended for the words; 11R reads as a flat "seriously?" stare; mouths follow the voice; Papa matches across 12 and 16; shot 14 swap and the end hold are fine.
- Real fault, fixed: the 672-677 paper-lowering wipe on the new plates read as a static crop with a seam, with legs and hands popping.
  Now the K2-v2 newspaper (with his fingers) is masked (media/art/v3/K2-v2-paper-mask.png) and slides down over K-v3 (quartic ease-out, landing on the lap at 677). The last snap (784) does the same in reverse, half way up.
  Re-checked twice (review-fix.md, review-fix2.md): it now reads as the paper moving. There is no double newspaper or background strip. Verdict OK.
- Rejected as not real:
  - "Blink looks like a wink at 521-522": pixel check shows both eye areas closed and identical in 520-522.
  - "Hero's irises mismatched in 11R": he has gold and brown eyes by design (R-prompt / character sheet).
- Left as art notes, not fixed:
  - The hero's hand is on his head in shot 10 but down in shots 9 and 11.
  - Papa's room in 15-17 differs from 12/13 (chair throw, lamp, tumbler).
  - 676->677 the falling sheet becomes the folded lap paper in one frame. It reads as a drop.
  - The K plates' legs and throw differ slightly, hidden by the moving sheet.
