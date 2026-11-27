# Shot 17: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
Her lip sync on 'Lekin is ghar ke boss to aap ho na?' (open, wide, 'o' on boss/to/ho). On 'aap' (36.7) her head tilts (tilt-closed + its own mouth set t-open, t-o) and stays tilted. His eyes drop on 'boss' (36.1), a blink at 36.7 brings them back up.

## Fix round
Fix 2026-11-27: the faint old-iris and old-lid lines above both eyes in the eyes-down drawing (k-down2) were painted out with the surrounding skin.

## Fix round 2
Fix round 2, 2026-11-27 (QA tech #4, #7): her 'o' mouths redrawn as a small smiling o (m-o2, t-o2), mouth-only patches; eyes, brows, blush stay her smiling ones. Her head tilt sits in the 4 silent frames between 'to' and 'aap': 36.57 her blink on the plate head (mb, eyes only, skin tone matched), 36.63 the half tilt with eyes still closed (t-half), 36.70 the tilted head opens on 'aap' (his blink lands there too).

## Weak
t-half is a full Codex head (the in-between): its lips are slightly parted in the silence and a faint ghost of the open-eye line sits above her closed left eye (2 frames). Two 1 to 2 px gaps in his eyes-down outlines (earlier note). Before round 2: Two 1 to 2 px gaps remain in the new eye outlines (raw drawing), not visible at phone size. Earlier notes: Eyes-down patch (k-down2) has a faint ghost of the old iris above his right eye at full size (0.6 s; not seen at phone size). Her head tilt is a hard swap (falls on his blink, not hers). Her open/wide flap alternates fast on 'lekin'.

## Sequence
| from | img | patches |
|---|---|---|
| 34.30 | d01.png | plate |
| 34.57 | d02.png | m-wide |
| 34.63 | d03.png | m-open |
| 34.70 | d02.png | m-wide |
| 34.77 | d03.png | m-open |
| 34.90 | d02.png | m-wide |
| 34.97 | d03.png | m-open |
| 35.03 | d02.png | m-wide |
| 35.13 | d01.png | plate |
| 35.43 | d02.png | m-wide |
| 35.50 | d03.png | m-open |
| 35.70 | d02.png | m-wide |
| 35.83 | d03.png | m-open |
| 35.97 | d02.png | m-wide |
| 36.10 | d04.png | m-o2 + k-down2 |
| 36.23 | d05.png | m-open + k-down2 |
| 36.30 | d04.png | m-o2 + k-down2 |
| 36.43 | d05.png | m-open + k-down2 |
| 36.50 | d04.png | m-o2 + k-down2 |
| 36.57 | d06.png | mb + k-down2 |
| 36.63 | d07.png | t-half + k-down2 |
| 36.70 | d08.png | tilt-closed + t-open + k-blink2 |
| 36.83 | d09.png | tilt-closed + t-open |
| 37.10 | d10.png | tilt-closed + t-o2 |
| 37.23 | d09.png | tilt-closed + t-open |
| 37.50 | d11.png | tilt-closed |
