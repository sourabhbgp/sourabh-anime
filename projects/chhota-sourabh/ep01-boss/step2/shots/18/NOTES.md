# Shot 18: step 2 motion

Night agent, 2026-11-27. Every drawing is the board plate (941x1672, plate size: upscale like the step-1 hd plates) with feathered patches from Codex in-place edits (registered to the plate, pasted only where they changed: outside the mattes the pixels are the plate's). Tools: `step2/night/` (comp.py, patch_all.py, build_night.py, seq.py). Raw edits in `raw/`, patches in `p/`, `drawings.json` says which patches make each dN.png. Preview without camera: `step2/night/out/night-preview.mp4`.

## What moves
Opens 'caught': arm down, eyes up at her (37.76); her blink in the pause (38.3); hand on its way up, eyes slide away (38.77); plate pose, hand on his head (39.0). His lip sync on 'Raat mein aap boss ho' ('o' on boss/ho). After 'ho' her smile grows (42.27) with one blink (42.57).

## Fix round
Fix 2026-11-27: his head is locked. k-armdown (arm hangs, hair drawn only where the plate's hand was) + k-eyesup (eyes up at her, closed mouth; features only) 37.76; his blink 38.6 (k-blink, the eye change sits inside it); k-mid (hand raised beside the head, hair only where the plate's hand was) 38.73; plate 39.0. Head outline and hair are the plate's in all three. Her bigger smile is msmile2 with the under-eye lines painted out (also on her blink drawing).

## Fix round 2
Fix round 2, 2026-11-27 (QA tech #15, visual top fix 1): k-mid redrawn (raw/mid3.png, via fix18.body_patch): hand at the side of his head on its way up, back of the hand to camera, fingers loosely curled, elbow low; head and hair stay the plate's. Timing unchanged.

## Weak
The hair patch where the plate's hand was differs a little between caught and mid (inside the outline). Her bigger smile: under-eye lines cleaned (earlier note). Before round 2: The hair patch where the plate's hand was differs a little between caught and mid (small, inside the outline). Earlier notes: caught > mid > plate each carry a redrawn head (head angle differs a little): the 2 changes pop more than a features-only change. Her bigger smile adds faint lines under the eyes (ages her a touch).

## Sequence
| from | img | patches |
|---|---|---|
| 37.76 | d01.png | k-armdown + k-eyesup |
| 38.30 | d02.png | k-armdown + k-eyesup + m-blink |
| 38.43 | d01.png | k-armdown + k-eyesup |
| 38.60 | d03.png | k-armdown + k-blink |
| 38.73 | d04.png | k-mid |
| 39.00 | d05.png | plate |
| 39.77 | d06.png | k-slight |
| 39.83 | d07.png | k-open |
| 39.90 | d06.png | k-slight |
| 40.03 | d07.png | k-open |
| 40.27 | d05.png | plate |
| 40.43 | d06.png | k-slight |
| 40.50 | d07.png | k-open |
| 40.70 | d05.png | plate |
| 40.97 | d07.png | k-open |
| 41.10 | d06.png | k-slight |
| 41.20 | d05.png | plate |
| 41.43 | d06.png | k-slight |
| 41.50 | d08.png | k-o |
| 41.77 | d06.png | k-slight |
| 41.90 | d08.png | k-o |
| 42.03 | d06.png | k-slight |
| 42.13 | d05.png | plate |
| 42.23 | d09.png | m-smile |
| 42.53 | d10.png | m-smile + m-blink |
| 42.67 | d09.png | m-smile |
