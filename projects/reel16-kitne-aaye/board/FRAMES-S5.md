# Scene 5 frames (round 4), for the checker and the builder
40 stills in the film, all in Studio to review: S5-1a-1 to 9, 8o, 8h; S5-1b-1 to 7, 4b, 9; S5-2-1, 2; S5-3-01 to 11, 03m, 04s, 04b, 04bs, 05s, 05b, 09b. Out, files stay: S5-1b-8, S5-2-3. Order, times, words: `preview/s5-sheet.png`. S5-3 picture 10 comes back after the blink (16.30 to 16.90).
**Weak or different from the plan**
- S5-3: his head is about 42 % and the push 1.05 (accepted). His knees and thighs show at the bottom. His hand ends on his thigh inside the frame, not out of it.
- S5-3: a small gap of navy handle stays between her lower fist and his hand. Her brows do not move when she smiles.
- S5-3-05: his line runs to 14.38, so he still speaks while her first hand is on the handle.
- S5-2: picture 1 is held; 2 only for 7.80 to 8.00 (arms move, body still). Batting not tested on a stranger.
- S5-1a: she is a little larger than planned, his face is small, so the half mouths are subtle. S5-1b: the grey desk fills much of the lower half.
- Made in code: his left thumb (1a, 1b), his right thumb in S5-3-09b, 10 and 11 (thin), the light falling off downward in S5-3 to match S5-2.
**Checked:** hands and faces zoomed at 1x, all stills at 1/8 size, Studio loads all 40. Inside each shot the areas that should not move are the same (only her floor shadow moves in S5-2). S5-3 wall is a little redder than S5-2's (217,149,109 against 215,159,121).
**Not checked:** anything in motion, lips against the sound, the joins to scenes 4 and 6. No rough sequence sheet was made first.
**Layers (`work-s5/`, 1x 941x1672; enlarge the finished frame, not the layers)**
- S5-1a, S5-1b, S5-3: use the whole stills in `frames/`, they register to the pixel; dissolve or swap. In S5-1a-4, 5 and 9 his head and shoulders move, so keep those changes short. All of it is built by `film.py`.
- S5-1b: `layers/s51b-base.png`, over it `s51b-empty.png` (empty door), then one of `stand`, `arm`, `turn`, `pass`, `out` (her) or `sink1` (him; `sink2` is out). They have his first face only, she has no mouth there (use the stills), and they differ a little from the stills at some edges (up to 26 of 255), so do not mix them with the stills in one move.
- S5-2 (all 1022x1816, larger for the push): `plates/s52-plate.png`, `layers/s52-ready`, `-swing1`, `-swing2.png`, each with its `-shadow.png` (a grey matte that darkens the floor). Frame = plate[72:1744, 40:981].
- S5-3 bat: `layers/s53-bat.png` (upright), placed by `bat53.py`. Upright in 01 to 03m, leaning 3.5 degrees to her from 04 on, turned about its toe at film x 502, y 1740 (below the frame).
**Fixed after the check** (all 3 A, all 6 B, part of C10; 6 new images, the rest in code)
- A1, A2 as ordered. A3: nose and flat mouth in S5-1b-1, 2, corners down in 3. B4: brows of the snap down and together in S5-1a-4, 5, flat again in 6. B5: patches 35 % toward his skin, crease kept. B8: wider closed smile, lower lids up.
- B7: one bat layer with sloping shoulders. B9: new stills with o (open), h (half), s (shut), m (her mouth). B6: 04b (at 13.55, my time) and 09b (at 15.62, my time). C10: sliver and spur gone, nail on his left thumb.
- Looked at 300 px wide: S5-2-1 reads as a stance to me, but I know the story; S5-3-07 to 10: she happy, he sad.
- Still weak: 03 to 04, the bat can turn on its layer but his forearm has no drawing between, so keep that change short. His thumbs in S5-3-09b to 11 are thin. S5-1b-3: her mouth is tiny. Eye patches in S5-1a unchanged, now a little stronger than S5-3's.
- C10 left as it was: ribbon cut by the right edge, solid desk side, no water glass, her hand off the jamb in S5-1b. Nothing seen in motion or with the sound.
**Video round 2: two new drawings** (6 new images)
- S5-3-05b (14.25, my time): her RIGHT forearm half way up, hand open, thumb and four fingers, his mouth shut. Fingertips pass just in front of the handle's edge. Against 05s only that arm and the strip it uncovers change; the fold under her left sleeve goes here, as in 06. The cue sheet lets his line run to 14.38: if his voice is still open at 14.25, take the mouth of S5-3-05 (his head is the same pixels).
- S5-1b-4b (4.60, my time): she passes, weight on the front foot, ball in her LEFT hand. The front foot stands where it stood in 4 (heel 4 px further back, toes 3 px further forward, 941 wide): keep 4b short. Layer: `layers/s51b-pass.png`. No contact drawing between 4b and 5: 5 is the next contact.
- Not checked: both in motion. The other 38 stills are unchanged.
