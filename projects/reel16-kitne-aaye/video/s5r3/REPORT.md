# r4 (2026-12-22): `S5-r4-sound.mp4`, `S5-r4.mp4`, the current files. He is cut in at frame 67 (2.23), so she is never on the floor there; the rice (231 to 305) is cropped 1.15 > 1.28, face, hand and whole plate always in. The other 535 source pictures are identical to r3 (`work/prove_r4.py`); in the mp4, frames 17 to 66, 69 to 101 and 184 to 230 are the same pictures compressed anew (43.6 dB or better), the rest decodes bit for bit. Same sound stream, 0 flashes. Weak: at 10.17 the plate stands 3 % from the right edge, under Instagram's buttons; his foot leaves the picture. Old weak spots 2 and 4 (size of his eyes) are solved; `strip.jpg` is still r3. Rebuild: `work/build_r4.py`.

# Scene 5 with the push, round 3 (2026-12-22): `S5-r3-sound.mp4` (sound s5-r4), `S5-r3.mp4`, `strip.jpg`. 612 frames, 20.40 s
**Weak spots first**
1. **Nobody has watched it play or heard it with the picture:** I looked at frames and measured. No independent QA, no fresh viewer.
2. **2.23 to 2.30:** the hook's last two frames already show her on the floor with the plate in the air. The plan wanted no picture of her there. Taken unchanged, as briefed; cutting to him 2 frames earlier would remove it.
3. **0 to 2.30 has no slow push** (the hook has none): single frames stand up to 0.1 s; at 1.20 to 1.50 only her mouth moves.
4. **The rice, 8.20 to 9.50:** only the push moves. The fingers close in one step (forearm about 25 px). He is 54 % high, so his eyes at 9.50 are small on a phone.
5. **She gets up in 4 drawings** (5.20, 5.40, 5.50): her head goes right, then back left; the loose hair is tidy from 5.50. She is drawn slightly softer until then.
6. **Door leaf:** one long panel up to 10.20, several panels and a handle after it (old S5-2). Not changed.
**Built:** 0 to 68 = the hook's own frames. 69 word ends, 72 mouth shut, 76 eyes wide (clang at 73.5). 102 the hand trembles, 128 his eyes go to her. 135 she sits, 147 his eyes up, 156, 162, 165 she rises, 177 goes, 189 gone; **empty door 1.40 s**; breath out 190 to 212, eyes shut 219. 231 fingers open, 246 closed on the grain, 285 only his eyes lift. The 5-2 arm move is out. Push in every picture from 2.30.
**Made in code:** half mouth at 2.30, half lids at 9.50, ball green in her walk. Old sharp S5-1b stills under the new desk and spill, so nothing changes sharpness.
**Desk:** the hook's narrower desk does not jump into picture 2 (closer camera, about 30 of 640 px wider at the corner).
**Checked:** 0 flashes, no black, no doubles seen; 3 frames round the four new cuts, and the first frames after 10.20 and 13.10; the hands of each new picture enlarged, the hook's hands on a smaller sheet. Frames 306 to 611 decode bit for bit like old 201 to 506. Sound offset 0, -15.9 LUFS. `dropout_scan` flags 103 to 126: the trembling hand. Colour: matrix bt709, primaries and transfer untagged, as in the old scene and the hook.
**Rebuild:** `work/prep.py`, `work/render.sh`, `work/build.py encode`. `video/film/` not touched.
