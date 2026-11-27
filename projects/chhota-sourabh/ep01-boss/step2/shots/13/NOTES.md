# Shot 13: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
Shadow lean: plate, leanhalf (head a little higher), tilthalf, lean (shadow leans toward picture-right and up the corridor), back the same way. Lean 22.55-23.45, held 22.77-23.25.

## Fix round 2
Fix round 2, 2026-11-27 (QA step2-v1 #11, visual 13): one clear forward lean built by `lean13.py`. Codex drew the floor without the shadow (raw/clean.png); the shadow is a darkening map (plate / clean floor) that is moved, never the room: head and shoulders slide 66 px up the corridor floor, the torso band stretches, legs stay planted. l0 = still (the plate's shadow over the clean floor, used for the whole shot so the floor never switches), l1/l2 = exact 1/3 and 2/3, l3 = full lean. Out on twos 22.50, 22.57, full lean 22.63 held 0.40 s, back on twos 23.03, 23.10, still 23.17. Shadow edge stays the plate's crisp edge (hair spikes kept).

## Weak
The lean is a lengthening of the shadow (straight up the floor), not a redrawn silhouette: if he should also bend visibly at the waist it needs a drawn pose. A faint light band beside the right fist in the full lean (contrast-boosted only). Before round 2: The lean is more sideways (peeking past the frame) than straight forward; tilthalf and lean are nearly the same drawing, so the move is basically two steps. Small at phone size: the locked camera the QA asked for helps.

## Sequence
| from | img | patches |
|---|---|---|
| 21.90 | d01.png | l0 |
| 22.50 | d02.png | l1 |
| 22.57 | d03.png | l2 |
| 22.63 | d04.png | l3 |
| 23.03 | d03.png | l2 |
| 23.10 | d02.png | l1 |
| 23.17 | d01.png | l0 |
