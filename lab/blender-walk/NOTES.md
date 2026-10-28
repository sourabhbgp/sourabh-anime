# Side walk, pure Blender 2D cutout (side_v1, 2026-10-28)

One drawing (`src/hero_side.png`), cut into parts and rigged in Blender 5.2.2 (scene `SideWalk`). No AI frames,
no redraws. Room = `src/bg_side.png`.

## Run (from `lab/blender-walk/`; PY = `~/Desktop/blender-experiments/.venv/bin/python`, BL = `python3 ~/Desktop/blender-experiments/tools/bl.py`)
1. `uvx modal run tools/01_seethrough_modal.py --src src/hero_side.png --out st` (See-through layers, ~3 min, ~$0.10)
2. `PY tools/02_parts.py`: parts/*.png + parts.json (pivots measured on the drawing). Prints the rest-pose diff.
3. `PY tools/03_plan.py`: the walk, planned in 2D -> parts/plan.json. Prints knee/reach per frame, bob, clearance.
4. `BL tools/04_build.py`: scene, meshes (5 px grid), rig, scripted weights (live Blender)
5. `BL tools/05_animate.py`: keys every frame (ones, LINEAR)
6. `tools/06_render.sh side_v1`: saves `blend/side_walk.blend`, headless Eevee render (~35 s), runs step 7
7. `PY tools/07_composite.py side_v1`: room scroll, contact shadows, floor reflection, mp4s, strip
8. `BL tools/08_check.py`: measured self-check on the deformed meshes -> parts/check.json
9. `PY tools/09_holes.py side_v1`: enclosed holes in every rendered frame (joint gaps)
10. `PY tools/10_pixel_lock.py side_v1`: foot lock measured on the delivered composite frames

## How it works
- **Parts (10):** far arm, far leg, far shorts tube, near leg, shorts (waist + near tube), neck, torso, head, hair,
  near arm. Near = his left = the forward arm (See-through depth 0.68 vs 0.91) and the back leg (stripe on its tube).
  Every pixel seen at rest is the original pixel (front-most part owns it, white paper removed from edge pixels);
  See-through supplies only hidden pixels (thighs under the shorts, torso under the sleeve, bald head under hair).
- See-through dropped both sleeves: they are cut from the original with hand polygons and glued to the arms.
  The far tube's hidden body is the near tube's own drawing (back contour + hem, stripe painted out) moved 40 px.
- **Physics in the planner, not the rig.** World is fixed; the hip moves at constant v = step/12. Each foot has
  a phase model: heel strike 17 deg toes up rotating about the HEEL, flat, heel-off rotating about the BALL
  (toes stay flat: toe bone counter-rotates), toe-off -34 deg, swing arc to the next strike. Legs use analytic
  2-bone IK (law of cosines, knee always on the forward side) and are keyed as FK rotations, so the knee can
  never flip (Blender's IK solver flips planar chains). Hip height = the highest the grounded legs reach with
  Perry knee-flex targets (contact 3, loading 20, midstance 6 deg), fitted with smooth harmonics and lowered
  until under that limit everywhere: the bob comes out of the legs.
- The drawing's far foot stands 28 px higher (depth seen from slightly above), so the far hip pivot is 28 px
  higher too; both legs then measure 634 px floor to hip and the two steps match.
- Step 0.31 h (0.72 x hip height; this figure's hip is at 0.43 h), speed 38.1 src px/frame = 14.5 screen px/frame.
- Arms: opposite the legs, upper arm +-17 deg about 2 deg forward, elbow 13 +-10 deg lagging 2 frames.
  Torso leans 2.5 deg, head counter-rotates to stay level and nods 1 frame late. Shorts hems follow the thighs 75 %.
- Hair: 3 clumps (back, top, front) as damped rotational springs (3.0 to 3.6 Hz, damping 0.32 to 0.40) driven
  by the head's acceleration, baked with 48 frames of pre-roll.
- **Render:** hero alone, transparent film, 1500 x 1700 window at 1:1 source px, camera = hip x. Composite in
  Python: hero x 0.38, room x 1.4 mirror-tiled, room shifted by exactly 0.38 x camera travel.

## Checks (side_v1)
- Planted foot on the delivered frames: sole back edge drift 0 px against the room over 4-frame flat runs
  (10_pixel_lock). Deformed sole vertices in Blender: <= 1.2 screen px (far heel 3.2 src px; the probe vertex sits 6 px
  off the heel pivot, so this is rotation about the pivot, not slide). Plan-level slide 0.000.
- Knees: 6 to 65.5 deg, never negative (forward only). Swing clearance >= 15 src px.
- Bob 38 px = 2.6 % h, lowest at contact/down, highest at frame 7-8 of the step.
- Arm vs thigh correlation -0.63 (opposite). No joint holes (only negative space between crossing legs).
- Far sleeve got a larger hidden navy body behind the torso (a gap opened above it at full forward swing).
- Stretch: torso/neck/arms 0.74 to 1.23 area ratio; legs fold at the back of the knee at 60+ deg (hidden
  overlap) and stretch to 2.1 x at the front of the knee; shorts tubes 0.27 to 1.93 (cloth, reads OK).

## Ones vs twos
`side_v1.mp4` is on ones; `side_v1_twos.mp4` holds the whole picture (room too) for 2 frames so the feet stay
locked. My call: ONES. The room pans 14.5 px/frame; on twos it jumps 29 px and strobes. Character-on-twos with
the room on ones would slide the planted foot 14.5 screen px every held frame.

## Weak / open
- Legs are analytic IK in the planner keyed as FK, not Blender IK constraints (planar chains flip in the solver).
- Bob is lowest at contact, not at down; untried knob for a less soft walk: earlier heel-off (p_heeloff 0.30)
  with a bigger toe-off angle (-45), so the trailing leg reaches further and the hip can ride higher.
- Far sleeve top edge has no outline when it swings out from behind the torso.
- LBS knee: a smooth bend, slight rubbery bulge at the front of the knee at max swing flex (65 deg).
- Feet/legs never change drawing: the planted foot is always seen in the same profile; no sole is ever shown.
- Stance knees 14 to 20 deg on the near leg: a soft, casual walk (the near thigh/shin ratio 338/224 is sensitive).
- One room layer (no parallax); the floor art's tile lines are vertical, so shearing the floor would be wrong.
- Mirror tile: the second door pair is a mirror (handles face each other).

# side_v2 (2026-10-29): cloth moves on its own

Sourabh on v1: "cloth is off first of all. You are moving the clothes also." A critic ranked the faults (shorts
glued to the thigh, sleeves banded to the arm, frozen shirt, jerky bob, glued flip-flops, no toe lift, shuffle).
Same drawing, same room, same length (96 frames on ones), same composite. v1 files are kept (tools 02 to 10,
`parts/`, `blend/side_walk_v1.blend`, `render/side_v1*`), so the two compare directly.

## Run (v2)
1. `PY tools/11_parts_v2.py` -> `parts2/` (new parts + cloth limits), `check/v2/`
2. `PY tools/12_plan_v2.py` -> `parts2/plan.json` (prints bob, knees, cloth lag numbers)
3. `BL tools/13_build_v2.py`, then `BL tools/14_animate_v2.py`
4. `tools/15_render_v2.sh side_v2` (saves `blend/side_walk.blend`, renders, runs `16_composite_v2.py`)
5. Checks: `BL tools/20_check_v2.py`, `PY tools/17_holes_v2.py side_v2`, `PY tools/18_pixel_lock_v2.py side_v2`
6. Sheets: `PY tools/19_sheets_v2.py side_v2` (cycle), `PY tools/21_compare_v2.py` -> `render/side_v2_compare.png`

## What changed
- **Cloth is split from the body.** New parts: near_sleeve, far_sleeve, near_sole, far_sole, back_fill. Each sleeve
  sits in front of its arm. The arm under the sleeve did not exist (See-through starts the arm at the cuff), so the
  arm's top rows are smeared up the upper-arm axis to the shoulder, hidden inside the sleeve.
- **Cloth limits, measured.** For each tube and sleeve, 11_parts tries every relative angle (limb minus cloth) and
  keeps the range where no hidden limb pixel shows above the cloth hem. Near tube -3.5 to 10.75 deg, far tube -25
  to 5, near sleeve -14.75 to 11, far sleeve -4.25 to 25. The planner clamps to it: the limb pushes the cloth,
  the cloth never lets the limb poke through.
- **Shorts:** each tube is rigid on its own bone at the hip, on a damped spring toward 0.62 of the thigh angle.
  The waist stays on the pelvis; a soft band (near y 850 to 930, far 880 to 960) takes the fold at the hip, so no
  gap opens between waist and tube. Below the band the tube is rigid: the stripe stays straight down to the hem.
  Leg tops cut 35 px above the hem; the baked hem outline (dotted seam) on the legs is inpainted away.
- **Sleeves:** rigid on their own bones at the shoulders, spring toward 0.5 of the upper arm. The shoulder seam
  band blends to the chest. The far cuff's torso notch is now a static back filler, so the white wedge is gone.
- **Shirt hem:** the lower shirt is a pendulum on the pelvis (pivot y 660), driven by the hip's forward surge
  (the hip now speeds up 6 % at double support and slows at midstance; the camera keeps a constant speed).
- **Bob:** one cosine per step (plus a small 24-frame term for leg asymmetry). No higher harmonics. Phase,
  amplitude and asymmetry are searched so the curve stays under the near-straight-leg limit and the stance leg is
  as straight as it can be at midstance. IK re-solves from it, so the feet stay planted.
- **Flip-flops:** the sole pivots at the toe post (the ball). Flat stance: sole = foot. Heel-off: sole stays flat
  on the floor, the heel lifts off it. Swing: it hangs off the heel on a spring (14 deg target), never through the
  floor, and snaps up at toe-off.
- **Toe lift:** in swing the foot reaches +9 deg past the strike angle by 3/4 of the swing, then settles to 17.
- **Stride and push-off:** step 0.34 h, heel-off earlier (p 0.30), toe-off -45 deg.
- Preserve-volume skinning on the legs was tried and dropped: no visible change at the knee, and the knee-front
  stretch rose (2.65 vs 2.23).

## Measured (v2)
- Bob 58.6 px = 4.0 % h, smooth, lowest 1 frame after contact, highest at frame 7 of the step. Hip y per frame
  (one cycle): -41 -42 -36 -24 -9 5 14 16 11 -1 -16 -30 -40 -42 -37 -26 -12 2 10 12 7 -5 -19 -32. No hiccups.
  On the rendered frames, collar centroid y (window px, f1 to f24): 451 452 448 439 424 409 400 398 404 416 431 444
  450 452 449 441 427 413 404 402 408 419 433 445 (v1: 444 437 440 434 ... 406 410 408 428, with the two
  hiccups). The topmost collar pixel (the critic's metric) still jumps up to 20 px: the back hair tips cover the
  back of the collar as they swing, so it measures the hair, not the body.
- Stride 0.34 h (501 px), speed 41.8 src px = 15.9 screen px per frame.
- Stance knee at midstance: 6.4 deg at its straightest (6.4 to 17.9 across the midstance window). Knees 6.4 to
  64.8 deg, never negative (forward only).
- Shorts tubes: lag 1 frame, follow 0.79 (near) and 0.72 (far) of the thigh swing. The thigh hits the front
  limit at heel strike, so there the tube is pushed, not lagging. Far tube swings free behind (up to 12.5 deg).
- Sleeves: lag 1 frame, 0.56 (near) and 0.50 (far) of the upper-arm swing; the arm slides inside the cuff.
- Shirt hem sway -3.4 to +3.4 deg. Sole gap 0 in stance, up to 41 deg at heel-off, 6 to 16 deg in swing.
- Arm vs thigh correlation -0.60 / -0.64 (opposite).
- Planted foot on the delivered frames: sole back edge drift 0 px over every flat run (near 5-8, 29-32;
  far 17-20, 41-44). Blender sole probe drift 0.0 (near) and 0.3 (far) screen px in stance. The leg's heel probe
  moves 2.7 screen px only in the heel phase: that vertex sits 23 px above the heel pivot (the foot rotates about
  the heel); it is 0 in the flat phase.
- Holes: none in the body. The only enclosed holes are between the legs and one between hand and shorts (f13).
- Stretch: torso 0.83 to 1.15, arms 0.74 to 1.23, sleeves 0.38 to 1.48, far tube 0.05 to 1.5, legs up to 2.23
  at the knee front (v1 2.1). shorts_near 0 to
  5.7 in the hip band only (the fabric band folds and stretches there; rigid below).

## Still weak (side_v2)
- Stride 0.38 h was asked for. Tested: for this figure (hip at 0.43 h) it is 0.88 of leg length and gives a 72 px
  (4.9 % h) bob with the same knee targets. 0.34 h is the compromise; bob is still bigger than v1 (38 px) because
  the stance leg is now near straight.
- The near tube still tilts a lot at heel strike: the thigh is only 40 px narrower than the tube at the hem, so the
  tube must follow within 10.75 deg. A level hem would need a wider tube drawing or fold-state drawings.
- The stripe bends in the hip band (a fold at the hip), then runs straight. It no longer S-bends.
- A faint horizontal seam where the front waist piece meets the far tube (y 880) can show when the far tube swings.
- The sole cannot slap 1 frame after the heel: at contact the heel is on the sole, so the sole lands with the foot.
  The flap now happens at toe-off (the sole snaps up from 41 deg); before contact the floor pushes the hanging sole
  back up to the heel (gap 16, 13, 6, 0 over the last frames).
- Knee bulge at max swing flex (65 deg) is about the same as v1; preserve volume did not help.
- Hair is still one spring per clump (no 2-bone chains).

# side_v3 (2026-10-29): rigid legs, hinge at the knee

Sourabh on v2: "his leg looks bended". The legs curved like rubber from hip to ankle (skin weights blending
across the knee); the straight stance leg read as bowed backward. Only the legs changed; cloth, arms, bob, plan,
camera and composite are v2 (`parts2/plan.json` is reused). v2 scene kept as `blend/side_walk_v2.blend`.

## Run (v3)
`PY tools/22_parts_v3.py` (-> `parts3/`), `BL tools/23_build_v3.py`, `BL tools/14_animate_v2.py`,
`tools/15_render_v2.sh side_v3`, checks `BL tools/25_check_v3.py`, `PY tools/18_pixel_lock_v2.py side_v3`,
`PY tools/17_holes_v2.py side_v3`, sheet `PY tools/24_legs_compare_v3.py` -> `render/side_v3_legs_compare.png`.

## What changed
- Each leg is two rigid pieces. Thigh: the leg above a flat cut through the knee pivot, square to the thigh, 100 %
  on the thigh bone, drawn in front. Shin: the rest (shin, foot, strap), on the shin bone, behind. The foot and toe
  blend at the ankle is kept as v2. No weights cross the knee.
- Hidden knee cap on the shin piece: a disc around the knee pivot on the thigh side of the cut, radius = the
  pivot's distance to the front edge (near 20 px, far 44 px), carrying the drawing's own knee pixels, outlined on
  its front arc. At rest the thigh covers it; when the knee bends it fills the front with a round, outlined knee.
- The thigh runs 3 px past the cut over identical shin pixels, and the cuts are alpha-only (colour kept under the
  transparent side). The first try drew a dark line across every knee: texture filtering pulled in black.

## Measured (v3)
- Thigh pieces stretch 1.00 to 1.00 (rigid). Shin pieces stretch only at the ankle (0 to 2.26, as v2).
- Knees 6.4 to 64.8 deg, forward only; the stance leg never goes past straight (min 6.4, bone angles equal the
  drawn angles since the drawn legs are straight between the pivots).
- Planted sole drift 0 px on the delivered frames (all four flat runs). No holes in the body.

## Still weak (side_v3)
- The near knee pivot sits 20 px from the front of the leg (68 px from the back), as measured in v1. At full flex
  the calf shows behind the thigh, which reads as a fold, not a fault.
- The ankle is still skinned (a short blend), so the ankle bends softly, not as a hinge.
- Stance knee is 6 deg at its straightest: a slight soft knee at midstance, never a backward bow.

# side_v4 (2026-10-29): legs planned from LEG_SPEC

Sourabh on v3: "leg movement still not fixed". A research pass (tutorials + gait data) wrote
`~/Desktop/blender-experiments/learning/side-walk-legs/LEG_SPEC.md` and `DIAGNOSIS.md`. v4 changes only the leg
planning; rig (v3 rigid thigh and shin), cloth, arms, camera and composite are as v3.

## Run (v4)
`PY tools/26_plan_v4.py` (-> `parts4/plan.json`, prints spec checks), `BL tools/27_animate_v4.py` (scene built by
`23_build_v3.py`), `tools/29_render_v4.sh side_v4`, checks `BL tools/31_check_v4.py`, `PY tools/30_pixel_lock_v4.py`,
`PY tools/17_holes_v2.py side_v4`, sheet `PY tools/32_compare_v4.py` -> `render/side_v4_compare.png`.
v3 scene kept as `blend/side_walk_v3.blend`.

## What changed (planner only)
- Strike heel 0.38 of a step ahead of the hip (was 0.47): the legs now work under the body.
- Stance foot by cycle frame: heel 18, 7 then flat on frame 3 (2-frame slap); heel peels about the ball from
  frame 9 (-3, -7, -11, -15); then the foot stands on the toe tip (toes bend 30 % of the foot angle) and the heel
  lift on frames 13 to 16 is solved so the trailing knee is 26, 31, 38, 45. Toe-off on frame 16.
- Hip from the legs, not a cosine: each frame as high as the loaded legs allow with the spec knee targets
  (2, 14, 18, 20, 12, 7, 5, 4, 4, 4, 6, 8, 10), lowered on the last 3 swing frames so the swing leg lands straight,
  3-tap smoothing, never above near-full reach.
- Swing ankle path in world from toe-off to the next strike, with the spec clearance table (heel 27, 22, 14 %
  behind, toe 2 % at passing, heel 3, 2.2, 1.2, 0.4 % into the strike; toes up only to the strike angle). The old
  lift and dorsiflexion hacks are gone. Toes straighten over 2 frames after toe-off.
- Flip-flop on the toe tip: the sole's front end stays on the floor, its back lifts with the ball.
- `LEGLEN` bug caught on the way: Y-up pivots, so leg length is hip y minus floor (634 px), not the flipped value.

## Measured (v4 vs spec, near leg; far leg matches within 4 deg)
- Knee at contact 2 (spec 2). Back knee at the other contact 26 (spec 26). Swing knee peak 66 (spec 63).
- Thigh +23 at contact, -16 behind, +24 most forward (spec +23, -15, +22). Max thigh diff 4 deg.
- Swing toe max in the last 4 frames 10.9 % of leg (spec 10.9). Heel peak behind 27 % (spec 27).
- Hip 617 to 650 px, bob 33 px (spec 619 to 650, 31), plateau from passing to up, 3-frame fall.
- Max knee diff to spec 10 deg (stance frames 10 to 12: 14, 25, 30 vs 4, 17, 25).
- Planted sole: Blender probe drift 0.0 (near) and 0.3 (far) screen px; on the delivered frames the sole back
  edge holds within 1 px (sub-pixel rounding of the scroll). No holes in the body.

## Still weak (side_v4)
- The stance knee starts to give 1 to 2 frames early (frames 10 to 12): the hip smoothing starts the drop early.
- Rigid pieces at the extremes: the swing knee (60 to 66 deg) and the steep toe-tip foot have no drawing swap
  (LEG_SPEC suggests a bent-knee drawing above 45 deg and a toe-tip foot drawing).
- The flip-flop sole jumps about 12 deg when the foot goes from the ball to the toe tip (frame 13).
- Ankle still a short skinned blend; feet are one drawing in every state.

# side_v5 (2026-10-29): the full frame, and the last leg faults

Sourabh on v4: "better than before in blender motion, now improve full frame, and remaining leg issue".
Drawing and proportions unchanged. v4 scene kept as `blend/side_walk_v4.blend`.

## Run (v5)
`PY tools/33_parts_v5.py` (-> `parts5/`), `PY tools/35_plan_v5.py` (-> `parts5/plan.json`), `BL tools/34_build_v5.py`,
`BL tools/36_animate_v5.py`, `tools/38_render_v5.sh side_v5` (composite `37_composite_v5.py`), checks
`BL tools/40_check_v5.py`, `PY tools/39_pixel_lock_v5.py`, `PY tools/17_holes_v2.py side_v5`,
sheet `PY tools/41_compare_v5.py` -> `render/side_v5_compare.png`.

## Legs
- Ankle is a rigid hinge: shin piece 100 % shin bone (front), foot piece 100 % foot bone (behind; the toe joint
  blend at the ball kept). The cut is slanted from the front ankle crease (30 px above the pivot) to the back of
  the ankle (10 px above), so both corners of the foot piece sit on a cap circle (radius 41 near, 46 far) drawn
  with the leg's own pixels and an outline. A first, square cut left a notch and stray lines at the instep.
- Heel-off to toe tip is blended over frames 12 to 14 (toe angle 30 %, 65 %, 100 % of its toe-tip value), so the
  flip-flop sole no longer jumps 12 deg: sole gap per frame 3, 7, 11, 15, 14, 15, 12, 18.
- Stance knee: the hip smoothing may not sink below the leg limit by more than 1 px. Frame 9 knee 8 (v4 14,
  spec 4). Frames 10 and 11 stay 25 and 30 (spec 17, 25): the other leg's landing reach sets that hip, and a
  bent-knee landing target only lowers it further (tried, reverted).

## Full frame
- Scale 0.38 -> 0.448 (+18 %), feet at y 905 (was 950): he is door height and stands nearer the wall, so he no
  longer reads as a child. The room still moves exactly 0.448 x camera travel.
- Grounding: two-layer contact shadow per foot (tight core 0.42, soft 0.20, fading over 90 src px of lift) and a
  floor reflection (him mirrored about the floor line, 0.38 at the feet fading over 230 px, blur 1.5).
  The plant's own reflection is about 0.8 opaque; 0.38 reads the same on his darker clothes without doubling him.
- Light: 22 % warm grade toward the wall tone, up to 12 % darker on his front (away from the window), a 2 to 3 px
  warm rim on the window-facing edges, inside the silhouette only (no glow).
- Arms: extreme at the opposite contact, +-22 deg, elbow 12 at the back to 28 at the front, hand 2 frames behind.
  Arm vs thigh correlation -0.94.

## Measured (v5)
- Planted sole on the rendered frames: 0.04 (near) and 0.17 (far) screen px drift (new check 39: sub-pixel
  alpha edge, frames where the other sole passes over are skipped). Blender probe 0.0 / 0.33.
- Knees 2 to 66 deg, forward only; contact 2, back knee at contact 26, toe max late swing 10.9 %. Bob 33 px.
- Thigh, shin and foot pieces rigid (area 1.0; toes 0.17 at the toe joint). No holes in the body (arm-to-body
  gaps only).

## Still weak (side_v5)
- Stance knee frames 10 and 11: 25 and 30 (spec 17 and 25).
- A faint line can show where the ankle cut crosses the skin, and a tiny step at the front of the ankle at the
  largest foot angles. The steep toe-tip foot and the 60+ deg swing knee still have no drawing swap.
- Rim light is very subtle at phone size. Room is one layer (no parallax between wall and floor).
- Not done: the stripe bend at the hip, the faint waist seam, 2-bone hair.

# side_v6 (2026-10-29): shorts follow the thighs, relaxed hands, rigid arms

Sourabh on v5: "see hand, also his lower pant is not aligned with the motion", then "see arm also, it cut".
Everything else is v5. v5 scene kept as `blend/side_walk_v5.blend`.

## Run (v6)
`PY tools/43_parts_v6.py && PY tools/42_hands_v6.py` (-> `parts6/`), `PY tools/45_plan_v6.py` (-> `parts6/plan.json`),
`BL tools/44_build_v6.py`, `BL tools/46_animate_v6.py`, `tools/48_render_v6.sh side_v6` (composite
`47_composite_v6.py`), checks `PY tools/50_pixel_lock_v6.py`, `PY tools/17_holes_v2.py side_v6`,
sheet `PY tools/49_compare_v6.py` -> `render/side_v6_compare.png`.

## What changed
- Shorts: each tube hangs at 0.88 of its thigh's angle from vertical (the drawn tubes hang at -8 near, +10 far,
  read from their hems), spring 4.5 Hz, 1 frame of lag, still rigid below the hip band, so the hem stays square
  to the thigh and wraps it. v2 to v5 used 0.62 of the thigh's turn, which left the shorts a near-vertical box
  with the legs coming out at an angle (a skirt).
- The far tube's hidden body was a full copy of the near tube; following the thigh closely it swung out behind as
  a flap. It is trimmed to the far thigh plus about 35 px, with an outline on the new back edge. Its cloth limit
  now counts only the far tube as cover (the near tube moves), so the far thigh never shows behind it.
- Arms are rigid pieces: upper arm, forearm, hand, cut square at the elbow and the wrist, each lower piece with a
  hidden cap disc (cap radius elbow 26/22, wrist 30/27 px). New hand bones at the wrists.
- Hands: the drawn fingers are folded to 55 % of their length along the hand axis with a soft shade on the fold
  (`42_hands_v6.py`), so both hands hang loosely curled instead of open.
- Arm swing: near arm +18 forward, -14 back; far arm +3 forward, -14 back, so going forward it stays behind the
  body (at +8 only a fingertip sliver showed at the hip; in v5 a forearm floated in front of the waist with no
  upper arm). Elbow 12 deg at the back to 26 at the front, forearm 1 frame late, hand 2 frames late.

## Measured (v6)
- Tubes follow 0.85 of the thigh swing (near and far), lag 1 frame, inside their limits.
- Planted sole drift 0.04 (near) and 0.17 (far) screen px. Knees 2 to 66, forward only. No holes in the body
  (one hand-to-shorts gap).

## Still weak (side_v6)
- The stripe bends in the hip band at full stride (the waist stays, the tube turns 30+ deg): a curve at the hip,
  straight below. No S-bend.
- At full stride a dark V shows between the two tubes below the crotch (the far tube seen through the split).
  It reads as the split between the legs, not skin or background.
- The curled hands are folded drawings, not redrawn fists: the near hand's fingertips are blunt up close.
- The far arm going forward is hidden by the body (it does not show past the chest at all).

# side_v7 (2026-10-29): fitted sleeves

Sourabh's catch on v6: the sleeve opening was twice the arm's width, the arm hung at its front edge, and the cuff
stayed a level ring. Sleeves only; everything else is v6. v6 scene kept as `blend/side_walk_v6.blend`.

## Run (v7)
`PY tools/43_parts_v6.py && PY tools/42_hands_v6.py && PY tools/51_sleeves_v7.py` (-> `parts7/`),
`PY tools/52_plan_v7.py`, `BL tools/53_build_v7.py`, `BL tools/54_animate_v7.py`, `tools/56_render_v7.sh side_v7`,
sheet `PY tools/57_compare_v7.py` -> `render/side_v7_compare.png`.

## What changed
- The real cause: the drawing's piece of arm seen inside the cuff was part of the SLEEVE (skin inside the sleeve
  polygon), so the "arm in the opening" never moved with the arm. Those pixels are removed; the arm piece shows
  through. The cuff's darker inner lining is its own part (`near_sleeve_in`) behind the arm.
- Near sleeve squeezed toward the arm's axis below the shoulder (back 0.64, front 0.82): the cuff's outer edge
  is the arm's edge + 18 px (lining + ease). 8 px made the arm bulge out below a too-tight ring.
- The hidden upper arm (See-through's, thinner than the drawn arm and carrying the old cuff shadow) is rebuilt
  from the first clean drawn row below the old cuff, interior smoothed, smeared up the arm axis.
- Sleeves follow the upper arm at 0.85 (near clamps to about 0.95 by its fit), about 1 frame of lag: the cuff
  tilts with the arm, roughly square to it.
- Cast shadow under each cuff (skin shadow tone, 12 px, from 0.65), on the sleeve piece, clipped to the arm.
- Torso pixels hidden under the near arm and sleeve inpainted from the visible shirt (See-through had a dark
  block there).

## Still weak (side_v7)
- Tiny dark ticks at the cuff ends on some frames (leftover outline of the drawn back lip).
- The cast shadow is subtle at screen size. A small dark dot on the shirt by the front of the near cuff.
- Not done: the dark V between the shorts legs at full stride.
