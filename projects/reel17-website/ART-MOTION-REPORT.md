**Verdict:** ready for the build. New faces, all moves, mouths and blinks play on the locked audio for all 684 frames: `board/work/him/preview.mp4`. My own check, from strips and full-size crops; I cannot hear it, so the lips need one look with sound.
**Images used:** 32 calls (3 faces and 1 redo, 8 arm steps with 2 redone, 3 lean steps, 1 turn sheet, 7 turn drawings, 4 brow fixes, 5 mouth and blink sheets). Weekly Codex limit at about 20 %.
**Worst weakness:** the turn changes angle most between frames 124 and 125 (from behind him to his side, one drawing). It is quick and reads as a turn in the strip, but it is the first place to look if something feels like a jump.
**MOTION done**

## For the builder
- Play `board/work/him/frames.json`: status is now `final`, the format on top did not change. New: labels `mouth` and `eyes` (information only) and two notes in the format list.
- 74 PNG layers in `board/work/him/layers/`. Chair settling sits in the layer x. `him.scale` is his breathing (up to 0.28 %, pivot at the seat).
- **`him.x` is the slide for my suggested push.** Your camera does its own slide, so keep ignoring `him.x`.
- The tap at 10.62 is unseen: his hand is below the picture from frame 315 to 321, the tap is frame 319.

## The three faces
| Key | Now | Changed |
|---|---|---|
| S1-03 | brows up, eyes open and soft, lips parted, smile starting | brows, eyes, mouth |
| S1-05 (and 05b) | brows relaxed and lifted, soft eyes, small smile | brows, eyes, mouth |
| S1-07 | small easy smile, warm eyes | mouth, eyes slightly |

They are in Studio for review. In the film, S1-03 holds with closed lips until he speaks, because the brief wants the mouth closed in every pause.

## Moves
| Frames | Move | Drawings |
|---|---|---|
| 102 to 109, 675 to 682 | space bar pressed | 1 |
| 118 to 139 | turn to us, head first, then a blink and a 7 px chair settle | 7 |
| 277 to 281 | palm opens on "kaise" (9.33 s) | 2 and the key |
| 309 to 326 | palm down, hand out of the frame, back to his thigh | 4, used both ways |
| 372 to 379 | thumb to the screen | 3 and the key |
| 378 to 455 | eyes on the page for the three nouns, back to us in a blink on "sab" | 1 |
| 486 to 503 | hand down, lean in | 3 arm, 3 lean and the key |
| 584 to 596 | lean back, starts to turn | 4 and the key |
| 654 to 669 | turn back | 6 |

- The turn back uses the turn drawings backwards and works in full view, so the camera past his shoulder is a choice, not a rescue.
- In all upright poses facing us, head, hair, torso and left arm are one drawing; only the right arm and the features change. The room is never in a layer.

## Mouths and blinks
- Five sets, one per mood: surprised, amused, proud, sincere, goodbye. Six shapes each: closed, slight, a, aa, o, ee. The exact words were given to the model.
- Loudness of the locked voice decides when he opens, the Hindi vowel decides the shape, and lips meet on m, b and p.
- 11 blinks (half, shut, half). Mood changes between upright poses are hidden in a blink.

## Checks
| Check | Result |
|---|---|
| Every spoken line, face strip, every frame | pass |
| Moves as strips (turn, palm, tap, thumb, lean, turn back) | pass |
| Mouth open inside a pause | 0 frames |
| Longest hold of one open shape | 6 frames |
| Mouth seams, full size, 8 frames over all five sets | pass |
| Arms and hands on the in-between drawings | pass: no extra or missing fingers seen |
| Eyes: gold on the picture's left, brown on its right | pass; in profile only the brown eye shows |
| Gap at the right edge from breathing or settling | 0 frames |
| Hair over the big screen, my suggested push | 0 px while the thumb is up; up to 13 px before it, 68 px in the lean (17.0 s), 38 px in the goodbye |
| Preview | 684 frames, 22.80 s, with sound |

## Rebuild
`board/work/mo/` holds the raw drawings and scripts: `patches.py` (mouths, eyes), `sub.py` (faces on turn and lean), `bodies.py` (layers), `publish.py` (keys). In `board/work/him/`: `mouthtrack.py`, `timeline.py`, `preview.py`, `check.py`. After a change in timing, run only `timeline.py` and `preview.py`.

Nothing committed. The two approved references are untouched.
