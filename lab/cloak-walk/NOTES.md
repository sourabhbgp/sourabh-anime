# Cloak walk lab (2026-11-09)

Question: can Blender 3D-toon give an anime action shot (slow-motion walk, long cloak in the wind, hair moving)?
No video models. Blender 5.2.2, EEVEE, headless.

## Outputs
- `render/cloak-walk-ones.mp4` 1080x1920, 24 fps, 5 s, every frame new (smooth).
- `render/cloak-walk-twos.mp4` same bake, each drawing held 2 frames (anime stepped).
- `render/strip_p1_v5.png` phase 1 gate strip (grey test set), `render/strip_shot_v4.png` strip of the final shot.
- Frames `render/shot_v4/`, blends `blend/cloak_v7.blend` (character + bake setup), `blend/shot_v4.blend` (shot).
- Live page `live.html` (helper `scripts/live.py`).

## Build (scripts, run in order)
1. `06_build.py` on `~/Desktop/blender-experiments/scenes/04-walk-test/blend/walk_lead.blend`: slow walk, cloak,
   hair, fists, outlines, test camera. `blender -b -y walk_lead.blend --python 06_build.py -- out.blend`
2. `08_scene.py` on that: Bengaluru evening lane, evening grade, shot camera.
3. `07_bake_render.py -- <dir> 73-192 100`: re-simulates the cloth (marks cache outdated) then renders, same process.
4. MP4s with ffmpeg (twos: `select=not(mod(n,2)),setpts=N/12/TB,fps=24`).

## Settings that mattered
- **Slow motion x3 (K=3)**: the walk is regenerated with 36 frames per step (was 12), keyed every frame, and the
  cloth `time_scale = 1/3`. Gust curves and hair flutter are written in real time `t/K`, so all three slow together.
- **Root travel**: the rig object moves -Y at stride/step (0.0167 m/frame) so the planted foot is fixed in the world.
  This also gives the cloak real air drag, and the camera simply rides on the rig.
- **Wind = tilted gravity.** Big finding: in 5.2 the Wind, Force and Turbulence fields barely move this cloak
  (tested numerically: wind 1000 or a plane force of 40 moved the hem under 6 cm). Scene gravity acts only on the
  cloth here (nothing else is simulated), so wind is `g = (0,0,-9.81) + 8.5 m/s^2 * dir * gust(t/K)`, keyed per
  frame, eased in over the pre-roll. Direction (-0.7, 0.7, 0.15): toward his right and back, so for the 3/4 camera
  on his right the cloak streams across frame, not hidden behind him.
- **Cloth**: 40 x 32 grid (1280 verts, coarse on purpose: few big folds), quality 10, mass 0.4, tension/compression
  40, shear 8, bending 6, air damping 1.6, collision quality 5, distance 0.012, self collision on (0.006).
  Pinned: neck and shoulder cap rows, armature-weighted to DEF-spine.003/004 and shoulders; 3 rows of soft falloff.
  After the sim: Smooth (0.7 x 4) + Subsurf 1 melt small wrinkles, Solidify 8 mm (lining = inner shell, wine red;
  rim = ink so free edges get a line), inverted-hull outline 14 mm.
- **Collision proxies**: copies of body, tee and shorts with only Armature + Collision (outer 15-20 mm), hidden.
  Colliding with the real meshes would include the inverted-hull outline. No hem-through-leg tunnelling seen.
- **Pre-roll** 72 frames (sim settles), shot = frames 73 to 192.
- **Cel look**: shading is N.L against a fixed light vector into a CONSTANT ramp (hard 2 tones, no shadow-map
  noise; the Shader-to-RGB version had noisy mottled patches). Only the ground uses Shader to RGB so it receives his
  cast contact shadow. Outlines 11 mm body, 14 mm cloak, 9 mm hair; checked on 3 consecutive frames at 2x: stable.
- **Hair**: old blob kept as the mass + 9 tapered spike clumps (crown, back, sides, 3 bangs). No sim: each clump is
  keyed per frame (lean into the wind flow + headwind, 2 sine flutters per clump with its own phase, a bob cue),
  all in real time / K. Cannot jelly or clip into itself.
