# Layers of S6-4 (his face), for S6-4a and S6-4b. Plate 1882 x 3344 = the frame before the push (frame px x 1.7426)
Order, back to front: `bg.png` > `collar-inside.png` > neck (part of the head picture) > `body.png` > head. All BGRA, not premultiplied, except K and bg.
- `bg.png`: 20 % larger than the plate, plate origin at (188, 334). White wall, green almirah, edge of the door frame; from S6-3-01, out of focus, nobody.
- `body.png`: kurta and both arms, one piece, 80 px longer at the foot. Shoulders up = the whole layer (with `collar-inside`) moves UP: 37 px = the 3 % of the sheet. At the end of 4a it is up, and it stays up.
- `K0..K3.png`: the locked head on plain grey, whole. K0 happy, K1 the mouth opens, K2 eyes dead, K3 smile gone (approved third face). Outside the face polygon all four are the same pixels.
- `features-0..3.png`: only the face region of each K. `head-no-features.png`: hair, ear, glasses, nose, neck (jaw line of K3); leftovers of the far brow and of the moustache under the nose lie under any features you paste.
- **How to use for 4b:** make the new faces with `../faces.py` (refs/door names s5, s6, s7), lock them to the same glasses with `../keys.py`, then `../layers.py`; `video/s6face/work/build.py` has the point-to-point change (`pair`), the skin drain (`grey`) and `figure(f)`.
- **4a ends at:** push 1.06 round the point 43 across, 29 down (background moves 0.6 of it); skin drain 0.33 (the sheet's third face is 0.2, its next one 0.5); lower lip at rest; shoulders up.
- Remake all: guide.py, faces.py, realesrgan 2x of c/f0..f3 and body-3, keys.py, layers.py. `.venv-parler/bin/python`, from `board/work-s6-4/`.
