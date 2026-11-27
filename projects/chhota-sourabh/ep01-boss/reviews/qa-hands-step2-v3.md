# Hands and anatomy QA, step 2 drawings, v3 (2026-11-27)

Scope: every unique drawing named in `step2/shots/<id>/seq.json` (128 drawings, 18 shots). Method: a pixel diff of
each drawing against its shot's first drawing (to find every pasted region), then crops of every hand, face, foot and
paste edge at full size or larger (1x to 5x, never a contact sheet), counting digits and checking ghosts, doubled
outlines, seams, eye colour (his RIGHT eye gold = picture-left when he faces us) and changes in the room or clothes.
Pixel boxes are `x0,y0 - x1,y1` in the 941x1672 drawing. Working crops are in the session scratchpad, not kept.

## Faults

| shot | drawing | problem | where (pixel box) |
|---|---|---|---|
| 12 | 12_face-closed.png | **Blink paste cut through her picture-left eye**: the left half is still the open eye (iris, white, highlight), the right half is the closed lid, joined by a hard vertical seam at x 326. Reads as a broken eye. | 262,561 - 386,633 |
| 11 | 11_mouth-closed, 11_mouth-slight, 11_mouth-aa, 11_mouth-closed_palm-back, 11_mouth-slight_palm-back, 11_mouth-aa_palm-back | **Mummy's hand at the table edge has 4 digits** (3 fingers + thumb, one finger missing). It is the board plate's hand, so every drawing that keeps it has it; the fingers-back drawings replace it and are fine. | 20,940 - 180,1075 |
| 05 | 05_slide-s08.png | Head paste seam at the neck: rectangular blocks of the plate's chair colour left of the neck, a jagged block at the right collar. | 345,990 - 380,1040 and 525,1025 - 580,1062 |
| 05 | 05_slide-s10.png | Same neck seam: wood-coloured square under the ear left of the neck, jagged block at the right collar. | 355,960 - 390,1008 and 530,1010 - 560,1038 |
| 05 | 05_slide-s11.png | Same neck seam: blocks left and right of the neck, a beige square behind the neck. | 355,855 - 386,900 and 540,870 - 578,930 and 425,895 - 505,925 |
| 01 | 01_hand-lift.png | Ghost of the plate's hand: a skin-coloured strip left across the hair under the lifted hand. | 418,741 - 578,789 |
| 01 | 01_hand-up.png | Smaller version of the same: faint skin smear in the hair, soft blurred seam along the lower edge of the hand. | 410,735 - 470,770 and 520,770 - 620,800 |
| 02 | 02_legs-fwd.png | Picture-right foot: ghost of the plate's big toe (a second nail arc above the new big toe, old toe creases) and a ghost lump on the outer ankle. | 515,480 - 560,515 and 612,380 - 642,410 |
| 02 | 02_legs-back.png | Picture-left knee: smeared double kneecap and a hard-edged light patch; the shin below is darker than the thigh (seam across the knee). | 240,200 - 420,330 |
| 14 | d01.png (a-flat) | Picture-left knee: double kneecap (two crease arcs; the plate d03 has one). | 280,525 - 385,595 |
| 14 | d02.png (b-heel) | Hard-edged dark shading patch on the picture-left shin (paste edge). | 245,680 - 355,805 |
| 18 | d01.png, d02.png (k-eyesup) | **Eye colour**: his LEFT eye (picture-right) is amber-gold like his right eye; it is brown in d03 to d10 and in every other shot. | 296,666 - 344,718 |
| 18 | d01.png, d02.png | Faint ghost of the plate's half-lidded eye (a curved lid line) beside the nose bridge. | 275,680 - 305,720 |
| 11 | 11_mouth-aa_palm-back.png | Soft-edged navy patch: his shirt shoulder spreads toward the palm, so the shirt changes shape for this drawing only. | 628,822 - 660,875 |
| 11 | 11_mouth-slight_palm-back.png | Stray navy blob floating right of the palm. | 630,828 - 645,840 |
| 11 | 11_mouth-closed_palm-back.png | Stray navy streak floating by his jaw. | 668,822 - 690,835 |
| 09 | 09_hand-e, 09_hand-f, 09_hand-g | The little finger is a tiny stub beside the index tip; at full size it reads as a wart or extra nub, not a finger. | e 100,894 - 115,913; f 103,901 - 113,917; g 84,959 - 94,974 |
| 05 | 05_sit-05a.png, 05_slide-s04.png | Faint pale ghost arc (an old cushion outline) across the chair posts on both sides of the boy. | 180,725 - 270,765 and 620,720 - 760,775 |
| 05 | 05_slide-s04.png | Rough jagged cut on the hair edge at the picture-left shoulder. | 290,755 - 325,785 |
| 06 | 06_boy-tilt_thumb-scroll.png | Low confidence: her picture-left hand reads as thumb + 2 fingers, and the phone's lower half is suddenly bare, so the phone looks longer than in the other drawings. | 290,780 - 380,850 |

## Clean

- 03 (6 drawings: m-closed, m-mb, m-aa, m-ee, m-small, m-o): toes 5+5, crossed arms plate, sunglasses cover the eyes.
- 04 (5): phone hands are the plate in every drawing (4 fingers each, thumbs behind the phone), face changes clean.
- 06 base, mum-up, boy-tiltmid, boy-tilt: clean.
- 08 (13): raised and wagging finger, hip fist, both of Mummy's hands, all four feet, faces; gold eye correct.
- 09 hand-a, b, c, d, de: thumb and fingers read; bangle, glass and phone constant.
- 11 fingers-back x3: four fingers curled on the knee, thumb hidden; boy's stop palm has 5 digits in all 9.
- 12 base, face-press, face-snort.
- 13 (4) shadow drawings; 14 d03 (plate), d04, d05 (5 toes on the lifted foot, big toe on the inner side).
- 15 (3): door-frame grip, back of head, feet.
- 16 (8): Mummy's walking hand, her left fist in d04, the boy's door grip, faces; gold eye correct.
- 16b (10): door grip plate, all mouths, blink.
- 17 (11): clasped hands, Mummy's hands on knees (5+5, thumbs inward), feet, all faces; gold eye correct in the downward look.
- 18 d03 to d10: hand behind the head, shirt tug, Mummy's hands and blink, feet.
- 19 (11): every reach drawing has 5 digits on both hands (her thumb on picture-left, his thumb on picture-left with the palm to camera); half grip and full grip read, her fingertip shows inside his fist. d11 is now byte-identical to d10 (the extra-finger drawing is gone).
- Gold eye: correct everywhere except 18 d01 and d02 (above).
