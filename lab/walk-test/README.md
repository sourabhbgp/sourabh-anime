# Walk test (2026-10-23/24)

Can the lead walk without a video model? Shot: legs first, camera tilts up to his face while he walks along a
street. Every try on the lab page, Step 11. Research behind it: `docs/research/reports/Anime walk animation methods.md`.

## What failed
- One image with the whole cycle (LoRA strip): 4 or 5 copies in nearly the same stride.
- klein edits of a standing pose into walk steps: legs barely change, one third leg.
- My own grey mannequins as pose refs for klein: grey limbs, pose ignored.
- Pose control alone (Z-Image Fun ControlNet Union 2.1 + LoRA): exact legs, wrong person.

## What worked (the chain, ~13 min per frame on the 16 GB Mac, ~10 of it memory swap)
1. `pose_cn.py`: Muybridge 1887 walk frame (public domain, kept in the scratchpad, never published) -> pose control
   + LoRA v2 (hold 0.65, `--no-bake-lora -q 8`). Model folder `models/zimg8-cn` = symlinks to the cached 8-bit base
   + `controlnet/` with the 6.7 GB weights (gitignored).
2. `swap_id.py`: klein redraws that pose as him (pose-501 as reference).
3. `fix_face.py`: klein eye colours + skin hex pass.
4. `walk_compose.py plan-walk.json`: cut-out (edge flood fill of light grey, outlines keep the soles), drawings lined
   up on the torso, held on threes, street slides, camera tilt keys, 85% scale so road shows under him.

## Verdict (Sourabh, 2026-10-24): "no, not even close". Route CLOSED.
Why (my read): uneven spacing between drawings (photo + AI redraws), identity flicker every drawing (frames made one
at a time), feet not truly planted, loop jump. A fix pass cannot cure per-frame drift. Next: Blender research
(`docs/research/reports/Blender anime walk pipeline.md`).

## Open (if ever reopened)
- Eye colours and skin flicker between frames; a logo on frame 2. Needs a stricter fix pass or a v4 LoRA.
- Foot speed is estimated from the drawings (noisy); exact foot planting not verified.
- Muybridge row 1 = one step; the loop jumps when it restarts (the other leg's step is not drawn).
- Speed: move the pose step to Modal (~30 s/frame est., ~$1 per cycle est.) or try the 2 GB lite ControlNet.
