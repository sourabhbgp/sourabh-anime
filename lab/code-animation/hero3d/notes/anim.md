# Animation (Phase 2, first motion test: above the shoulders)

13.5 s clip, one loop: alive (0 to 2.2 s), look right, back, look left, back, nod, tilt (2.2 to 6.3 s), talking (6.3 to
9.75 s), big laugh into a warm closed smile (9.9 to 13.2 s). No voice.

## Files
- `src/anim/clip.js`: the performance. All timing, moves, blinks, saccades, speech, laugh. `poseAt(t, frame)` is pure.
- `src/anim/rig.js`: joins the parts, applies a pose, skins the neck, the two view cheats (nose, key light).
- `src/anim/hairBake.js`: runs the springs once at load, stores each clump's rotation per frame.
- `src/anim/player.js`: `window.__seek(t)`, live loop, scrubber, play/pause, laugh button, on twos link.
- `tools/render.mjs`: `__seek` frame by frame, PNG, ffmpeg. `FRAMES=60,72 node tools/render.mjs smooth` renders only those.
- `tools/strip.py`, `tools/anim-strips.py`: contact strips, joint crops, phone size, frame-difference numbers.
- `tools/anim-check.mjs`: same t gives the same pixels in random order (smooth and twos), live page controls work.

Live: `http://127.0.0.1:5181/?view=anim`, on twos `&twos=1`. Debug: `&nosway=1` holds the hair at rest.

## Rig
`spine > chest > neckRoot (at neckBase) > head (at neckTop) > headLocal > hair`. Only in the anim view; other views stay as
built. Head is not under the `neck` group: that group's frame is flipped about 180 degrees by `aim()`.
- Shoulders: all on `spine` (the tee is one rigid mesh, and collar, arms hang off `chest`, so `chest` itself never rotates
  against the tee). Yaw about 21% of the head, 2 frames late and smoothed over 5.
- Neck: the mesh, its lines and the throat mark are baked to chest space and skinned on the CPU each frame. Weight 0 below
  y 1.402 (stays with the collar), 1 above y 1.46 (turns with the head). Pitch and roll are split 40% at the neck base, 60%
  at the skull so the head arcs. No gap, no flare through the collar at any frame checked.
- Breathing: spine rises 4 mm, leans back 0.5 degrees, scales about 1%; `neckRoot` undoes the scale so the head keeps its size.
- Call order in a frame: pose, hair table, `updateMatrixWorld`, `setHeadMatrix`, `updateForCamera`, nose and light cheats,
  `updateToon`, render. `updateForCamera` must run before render: the skull's ink shell draws before the skull's
  `onBeforeRender`, and `visible` is read when the render list is built. Getting this wrong made frames depend on
  the frame before (found by `anim-check.mjs`).

## Motion rules used
- Eyes lead the head by 3 frames. The eye holds a world target, the iris shows target minus head yaw, so it settles by itself.
- Blink: 2 closing, 2 closed, 3 opening frames. Double blink at frames 41 and 49. Blinks ride the turns at 55 and 99.
- Moves overshoot about 5% and settle; the head dips through a turn.
- Mouth: all cell changes on even frames, so `?twos=1` keeps every one. Speech is a made-up Hinglish rhythm, swap it for
  real timing when there is a voice.
- Twos: every character pose holds 2 frames. Camera never moves in either mode.
- Hair: spring stiffness and drag are derived from a target frequency (2.2 to 2.6 Hz) and damping ratio per clump family, at 96
  steps per second, two loops (the first only settles). Swing limits: fringe 7, side 12, back and crown 10 degrees. A tip may
  slide along the head but not sink toward it. The table loops, so the seam has no hair jump.

## Laugh (frames)
238 head dips, lids narrow. 244 head tips back (net 18 degrees, plus 5 yaw, 3.5 roll). 246 eyes become arcs. Ha pulses at 248,
252, 258, 262, 268 (about 5 per second, strength 1 to 0.34): spine jumps 7.5 mm, chin dips 3.2 degrees, mouth `laugh` then
`laughMid`. 270 head comes down. 284 eyes open, mouth `relaxed` (the warm smile), back to neutral at 318.
- `mouth.js`: new cells `laugh`, `laughMid`. `eyes.js`: `set({ arc: 1 })` draws the ^ ^ crescent over the eye, in `drawLid`.

## View cheats added (all in rig.js, none in the static views)
- Nose: nose.js has a 3/4 drawing for one side only, the static views never looked the other way. A mirrored copy of the strip
  covers the head-right turn; the crossfade is finished by 19 degrees because the clip holds inside nose.js's slower one.
- Key light: 37 degrees to picture right. Turned toward it the near cheek went into a hard stripe, so the light eases toward
  the camera on that turn only. The tee's shading drifts slightly with it.
- Skull cel threshold drops on that turn and when the head tips back: the jaw floor was never meant to be seen and blotched.

## Weak points
1. Hair at 3/4: side clumps read as long stacked fins and one long spike sticks out. It is the rest geometry (same with `nosway`).
2. The nose at 3/4 has a small stray ink tick beside it at 2x, gone at phone size.
3. Look left is 23 degrees, not 26+: further and the fringe crosses the gold iris. On the way back from look right a strand
   still crosses the gold iris for about 6 frames (84 to 90).
4. Neck cast shadow is painted to the head: its soft edge slides on the neck during turns, reads as a shape at 2x.
5. The smile corner asymmetry from the master is kept; with head tilt it is the frame most at risk of looking smug.
6. `relaxed` to `neutral` at frame 318 is a small mouth swap.
7. One joint per hair clump: clumps swing as rigid blades.
8. Frames 243 to 245: narrowed lids with the first grin read a little smug for 2 or 3 frames, before the arcs land.

## Changes outside src/anim
- `src/main.js`: anim view, wiring. `src/toon.js`: the temple fill now fades by about 12 degrees of yaw (it showed as a block by
  the ear on turns); front and 3/4 views unchanged. `src/parts/hair.js`: finer cap mesh, anim view only (forehead stairs).
- `src/parts/head/mouth.js`: `laugh`, `laughMid`. `src/parts/head/eyes.js`: `arc` state.
