# Scene 4 round 2: timing sheet (scene frames 0 to 524 at 30 fps, second = frame / 30)
Sound: `sound/s4/s4-r3.wav` (locked), cues `cues-s4-r3.json`. Build: `work/build.py`. Stills: `board/frames/S4-*.png` (2x), never changed.
"a > b" = in-between drawings made from the two approved stills only (`work/mid/`, never two drawings mixed): his moves `work/unit.py` (he is cut out, the room stays), her head `work/head.py`, small moves `work/morph.py`.
| Frames | Seconds | Picture | Note |
|---|---|---|---|
| **S4-1** 0 to 146 | 0.00 to 4.90 | straight cut in | closer (r2): window 62.0 to 57.4 % of the still, never over 2x of the original; head with hair about 45 % of the width; her hands and the ball are out |
| 0 | 0.00 | 1b eyes away | 28: 1b > 1a, 30: 1a eyes on the seat |
| 117, 118, 122, 124 | 3.90 to 4.13 | half, shut, half, open (`1a-half`, `1a-shut`) | blink, after the question; the brows of 1h ease while the lids are shut (120) |
| **S4-2** 147 to 217 | 4.90 to 7.27 | straight cut, 2d | push 1.00 to 1.06 about (42, 46) % |
| 156, 160, 165 | 5.20 to 5.50 | 2d > 2e, 3 drawings | he sinks a little, on the cloth sound |
| 185 to 193, 194 | 6.17 to 6.47 | 2d > 2e, 3 drawings, 2e | on his long breath out |
| 198, 202, 206 | 6.60 to 6.87 | 2e > 2f, 2 drawings, 2f | the whole weight |
| 154, 164, 184 | | 2h needles apart | click at 159, 169, 189 |
| 215 to 217 | 7.17 | 2g lids shut | one blink, closed over the cut |
| **S4-3** 218 to 341 | 7.27 to 11.40 | straight cut inside the blink, 3b | push 1.00 to 1.10 about (45, 32) % |
| 220 | 7.33 | 3a | eyes open |
| 226, 228, 231, 234 | 7.53 to 7.80 | 3a > 3c, 3 drawings, 3c | short breath in, lips part; held under her question |
| 276, 279, 282 | 9.20 | 3c > 3d, 2 drawings, 3d | the chest goes back |
| 285, 287 | 9.50, 9.57 | 3e, 3f | lips close, eyes drop |
| 289 to 301, 302 | 9.63 to 10.03 | 3f > 3g > 3h, 7 drawings on twos, 3h | the head comes off her, eased; her arm and sleeve glide with it |
| 218, 278, 289 | | 3l her hand | click at 220, 283, 294 |
| **S4-4** 342 to 453 | 11.40 to 15.13 | straight cut, 4a | push 1.00 to 1.07 about (40, 40) % |
| 344 to 348, 349 | 11.47 to 11.63 | 4a > 4b, 5 drawings, 4b | he straightens; the last two already with the open mouth of 4c |
| 373, 375, 377 | 12.43 | 4b > 4e, 2 drawings, her head of 4f | she looks at him |
| 411, 413, 415 | 13.70 | the same back, her head of 4g | eyes to the wool; his smile half gone 413 |
| 416, 418 | 13.87, 13.93 | 4g > 4h, 4h | the smile has fallen, held 1.2 s |
| 426, 428, 434, 437 | 14.20 to 14.57 | half, shut, half, open (`4h-half`, `4h-shut`) | slow blink on the fallen smile |
| 415, 423, 436 | | 4j needles apart | click at 418, 428, 441 |
| **S4-5** 454 to 524 | 15.13 to 17.50 | straight cut, 5c | push 1.00 to 1.03 about (52, 42) %; window warmed towards S4-4 (`work/warm.py`) |
| 455, 468 | | 5d needles apart | click at 459, 473; hands still from then |
| 492, 494, 496 | 16.40 to 16.53 | 5c > 5e, 2 drawings, 5e | she looks at the empty seat, held to the cut |
## Mouths (only the mouth box changes; open one frame before the sound; formants in `work/formants.py`)
- "Mummy...": open 12, shut 14, wide 18, shut 28. "thodi der": round 58, wide 61, shut 64, wide 65, open 69, shut 73.
- "aapke paas baith jaaun?": open 82, shut 86, wide 88, shut 91, open 93, wide 95, shut 97, open 99, wide 103, open 105, round 109, shut 114.
- "Abhi nahi aaya.": open 302, shut 305, wide 307, shut 318, open 322, wide 324, open 329, wide 333, open 335, wide 338, shut 340.
- "Aa jayega.": open 347, wide 352, shut 361, open 362, wide 365, shut 368. "Aap tension mat lo.": open 378, wide 381, shut 384, wide 387, shut 392, round 393, wide 395, shut 397, wide 399, shut 402, round 404, shut 408.
## Different from the plan, and why
- One blink, not two (6.90 and 7.35): closed over the cut at 7.27, so his face changes size while the lids are shut. So the "soft cut 6 f" is a straight cut: a dissolve showed two faces.
- Still 3k (shut mouth) is not used: ticks at the mouth ends read as a grimace. The shut mouth is 3h's own.
- S4-1 blink at 3.90, not 3.3: "aapke paas baith jaaun?" runs from 2.73 to 3.80 without a gap.
- Lids are drawn in code on the locked heads (`work/lids.py`), no image edits; moves of his head by `work/headfield.py` and `move2.py`, the sink (S4-2, 5.20 to 6.47) by `sink2.py`, clean sleeve and face edges by `clean3.py`.
