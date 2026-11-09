I've built `render/s6-G3.mp4` (24.00 s) and `render/s1-s6-G3.mp4` (136.90 s, 4107 frames), with the script in `build/make_s6_g3.py` and G3 notes in `render/G1-NOTES.md`. The camera pushes in from 2.6 s to a full close at 4.0 s; at the close the side bezels are out of frame and the top and bottom strips are 6.3 to 7.5 %. F3 is now a Real-ESRGAN x4 upscale and the tape is rendered at about 1:1, so it stays crisp. Audio and the join are unchanged. I checked frames as stills and the lip flap works; I haven't watched it through.

Weak spots:
- **Dark side bars:** from about 3.0 to 3.8 s they show beside the tape picture, because it's an upright picture on a wide screen. It reads as a screen, but isn't true to a real camcorder tape.
- **Crossfade:** F2's lit screen still lines up with F3's only in position, not in size.
- **Bezel strips and pull-back:** the strips are plain, with no screw or finger. During the final pull-back the bottom strip grows to 9 %, slightly over the 8 % limit.
- **T3 framing:** late in the shot the child's left knee is only about 20 px inside the frame edge.