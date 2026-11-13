# Check G2 (night door): S1-01, 02, 17, 18a, 18b, 19, 20, 21

Independent checker, read-only, 2026-11-13. Frames are 0-based, pixel positions are in the 1920x1080 render.

**Result: 5 cuts FAIL (S1-01, S1-02, S1-17, S1-18a, S1-19), 3 cuts PASS (S1-18b, S1-20, S1-21). 9 failed items.**

Lengths against the plan: 72, 84, 108, 48, 77, 36, 72 frames are right. S1-18b is 39 frames (1.6 s is 38.4): one
frame long, trim in assembly. All 1920x1080, 24 fps. No repeated neighbours. Swap frames are where the notes say.

## Failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| 1 | S1-17 | 7 | From f74 to the last frame her head is clipped by straight edges in almost every drawing: back of the head cut by a vertical line (f74), a square notch at the shoulder (f80), the right half of the head missing (f85, 87, 90, 93), a flat-cut top (f95), square notches in the hair (f98 to f107). The standing figure runs past the edge of its cel | Enlarge the cel canvas (or the crop it is drawn on) so the standing head is inside it, re-matte F18 to F32, re-render. Check every frame from f72 |
| 2 | S1-17 | 3 | f83 and f84: a plate rim shows on BOTH sides of her body as she turns her back (one at each hip). One plate only | Redraw F22/F23 with the plate hidden in front of her, or seen at one side only |
| 3 | S1-17 | 2 | She stops in front of the door's left jamb, on the bare floor past her mat, not in the opening. Ledger: "then in doorway". S1-18a opens with her standing inside the doorway | Carry the last 2 or 3 drawings one body width right so the last frame has her in the opening |
| 4 | S1-18a | 3 | Her plate is held out to picture LEFT. S1-17 ends, also back to camera from the lane side, with the plate at picture RIGHT. The plate changes side on the cut. S1-18b agrees with S1-18a | Pick one side for S1-17's last drawings and S1-18a/b (changing S1-17's end is fewer drawings) |
| 5 | S1-01 | 4 | L2 to L4 (f24 to f30): the leaf reads as swinging OUTWARD over the verandah. Its free edge is about 5% taller than its hinge edge, its bottom corner sits below her feet at the sill, and it covers her while she stands on the threshold. Stage sheet: opens inward, never over the verandah. L5 (f31) reads inward | Redraw L2 to L4 with the free edge shorter than the hinge edge and its foot above the sill line, Amma in front of the leaf's free edge or clearly behind the sill |
| 6 | S1-02 | 9 | The sink is not on one registered figure. At f61 and again at f67 she jumps bigger (head about 25% wider at f67) and sideways in one swap, then one drawing slides for 17 frames | Draw the three sink poses at one scale from the base drawing, or use one drawing sliding down from f55 |
| 7 | S1-02 | 10 | During the sink (f55 to f66) the doorway behind her changes: dark navy patches between her arm and the left jamb, a smear on the wall beside the jamb at the lower left (f66), and the right jamb edge shifts at each swap | Matte the figure only; jambs, wall and room dark from the LOW-N plate |
| 8 | S1-02 | 2 | At f31 her eyes lift to picture RIGHT. In this camera the mats and his seat are at picture LEFT, and she then sinks to the left | Check against board P2; if the lift is toward the mats, redraw the eye patch looking left |
| 9 | S1-19 | 6 | At f48 (C6 to SHUT19) the whole door darkens about 15% and turns greener in one frame; the bar and ring drop a few pixels | Tone-match SHUT19 to C6 on the door planks and register it on the ring, or grade C1 to C6 toward SHUT19 |

## Counts per question (failed rows)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 2 | 2 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |

## Passed
- **S1-18b:** head locked, blink is eyes only (f22 to f25), no double edge. Looks down to picture left. Eyes dry.
- **S1-20:** crack of light goes dark over f17 to f19, chain swings as one whole layer and settles. Plate stable.
- **S1-21:** door shut, his plate and the lota on his mat, her mat bare, padlocked house and far light. One flat pull.
- **S1-01 otherwise:** hinge on the right, gap opens at the mat side, leaf out of sight when open. Amma matches the
  colour sheet, one plate in each hand, feet on the sill, steam on both plates from f33.
- **S1-17 rise (f0 to f71):** seated at the door end of her mat, her plate in her hands, his plate and lota in place.
  The 16 rise drawings hold her size and feet; no clipping before f74.
- **S1-18a otherwise:** stands inside the doorway, feet on the floor, head turns only to profile, toward the mats.
- **S1-19 otherwise:** hinge on the right, leaf reads inward, the gap closes at the mat side, she is behind the leaf,
  no plate in her hands (it is indoors), his plate and lota untouched.