- **Set**: lane at real scale (road 6 m, compound walls 1.3 m with gates, houses 2 to 4 floors of 3 m set back 4.6 m,
  black roof tanks, balconies, lit windows, poles 9 m with sagging wires, far houses closing the lane). Same N.L cel
  shader and light as him; distance haze toward the horizon colour (10 to 70 m). Sky is camera-only gradient;
  lighting ambient kept dark. Evening grade: lit tones x warm, shadow tones x violet, on him and the set alike.
- **Camera**: 32 mm, 3/4 front on his right (gold-eye side), rides the root, push 5.6 m to 4.4 m and 24 to 20 deg
  over 5 s, no shake.

## Timing (M-series Mac, 16 GB)
- Cloth bake 0.10 s/frame (192 frames in 20 s). Render 0.75 s/frame at 1080x1920, 32 samples (120 frames in 90 s).
- One full rebuild + bake + render cycle is about 3 minutes.

## Checks done (evidence)
- Planted foot: foot_ik.L world Y measured every frame 73 to 192: 0.0 mm drift through each 34-frame stance (the
  only moves are lift-off). No skating.
- Continuity: mean abs difference between consecutive frames (270x480 grey): median 1.46, min 1.14, max 1.86, no
  frame above 2x median (no pops); second-difference sign changes 37 of 117 (smooth, not jittery). Contact sheet of
  all 120 frames scanned: no hem-through-leg, no flips.
- Outlines: same cloak edge on 3 consecutive frames at 2x: stable, no flicker.
- Both MP4s: 120 frames, 1080x1920, 24 fps.
- The twos MP4 holds the WHOLE frame for 2, so the camera push and set also step at 12 fps. True anime twos would be
  the character on transparent held on twos over the set on ones (one extra render pass, about 3 minutes).

## Self rating
- Cloak 6/10: streams across frame, big clean folds, steady lines, no clipping; main weakness is a thick felt-slab
  feel with no thin sharp hem flick, and it shows mostly one tone.
- Hair 4/10: reads as spiky anime hair and moves with the wind; main weakness is rigid clumps (no bend), so motion
  is small and stiff. 9 clumps were used (brief said 3 to 5) to make the silhouette spiky enough.

## Honest weaknesses
- Cloak: reads clean and anime-ish at phone size, but it behaves like a thick, slightly stiff felt slab (the smoothing
  that kills small wrinkles also kills the thin, sharp flick at the hem). At this light angle it shows mostly its shadow
  tone; the lit tone is rare. Fronts sometimes fold open like a bathrobe. The near arm comes out through the front
  opening rather than under the cloak.
- Hair: spikes lean and flutter but each clump is rigid (no bend along its length), so motion is small and stiff;
  bangs hide the eyes; silhouette is simpler than his real hair.
- Character: stand-in body, faceless head (no brows, mouth, nose), stick arms with blob fists. Identity was out of
  scope but it is the first thing a viewer sees.
- Set: clean and to scale, he sits in it (shadow, scale, grade), but it is blocky (no signage, clutter, scooters,
  texture); the road is plain. Painted look comes only from flat colour + haze.
- The hero3d head (other worktree) was not used: canvas textures, onBeforeCompile shader hacks and decals, not a
  clean GLTF export. The existing Blender sphere head was kept.

## Next if it continues
- Bend hair clumps (Simple Deform keyed, or 2-bone chains) for a tip flick; add a face.
- Cloak: a separate thin hem band with less smoothing for sharper flicks; key light more from the side so 2 tones
  read on the cloak; animate wind direction slightly for one big billow across frame.
- Set dressing pass: shop board, scooter, potted plants, cables, rangoli at gates.

## Verdict (Sourabh, 2026-11-09): DROPPED
"It looks very odd ... not even face visible. We will not be able to achieve the quality I wanted." Blender 3D-toon route for anime action closed. Renders and blend files deleted; scripts and notes kept as the record.
