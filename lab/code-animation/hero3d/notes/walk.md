# Walk (mocap agent, 2026-11-04)

Renders: `shots/walk-side.mp4`, `shots/walk-q34.mp4`, `shots/walk-front.mp4` (1080x1920, 24 fps, 9.33 s, loops). Live: `http://127.0.0.1:5181/?view=walk&angle=side|q34|front`, on twos link in the page.
Review strips: `shots/walk-review-side.png`, `walk-review-front.png`, `walk-review-q34.png`.

## Source and reference
- Motion: CMU clip 35_02 (subject 35, walk), one cycle, 1.158 s. Same licence and credit as `notes/mocap.md`: fine in products, the data must not be resold even converted, so `src/walk/walk.json` stays in the private repo. Chosen by `tools/mocap/walk-survey.mjs`: subjects 7 and 8 bob about twice as much.
- Target look: the brief named `data-v2/43.png`. That file is not in data-v2; the only copy is in `data-v2-rejected/`, so it was not opened or used. Used instead: `data-v2/57.png` (caption "walking", waist down, toward the viewer, feet near the centre line), the only walking image in the approved set. No approved image shows the whole body walking.

## How it works
- Treadmill: he stays over the origin, the ground runs under him at speed v. One tile per stride, so the marks return every cycle and the loop has no seam. 8 cycles of 28 frames = 224 frames.
- `tools/mocap/walk-bake.mjs` (Node) -> `src/walk/walk.json`. `src/walk/legRig.js`: two-bone IK at seek time, pure maths from rest, in pelvis space. `src/walk/walkClip.js`: pose, ground, camera.
- Stance feet are solved, not captured: a fixed ground spot, heel pivot (roll under 0), flat, ball pivot (roll over 0, toe = roll so the toes stay down). Capture gives timing, foot pitch and the swing path, with its end errors spread across the swing.
- Hip height from reach (leg-spec R15): as high as the legs allow at REACH 0.995, capped at BOB_MAX above the lowest point, then smoothed.
- Slipper lag: rises while the heel peels, 1 after toe-off, eased to 0 from 45 to 85% of swing.
- Chest, arms and head: capture, zero phase low-pass (wrapped), reduced strength (`K` in walk-bake.mjs). Head yaw, pitch and roll cancel the pelvis so the head stays steady. Hands relaxed, wrist as in `retarget.mjs`.
- Hair: `bakeHair` as usual, the pelvis is applied in `rig.applyBody`, so it follows. Sleeve and shoulder cloth: `clothBake.js` over `WALK_CYCLE` (28 unique poses).
- Knobs: `KZ` stride against capture (0.85), `BOB_MAX` 0.046, `FOOT_X` 0.075, `K`.

Edits outside new files: `src/anim/rig.js` (root and legs options), `src/anim/player.js` (onSeek, onUi hooks), `src/main.js` (view), `src/parts/body/clothBake.js` (walk table). `body.js` not edited: the thigh does not poke through the tee in this walk.

## Measured (`check-walk.mjs`, on the rig in Chrome; `check-walk-table.mjs`, `check-walk-view.mjs`)
- Foot slide in stance: 0.00 cm along and across, both feet, heel and ball pivots. Expected: it is solved that way. The check reads the rig's sole position against ground travel, so it does prove the IK lands and the ground speed matches.
- Pivots never below the floor; ball rises at most 0.39 cm while its pivot is labelled.
- Stance 61% of the cycle. Speed 1.02 m/s, stride 1.19 m. Hip travel 4.7 cm (spec about 4 on his leg), sway 2.5 cm, head yaw 3.1 degrees.
- Knee, stance after the strike: 9 to 17 degrees (spec 5 at passing, 18 to 20 peak); swing peak 66 to 69 (spec 63). Max reach 0.997, no frame at the IK clamp.
- Seam: pelvis under 0.8 cm, joints under 0.15 degrees.
- Same t gives the same pixels in any order, smooth and twos. hands, mocap, anim, still views load. No page errors.

## What is wrong or weak
1. Knee at heel strike is 18 to 21 degrees, spec R1 says 0 to 5. The front leg is not straight at contact; hip height is limited by the double support.
2. Knee at mid stance 9 to 13, a little soft against the spec's 5.
3. One cycle repeated: every step of a side is identical, about every 1.17 s.
4. Stride is cut to 85% of capture and time stretched 0.8% to 28 frames. Fine, but it is not the raw performance.
5. Arm swing is modest, and the arms stay a bit bent.
6. Shorts have no cloth lag: the hem follows the thigh by the pure function in legs.js. The tee hem does not lift.
7. One oval shadow, no contact shadow per foot.
8. Toe tip stage of leg-spec (frames 14 to 16) is not modelled: the foot leaves from the ball at roll 0.85.
9. Judged from strips and numbers, not by a person at speed. The twos mode passed the seek check, no twos MP4 was rendered.
