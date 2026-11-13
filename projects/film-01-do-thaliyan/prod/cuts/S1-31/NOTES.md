# S1-31 NOTES (CAM, built by the wave 2 cut builder)
- Start 2026-11-13 20:21:47, end 2026-11-13 20:23:41.
- Images: 0 of 0 budget (no Codex). Plate = Real-ESRGAN 2x of the master. Code: build.py (shared, one file builds both: `prod/lib/py prod/cuts/S1-31/build.py S1-31`).
- Method: CAM. Focus = the still plate and the slow light. Push + drifting leaf-shadow multiply layer (code, soft, falls from upper left, drifts slowly) + one faint glint sliding along the top rim of the plate (7 slide keys, fades in and out).
- cutcheck: PASS (all rows). Eye check on strip + 1:1 crops: plate, lota, wet ring, mats exactly as the master; no figure, no toes, no hem.
- Open: S1-41 card says "mist thinner than S1-26"; S1-26 has no build yet, so no extra mist added (the painted mist stays as is). The glint is subtle at phone size.

## Round 1 (fixer, 2026-11-13, row 4 of `prod/cuts/check-F2F5.md`)
- Output `render/cuts/S1-31.mp4` (53 f). cutcheck PASS on every row. Build unchanged: `prod/lib/py prod/cuts/S1-31/build.py S1-31`.
- Glint rebuilt: clipped to the plate's rim band and travelling along the rim's own ellipse. Rim measured on the plate
  (radial luminance edges at 12 angles): centre (1359.5, 853), outer edge r 166 (x) and 0.89 r (y), bright lip band r 158
  to 166. Per drawn frame (on twos, 27 RGBA states in a 380x200 box): a soft spot 16 px along the rim x the ring mask
  (1 px soft edges, nothing past the rim), from upper left over the top to upper right, fading in by f8 and out over the
  last 12 f. The old flat dash (`assets/glint.png`) is gone; S1-41 is untouched (no glint).
- Look: `chk-glint.jpg` (2x, f6 14 26 38 46) and 1:1: the glint stays on the steel rim in every frame, never on the mat.
  Subtle at phone size, as before.
