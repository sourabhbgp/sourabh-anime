# Animation pass (Sourabh, 2026-11-14: "add keyframes, animation, motion wherever needed, GIF approach, smoother")

Do Thaliyan wave 2 methods (`video/ref/LEARNINGS-wave2.md`): pick the method by the shot's focus.
- **GIF approach, headless** (body actions): a 4x4 sprite-sheet motion guide from `scripts/codex_image.py` (fresh
  session, our keyframe as the only image ref), pick one clean cycle (8 to 12 drawings), then per drawing an in-place
  edit of OUR plate through ONE fixed feathered mask; play at the guide's timing on twos. Never cutout, never warps.
- **KEY**: start and end keys (+ a middle key for a big move), all in-betweens in ONE image, aligned on a part that
  must not move, pasted on the fixed plate, eased.
- **FACE**: head locked, eyes/brows/mouth pasted registered; blinks (4 f: half, shut, shut, half) every 3 to 5 s on
  every held face; expression changes over 10 to 12 f through one drawn in-between; lip flap on every talking face.
- **CAM**: every shot moves (push, pull, drift, pan), eased, visible on a phone; a 1 % breath on held figures.
- Kit overlays: steam, dust in sun, phone and monitor glow, curtain sway only with an open window (no flutter without
  wind), the ceiling fan's blades turning (a drawn rotation of the fan layer only).
- Walks: full L, R, L, R cycle, or one cut per footstep; never a gliding figure.

## Where (cut: method, drawings)

| Cut | Action | Method |
|---|---|---|
| H1 | stirring the pot | KEY: 3 stir states on the hand and ladle, loop on twos |
| H3b to H4 | the spoon falling and landing | KEY (exists), add 2 in-betweens to the hand opening |
| S1-02 | her door opening | KEY: 5 leaf states on twos |
| S1-03 | the twirl | GIF (8 to 10 drawings), the pallu following through |
| S1-04, S1-07 | his thumbs on the phone | KEY: 2 thumb states, irregular rhythm |
| S1-06 | she lifts the purse and turns to him | GIF (6 to 8 drawings) |
| S2-01 / S2-04 | the front door closing | KEY: 4 leaf states |
| S2-07 | the auto passing | sprite with motion streak + her arm lowering (KEY 2) |
| S2-08 | her walking toward us | GIF walk cycle L, R, L, R (8 drawings) with the drift |
| S2-09 | climbing the steps | GIF (6 to 8 drawings) |
| S2-05 | hand to the bell, the bell swinging | KEY (exists) + bell swing 4 states, eased decay |
| S2-10 | tired breath, fixing her hair, the smile | GIF for the hand to hair and pallu to forehead (8 drawings) + FACE for the smile |
| S3-01 | the front door opening, her stepping in | KEY door 5 states + her 2 steps |
| S3-04 | the box set down | KEY: 3 states with a small settle |
| S4-03 | her thumb pressing the side button, screen off | KEY 2 + the screen light dying over 6 f |
| S4-05 | the light turning | the two light states crossfaded + the sliding window-bar shadows |
| S5-01, S5-12 | stirring at the stove | KEY loop as H1 |
| S5-11 | his hand stops, then moves on | KEY 3 |
| S5-13 / S7-11 | the cover coming down / lifted | KEY 4 states each (mirror) |
| S5-14 | the plate set down, her hands withdrawing | KEY 4 |
| S6-01 | the light switch, then the dark | KEY finger 2 + light state |
| S6-05 | her thumb settling on his face | KEY 3, slow |
| S7-03 | his hand tapping the phone | KEY 2 |
| S7-05 | headphones slid off to the neck | GIF (8 drawings) |
| S7-13 | hands rising to his head | GIF (8 drawings) |
| S8-03 | a blink, a swallow | FACE |
| every held face | blinks, breath | FACE + CAM |

Smoothness rules: pose changes on one plate crossfade 8 to 12 f under the move; two different face drawings never
dissolve (hard cut); in-betweens on twos for bodies, ones for fast hands; every move eases out over at least 0.5 s.
