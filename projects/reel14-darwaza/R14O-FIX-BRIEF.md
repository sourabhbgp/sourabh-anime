# Darwaza r14o: Sourabh's 3 notes on r14n + 3 QA defects (fix + splice, one agent)

Worker agent. Never call the advisor. No em-dashes. Read `R14M-COMMON.md` (fixer rules: FFV1 clips keyed to master
frames, step-0 baseline, from-scratch redraws not patches, no ghost dissolves, no pops, lip sync charted to the voice
stem, heavy jobs under `/private/tmp/r14m-heavy.lock`) and `R14M-INTEG-BRIEF.md` (splice method). Skills: reel-qa,
reel-expression, continuity-check, hand-action.
BASE = `video/r14n/darwaza-r14n.mp4` (4019 f, 30 fps; picture lock `darwaza-r14n-pic.mp4`), report
`video/r14n/R14N-REPORT.md`, parts in `video/r14n/parts/` (n10 MANIFEST maps r14m frames; r14n = r14m - 212 from
scene 10's bell onward, check it). FIX ONLY THESE SHOTS. No length change, sound untouched except item 2 if a mouth
needs it (it should not). Every other frame and the PCM must stay bit-identical (verify as in r14n).

## Sourabh's notes (must)
1. **His crying close, about 1:48-1:52** (the n10 cut-in, eyes squeezed, tears; his screenshot shows the head too
   big, hair and head cut by the frame edges). Reframe: whole head and hair inside the frame with headroom, face
   about 40-50 % of frame width (memory face-size-benchmark), the slow push kept gentle. Same drawings, only the
   camera/crop changes; if the art has no room, extend it properly (no stretch).
2. **Her line with the raised finger, about 1:52-1:57 ("Aur aap ghanti..." and the lines around it): the lip sync is
   off again.** Re-chart every mouth frame of her talking in this shot to the voice stem (`sound/r14m/` and r14n's
   mix; find her line's stem): closed on m/b/p, mid, open on open vowels, mouth still when she is silent, changes every
   2-4 frames while she talks. Check at full size against the level, frame by frame (memory mouths-frame-by-frame).
   Look at every other talking shot of hers in scene 10 too and report any that are off (fix them the same way).
3. **Last picture, from about 2:09 to the end: his shoulders heave far too much.** Sourabh: r14m's shoulder movement
   was fine. Remove the big heave (`back17-big`): use r14m's small sob movement only (base <> small heave), at r14m's
   timing and strength. Keep the new slow pull-back, the shoes, the fade.

## QA defects (`reviews/r14n/qa-visual.md`, items 1-3 there)
4. Watch on the wrong wrist in the hand-off-the-bell insert (r14n 3508-3524): bare right wrist under the coat sleeve,
   mustard cuff, as at 2684.
5. Phone drop (2655-2683): the vertical matte line cutting the hand and phone (2656-2658), the 300 px one-frame
   jump (add one in-between), the leftover cuff patch on the sweater.
6. Scene 9 her close (1:18.60-1:23.53, 1:24.57-1:26.00): the shoe pair behind her by the door must match the door
   insert's child pair (colour, toe caps, scale about 0.27 of the door width).

## Deliver
`video/r14o/darwaza-r14o.mp4` (+ `~/Desktop/darwaza-r14o.mp4`, pic lock), `video/r14o/R14O-REPORT.md` (per item:
frames, what changed, before/after sheet path, verify numbers), before-after sheets in `video/r14o/parts/`. Any new
BODY POSE (not a crop, mouth or small in-between) needs Sourabh's yes: put it on `reviews/r14o-needs-yes.png`, write
NEEDS HIS YES in the report, finish everything else, and stop. Reply with only the report path.
