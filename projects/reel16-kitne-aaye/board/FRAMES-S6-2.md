# S6-2 (door at night) and S6-3 (morning, up to the palm): stills, round 1, by r16-pass
20 stills in `board/frames/` (S6-2-01 to 08 with 07h, 07o; S6-3-01 to 07 with 03b, 07h, 07o), 1882x3344, all "to review" in Studio. Sheet: `board/preview/s6b-sheet.png`. 28 images made. Extra: 03b (empty hand waits, ball falling), h = half mouth, o = round mouth.
**Weak spots, look here first**
1. Papa stands side-on (as `papa-b-t1`), not in the three-quarter back view of sheet bodies b, c, d. In the morning he is seen down to his bare feet.
2. Palm on the door shows the BACK of his left hand, thumb to picture right; the sheet has it edge-on. Little finger is whole and separate.
3. Places differ from the plan's table (across, down in %): night knuckles 69, 31 (plan 72, 32); night ball 58, 50 (64, 56); night end hand 46, 41 (66, 44); morning ball 51, 43.5 (60, 51); morning waiting hand 42, 37 (61, 42); palm 65, 31 (66, 32).
4. The waiting left hand is close to his chest to leave the ball's path free; in 03 the ball still passes only about 2 % of the width from its fingertips.
5. The ball has no spin and no shadow on the door. S6-3-05 has a stronger hand shadow than 04 and 06: it may flash, soften it if it does.
6. No handle, bolt or hinge is drawn. At night his forearm crosses the door's edge at handle height; in the morning that spot is bare in 01, 02, 03 and 07.
**Layers** (`board/work-s6b/layers/`, 1x 941x1672, full frame; the 2x stills are about 3 levels of 255 brighter, so do not mix 1x layers with 2x stills without matching)
- Night: `S62-under` (room, man smiling, no left arm), then `S62-arm-{up,third,twothird,low}-shadow` (multiply), then `S62-arm-{same}`. Morning: `S63-under`, `S63-left-{wait,half,near,palm}-shadow`, `S63-left-{same}`; toss: `S63-02-lift` / `S63-02-empty` (whole picture without ball) with `S63-ball` on top; `S63-right-{lift,empty}` = the right arm alone.
- Faces have no layers: take them from the stills (S6-2-02, 03, 07, 07h, 07o, 08; S6-3-02, 07, 07h, 07o); the head is locked. Rebuild all: `film.py`, `up2x.sh`, `sheet.py`, `put_frames.py`.
**Checked by me:** hands at full size, faces small, room and body identical outside arm and face, left-arm layers rebuild the stills (3 stray pixels at most). **Not checked:** motion, lip sync, sound, a fresh checker's eye.
