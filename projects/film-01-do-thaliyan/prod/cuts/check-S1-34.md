# Check S1-34 (walk pilot, round 1). 2026-11-13. Read-only checker

Item: `render/cuts/S1-34.mp4` (1920x1080, 24 fps, 72 f = 3.0 s, card 72 f: length right). Round 0 `S1-34-r0.mp4` for comparison.
How it was checked: all 72 frames dumped; every one of the 20 drawings opened at 1:1; feet, head, wheels, leg edges at 2.2x to 4.4x;
body tracked on every frame by the red gamchha. I cannot play video: the motion verdict is from the frames and the measured track, not from a played viewing.

**FAILED: 2**

## Failed items (cut, Q, what I see, fix)
- S1-34, FOCUS + Q2, f34 to f71: the "look to the verandah" reads as his head DROPPING. The new head tips forward about 10 degrees, chin onto the collar, lids almost shut, eyes on the ground just ahead of his front wheel. He was already facing picture left, so nothing says "he sees something": it reads as a tired nod or eyes closing. The step is far ahead of him at lane level, so a look at it is level or a little UP from "eyes on the road", not further down. Fix: one new head patch on the same locked head place: chin level (or lifted a little from the f33 head), eyes OPEN and aimed far to picture left, brows a little raised. Hard swap at f34 stays (the swap itself is clean, see Q9).
- S1-34, Q1, all frames (clearest f6, f19, f34, f48, f63 when the legs clear it): the bicycle has NO crank, pedal or chain. The bottom bracket is a bare bolt with the stays meeting at it. The approved sheet's bicycle has a crank arm with a pedal and a chainwheel. S1-35 (lane level, feet and wheel) takes its feet from these drawings, so it will show there too. Fix: one single-region edit on the ONE body and bicycle drawing: near-side crank and pedal at the bottom bracket (still: pedals do not turn when a bicycle is pushed), then re-run the leg paste so the legs pass in front of it.

## FOCUS (the walk), part by part
| Part | Verdict | Measured / seen |
|---|---|---|
| Body calm, no vibration | pass | gamchha centroid y 465.3 to 468.4 over all 72 f (noise, no bob). Inside a held drawing x moves under 1 px (3 single-frame blips of 2 to 5 px at f11, f12, f27 are my colour tracker catching sky pixels, not the figure). |
| Head steady | pass | one drawing, moves only with the body; one swap at f34 |
| Even advance | pass | per drawing, px at 1920: 44, 46, 51, 52, 53, 56, 48, 58, 47, 50, 54, 52, 56, 59, 52, 55, 51, 51, 58. Round 0 was two big jumps per step. No drawing stands still, none leaps. |
| Feet never skate | pass | planted foot on one spot against the lane stones through f13/16/19/23 and f26/30/34/37 (2.2x crops), heel lifts in place at the next contact (f26, f40). Toe outline changes about 2 to 3 px between drawings, not seen at 1:1. |
| Leg order | pass | far leg passes BEHIND the planted shin (f6, f34, f63), near leg passes IN FRONT (f19, f48). Two legs, each joined under the dhoti, on all 20 drawings. |
| Pace, tired man of 50 | pass | contacts f0, 13, 26, 40, 55 = steps of 13, 13, 14, 15, 17 f (about 100 steps a minute slowing to 85). Mean speed 14.5 px/f before f34, 13.1 after: slows, never stops. |
| Arms | pass, with a note | BOTH hands are on the handlebar (near hand on the near grip, far forearm reaching the far grip by the bell; NOTES says the far arm is hidden, it is not). With two hands on a rigid bar there is no arm swing to expect, so "arms opposite to legs" does not apply. Locked arms are acceptable here: the bicycle gives the reason. |
| Wheels turn with the ground | pass, weak | the spoke pattern is different on every drawing (f44, 48, 51, 55 front and rear compared), never frozen while he moves. But the spokes are hair-thin and even, so the turn is hard to SEE at viewing size: the wheels read as nearly empty rims. |
| Head turn at 1.4 s | **FAIL** | see above. Timing is right (f34 = 1.42 s, on a drawing change). |

