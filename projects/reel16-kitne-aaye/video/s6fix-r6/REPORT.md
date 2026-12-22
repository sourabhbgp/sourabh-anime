# Fix A, Papa's mouth, film r6: done in code, 0 image calls
**Weak spots first**
1. **Kneeling, at 200 px wide:** his mouth is only about 3 px high there. It reads as a grey mouth under a dark moustache, but the thin skin line itself is lost; it shows at full size.
2. **131.6 to 132.8:** the inside is brighter red than at 131.0, because the black at the back of the mouth is gone. The tongue is about the same red. Judge it once in motion.
3. **131.37:** the lips still part from one frame to the next, as in r5 (timing not touched); now the red shows at once. Nobody has watched it play in real time.
**For the join (silent, 1080x1920, 30 fps, bt709):** `S6-4b-r6.mp4`, 78 frames, in place of `S6-4b-r3`; `S6-6-r6.mp4`, 270 frames, in place of `S6-6-r2`. Same cuts.
**What changed:** inside the old black opening only: a line of skin under the moustache, a thin ink line, dark red, tongue. Outline, size, moustache, eyes and brows stay. One painted mouth for close and standing; the same change laid on the six falling and kneeling drawings.
**Grey values in black and white:** moustache about 20 to 41, mouth was 11, now about 50 (back) to 95 (tongue), skin line about 130 (measured one colour step before the final; the final tongue is slightly darker).
**Proof:** all 348 frames rendered old and new. S6-4b frames 0 to 35 identical; 36 to 77 and all of S6-6 differ only in a box round the mouth (at most about 215 x 100 px). Before the encode; the clips are encoded anew with the old settings. No black frame, no new jump between frames.
**Look:** `phone-200px-old-new.jpg` (two rows old, two rows new), `mouth-close.png`. Code: `work/mouth.py`, `last.py`, `end.py`, `render.sh`, `check.py`.
