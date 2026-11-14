# Motion shared code (MOTION-DESIGN.md section 5, jobs 1 to 5)

Built 2026-11-14. Shared code only: no cut's `out.mp4`, no drawing and no audio was changed. Job 6 (title card) and
every per-cut motion pass (S4-05 first, per the plan's order) are NOT done; they wait for Sourabh's yes on the plan.
Run everything with `.venv-parler/bin/python` (the system python has no numpy, PIL or scipy).

## Files

| File | What |
|---|---|
| `motion.py` | the module: camera, eases, blur levels, light, grade, overlays, planes, rack, sound events |
| `handles.py` | 12 handle frames before/after a cut, from the builder that made it (`--transitions` = every XD/LUMA cut) |
| `assemble.py` | the one assembly: v5 grid, XD / LUMA / BLEACH joins, FIN (grain + vignette), the mix muxed once, a report |
| `test_motion.py` | one test per function on an existing cut's drawing: a clip and a strip of consecutive frames in `test/` |
| `test/` | test clips and strips; `test/mattes/` (rough test mattes, NOT for production); `test/handles/` (every handle frame); `test/joins/` (assembled joins) |

## How the builders use it

All three builders now `import motion as M` (A: `video/cuts/H1/build_A.py`; B: `video/cuts/_B/render_b.py`, which
`cuts_b.py` star-imports; C: `video/cuts/S6-01/build_C.py`). Nothing else in them changed: their cameras and kits
(steam, dust, glow, grey) stay until each cut gets its motion pass, so current output is unchanged. Proof: in-memory
frames hashed before and right after the edit were identical for A (10 frames), B (7) and C (6, re-hashed around my
one-line edit because another agent was editing build_C.py at the time). B and C still match at the end of the job.
A's hashes later moved because drawer A redrew H1, H3a, H3b, H4, S1-08, S2-04 and others between 18:01 and 18:12;
the only diff in `build_A.py` against my snapshot is the import line. `M.view` is bit-identical to
`build_A.camera` (tested) and has the same maths as `render_b.shoot` and `build_C.view`.

In a cut: build the plate (float RGB, plate px), apply lights, overlays and planes BEFORE the camera (so they ride
it), then `M.view(img, *M.cam_keys(f, keys, entry=..., exit=...))`. **`pool` and `scrl` write in place: pass a copy**
(the builders' `load()` returns cached plates; `img = plate.copy()` first).

## Function map (plan code -> function) and what the tests showed

| Code | Function | Test result |
|---|---|---|
| CAM2 | `ease`, `ease_fast`, `cam_keys(f, keys, entry, exit, drift, still, flow)`, `legal`, `view` | keys `(frame, zoom, cx, cy)`, each clamped to the plate; log-space zoom; bezier (0.45, 0, 0.2, 1). Two keys, eased: 0.01 %/s at the keys, then a 0.25 %/s drift ramped in over 12 f. `linear` entry/exit: constant speed, carried into the handles. Three or more keys use one monotone Hermite curve, so the camera does not stop at an interior key (pan 15.7 px/s at the interior key against 2.4 with `flow=False`). Drift and linear extrapolation stop at the cover limit (zoom 0.988). `still=True` for S3-04 and S7-09 |
| blur | `blur`, `BlurStack(img, weight, levels, fill)` | levels 0, 1.5, 3, 5, 7 px; `weight` = normalised convolution; under the other zone each zone is filled from a wide (30 px) blur of its own pixels |
| POOL | `pool(img, x, y, rx, ry, colour, amt, mode)`, `lamp_breath(t)`, `flame_level(g)` | screen / multiply / add (add = the old glow kits' maths). Computed on a 2.5-radius box; no box edge at 200 % on the H3a flame |
| SCRL | `scrl_level(cid, f, behaviour, flashes, f_die)`, `scrl(...)` | flicker on S1-07: +/- 8 % stepped on twos and a +0.6 flash on each `game hit` event (level 1.53 at f8, 1.66 at f26), decaying over 4 f. `die` on S4-03 lands on the `screen off` event (f53). Randomness and breath phase run on the FILM frame, so they continue across a cut. Placement on the face is per cut (the first test pool sat on the background; moved to his cheek) |
| BLOOM | `bloom(img, amt, thr, sigma, key)` | soft bright mask from about 200 up, blurred 26 px at 1/4 size. S1-01 has few bright pixels, so 0.14 is faint there (0.7 % of pixels lift more than 3 levels); S2-06 lifts 4.9 %. Lower `thr` (190) on warm mid-tone drawings if the dial must read. `key` caches the layer: use it only for a plate that does not change |
| ADAPT | `adapt_out(img, f, f0)`, `adapt_in(img, f, f0, keep=matte)` | out on S2-06: x1.34 brightness at f0 (0.45 stop, clipped), 1.02 by f6, 1.00 by f10 (fast ease-out). in on S6-02: room 0.35, 0.61, 0.95, 1.00 at f0, 12, 24, 36, the window matte held at 1.0. Both pure in f (the bloom layer comes from the input plate) |
| GRADE | `grade(img, sat, warm, lift, gain)`, `vignette`, `memory(img, amt)` | ramp the values on the FILM clock. `memory` 0.5 and 1.0 checked on S1-03 |
| WEDGE | `wedge(img, hinge, latch, open_u, amt, shadow, dim, dim_matte)` | geometry checked on S2-04 by an amplified difference: full, half, a sliver at open_u 0.15, her shadow inside. On a floor already lit by sun a 0.26 screen barely reads: place it on floor in shade or raise amt, per cut |
| SWEEP | `sweep(img, matte, angle, period, duty, offset, stretch, origin, amt)` | S4-05 with a rough table matte: bands slide 150 px and grow 12 % on one 36 f ramp, and also fall on the flowers and box (right for light). No edge at the matte at 200 % |
| DAPPLE | `dapple(img, f, matte, ...)` | S1-01 with a bright-floor matte: subtle at 0.10. The plan's own test (drop it if it reads as flicker) still needs Sourabh's eye |
| HAZE | `haze(img, f, box, ...)` | S2-08 far road: soft bands rise and fade |
| FAN | `fan(img, f, cx, cy, rx, ry, ceiling, tps, tilt, keep)`, `fan_ellipse(cx, cy, tips)` | S1-01: rx 216, ry 41, tilt -4 deg. `keep` must be the drawn metal picked by COLOUR (rod, canopy, motor); a geometric ellipse left a light ring of ceiling round the motor (seen at 200 %, fixed). The tip solve can be degenerate (first try rx 36, ry 321): it now raises, so set rx/ry/tilt by hand. Left for the per-cut pass: the blade-root bracket at the motor stays static, the bottom blade's tip ghosts faintly at the rim (raise `grow`), and S1-01's drawn blade shadow on the ceiling stays static |
| STREAK | `streak_sprite(path, blur_x, scale, min_hole)`, `streak(img, f, sprite, f0, f1, x0, x1, y)` | `S2-AUTO.png` has no alpha: the grey is keyed (border-connected plus enclosed holes of at least 1500 px, so the cabin openings are clear and the wheel hubs stay; checked on a checkerboard). Blurred premultiplied; soft leading edge at 200 %. Returns coverage per frame for HIDE (up to 12 % at scale 0.5; size and place it to cover her for the 3 HIDE frames) |
| PLX | `plx_g(img, matte, s, ax, ay, blur, feather, s_max)`, `plx_g_travel`, `plx_c(clean, img, matte, dx)` | S2-06 helmet plane: no double edge at the inner edge at 200 %. **The plan's growth values break its own rule:** at feather 28 the helmet may grow only to 1.028 (1.05 moves its inner edge 25 px, more than half the feather). A large corner plane like S1-03's (inner edge about 900 px from the corner) is capped near 1.016. Use a wider feather or less growth; `plx_g` asserts it |
| RACK | `Rack(img, matte).at(bf, bb)`, `rack_curve` | S4-03: front 0 to 6 while back 6 to 0 over 18 f; with a hard (blur 2) matte the end state adds no black and no sharp copy of the front (pixel row across the hair edge checked). The test matte is rough (it takes the arch shelves into the front): production needs the hand-painted matte |
| sound | `tl`, `cut_info`, `film_frame`, `ev(cid, key, handles)`, `line_frames` | keys found in v5: `gunfire`, `game hit`, `hit`, `latch`, `closes`, `bell ring`, `clock tick`, `screen off`, `switch`, `eliminated`, `horn`. A missing key returns an empty list and a note on stderr (never an assert) |

What I looked at frame by frame at 200 %: rack (start and end, hard matte), plane inner edge, flame pool, sweep at
the matte edge, streak edge, fan (before and after the fix), screen die. Wedge was checked by an amplified
difference; flicker, adapt and bloom by measured values; the rest (haze, dapple, grade, memory, sweep slide) by eye
at reduced size.

## Handles and assembly

- `handles.py` writes a handle only when the cut's `out.mp4` has the v5 frame count AND its first and last frames
  still match what the builder draws now (mean difference under 4 levels; codec noise is 1 to 2.5). The assembly
  uses a handle only if the clip's mtime still equals the one stored in `video/cuts/handles.json` (re-render a cut,
  re-run its handles). Written, every frame looked at (`test/handles/`): S4-05, S5-01, S5-16, S6-01, S7-13, S8-01.
  S4-05's in-handle is S4-04's held face (its dissolve is baked in); only its out-handle is used. Skipped: S1-08,
  S2-01 (old timeline lengths, and their clips no longer match the redrawn drawings).
- Frame functions were written for 0 <= f < n. Known traps outside it: block A's lip-flap states index wraps for
  f < 0 (S1-03, S1-04, H1), and H3b/H3c take fractional powers of negative numbers. None of those cuts is on a join;
  look at the handle sheet of any new join cut before using it.
- TRANSITIONS (MOTION-DESIGN 4.10), centred on the cut: XD 8 S1-08 > S2-01, BLEACH 12 S2-05 > S2-10, LUMA 20 S4-05 >
  S5-01, XD 14 S5-16 > S6-01, BLEACH 10 S7-05 > S7-06, XD 12 S7-13 > S8-01. XD is a linear mix (half-way on the
  cut). NOT in the table: S4-04 > S4-05 (24 f dissolve baked into S4-05) and the hook rewind (baked). BLEACH lives
  here, so cut builders must not bake it.
- Joins tested (`test/joins/`, every frame across each join looked at): LUMA brings the night kitchen's darks first;
  both XDs blend moving handles; BLEACH goes out to pale and comes in from it with no overlap; S1-08 > S2-01 falls
  back to a dissolve over held frames (reported).
- FIN: luminance grain sigma 2.2 (8 tiles, a new one every 2 frames, hashed order) and vignette 0.14 by day (H7, S1
  to S4: H7 counts as day because it is one move with S1-01), 0.24 at night (hook, S5 to S8), 0.06 in memories
  because `build_C.grey()` already bakes 0.35 (move to 0.40 when the memory cuts use `motion.memory`). Blended
  across XD joins.
- Colour: clips are decoded with their own tags (B tagged bt709 tv; A and C untagged, decoded as bt601 like they were
  encoded). Decoded against the builder: B S4-02 2.1, C S7-01 1.8, S6-01 1.6 levels; A's path checked by encoding
  S1-05 frames with build_A's own ffmpeg command: 2.1 levels, no colour shift (A's real clips are stale, see below).
  The film is encoded once, tagged bt709, with an exact `-t` (`-shortest` had cut a frame) and the mix padded.
- Conform and report: start frames are asserted against v5; a cut longer than v5 is trimmed, a shorter one held, a
  missing one black; all listed in the report next to the output.

## For the orchestrator

1. **Block A's clips are stale.** S1-08, S2-01, S2-04 and S2-05 are on the old timeline (84, 72, 60 and 72 frames
   against v5's 55, 60, 48 and 60). S2-06 to S2-10 are not built. Every A clip I checked (H1, H3c, H4, S1-02, S1-05)
   differs from what build_A draws now by 30 to 50 levels: the drawings changed after the renders, and drawer A is
   still redrawing. Re-render block A on v5 once FRAMES.md marks the drawings final, then `handles.py S1-08 S2-01`.
2. The plan's PLX-G growth values (1.03 to 1.07) need wider feathers or less growth (table above).
3. Full-film test assembly on the final code: `render/motion-assembly.mp4` and its report `render/motion-assembly.md`.
