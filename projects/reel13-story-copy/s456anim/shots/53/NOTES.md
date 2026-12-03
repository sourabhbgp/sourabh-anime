# 53 the tawa: chimta in, pinch, lift, the flip, golden landing, chimta out (26.47-30.5), Agent D
Built by `work-d/tools/s53.py` (patches + timeline), cut-out `work-d/tools/h6.py`; preview `work-d/prev-53.mp4`
(`work-d/tools/prev.py 53`, the build's Scene 5 grade applied). Every drawing = S5-03a/03b/03c (registered to each
other, max diff 0 outside the food and hand) edited in place; outside the mattes each drawing equals its plate
(asserted against 03a plus the 03b/03c plate differences, max diff 1). Holds 2 frames or more. No words in this shot.

## What moves (scene clock, every entry has a "beat" label)
| from | drawing | beat |
|---|---|---|
| 26.467 | 03a | tawa, hold (flame flicker only) |
| 27.433-27.633 | H over 03a, 4 steps on twos, dx -330/-180/-90/-45, motion blur | the chimta slides in from the left |
| 27.700 | H over 03a, dx -32 | tips short of the paratha edge (searching, held 0.4 s) |
| 28.100 | H over 03a, dx -14 | tips reach the edge |
| 28.400 | H over 03a, dx 0 | pinch |
| 28.867 | c4 (Codex, on 03a) | the near edge lifts, bends up |
| 29.033 | c4b (Codex, on 03b) | lifting, the paratha slanting up, its lower edge on the tawa |
| 29.200 | 03b (plate) | held up mid-flip |
| 29.467 | c5 (Codex, on 03b) | past vertical, motion blurred, golden side coming up |
| 29.667 | c6 (Codex, on 03c, only x < 430 changed) | lands golden, the chimta still on its edge |
| 29.800-30.000 | H over 03c, lifted 10 px then sliding out left (dx -6/-50/-150/-320, blur) | the chimta lifts away |
| 30.067 | 03c (plate) | golden, clean, to the cut |

- **H** = c6's hand + chimta cut out by its difference from 03c (`h6.png`; the paratha's golden pixels at the tips
  excluded, the dark lower tong arm kept), moved WHOLE (no warp) over 03a for the approach and pinch and over 03c for
  the lift-away. One hand drawing for all of them, so no hand boil. Codex c1/c2/c3 (open tongs approaching) timed out
  under the throttle and were dropped for this.
- Hands checked at full size: her right hand from the back, thumb on top, five fingers, the red and green glass
  bangles, the burn marks up the forearm (c4, c4b, c5, c6 all match 03b's hand).
- The paratha: 03a pale, c4 bent up (same size), c4b/03b/c5 in the air, c6/03c golden: c6's golden paratha is 03c's
  own pixels (c6 changed only left of x 430), so c6 to 03c is only the chimta leaving.
- Flame under the tawa: plate + f2 + f3 cycled in an irregular order every 3-4 frames through the whole shot, on all
  three plates (the flame region is identical in 03a/03b/03c).

## Re-timing
The flip is on the reference (lands 29.65, ref 125.72); move all entries from 27.433 together if the sfx moves.

## Weak
- The tips are closed already while approaching (the cut-out is the pinching hand); at phone size it reads as the
  chimta coming in to the edge, the open-close is not drawn.
- c5 (past vertical) is a little brighter/warmer than 03b in its blur trail (6 frames, dark grade hides most).
- The arm in c5 shows a little more forearm than 03b (the hand follows the paratha right): reads as following.

## Checks done
Frame dump of the graded preview (the build's Scene 5 grade): frame-to-frame changes only at the flame, the hand/chimta and the paratha; every drawing held 2 frames or more (asserted); phone size (360 wide) reads the pinch, lift, flip and landing. Not checked with `build.py --still` (it upscales every shot's drawings: a heavy job on the shared 16 GB Mac); `work-d/tools/prev.py` applies the same grade function.
