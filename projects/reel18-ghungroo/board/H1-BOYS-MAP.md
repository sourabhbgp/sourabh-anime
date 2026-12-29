# Hook shots A and C: file map (2026-12-29)
All in `board/frames/`, 941x1672. Rough motion test: `board/H1-A-preview.mp4` (12 drawings a second, 2.4 s, no sound). No fresh checker has looked.

## Shot A: layers, bottom to top, all at 0,0, no moving or scaling
| Layer | Files | What it is |
|---|---|---|
| Room | `H1-A-plate-shut`, `-d1`, `-d2`, `-open` | Four door positions. Identical left of the door |
| Boys | `H1-A-boys-1-d1`, `-1-d2`, `-1`, `-2`, `-3` | 1: friend starts to laugh, Sourabh looks at her. 2: friend laughs big. 3: Sourabh glances at the friend. Already cut to the door opening: use `-d1` and `-d2` only with that plate |
| Mummy | `H1-A-mummy-01` to `-15` | With her floor shadow |

**Mummy:** 01 step 1. 02 to 06 in-betweens (03 the foot lands, 05 the other foot is in the air). 07 step 2. 08 to 11 into step 3 (08 is only the weight moving over). 12 step 3. 13 and 14 the freeze. 15 caught.

**Order used in the preview** (drawings at 12 a second):
- Mummy: 1 1 1 2 3 4 5 6 7 7 7 8 9 10 11 12 (x6) 13 14 15 (x6)
- Door: shut x11, d1, d2, open x16
- Boys: none x11, 1-d1, 1-d2, 1 x2, 2 x4, then 3

Flat pictures for Studio: `H1-A1` step 1, `H1-A2` step 2, `H1-A3` third step with the boys, `H1-A4` caught.

## Shot C: full frames, hard swaps
| File | What it is |
|---|---|
| `H1-C1`, `H1-C1-friend2` | Sourabh's eyes on the friend; friend holds the laugh in, then it slips out |
| `H1-C2`, `H1-C2-friend2` | Eyes on her, mouth closed; same two friend states |
| `H1-C2-small`, `-wide`, `-round` | His mouths. Friend is in state 1 |

Order: C1, C1-friend2, C2, then "Yeh (small) kya (wide) kar (wide) ra-hi (wide, small) ho (round)?", then C2. To mix a mouth with friend2, take x 534 to 802, y 411 to 699 from `H1-C2-friend2`.

## Checked
- Outside the layers, A4 equals the room plate exactly (difference 0). In C only the eyes, brows, mouth or friend's face change.
- The friend's laugh reads at 200 px. Her shoulder in C is about 11 % of the width at its widest.

## Known faults
- **C2 face:** three tries, two too angry, one too soft. The final is put together from them by hand (brows moved and creases painted). With the mouth closed it reads more ashamed than harsh; the wide mouth carries the scolding.
- **Mummy 15:** she reads startled; the smile is gone, not stopping. 13 and 14 still have it.
- **Mummy 06:** its legs are copied from 07, because the drawn landing foot was wrong.
- **Mummy 08 to 09:** her hips move about 48 px across these; if it looks quick, hold 08 one drawing longer.
- **Room:** a 1.4 times enlargement of the approved room, so the door is bigger. The slippers by the bed are taken out, she would step on them. Shots D and E may still show them.
- **Bed and lamp:** Mummy covers most of the lamp.
- **Board:** cuts are `H1-A` and `H1-C`, so Studio does not hold them behind the four unjudged S1 references.
