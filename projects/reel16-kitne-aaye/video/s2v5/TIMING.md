# Scene 2 v5 "Teen shaamein": timing sheet (scene frames 0 to 506 at 30 fps, + 12 spare 507 to 518)
Scene frame f = scene second f/30; film frame = f + 894 (film 29.80 s). Words from `sound/s2v5/cues-s2v5.json` (set 1 = `s2-r1.wav`) and the stems' envelopes (`work/flap.py`); the picture follows the sound.
Stills: `board/frames/<id>.png` (2x, 1882x3342), approved, never changed. Two video-only cleanups: `work/clean/H-push2.png`, `H-push3.png` (old plate ghost removed, see REPORT).

## Camera (2x still px; window top-left x0 = 0 all scene, height 3342/s, width = height x 0.5625; monotone cubic through the keys)
| Scene s | Scale s | Window top y0 | Motive |
|---|---|---|---|
| 0.00 | 1.00 | 0 | the whole picture |
| 12.55 | 1.20 | 200 | one even push (about 1.6 % a second), leaning up so Papa's face stays in; runs through both melts |
| 14.20 | 1.26 | 470 | the frame comes down with the thumb to the plate (about 10 % of its height), eased both ends |
| 17.30 | 1.305 | 530 | nearly still, never stops; last frame 16.90 about 1.30 |
Window is never under 1440 px wide: always a downscale (supersampled 2x, then area filter).

## Melts (same picture, registered: no double face)
| Frames | Seconds | From | To | Curve |
|---|---|---|---|---|
| 0 to 20 | 0.00 to 0.70 | scene 1 `S1-07-r7b.mp4` spare frames 131 to 142, then 142 held | E1-pick | smoothstep (f+1)/22 |
| 164 to 187 | 5.45 to 6.25 | E1-master | E2-base | smoothstep (f-163)/25 |
| 257 to 283 | 8.55 to 9.45 | E2-thumb | E3-base (thumb the same drawing) | smoothstep (f-256)/28 |

## The boy (one still per frame; hard changes = drawn poses)
| Frames | Seconds | Still | Note |
|---|---|---|---|
| 0 to 26 | 0.00 to 0.90 | E1-pick | fingers in the clean plate |
| 27 to 32 | 0.90 to 1.10 | E1-bitemid | hand comes up |
| 33 to 38 | 1.10 to 1.30 | E1-bite | the last bite |
| 39 to 91 | 1.30 to 3.05 | E1-master, E1-chew at 41 to 46 and 55 to 60 | chews twice; hand back on the table in one step at 39 |
| 92 to 97 | 3.05 to 3.25 | E1-turnhalf-r1 | he turns, thumb at the chest |
| 98 to 145 | 3.25 to 4.85 | E1-turn-r1 / E1-badhiya-r1 | profile, thumb up; mouth below |
| 146 to 151 | 4.85 to 5.05 | E1-turnhalf-r1 | back toward the book |
| 152 to 163 | 5.05 to 5.45 | E1-master | thumb down, eyes on the book |
| 164 to 221 | 5.45 to 7.40 | (melt) E2-base | nobody moves |
| 222 to 223 | 7.40 | E2-armlow-r1 | arm ladder on twos |
| 224 to 225 | 7.47 | E2-armmid1-r1 | |
| 226 to 227 | 7.53 | E2-armmid2-r1 | |
| 228 to 245 | 7.60 to 8.20 | E2-thumb-r1 | only the thumb answers |
| 246 to 248 | 8.20 to 8.30 | E2-blink-r1 | the one blink of evening 2 |
| 249 to 256 | 8.30 to 8.55 | E2-thumb-r1 | |
| 257 to 349 | 8.55 to 11.65 | (melt) E3-base-r1 + Papa below | thumb up through the melt |
| 350 to 376 | 11.65 to 12.55 | H-thumb-up-r1 | the empty doorway, thumb up 0.9 s, nothing moves but the camera |
| 377 to 383 | 12.55 to 12.80 | H-down1-r1 | thumb ladder down (drawings held 7 to 9 frames: the slow lowering of the plan) |
| 384 to 392 | 12.80 to 13.10 | H-down2-r1 | |
| 393 to 400 | 13.10 to 13.35 | H-down3-r1 | |
| 401 to 410 | 13.35 to 13.70 | H-down4-r1 | hand on the table beside the plate |
| 411 to 413 | 13.70 to 13.80 | H-blink-r1 | blink; the eyes change under it |
| 414 to 418 | 13.80 to 13.97 | H-eyes-plate-r1 | eyes on the plate |
| 419 to 424 | 13.97 to 14.15 | H-push1-r1 | fingers at the far rim |
| 425 to 433 | 14.17 to 14.47 | H-push2 (clean) | plate half pushed: the scrape starts 14.14 |
| 434 to 518 | 14.47 to 17.27 | H-push3 (clean) | pushed a hand width; eyes on the food. Breath at 16.0: NOT possible without a drawing (see REPORT) |

## Mouths
- **Boy, "Badhiya, Papa."** (turn-r1 = closed small smile, badhiya-r1 = open). Open 103 to 105 (Ba), closed 106, open 107 to 115 (dhi-ya), closed 116 to 119, open 120 to 122 (Pa), closed 123 to 124 (p), open 125 to 127 (pa), closed from 128. Audio: Badhiya 3.45 to 3.95, Papa 4.03 to 4.34; 1 frame lead.
- **Papa, evening 1** (only the MOUTH of E1-papa-talk, an ellipse at 2x (568, 733) radii 40 x 22, pasted on the evening's head: the talk still redraws his eyes too): open 36 to 44 (Aur), 63 to 67, 69 to 73, 75 to 77, 79 to 80, 83 to 85, 87 to 89, 91 to 93, 95 to 97 (taiyaari kaisi chal rahi hai). Audio 1.23 to 3.30.
- **Papa, evening 2** (mouth of E2-papa-talk, same ellipse): open 194 to 195, 197 to 204 (Aur), 211 to 212, 214 to 219 (taiyaari). Audio 6.46 to 7.40.
- No mouth moves in silence.

## Papa (E3, whole-head stills; no nod drawings exist)
| Frames | Seconds | Still |
|---|---|---|
| 257 to 292 | 8.55 to 9.75 | E3-base-r1 |
| 293 to 314 | 9.75 to 10.50 | E3-papa-chin-r1 |
| 315 to 329 | 10.50 to 11.00 | E3-papa-smile-r1 |
| 330 to 340 | 11.00 to 11.35 | E3-exit1-r1 |
| 341 to 349 | 11.35 to 11.65 | E3-exit2-r1 |
Papa dip at 4.45 and 7.90: NOT used (his feet stand on the floor in full view; a whole-layer dip sinks them: a slide, not a nod).

## Sound events against the picture (for the say-see check)
door 0.10 / 5.45 / 8.90 (under the melts, off screen) | Papa A 1.23 to 3.37 | BETA 3.45 to 4.34 | ball 4.62 (off screen) | needles 4.98, 5.20, 7.80, 8.02 (hands visible, no needle drawing) | Papa B 6.46 to 7.62 | music restarts 5.70, 9.08 | last note 11.63, silence from 13.0 | scrape 14.14 to 14.72 = plate steps at 425 and 434 | ladle 15.33 (off screen).
