# Shot 14: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
GIF method: 4x4 guide (`raw/guide.png`, cells in `raw/cells/`), then in-place edits of the plate per pose. a-flat 23.9 > b-heel 24.2 > plate (lifted) 24.37 on the first rustle > d-hover over the threshold 24.55 > e-curl (hesitates back a little) 25.0 > plate 25.35 on the second rustle > b-heel 25.5 > a-flat 25.65.

## Weak
b-heel: the shin shading under the knee is a little blotchy. e-curl does not show a toe curl; it reads as the foot drawing back a bit, which still works as the hesitation. Right foot stays planted in all drawings.

## Sequence
| from | img | patches |
|---|---|---|
| 23.90 | d01.png | a-flat |
| 24.20 | d02.png | b-heel |
| 24.37 | d03.png | plate |
| 24.53 | d04.png | d-hover |
| 25.00 | d05.png | e-curl |
| 25.37 | d03.png | plate |
| 25.50 | d02.png | b-heel |
| 25.63 | d01.png | a-flat |
