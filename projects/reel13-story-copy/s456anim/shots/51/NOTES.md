# 51 the knob, the flame up, both arms slide out (21.43-23.77), Agent D
Built by `work-d/tools/s51.py` (patches + timeline), arm matte `work-d/tools/armmask.py`, clean background
`work-d/tools/clean51.py`; preview `work-d/prev-51.mp4` (`work-d/tools/prev.py 51`, the build's Scene 5 grade).
Every drawing = S5-01a edited in place; outside the mattes identical (asserted, max diff 1). Every drawing held 2
frames or more (debounced timeline, asserted). No words in this shot.

## What moves (scene clock; every seq entry has a "beat" label)
| from | what |
|---|---|
| 21.433 | plate 01a: her left hand holds the clock, her right hand on the knob, the flame low |
| 21.800, 21.900, 22.000 | the knob turns 12, 24, 30 degrees anticlockwise under her fingers |
| 22.000 | the gas flame jumps up (Codex h1, h2, h3: tall blue tongues licking up round the pan), cycled in an irregular order every 3-4 frames to the cut |
| 22.300-23.033 | both arms slide out left as ONE rigid cut-out, 12 steps on twos, easing in (13 px to 860 px), horizontal motion blur = half the step |
| 23.100 | arms gone: the clock alone on the counter (01b's content), held to the cut |

- **Knob:** the round knob face (with its red rubber band and white indicator) is turned WHOLE about its own centre
  in its perspective ellipse (a rigid part, no warp), her fingers stay the plate's fingers over it; in r12/r24/r30 only the knob ellipse differs from 01a. The two Codex
  hand turns came back with a redrawn, rotated wrist (a hard seam at the zone edge, rejected) or timed out under the
  throttle. The knob stays at 30 degrees after the hands leave (same rotated knob under the slide and in the end state).
- **The clean background (no arms):** S5-01b's pixels under the arms, but 01b draws the stove's left edge 31 px
  further left than 01a; that strip (wall + stove edge) is moved right whole by 31 px and feathered, so the stove
  never jumps when the arms leave. Outside the grown arm matte it is 01a's own pixels. The end state is this clean
  image, not raw 01b (raw 01b would jump the stove).
- **The clock never moves** (its pixels are the plate's in every drawing). It has no second hand: no tick drawn.
- Arms checked at full size: the plate's own arms (bangles, burn marks), moved whole; the red knob band is not part
  of the arm matte (it stays on the knob).

## Weak
- Her fingers do not rotate with the knob (only the knob turns under them, 0.2 s). At phone size it reads as the
  knob turning; a Codex finger roll can replace r12/r24/r30 later (jobs 51-k1b/k2b in `work-d/jobs2.json`, not run).
- A faint dark arc is left on the wall left of the stove where the arm's rim light was (very dark after the grade).
- The plate's window shows rain (day three is dry per S456-DECISIONS): the plate's, not changed here; the same in
  52 and 53.

## Checks done
Graded frame dump: changes only at the knob (21.8-22.0), the flame (from 22.0) and the arms (22.3-23.1); the stove and clock never move; every drawing held 2 frames or more (asserted); phone size reads the flame jump and the slide. Not checked with `build.py --still` (heavy upscale on the shared Mac); `prev.py` applies the same grade.
