# Scenes 6+7 v5: the walk cut on the gate touch + QA-v4 fixes 1, 2, 3, 4, 6 (worker walkcut, 2026-11-18)

Brief: `ANIM-BRIEF-S6-S7-V5-WALKCUT.md` + the orchestrator's add-on (QA-v4 items 1-6, skip 5 and 7; Sourabh: #1 first).

Files: `S6S7-v5.mp4` (24 fps, 430 frames, **17.92 s**; v4 was 17.33 s, v3 19.75 s), `S6S7-v5-30fps.mp4` (538 frames),
`S5S6-join-v5.mp4` (Scene 5 v5 from its file 9.35, then v5 at 30 fps). Audio: `audio/S6-S7/S6S7-v7-E1walk.wav`
(+ .mp3, `timing-v7.json`, `stems-v7-E1walk/`), listening page `audio/S6-S7/listen-v7.html` (v7, v6, E1).
Build: `render_v5.sh` (`build_s6s7.py --v5`, audio `END_V=E1 V7=1 mix_s67.py`), strips `work/post_v5.py`.
Strips: `work/v5-strips/` (below). QA frames: `work/qa-S6S7-v5/`, `work/qa-S6S7-v5-30fps/`.

## The new clock (t'' : v3 / E1's own clock up to the cut, then v4 + 0.60 = E1 - 1.81)
| t'' | what |
|---|---|
| -0.35 to 0.35 | Scene 5 v5 dissolves into the lane (exactly as v3) |
| 0 to 1.333 | the walk exactly as v3: same start, same speed, the same drawings (walk-00 .. walk-13 on their chart frames) |
| 1.333 | **walk-13: his right hand on the SHUT gate** (the latch clicks under it, 1.34); walk-13 holds |
| 1.40 to 1.60 | the 6-frame soft cut to S6-02 (centre 1.50 = the music splice) |
| 1.50 to 2.19 | S6-02 the feet, 0.69 s as v4 |
| 2.19 on | v4 exactly, 0.60 s later: hall line 2.59, his turn 6.57, kitchen 7.39, P4 > P5 11.65, final chord 15.01, end 17.59 |
No drawing after walk-13: no gate opening, no stepping through.

## Brief items
- **Walk**: v4's clock warp (W = 1.10, the walk entering at its 0.75) removed; the walk is v3's frame for frame.
- **Touch drawing (QA #3)**: walk-13 picked at full size (`work/v5-strips/walk-touch-arm.jpg`): the arm and hand are fully
  in FRONT of the bars, no bar across the sleeve or the hand. walk-12 has a bar through the fingers, walk-14 a bar line at
  the wrist; walk-15 on the gate starts to open. Strip of the last 8 drawings + the cut: `work/v5-strips/walk-last8-and-cut.jpg`.
- **Audio v7**: built on E1's own stems (the v6 path, re-parametrised: D = 1.81, W = 0, cut 1.50). Walk sounds on E1's
  clock: the two flip-flop taps (0.55, 1.05) as E1, **the latch on the touch (1.34)**, no hinge, no puddle step (he has
  stopped at the gate). ONE music splice on the S6-01 > S6-02 cut: source 154.32 > 170.53 (jump 16.21 s = E1's 14.40 +
  1.81), 0.40 s equal power, no fade. The out-point sits inside the same quiet dip E1's own walk edit used (154.40); the
  in-point is v6's, so everything after the cut is v6/v4. Chroma 0.89 (v6's splice 0.68, E1's edit 0.60 on the same
  measure). The in-side's next beat lands 0.044 s after where the out-side's would (the piece's own rubato is 0.53 to 0.70
  s per beat). A whole-bar jump was not possible: the walk is fixed to the touch and the feet to 0.69 s, which fixes the
  removed length at 1.81 s (3 beats). The -3 dB ride after it as v6 (back to 0 by 2.35). Level across the splice: -38.6,
  -36.9, -35.6, -34.0 dB in 0.1 s steps (rising out of the dip, no jump).
