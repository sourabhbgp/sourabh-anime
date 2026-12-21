# Layers of S6-4, close-up (round 2). Plate 2508 x 2840 = 2 plate px per px of the approved 1254 px pictures
Order, back to front: `bg.png` (opaque) > `cloth-under.png` > `neck.png` > `cloth-front.png` > head. BGRA, not premultiplied. Skin undrained.
- `K0..K3.png` (2508 square, plain grey ground): K0 happy, K1 mouth opens, K2 eyes dead, K3 smile gone. K3 = the approved third face, only its white eye lights are now the small dim ones of K2. Outside the face polygon all four are the same pixels.
- Head = `matte(K) x head-mask.png`, cut out anew per drawing (cheek and chin line move with the mouth); neck skin comes from the same K through `neck-core.png`. `head.png` = K0 ready cut. `features-0..3.png` = the face region only. `head-no-features.png`: leftovers of the far brow and under the nose lie under any features you paste.
- Shoulders up = both cloth layers move UP together, 44 plate px (22 source px). At the end of 4a they are up and stay up.
- **Camera:** `cam(f)` in `video/s6face-r2/work/build.py`: frame px = (source px - (x0, y0)) x z. 4a: z 1.260 to 1.422. **4b starts 2 % closer: z = 1.450**, eyes (627, 463) at about 38 % down, left hair edge (198) about 63 px in. The ground moves 0.55 of the push.
- 4a ends at: skin drain 0.33 (`grey`), lower lip at rest (K3), no blink.
- New faces for 4b: `../faces.py` (names s5, s6, s7 of refs/door) > realesrgan 2x > lock to the same glasses as in `../keys.py` > `matte`. Remake all: `../layers_r2.py`, run from `board/work-s6-4/`.
