# Shot 19: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
Her hand hangs alone (42.95), his hand enters from bottom-left (43.33), reaches (43.53), touches her two fingers (43.73), half-closed grip (43.97), full grip = the plate (44.13), her fingers close a little (44.47) and hold into the fade. Hand-action method: 4x4 guide, then in-place edits of the alone plate (h1-h3) and of the gripped plate (h4, h6).

## Fix round 2
Fix round 2, 2026-11-27 (QA visual 19, tech #16): fingertips enter at the bottom-left edge at 43.10 (h0), hand and wrist 43.23 (h01), then the reach h1 43.33, h12 43.40, h2 43.47, h23 43.57, h3 touch 43.67, h4 half grip 43.77, full grip (plate) 43.87, her fingers close (h6) 44.20, held into the fade (about 0.9 s of finished grip before the fade starts at 44.8). `reach19.py` / `hand19.py`: every reach drawing is the alone picture plus ONLY the child's arm (and her fingers at the touch), so the corridor glow and floor no longer change at each swap (they did by 20 to 35k px). h0/h01 were drawn small by Codex and are scaled 1.35x about the corner to match the h1 hand (hand pixels only). All patches cut with edge=True (no plate arm leaking at the frame border).

## Weak
The entry hands h0/h01 are scaled Codex drawings (hand only); their outline is a touch softer than h1's. The h2, h23 in-betweens are close to each other (a slow-in before the touch). Five fingers, thumb on the upper side in every drawing. Before round 2: Five fingers on every hand, thumb on the upper side. The 'alone' patch registered 1 px lower than the hand drawings: a possible tiny tick in the lower-left floor at 43.33. Grip completes before the 44.75 fade.

## Sequence
| from | img | patches |
|---|---|---|
| 42.95 | d01.png | alone |
| 43.10 | d02.png | alone + h0 |
| 43.23 | d03.png | alone + h01 |
| 43.33 | d04.png | alone + h1 |
| 43.40 | d05.png | alone + h12 |
| 43.47 | d06.png | alone + h2 |
| 43.57 | d07.png | alone + h23 |
| 43.67 | d08.png | alone + h3 |
| 43.77 | d09.png | alone + h4 |
| 43.87 | d10.png | plate |
| 44.20 | d11.png | h6 |
- 2026-11-27: Sourabh saw extra fingers on Mummy's hand in the held grip (d11: ghost thumb at left, doubled fingers at right). d11 replaced by d10 (= the approved board grip, 5 + 5 digits).
