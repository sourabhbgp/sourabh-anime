# Face and hands QA: p3-v6-draft-1.mp4

Video: `out/v5/p3-v6-draft-1.mp4`, 33.1 s, 1080x1920, 30 fps (993 frames). Method: every 3rd frame (331)
pulled at full res; her head cropped and viewed at about 2x (brightened 1.4 to 1.6x); every frame (not every 3rd)
pulled for 6.3 to 24.0 s and 24.0 to 30.2 s and measured for eye-region change to find dissolves and panel swaps.
Crops of bad frames: `reviews/faceqa-p3-v6/`.

## Verdict: FAIL

One blocking defect type: **cross-dissolves between drawn face panels**, which give doubled or ghosted eyes, lids
and brows. Worst case: the lying close-up, 26.65 to 28.15 s, where the eyes look doubled for 1.5 s. The phone shots
(0 to 23.8 s) are clean.

## Per shot

| # | Time | Shot | Result |
|---|---|---|---|
| A | 0.00 to 3.40 | Over-shoulder insert, dialing | PASS. Phone in her right hand, 5 fingers, bangles, diya in left hand |
| B | 3.50 to 6.30 | Wide, sitting on step, phone at ear | PASS. Single panel, bindi present, no seam, no haze. Phone in right hand at right ear |
| C | 6.40 to 20.00 | Medium close, the call | PASS (face). Panels swap hard at 8.93 and 10.50 (clean cuts). Mouth flap 10.5 to 20.0: no rectangle, no seam, lips match the light, bindi and nose ring are always there, eyes stay fixed while the mouth moves. See smile note below |
| D | 20.10 to 20.80 | Insert, call ends | PASS. Right hand, thumb on key, screen goes dark |
| E | 21.00 to 23.80 | Head down, eyes lowered | PASS. Clean single panel, no haze. Phone in her lap under her right hand |
| F | 23.90 to 24.75 | Wide, lying on charpai | PASS with a note. Face clean but very small. The mouth is a short line half hidden by her hand, so on a phone it barely reads |
| G | 25.00 to 29.70 | Medium, lying, eyes close | **FAIL**. Dissolves between open and closed eye panels. The leaf crosses her face |
| H | 30.00 to 31.60 | Diya close-up | PASS (no face) |

## Bad frames (exact)

1. **24.77 to 25.00 (frames 743 to 750): two faces overlap.** The wide lying shot dissolves into the medium lying
   shot, so the big face and the small face are both visible at once (`01_t24.80`, `02_t24.90`). Fix: hard cut, or
   a dip through dark.
2. **25.80 to 25.87 (774 to 776): ghost iris under the closed lids** in the open-to-closed swap (`03_t25.83`).
3. **26.10 to 26.20 (783 to 786): doubled brows, lids and irises** in the closed-to-open swap (`04_t26.13`).
4. **26.65 to 28.15 (about frames 799 to 845): slow cross-dissolve from open to closed eyes.** For about 1.5 s
   both eye drawings show at once: irises under half-transparent lids, double lid lines and double brow edges
   (`05_t26.73`, `06_t27.07`, `07_t27.40`, `08_t27.77`). This is exactly the "doubled eye lines" failure. Fix: hard
   swap the panels (open, then a drawn half-closed panel if needed, then closed). Never fade between two face
   drawings.
5. **27.40 to 28.90 and 29.60 to 29.90: a falling leaf crosses her face.** It passes over her brow and bindi
   (28.0 to 28.5) and then her cheek next to her eye (29.8) (`09_t28.20`, `10_t29.80`). It is a bright, unlit green
   in a night shot, so it reads like a sticker on her face. Fix: route the leaf away from her head, darken it to the
   scene's light, or drop it.
6. Minor (a face dissolving over an object, not over another face): 29.73 to 30.07 (lying face over the diya
   close-up, `11_t29.90`), 20.83 to 21.03 (face over the phone insert, `12_t20.90`), 3.37 to 3.47 (face over the
   dialing hand, `13_t03.40`). These pass if the dissolves are a style choice. A hard cut would be cleaner.

## Smiles (tension check)

- 6.40 to 8.90: a warm closed-mouth smile with worried brows while she listens to the happy call. It is close to
  the script ("a small smile, for them") but reads softer and happier than tense. Borderline: your call.
- 10.50 to 20.00: a brave smile showing teeth on the closed mouth shapes, which ends in the breaking smile at
  20.0. This is intended. OK.
- 25.90 to 26.10 and 27.80 to 29.70: the closed-eye lying panel has a soft, content smile. It reads as peaceful
  sleep, not tension. Flagged for taste. If the beat should hurt, use a closed-eye panel with a neutral or sad mouth.
- There are no random or bright grins anywhere.

## Lying-shot framing

- Wide (23.9 to 24.75): her body plus the charpai fill about 0 to 71% of the width. Her body runs off the LEFT edge.
  The right third (diya, yard) is open.
- Medium (25.0 to 29.7): she fills about 0 to 68% of the width (head and pillow end near x 735 of 1080). Her body
  again runs off the left edge. The right third (diya, wall, plant) is open.
- Neither shot fills the frame edge to edge. Both bleed off the left edge only.

## Other checks

- Pasted features, mouth rectangles or seams: none found in any face shot (mouth crops checked at 2x at
  14.2, 17.2 and 18.9 s).
- Bindi: present in every face frame. Nose ring: present in shots B and C.
- Glow or haze on the face: none.
- Phone hand: always her right hand (A, B, C, D). In E it sits in her lap under her right hand.
