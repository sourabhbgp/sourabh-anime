**Verdict:** both references are ready for Sourabh in Studio (`S0-room`, `S0-lead-desk`). View 2 of the sheet is redrawn: both legs read at once. The room is unchanged. This is my own check, not an independent one.
**Images used:** 8 calls started in all (6 before, 2 tries of view 2 for R3, of 4 allowed), plus one small local edit on the room.
**Layout (1080 x 1920, at the settle):** screen x 31 to 487, y 655 to 902. Head with hair x 490 to 1017, y 387 to 920, eyes y 730, face 350 wide (32 %). Chair back x 363 to 1080, top y 1131. Window x 625 to 897, y 175 to 915. Lamp x 0 to 219, y 452 to 607. Web address x 78 to 921, y 236 to 303.
**Worst weakness:** at the closest point (face 424 wide, 39 %) his hair tips cover about 70 px of the screen's right edge. On the sheet: view 1 shows no legs below the seat (see the count).
**R3 done**

## Camera numbers for the build
Tested with him cut from the sheet and laid on the room: `board/work/fit-test.jpg` (script `fit_test.py`). A layout test only, never a film frame.

| Beat | Room push (from x 0, y 730) | Face, ear to ear | Head centre x, eye line y | Screen on the frame |
|---|---|---|---|---|
| Settle, 4.65 s | 1.00 | 350 | 757, 730 | x 31 to 487 |
| Thumb, 11.80 to 15.80 s | 1.05 | 360 | 772, 732 | x 33 to 511 |
| Closest, from 16.55 s | 1.10 | 424 | 790, 750 | x 34 to 536 |

- **Different from the director's plan:** 1.5 % a second for the whole push is too much here, his hair would cover the screen. Push the room only to 1.10 and let his own lean at 15.80 to 16.55 s bring the face to 39 %. He must be a separate layer from the room.
- The web address needs that layout: it runs over bare wall and the dark top of the window, under the plant and above his hair (hair top y 335 at the closest).
- At the thumb beat his hand is below the screen, over the keyboard. It covers nothing on the page.
- The address bar will be small: the whole screen is about 480 px wide. Draw the browser with an oversized bar, or it cannot be read on a phone.

## R3: view 2 and the count (full size)
View 2 was drawn new from words, with the faulty view blanked out of the reference. Chair about 40 degrees off us, chest and hips turned to us, head leading. Only that figure was pasted in: views 3 and 4 are identical pixel for pixel, and so is the drawing of view 1.

| View | Arms | Hands | Legs | Feet |
|---|---|---|---|---|
| 1, from behind | 2, to the elbows; forearms hidden by his body and the chair | 0 seen, hidden | **0 seen** | 0, out of the picture |
| 2, half turned | 2, each from its own shoulder | 2, apart: right on his thigh (4 fingers, thumb), left over the armrest (4 fingers, thumb hidden behind) | 2, two hems, background between the shins | 0, out of the picture |
| 3, facing us | 2 | 2 (4 fingers and a thumb tip each) | 2 | 0, out of the picture |
| 4, thumb | 2 | 2: right a fist with the thumb out, left on his thigh (4 fingers and a thumb tip) | 2 | 0, out of the picture |

- **Feet:** all four views end at the shins, so no feet are drawn. Showing them would mean making every figure smaller, and the brief says size stays. In view 2 both shins run straight down out of the picture.
- **View 1, not fixed because the brief says it stays:** from behind, his shins should show below the seat, on each side of the post. The film does not reach that low (the settle ends above the seat), so it matters only if this sheet is used as a reference for a wider shot.
- **The room's chair:** one back, one seat, one post, one lever, left armrest in the picture, the right one outside it. Nobody in it.

## Checked at full size
- **Room:** no people, no signs, screens blank, space bar visible, rain visible. Same wall, desk, lamp, plant, shelf, curtain, chair type, mug, pen cup, tablet, headphones and sticky notes as the 50K film. The books have a few marks on the spine, not readable.
- **Him:** gold eye on picture left and brown on picture right in all three faces; face matches the master; hands have the right fingers and the thumb is on the correct side; no dark circles, no glow. Lit warm from the left (lamp), blue from the right (window), like the room.
- **Small misses:** from behind, his forearms rest on the armrests, not on the keys. His smile is the same in views 3 and 4. The "noticing" face in view 2 is an open, glad smile, more glad than surprised. The mesh pattern on the chair differs a little: triangles in the room, squiggles on the sheet.
- Local edit: shelf and plant moved up 39 px so the lowest leaf clears the web address.

## Can `g4.png` be the first picture of the pull back?
**No, not in one unbroken move. Use it for the look only.** What does not match my room:
- It is only 465 x 830, too small for a full frame.
- Its monitor is turned a little and seen from a lower, closer camera; ours is straight on.
- The window is right behind its monitor. In our room there is wall behind it, the lamp above it and the window to the right.
- It has sticky notes on the top corners too, a moon, a lit tablet, a big mug and papers in front. Our notes are only on the lower edge, there is no moon (it rains), and the tablet lies to the right.

**Instead:** draw one new close frame of our own monitor from a crop of `S0-room.png`, and pull back from it into the room. The room picture alone is not enough: filling the frame with its screen is about 7.8 times enlargement, so the frame edges would be soft.

## Needed before the build
- A room plate without the chair: it is painted in, and he turns in it.
- The film is 9:16 and the screen is wide (about 1.85 to 1). Show the film upright in the middle of the player with the timeline around it, so the last move can end exactly on the film.

Nothing committed.
