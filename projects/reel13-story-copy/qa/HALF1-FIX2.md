# First half fix round 2 (worker, 2026-12-02)

Renders: Scene 2 `s2anim/out/s2-step2-v5.mp4` (26.5 s), Scene 3 `s3anim/out/s3-step2-v3.mp4` (now 25.5 s), first half
`media/half1/HALF1-v3.mp4` (now **81.0 s**, 2430 frames, audio and video both 81.000 s; Scene 1 v6 + transition
re-rendered for v5 + Scene 2 v5 + Scene 3 v3 on the rebuilt `HALF1-mix.wav`). No new images were needed (Codex off,
nothing queued in `imgqueue/`). Sourabh's notes file `qa/HALF1-V2-SOURABH.md` did not arrive during the round.
Layout now: Scene 3 55.5-81.0; shot starts 01 55.5, 02 59.2, 03 62.25, 04 68.6, 05 72.75, 06 74.55, **07 78.0**.

## Brief items
| # | Item | Done | How, and the frame check |
|---|---|---|---|
| 1 | VISUAL #1 hand jump 74.70 (S3-06) | yes | Three in-between drawings A, B, C (`s3anim/fix2/reach06.py`): the L2 forearm and hand cut out of 06-L2 and swung out from behind her saree edge, pivot sliding up her side, angle and visible length growing from L1's to L2's, hand scaled from L1's foreshortened size to L2's (no size pop); background = 06-L1 with its low hand removed, so face, mouth and gold eye are untouched. New timing on threes: L1 74.55, A 74.65, B 74.75 (bangles 74.80), C 74.85, L2 74.95, then L3 (on "Th-") 75.04 and the old chart from there. Hip to chest now takes 0.4 s (was 1 frame), in steps of about 100 px instead of one 380 px jump. Frames 2238-2257 checked one by one: an even rising, searching hand, bangles on the wrist from A on, no leftover of the low hand. |
| 2 | VISUAL #2 the near fan slab (S2-04) | yes (fast blur, not still) | `s2anim/fix2/fan04.py` (build.py now imports it; fix 1's file kept): blade plane flattened (left blade direction (-330, 30), was (-260, 290), so no in-frame blade point goes below y 165; the housing bottom is 188), 3.3 rev/s with a full shutter (16 samples), blades 55 % opaque over the clean ceiling, blade template chosen by position. Checked: single frames show faint smears in the ceiling plane, nothing hangs under the housing; 12-frame average (frames 1200-1211) is a soft disc, no dark block. |
| 3 | VISUAL #3 hold the end of the touch | yes, +1.0 s | Scene extended (not taken from 07): shot 06 ends 22.5 (was 21.5), so his eyes are closed under her still hand 76.60-78.00 = 1.4 s, camera push and rain still moving. Shot 07 and everything in it moved +1.0 (door leaf 23.7-25.2, blink 24.7). **Sound side done here too:** music runs on under the hold (envelope holds -18 then rises gently from 21.2 to the cut), room beds (rain wall, glue) run through, sizzle back and burner rise at the new cut 22.5, door squeak at 23.7 (measured peak 79.195, was 78.195). |
| 4 | VISUAL #4 "-hi" and "-ein" read closed | yes | `s3anim/fix2/mouth04.py` (mouth zone only, asserted nothing above the mouth changes): "-hi" = the sad open 'slight' on the t088 / t092 tear states (no smile, he is not smiling yet) 69.70-69.80, M closed 69.83-69.87; "-ein" = the forced-smile 'aa' at 60 % height 72.47-72.53. Also TECH #4: "Mu-" 'o' 1.5x bigger (69.90-69.93) and "-my" open (sad 'slight', 70.07-70.23, was the thin 'ee'). Checked at phone size: all read as open. |
| 5 | TECH #6 music rests | yes | `sound/half1/build_half1.py`: each rest bridged with a held copy of the chord sounding just before it (averaged spectrum, random phase, soft pad, 3 dB under that chord), crossfaded in under the decay and out under the next chord: 67.2-68.85 and 75.15-76.35. Measured (300 Hz-4 kHz, 0.5 s): 68.0 now -39.4 dB (was -48.6), 75.5 now -36.5 (was -42.4). No music dip over 6 dB under its running level anywhere in Scene 3 (deepest in the half: 6.7 dB at 8.4, the approved Scene 1 one); music over the room beds everywhere in Scene 3 (only 0.1-0.2 dB under at 66.6-67.0, was 16 dB under at 68.0). Voices bit-identical to v2 (whole 81 s); every SFX up to 77.5 identical; beds before the hold differ by under -80 dB (rounding). Half -14.5 LUFS, true peak -1.9 dBTP, LRA 10.8; speech per scene -11.2 / -11.23 / -11.3. `check_half1.py` updated for 81 s. |
| 6 | Other minor items, no new images | see below | |

