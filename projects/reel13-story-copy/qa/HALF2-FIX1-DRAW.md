# Second half fix round 1: Part DRAW (2026-12-02)

All new images by Codex (`scripts/codex_image.py`, 16 jobs in 3 small batches, no throttle, weekly use 7.0%); nothing
queued in `imgqueue/`. Every drawing = the old drawing edited in place: registered Codex edit, only the changed pixels
pasted with a feathered matte (no paste box), checked at 100% and frame by frame at plate size
(`s456anim/work-fix/tools/seqchk.py`, sheets in `s456anim/work-fix/chk/`). Originals kept in `s456anim/work-fix/orig*/`.
I did not run `build.py`: the BUILD lead's prep was upscaling the changed drawings at the time, and two upscales on the same
files would clash.

## VISUAL #1: the 61 crying close (camera push, plus brighter tears)
- **Digital push-in, no redraw.** The HD drawings (1440 wide) stay sharp: at zoom 1.45 the 1080 frame is only a 1.09x
  upscale (checked at 100%: lines and the tear crisp). **For BUILD: set `MOVE["61"] = (1.36, 1.45, 0.47, 0.57, 6)` in
  `s456anim/build.py`** (slow push 1.36 to 1.45, focus on his face). Result: his head (with hair) is about 40% of the frame
  width, eyes about 40% from the top, the hair top touches the frame top as in the reference, the piece in his fingers and the
  open dabba (lid at the left) stay at the bottom, and **the fan leaves the frame** for all 12 s (that also clears the
  "still fan" note). Test frames from build.py's own render with the patched MOVE: `work-fix/chk/p61-1.45-*.png`,
  phone size `p61-phone-final.png` (`work-fix/tools/push61.py`).
- **Tears brighter** (they read, but pale, at 270 px): `work-fix/tools/tears61.py` lifts only the tear water toward white (a
  pixel counts as water where its blue rises over the dry S6-01a skin under it, on plain skin only: no eye, no line, no red
  anywhere). Same rule for every drawing, so identical tears stay identical (no boil). 51 of the 61 drawings changed.
  At 270 px the stream on his cheek now reads as a white line.
- Lip fixes in `shots/61/seq.json` (TECH #7, #9, VISUAL #14): "Mummy": the "Mu" open held to 36.20, "my" on the small open
  shape (the "ee" slit read closed) 36.267; "itni": closed in the voice dip 40.967, open 41.067 to 41.267 on the loud part,
  closed on the "k" 41.267. All holds 2 frames or more.

## VISUAL #2 / TECH #1: 62 and 63 show the dabba open
- **62:** all five drawings (`shots/62/*`) now show the dabba OPEN (golden parathas with brown spots, one torn, aloo), its lid
  flat on the cloth to its LEFT, his hands resting either side, as in 61. Only his desk top, forearms and hands changed; his
  face and the blink drawings untouched. VISUAL #13 done too: the two classmates between the heads look down at their desks.
- **63:** new `shots/63/02b-open.png` + `shots/63/seq.json` (from 44.7; build.py reads it as it does every shot). Same changes
  in the deep wide (dabba open, lid left, hands either side, his wet eyes and small smile, the bully's sideways sulk, the
  classmates looking down). Rest of S6-02b pixel-identical. The board plate `S6-02b.png` is NOT changed (Studio).
- For BUILD (#3 dissolve / #5 softness): the pair now matches 62's content; the Codex edit of the pair is also available at
  2.6x plate resolution, `work-fix/raw/63-pair.png` (1254 px for plate box x 240-720, y 620-1100), if a sharper source
  helps the zoomed start of the dolly.

## VISUAL #5: 42 sleeves -> bare forearms
`shots/42/a0, i1, i2, b`: the long grey sleeves and frayed cuffs replaced by bare forearms from the top edge (only the end
of a short beige sleeve at the edge), hands unchanged, as in the first half's S1-01. Box, food, cloth below y 960 the plate.
**Do not re-run `work-b/tools/s42.py build`: it would rebuild the old sleeves** (re-run `work-fix/tools/f42.py` instead).

## VISUAL #6 / TECH #10: 42 lid lift middle drawing
New `shots/42/iM.png` (lid half way between i1 and i2, both hands on it, bare forearms) on Agent B's clean background.
`seq.json` on twos: a0 8.2, i1 8.433, iM 8.533, i2 8.633, b 8.767. Frame steps now 24 / 19 / 23 / 18 (even; was 16/17/12 on
5s with one 250 px jump). Still an anime lift of four drawings, not a video move.

## VISUAL #4: 43 sit-back, one more in-between
New `shots/43/43-ib0-p-o.png` (torso half risen off his arms, head lifted, still toward the thin boy, sulky; same head and
body size), the 03a box rigid in its plate place, between "press" and ib1. BUILD has since re-timed and box-locked the
shot (`seq.json` now press, ib0 12.9, ib1 13.0, ib2-lock 13.133, B3-lock 13.3); checked frame by frame: four even steps,
box never moves.

## VISUAL #8: 53 flip
- New in-betweens `53-c4a-{P,f2}` (edge half lifted, far edge on the tawa) and `53-c4c-{f2,f3}` (half way from c4b up to 03b).
- `53-c5b-{P,f3}` replaces c5: past vertical, half way down to the landing, the WHOLE disc above the tawa (not cut by the
  rim), blur trail kept. Old c5 files left in place, no longer in the seq.
- `seq.json` flip on twos: c4 28.9, c4a 28.967, c4b 29.033, c4c 29.1, 03b 29.167-29.4, c5b 29.467-29.633 (flame variants
  cycled), c6 lands 29.7 (sound 29.65 unchanged). Frame steps 4 / 13 / 9 / 15 / 17 / 20 (was two hops). Checked with the
  gamma lifted: no ghost paratha, chimta or bangle.

## VISUAL #11: the clock reads 4:40, not 10:10
Every drawing of 51 and 53 (clock face disc inside the rim only; in 51 her thumb and the arm passing the clock edge kept,
`work-fix/tools/fclock.py`). Hour hand between 4 and 5, minute hand on 8.

## Not done (not drawing, or accepted)
- VISUAL #10 (41 lid crack in-between, optional): left; the crack sits on the lid click and reads.
- VISUAL #12 / #15: accepted by the reviewer.
- TECH #8 (lips part in a silent in-breath at 40.03): the reviewer prefers a breath sound (BUILD/sound); the drawing stays.
- TECH #11 (flame lit before the knob turns): the reviewer prefers the sound fix (turn-up whoosh, no igniter tick).

## Files changed (all heavy media, not in git)
shots/42 (a0, i1, i2, b, iM new, seq.json), shots/43 (ib0 new, seq.json), shots/51 (clock, 21 files), shots/53 (clock, all
files; c4a, c4c, c5b new; seq.json), shots/61 (51 drawings tears; seq.json), shots/62 (5 drawings), shots/63 (new).
Changed drawings re-upscale on the next `build.py` run (mtime check).
