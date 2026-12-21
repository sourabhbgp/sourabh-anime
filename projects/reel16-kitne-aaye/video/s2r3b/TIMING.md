# Scene 2 round 3b: timing sheet (scene frames 0 to 571 at 30 fps, + 12 spare 572 to 583 in `S2-r3b-spare.mp4`)
Scene second = frame / 30; film frame = scene frame + 894 (film 29.80 s). Sound: `sound/s2r3b/s2-r3b.wav`, cues `cues-s2r3b.json`. Build: `work/build.py`. Stills: `board/frames/S2-*-r1.png` (2x), never changed.
| Frames | Seconds | Picture | Note |
|---|---|---|---|
| 0 to 163 | 0.00 to 5.45 | E1 | the approved r3 build, rendered again from its own code and stills; same picture as `S2-v5-r3.mp4` |
| 164 to 178 | 5.45 to 5.95 | dissolve E1 to M1 | 15 f, smoothstep; both cameras keep moving |
| 179 to 214 | to 7.15 | M1 | |
| 215 to 229 | 7.15 to 7.65 | dissolve M1 to E2 | the rain already runs |
| 230 to 281 | to 9.40 | E2b-base + Papa's mouth | |
| 282, 286, 290 | 9.40, 9.53, 9.67 | armA, armB, armC | on fours |
| 294 to 305 | 9.80 | thumb | |
| 306 to 314 | 10.20 | thumb-smile | |
| 315 to 317 | 10.50 | blink | then thumb-smile to 346 |
| 332 to 346 | 11.05 to 11.55 | dissolve E2 to M2 | |
| 347 to 382 | to 12.75 | M2 | |
| 383 to 397 | 12.75 to 13.25 | dissolve M2 to E3 | thumb already up |
| 398 to 409 | 13.27 | E3b-base | |
| 410, 413, 416 | 13.67 to 13.87 | two in-betweens, then papa-chin | on threes, `work/papamorph.py` |
| 431, 433 | 14.37, 14.43 | one in-between, then papa-smile | |
| 443 to 451 | 14.77 | papa-turn | |
| 452 to 457 | 15.07 to 15.25 | his layer fades, stepping out left on twos | gone from the picture by 457 |
| 458 to 481 | 15.27 to 16.05 | empty | 0.8 s, only the push |
| 482, 486 | 16.07, 16.20 | the arm sinks (2 steps, `work/down0.py`) | on fours |
| 490, 495, 500 | 16.33, 16.50, 16.67 | down1, down2, down3 | on fives and six |
| 506 | 16.87 | CUT to P-contact | |
| 512, 514, 516, 518, 520, 522 | 17.07 to 17.40 | slide: 2 in-betweens, slide-mid, 2 in-betweens, slide-end | on twos, with the scrape (17.03 to 17.46); eyes on the food from 522 |
| 536 to 566 | 17.87 to 18.87 | one breath | up 12 f, held 4, down 14; moves every frame |
| 571 | 19.03 | last frame | |
## Cameras (window on the plate; always a downscale)
E1 as built, runs on to 178. M1 window 91 %, tilts down 2 % a second, light warms about 5 %, dust. E2 1.00 to 1.05 about (42, 42) %. M2 window 91 %, low, slides 2 % a second, a soft light edge creeps. E3 1.00 to 1.05 about (60, 40) %. P 1.00 to 1.04 about (48, 42) %.
## Papa's mouth, "Aur, taiyaari?" (only the mouth changes)
Open 242 to 243, 245 to 252 (Aur, 8.10 to 8.59); 259 to 260, 262 to 267 (taiyaari, 8.65 to 9.14); one frame before the sound; closed everywhere else.
## Rain
The art agent's rain drawn at 2x (`work/rainlayers.py`): streaks fall 1.1 plate heights a second, each new sheet shifted sideways, so nothing repeats; slow drops creep on the glass; trimmed glass mask.