## Minor items (both v2 reports)
| Item | Done | How |
|---|---|---|
| VISUAL #10 bully slits (S2-02) | yes | Existing drawings only (`shots/02/seq.json`): open d01 at 32.13 ("te-"), open d10 at 32.63 and 33.73, round d13 at 33.10 ("koy-"). Checked frame by frame. |
| VISUAL #9 silhouette leaves right, door closes from the left | yes (exit); head dip no | `s3anim/fix2/sil07.py`: same figure and easing, now crosses right to left toward the door he pulls; Maa is revealed as he passes. Maa's head dip needs a new drawing: not done. |
| TECH #3 Maa S3-02 | yes | The "b" of "beta" is already closed in v2 (frames 1819-1820, checked), no change. "-ffin": the parted 'ee' 62.00-62.10, closed from 62.13 (was the thin 'slight' and closed at 62.10). |
| TECH #5 Maa S3-03 late opens | yes | The real open ('plate') of "Meri" and "ab theek se" 2 frames earlier (66.13, 67.53). |
| TECH #2 "Sach mein" | yes | = item 4. |
| VISUAL #8 catch light S3-05 | no (optional) | A bright line on the lower lid reads as water at phone size and would break the tears-only-in-04 standard; the reviewer accepted it as is. |
| VISUAL #5, #6, #7 (arm side, S2-06 eye and drop, Maa's lid shine) | no | Sourabh's calls (VISUAL #6 also excluded by the brief). |
| VISUAL #11 latch | no | Reviewer: leave. |
| TECH #1 +0.5 s before "Koi baat nahi" | no | Needs Sourabh's yes (voice timing locked; the brief keeps every voice time). |
| TECH #7 music under the laughs, TECH #8 loudness and the 16.5 s pre-limiter peak | no | His call / the full-reel join. |

## Whole-file checks (HALF1-v3)
- blackdetect (d 0.2, pix_th 0.10) and freezedetect (n 0.003, d 1.5): none. Flash frames: none.
- Large frame steps only at the planned cuts and dissolves (as v2) plus the new 78.0 dissolve into 07.
- v2 vs v3 picture diff over 0-77.0: changes only in S2-04 (36.17-44.27, the fan) and S3-06 from 74.6 (reach, hold);
  the mouth swaps (S2-02, S3-02, S3-03, S3-04) are below the diff threshold and were checked by eye frame by frame.

## Notes
- Scene 3 is now 25.5 s and the half 81.0 s: the second half (Scenes 4 to 6) starts at 81.0, not 80.0.
- Found, not changed: on this Mac's case-insensitive disk `s3anim/shots/02/02-AA.png` and `02-aa.png` are the same file
  (fix 1's big open overwrote the smaller 'aa'), so S3-02 has one open shape under both names. v2 QA passed it.
- New files: `s3anim/fix2/` (reach06.py, mouth04.py, sil07.py, the v2 seq/timing/build copies, render.log),
  `s2anim/fix2/fan04.py` and `seq02-v4.orig.json`.