- No cloth or hair flutter and no parallax in any cut. Plates stable outside the figures and doorway clips.

## Seen, not counted (outside the 10 questions, or already in the notes)
- S1-17 opens with her squatting, knees up; S1-14 and S1-16 show her cross-legged just before.
- Her size against the door: about 0.75 in S1-01, 0.93 in S1-17 and S1-19, about 0.8 in S1-18a.
- S1-17: a moth sprite crosses her hair (f72 to f80); small print boil between drawings; planted foot slides a little.
- S1-20: a small dark wedge sits beside the chain hook on f18 and f19 (the turned layer's shadow).
- DOOR-N is a wide front view, not the close door camera the stage sheet describes (approved master).

## Files opened
- Facts: `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`, `director/PRODUCTION-S1.md`, `prod/cuts/G2-NOTES.md`.
- Full size: `prod/masters/WIDE-N.png`, `prod/look/AMMA-colour-sheet.png` (earlier, G1).
- Renders: all 536 frames of the eight MP4s extracted to `/private/tmp/dt-check-g2/`. Every frame measured for its
  step to the next. Difference maps across the swaps of S1-02 and S1-18a. Crops at 1:1 or larger on every drawing of
  S1-01 (leaf), S1-02 (eyes, sink), S1-17 (all 32 drawings in strips, heads f62 to f107 at 1:1), S1-19 (all 8 states,
  door colour measured), S1-20 (crack and chain).
  Full frames viewed: S1-01 f59; S1-02 f10; S1-17 f5; S1-20 f4. Half-size overviews: S1-18a, S1-18b, S1-19, S1-21.
- **Not opened one by one:** the 67 source stills in the cut folders, and DOOR-N, LOW-N, LATCH-N, HIGH-N as separate
  files. Each was checked as it appears in the render (1080p). S1-18b and S1-21 were seen at half size only, with
  uniform frame steps and no swap spikes beyond the blink.

# Re-check (after fix round 1)

Independent checker, read-only, 2026-11-13. Items: the 9 failed rows above, all 10 questions on the re-rendered
S1-01, S1-02, S1-17, S1-18a, S1-18b, S1-19, and the plate side across S1-17, S1-18a, S1-18b.

**Result: 8 of the 9 items FIXED, 1 WITHDRAWN (my misread). 2 NEW small fails, both Q10: S1-17 and S1-18a.
S1-01, S1-02, S1-18b, S1-19 PASS. S1-20 and S1-21 are unchanged files (compared frame against frame) and still pass.**

Lengths: 72, 84, 108, 48, 38, 77 frames, all right (S1-18b is now 38). No repeated neighbours.

## The 9 items

| # | Cut | Q | Now |
|---|---|---|---|
| 1 | S1-17 | 7 | FIXED. Head whole on every drawing from f68 to f107 (all 16 at 1:1); no straight cut edges |
| 2 | S1-17 | 3 | FIXED. f83, f84: one plate, its rim at her right hip only |
| 3 | S1-17 | 2 | FIXED. Last frames have her inside the door opening, feet at the sill |
| 4 | S1-18a | 3 | FIXED. Plate at picture RIGHT in S1-17's end and through all of S1-18a. S1-18b is framed above the plate (none in frame). No side change on either cut |
| 5 | S1-01 | 4 | FIXED. The leaf is inside the room behind her in L2 to L4 (f24 to f30), free edge shorter than the hinge edge, foot above the sill, never over the verandah |
| 6 | S1-02 | 9 | FIXED. One figure at one scale through the sink (f56 to f83); the swaps at f68 and f72 change the pose, not her size or place |
| 7 | S1-02 | 10 | FIXED. Jambs, wall and room dark hold still through the sink; no navy patches, no smear |
| 8 | S1-02 | 2 | WITHDRAWN. At 4x both irises sit at the picture-left end of each eye: she looks to picture LEFT, toward the mats. My first reading was wrong; nothing to fix |
| 9 | S1-19 | 6 | FIXED. Door colour steps about 1 level at f48 (was about 13); bar and ring hold |

## New failed items

| # | Cut | Q | What I see | Fix |
|---|---|---|---|---|
| R1 | S1-17 | 10 | f103 to f107: a stray striped sliver (orange and dark blue, a piece of mat edge) lies on the floor just under her feet at the sill, about x 1560 to 1640, y 795, with a hatched dark patch between her feet. It travels with her | Clean the cel's matte under the feet for F30 to F32 (remove the carried mat pixels), keep only the soft code shadow |
| R2 | S1-18a | 10 | From f19 to the end a faint lighter patch with a straight vertical left edge sits on the floor below the sill, about x 1250, y 960 to 1060 (step about 5 levels; 2 on the first drawing). It appears with the first turn drawing | Limit the turn drawings to the doorway clip, or feather that clip's lower edge onto the plate floor |

## Counts per question (this re-check)

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## All 10 questions on the six cuts, otherwise no fails
- Q1: Amma matches the colour sheet in every cut (hair, bindi, maroon blouse, print, green bangles).
- Q2: S1-01 on the threshold; S1-02 sinks toward picture left; S1-17 seated, rises, turns, ends in the doorway;
  S1-18a in the doorway, head to profile only; S1-19 behind the leaf.
- Q3: both plates in her hands with steam (S1-01, S1-02); her plate in her hands, his plate and lota on his mat (S1-17, S1-19).
- Q4: hinge on the right, leaf inward, gap at the mat side, in S1-01 and S1-19.
- Q5, Q7, Q8: nothing forbidden; hands joined; feet on the floor or sill in every drawing.
- Q9: S1-02 and S1-18b heads locked, eyes-only patches, no double edge. Eyes dry.
- No cloth or hair flutter, no parallax.

## Seen, not counted
- S1-17: the planted foot slides on the two steps (in the notes); small print boil between drawings.
- S1-01: Amma is fully in view from f24 while the leaf is still half open behind her; room tint varies a little.
- S1-02: f56 to f67 is the base drawing sliding down with the eyes still lifted.
- Size against the door still differs by camera (in the notes).

## Files opened
- `prod/cuts/G2-NOTES.md` (Fix round 1).
- Renders: all 427 frames of the six re-rendered MP4s extracted to `/private/tmp/dt-check-g2r/`, every frame measured
  for its step to the next, and compared with the first check's frames. Crops at 1:1 or larger: S1-01 all leaf states
  (f22 to f36); S1-02 eyes f30/f31 at 4x, sink f60 to f83, difference maps; S1-17 all 32 drawings in strips, heads
  f68 to f107, feet f98 to f107 at 3x; S1-18a every drawing (head, plate, sill, floor at 2.2x), difference maps;
  S1-18b blink f21 to f24; S1-19 all 8 states, door colour measured f38 to f76.
- **Not opened:** the 12 new source stills; checked as they appear in the renders. S1-18b and S1-19 wide frames were
  seen at half size plus crops.

# Re-check 2 (after fix round 2)

Independent checker, read-only, 2026-11-13. Items: R1 and R2 from the re-check above, and all 10 questions on the
re-rendered S1-17 and S1-18a.

**Result: R1 and R2 FIXED. 0 failed items. S1-17 and S1-18a PASS. With this, all eight G2 cuts pass.**

Lengths unchanged and right: 108 and 48 frames. No repeated neighbours.

| # | Cut | Q | Now |
|---|---|---|---|
| R1 | S1-17 | 10 | FIXED. f98 to f107 at 3x: nothing under her feet but the soft shadow. No striped sliver, no hatched patch |
| R2 | S1-18a | 10 | FIXED. The floor below the sill is even on every drawing (f18 to f47 at 2.2x); the measured step is under 2 levels, the same as the plate's own texture (was about 5) |

## All 10 questions on the two cuts: no fails
- S1-17: changed from f80 on only (compared frame against frame with the last render). Head whole on every drawing,
  one plate at picture right, feet on the mat then the floor, she ends inside the door opening. His plate and lota
  in place, door open. Right person, same size through the rise and walk.
- S1-18a: stands inside the doorway, feet whole on the sill, plate at picture right, head turns to profile only.
  Wall, post and mat corner are the plate at every swap.
- No cloth or hair flutter, no parallax.

## Seen, not counted
- S1-17 ends on one drawing held for 5 frames with her back foot still lifted (mid-step), then cuts to S1-18a where
  she stands with both feet down.
- S1-17: the planted foot still slides on the two steps; small print boil between drawings.

## Files opened
- `prod/cuts/G2-NOTES.md` (Fix round 2).
- Renders: all 156 frames of the two MP4s extracted to `/private/tmp/dt-check-g2r2/`, every frame measured for its
  step to the next and compared with the previous render. Crops: S1-17 feet f98 to f107 at 3x; S1-18a sill and floor
  on all six drawings at 2.2x, floor step measured. Overview strips of both cuts at about half size (12 and 6 frames).
- **Not re-viewed at 1:1:** S1-17 heads f80 to f107 (seen whole at half size this round; they were checked at 1:1
  last round and the matte change was under the feet). S1-17 f0 to f79 is identical to the last render.
