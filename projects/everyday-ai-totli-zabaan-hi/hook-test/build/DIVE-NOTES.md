# Dive v1: opening camera move, S1-01 to S1-03 (frames 0 to 119, 0.0 to 4.0 s), 2026-11-02

Output: `render/dive-v1.mp4` (1080x1920, 30 fps, 120 frames, audio `hook-audio-v3.wav` 0 to 4.0 s),
`render/dive-v1-strip.png` (every 6th frame), `build/dive-v1-strip-handoff.png` (f 40 to 57, every frame),
`build/dive-v1-strip-glass.png` (f 60 to 94, every 2nd), `build/dive-v1-curves.png` (scale, rate, dolly).
Build: `lab/draw-test/.venv/bin/python build/render_dive.py` (cv2, numpy), then
`.venv-parler/bin/python build/plot_dive.py` (matplotlib). Frames go to `build/dive-frames/` (313 MB, heavy media:
not for git). Sources: the -hd art (1440x2160); A1, A2, A2-empty-window, S1-03a unchanged.

## What happens

| Frames | Time | Picture |
|---|---|---|
| 0 to 44 | 0.00 to 1.47 | A1 in 3 layers, push toward the window, ease-in (log rate 0.0085 per frame on f 0, 0.031 on f 45) |
| 45 to 52 | 1.50 to 1.73 | match-dissolve A1 to A2 (7 steps of 0.143), aligned on the window frame |
| 53 to 56 | 1.77 to 1.87 | A2 (its own drawn room in the window) |
| 56 to 65 | 1.87 to 2.17 | the window glass turns to the warm empty glass (A2 to A2-empty-window, 9 steps) |
| 66 to 81 | 2.20 to 2.70 | the glass clears (15 steps of 0.067) over S1-03a; room blur 7 px to 0 from f 64 to 84 |
| about 76 to 83 | 2.53 to 2.77 | the facade leaves the frame: transom over the top, balcony rail under the bottom |
| 84 to 119 | 2.80 to 3.97 | S1-03a only, camera easing out to a stop on f 119 (ends at 1.08x of the native 9:16 crop) |

Audio fit: her second call starts at 2.3 s with the glass muffle 2.3 to 2.8 s, the same window as the glass clearing
(f 66 to 84); the stop lands on f 119, under the catch at 3.95 s.

## Decisions (and why)

1. **Window match, not house match.** A1 and A2 draw the house differently (A1 from above, window a third of the
   facade; A2 frontal, window two thirds). Matched on the window's outer frame: A1 x 537 to 962, top 830; A2 x 251 to
   1272, top 695; scale 2.402. A hard cut was impossible, so a 7-frame dissolve. Doubled lamps and gate show during
   it (f 46 to 50); the window itself lines up.
2. **Two depths, one dolly (departs from "one transform").** With the room locked in one transform with the facade,
   the room is at about 2.3x when the window covers the frame: a hands close-up with Beta far over half the frame, not
   the wide S1-03a. So one camera travel `d` drives two planes: facade scale = 0.90 / (1 - d), room scale =
   K / (Zr - d), both about the same axis point (A2 x 720, y 1085; S1-03a centre). `d` is a C1 Hermite curve from
   f 45 (d = 0, d' = 0.031, matching S1-01's log rate) to f 119 (d = 1, d' = 0). Zr = 5.47 is the smallest depth for
   which the room covers the visible window opening on every frame it is drawn (checked in code, 6 px margin). The
   glass (amber, A2 drawn room) sits on the facade plane, in the facade's transform. Nothing slides inside the window
   except true parallax.
3. **Room end scale 0.96 (native crop is 0.889).** The room must already fill the frame when the window's lower edge
   leaves it, and cannot exceed about native at the end. Measured on f 119: Beta from hair top (y 365) to where his
   jeans go behind the blanket (y 1420) = 1055 px = 55 % of the frame height; at native (0.889) that is 51 %. His call:
   keep 0.96 (a small settle after the glass) or 0.889 (Beta at native, room frozen after the glass). That leaves the room very little growth after the glass: 0.907 at f 84 to 0.96 at f 119.
4. **S1-01 layers.** Far = sky and skyline (colour mask connected to the top edge), mid = everything else, near = our
   house, roof tank and heater, palm, compound and everything below y 1520 (hand polygon, feather 4 px). Log-scale
   rates 0.3 / 0.6 / 1.0, look-at drift scaled the same way. The push centre is inside the near layer, so the near
   layer only grows over the others: no hidden area is ever revealed, so no inpainting was needed. The house rises
   against the sky and skyline, which is the descend cue; the frame itself moves up the image toward the window (the
   board arrow), it does not travel down.
5. **Checks.** Frame-difference QA over all 119 pairs: no one-frame spikes (no interpolation pops); the motion
   energy falls from about 15 to 5 over f 79 to 84 as the facade leaves (the speed drop below), then decays smoothly to
   0.07 at f 118. Sky mask fills lit windows of distant buildings so they ride with the far layer (no crawl, checked at
   f 0 and f 12). The facade layer is skipped from f 89 (camera through the glass).
6. **Gap check.** Every frame is composited over magenta with alpha tracked: 0 uncovered pixels on all 120 frames.
   No stretched padding, no outpainting.

## Doubts for review

- **Perceived speed drop at the glass.** The facade's rate climbs to 0.06 per frame as it flies past (physical), then
  the room moves at about 0.003 per frame easing to 0. The camera curve is smooth, but the eye may read "fast, then
  nearly still" at about f 80 rather than a 0.5 s deceleration. More room motion needs either a bigger end push (Beta
  over 60 % of the frame) or room art wider than S1-03a.
- **The dissolve ghost** (f 46 to 50): two houses drawn differently. A shorter dissolve is not allowed by the 0.15
  opacity cap; a redrawn A2 matching A1's angle would remove it.
- **Room scale cheat**: inside the window at f 66 to 76 the room is much bigger than A2's drawn interior; the warm
  glass (f 56 to 66) hides the swap.
- **End frame**: at 0.96 Mummy's hair touches the left edge; her face is fully in.
- KEYS-PLAN stops the camera 15 frames into S1-03; this follows the brief and the v3 cues (stop by 4.0 s, f 119).
  The catch drawings (c1 to c6, S1-03) must be placed with the f 119 transform: room scale 0.96 about S1-03a centre
  (720, 1080), i.e. crop x 157.5 to 1282.5, y 80 to 2080 of the hd image, scaled to 1080x1920.
- The catch chart (KEYS-PLAN, S1-03) plays during f 84 to 119 while the camera is still easing: the drawings that
  replace S1-03a there must use each frame's room transform from `build/dive-curves.json` (`room_s`, `room_px`,
  `room_py`), not only the f 119 one.