Notes on the focus, not fails (creator's call):
- Stiffness: if it reads stiff when played, the cause will not be the arms. It is that kurta, gamchha, cans, both arms and the bicycle are one rigid block with 0 px of up-down, moving 44 to 59 px every 3 or 4 frames. The legs alone carry the walk. That is what the walk-physics rule asks for, so I do not fail it.
- Rhythm: the holds mix 3 and 4 frames with about the same jump each time, so the speed per frame swings 11.6 to 19.2 px (ratio 1.65). If a small judder shows in playback, make every hold the same length inside a step, or scale the jump to the hold.
- Lift: the near foot at passing (f19, f48) is about 68 px off the ground (mid-shin), the far foot (f34, f63) about 45 px. A tired man would lift both less; the near side looks a little like a deliberate step.
- Wheel readability: a valve, or 2 or 3 slightly heavier spokes on the spoke disc, would make the turn visible. At f19 a wedge about 25 px wide beside the calf has no spokes (leg mask edge); not seen at 1:1 speed.
- Direction: the bicycle is drawn about three quarter toward the camera but travels almost flat across the picture (feet y 845 to 880, size +13%). Known card deviation (NOTES "Still open"); watch in playback for a sideways-slide feel.

## The 10 questions
| Q | Result | |
|---|---|---|
| 1 | **FAIL** | man matches the sheet (face, grey-black hair, moustache, grey-blue kurta rolled sleeves, cream dhoti to the knee, bare shins, dark chappals, gamchha red and white check on the near shoulder). Bicycle misses crank, pedal, chain. |
| 2 | **FAIL** (head turn) | place and direction right: enters picture right, walks left, camera side of the bicycle, front wheel leading at picture left, clear of the legs. |
| 3 | pass | one small can on the handlebar, one large roped can on the carrier, bell on the bar. No second can. |
| 4 | n/a | no door in picture |
| 5 | pass | step corner bottom left empty: no mat, plate, lota, Amma. No flutter of gamchha, kurta or dhoti. No stop, wave or smile. Mist, one far bird, faint foot dust present. |
| 6 | pass | plate = `prod/masters/ARRIVE.png` (step, wall edge, palm, sun, field line all in place); slow centred creep only. |
| 7 | pass | both hands closed on the bar and joined to sleeves; legs joined under the dhoti on every drawing; head in profile-three-quarter on a body facing the same way. |
| 8 | pass | soles on the lane, soft contact shadow under each planted foot, tyres on the ground, nobody sunk. Far field line crosses him at the chest on f0 and f71. |
| 9 | pass | f33 to f34: one head replaced by one head on the same place (hair top y 315 to 312, chin 419 to 420), no ghost, no double edge, neck joined. No ghost at any of the 19 leg swaps. |
| 10 | pass | step-corner region changes by a constant 1.5 to 1.7 levels per frame over the whole cut (the creep only): no shimmer, jump or seam. No key-green pixels in the lane band round the legs (count 0 to 12 per frame). A 1 px olive edge line on some round 1 legs (f44, f48) is visible only at 4x. |

Counts: Q1 1, Q2 1 (the focus head turn), Q3 to Q10 0. Total 2.
Gate `cutcheck.txt`: only the matte-holes row fails; I agree it is wrong for this cut (the "holes" are the gaps between the bicycle tubes; 1:1 crops show clean edges).
Round 0 against round 1: round 0's two-jumps-per-step advance is gone; that fix holds.

## Files opened
`BRIEF-check-wave.md`, `prod/cuts/S1-34/NOTES.md`, `prod/cards/S1-34.md`, `prod/cuts/S1-34/cutcheck.txt`, `board/STAGE-SHEET.md` (top 40 lines),
`board/LEDGER-S1.md` (row S1-34), `prod/look/MILKMAN-colour-sheet.png`, `prod/masters/ARRIVE.png`, `render/cuts/S1-34.mp4` (72 frames),
`render/cuts/S1-34-r0.mp4` (72 frames, tracked only). Not opened: `director/PRODUCTION-S1.md`, `chk/*.jpg` (the maker's own look files).
Scratch: `/private/tmp/chk-s1-34/`.
