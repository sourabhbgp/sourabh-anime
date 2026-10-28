---
name: anime-motion
description: Use when a still anime frame must MOVE with fluid, close consecutive frames (walk, head turn, blink, talk, hair, cloth), when choosing between ChatGPT in-betweens, a Blender 2D cutout rig and code-drawn Grease Pencil line art, or when a walk, leg, arm, sleeve, shorts, hand or drawn animation looks rubbery, cut, floating, rushed or off-model.
---

# Anime motion from stills (what we learned, 2026-10-28/29)

**Status (Sourabh, 2026-10-29):** none of the three routes reached the film's bar yet; each got clearly better.
Use this skill to pick a route and skip the mistakes we already made. Image models alone cannot give close
consecutive frames; video models are not allowed (no-video-models rule).

## Pick a route

| Need | Route | Ref |
|---|---|---|
| Big move that shows new sides (head turn, walk-in toward camera) | **ChatGPT in-betweens**: our keys in, ~8 in-betweens in ONE image, we assemble over one fixed plate | `references/inbetween-chatgpt.md` |
| Side-view walk, any length, any speed | **Blender 2D cutout rig** from one profile drawing (See-through layers, rigid pieces, planned physics) | `references/blender-cutout-walk.md`, `references/leg-spec.md` |
| Blink, talk, small head lift/tilt, hair follow-through on a close shot | **Code-drawn line art** (Grease Pencil, headless) traced from our key, painted from a model sheet | `references/code-drawing.md`, `references/model-sheet-example.md` |
| Cuts and pacing between shots | Editing rules from the frame.tantra study | `references/editing-rules.md` |

A cutout rig works in ONE view only (side, mirrored for walking left). Each other angle (3/4, front, back) needs
its own rig cut from a drawing at that angle; the motion plan carries over. Every angle from one build = 3D toon.

## Rules that cost us a round each
1. **Learn first, then build.** The walk legs only got right after a study of real tutorials and gait data
   (`leg-spec.md`): plan legs by the spec table, never by feel.
2. **Rigid pieces, hinge joints.** Skinned (blended) limbs bend like rubber bananas. Thigh/shin/foot and
   upper arm/forearm/hand are rigid pieces with hidden round cap discs at knee, ankle, elbow, wrist.
3. **Hip from the legs, not a cosine.** Front leg straight at contact, stance leg straight passing to up.
4. **Cloth follows its limb closely (about 0.85 to 0.9 of the angle, 1 frame lag) but never bends.**
   0.6 made the shorts a skirt; skinning to the thigh made the stripe S-bend. Sleeve opening = arm width plus a
   small ease, arm centred, cuff square to the arm, a cast shadow under the cuff.
5. **Relaxed hands are loosely curled**, not open. Too big an arm swing makes the forward hand look like it is
   reaching. The far arm must read as one arm (no forearm floating at the waist).
6. **Ground the character:** contact shadow per foot, faint floor reflection if the floor is glossy, warm/cool
   grade to the room's light, scale by where the feet stand (nearer = bigger).
7. **Pacing (opening v8 to v11):** no footstep sounds (Sourabh removed them all); walking shots 0.8 to 0.9 s;
   holds only where he SEES something, and short (1.8 s); once he turns to camera, he talks at once.
8. **Code drawing:** trace SHAPES only, take colour, shadow, shine, eyes and line weight from a designed model
   sheet so every frame is identical. Keep the source's expression (lid shape) exactly. Clip eye fills to the
   eye opening. Mouths must be big enough to read at phone size.
9. **Check like he does:** strip every frame, crop joints (knees, sleeves, hands) at 2x, look at phone size, fix
   before showing; one result at a time; take all his notes before fixing.

## Where the work lives
- Blender walk: `lab/blender-walk/` (NOTES.md has v1 to v7 runs and numbers; best = `render/side_v7.mp4`).
- Code drawing: `lab/draw-test/` (NOTES.md; model sheet in `model-sheet/`; best shot = `out/G/G_anim.mp4`).
- In-betweens in the film: `projects/youtube-01-intro/final/art/wip/inbetween-gpt/` and `tools/turnC_build.py`.
- Leg study sources: `~/Desktop/blender-experiments/learning/side-walk-legs/` (NOTES, DIAGNOSIS, spec_solve.py).

## Open next steps
- Walk: bent-knee and toe-tip drawing swaps at the extremes; shorts V gap; stripe bend at the hip; 2-bone hair;
  3/4 and back rigs if walks need other angles.
- Drawing: bigger mouths, a real head turn needs a second key, lighter hair outline, exact lip sync (Rhubarb).
- Decide the film's look: soft painted (ChatGPT stills) vs clean TV cel (model-sheet frames). Mixed shots clash.