- **Null tests**: from the hall line (2.59) to the end against E1 shifted 1.81 s: **-131 dB** (identical); the head
  -0.35 to 1.20 against E1: -149 dB (the S5 handover untouched); after the cut against v6 shifted 0.60: identical except
  the removed bare step (#4). The approved E1 and v6 files are unchanged (md5).

## QA-v4 fixes
| # | fix | proof |
|---|---|---|
| 1 | The turn plate is **redrawn from b's own framing** (Codex, refs S6-04b-v4 + the old c for the pose; `faces/smile5/`, try 2 of 2): the same hallway, camera and scale, his head in b's place at b's size (eyes within ~10 px), only the turn pose (body toward picture right, arms swinging) and the **warm open smile** like b. The old c could not be re-cropped to match: his head sat at 79% of the plate width (b: 44%) and the room was 5% smaller, so lining up the room needed ~190 px of picture left of c's edge. New lids drawn from the new face. b > c is now a hard swap **inside one blink**: b open, b half, b closed, c closed, c half, c open (24 fps frames 164-168: b half, b closed, c closed, c half, c open; the swap at 166, t'' 6.57). Frame change at the swap 20 (body only, the room still), was 40 in v4 | `work/v5-strips/turn-10frames.jpg` (10 frames, 24 fps), `turn-10frames-face.jpg`, full size `work/v5-strips/turn-fullsize/` |
| 2 | P4 > P5 lean: the 4-frame dissolve is gone; a **hard cut on her last laugh burst** (v3 frame 323 = t'' 11.65), opening on P5's open laugh; the cloth rustle (11.54) and bangle (11.69) sit on it | `work/v5-strips/lean-hardcut.jpg` |
| 3 | see "Touch drawing" above: walk-13, clean | `walk-touch-arm.jpg` |
| 4 | The "bare step in" sound (was 1.74, over the still foot) is taken out (exactly: its window now -92 to -143 dB). The one step heard is the bare hall step already on the S6-03 cut (2.24); moving the bare step there too would have put two steps 0.05 s apart (a flam), so it is merged into that one | `timing-v7.json` beats |
| 6 | Her P4 laugh pulses: the mouth is the open laugh on her bursts and **half** only in the two troughs between them (v3 frames 309-310, 313-314) and in the quiet tail before the cut (317-322): open > half > open > half > open > half, then the cut to her open laugh on P5. (v4's chart flickered wide/half every 2-4 frames, which read as held.) His P4 mouths unchanged | `work/charts-v5.json` (mumP4), QA strip `work/qa-S6S7-v5/laugh-mumP4.jpg` |
Skipped as asked: #5 (the rain streak on his hair) and #7 (the quiet house hold).

## Scripted QA
| check | 24 fps | 30 fps |
|---|---|---|
| frames / duration | 430 / 17.92 s | 538 / 17.93 s |
| black / flash / dropout | none / 0 / 0 | none / 0 / 0 |
| loudness | -15.4 LUFS, TP -1.8 dBTP (AAC 256k) | the same |
| silence > 1 s under -45 dB | none | none |
| freezedetect | 15.53 to 17.32 (t''): the designed still hold on the house (drips, rings, shimmer move; frame step median 0.16), as v4 | the same |
| S5S6-join-v5 | -15.1 LUFS, TP -1.8 dBTP | |

## Open / for the orchestrator
- **#1 is a new drawing** (the turn plate), not a features-only edit: the only way to match b's framing and scale. It
  needs Sourabh's eye on the image (his rule: he approves images). Runner-up: `faces/smile5/raw/S6-04c-v5-t1.png`. The
  features-only warm-smile edits of the OLD c (kept in case he prefers the old pose): `faces/smile5/raw/him64c-smile-t1/t2.png`.
- Scene 5 as in v4: the head carries Scene 5 v5. If S5 v6 is approved, re-run the mix (`END_V=E1 V7=1`) and `render_v5.sh`.
- The full film was not re-joined. Nothing committed.
