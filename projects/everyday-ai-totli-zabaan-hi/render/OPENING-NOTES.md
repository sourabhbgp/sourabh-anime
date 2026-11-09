# Opening v3: crane down through the canopy (2026-11-09)

The plan is in `board/DIRECTOR-OPENING.md`. Renders: `render/s1s2-polish-P10.mp4` and `render/s1s2s4-old-J5.mp4`
(P10 + O3, audio J3, 90.03 s, the same length as J4).
Code: `build/s1redo/opening/` (`prep.py` builds the layers, `rig.py` is the camera, `gate.py` and `masks.py` run the
flicker gate). `make_s1p.py` replaced only the "opening (2026-11-09 v2" block and moved `DIP` outside it.

## Drawings (Codex, 6 images, weekly limit at 94%)
All are in `board/chatgpt/s1-opening/`.
- **D1.png** is the exterior master: the S9/K-open-house design, about 6 m up, looking down about 30 degrees. The window is
  now 3 tall panes (the middle one is half the width and nearly 9:16). The panes are flat #00FF00. Upscaled with ESRGAN x2 (`D1-x2`).
- **D2.png** is the near exterior, redrawn sharper from a crop of D1 (`D2-ref.png`). Upscaled with ESRGAN x2.
- **D3-raw2.png** is K-03t1__closed outpainted in place, wider. **D3v-raw.png** is the same, taller (ESRGAN x2).
  D3-raw.png was a first try that redrew the room. It is not used.
- **D4-leaves.png** is the canopy, transparent.

## Layers (`build/s1redo/opening/`)
- **W1**: D1 x2 with the panes keyed to alpha and the green unmixed and despilled. The key matte matches the fitted
  pane quads at IoU 0.995.
- **W2**: D2 warped into D1 coordinates (x4) by a homography on the 12 pane corners. The residual is max 0.77 D1 px,
  mean 0.43. A low-frequency gain map matches its colour to D1: wall mean BGR goes from 100.7/126.4/196.8 to
  83.9/113.9/190.5, against D1 at 84.8/114.1/190.6.
- **D3**: the room plate, 1800x2700 in K px. K-03t1__closed is pasted pixel-exact, with a feather only in the outer
  20 px that shot 0 crops off. The outpaint seams are aligned with dense flow and colour gain. A second fan canopy
  drawn by the outpaint was painted out. For each lip-flap mouth, the plate swaps in that K mouth drawing.
- **Leaves**: a screen layer that rises out by about 1.5 s. It scales from 1 to 1.3 and the blur goes from 9 to 3 px.
- **Glass**: a sky reflection at 15% over the panes. It fades out while the camera clock runs from 0.40 to 0.70.

## Rig (one clock for all layers)
- The clock L runs from 0 to 1. Speed is a + b t up to 2.4 s, then it brakes to 0 at 2.90 s (smoothstep). L(1.5) = 0.35.
- Each layer's log zoom is its depth factor times the clock: the room is 1x (1.18 log), the wall is 1.84x. The anchors
  glide to the frame centre, the wall's as (1-L)^2 and the room's as (1-L).
- `gcorr` maps the landing pose onto make_s1p's shot-0 framing. At 2.90 s the room plate gives K-03t1 at exactly
  that framing (mean diff 0.58 against shot 0), and shot 0 itself plays from 2.90 to the cut at 3.27.
- Window width: 0.37 W at frame 0 (centre at x 401, y 898), 0.81 W at 1.5 s. The panes leave the frame between
  2.2 and 2.37 s, and the wall layer is dropped at frame 71, once the middle pane covers the whole frame.
- D1 to D2 blend: 1.30 to 1.70 s, 12 frames, smoothstep, so opacity changes at most 0.125 per frame. It starts only
  once D2 overfills the frame by 24 px or more, so no black border can show. D2 is registered on the window corners
  and sill, so only the wall texture dissolves.
- Mullions: the mother's face always stays right of the left mullion, and the son's face left of the right one (frame
  by frame numbers in `rig.py`). No mullion crosses her eyes.

## Gate (frames 0 to 3.4 s, full size; `gate.py` with per-layer masks)
- Frame-to-frame MAD is a smooth curve: 8.6 at the start, about 19 to 24 through the blend, a peak of 31.5 at
  2.1 s (the wall leaving), then down to 0.03 at 3.27. The largest step between frames is 3.7.
- Room-only registration over 86 frames: the scale rises steadily from 1.0018 to 1.0266 per frame, then eases to
  1.0011. There are no reversals, and the residual is at most 10.
- The rig's own curves: wall zoom at most 4.66% per frame, room at most 2.63%. The largest second difference is
  0.00065 (wall) and 0.0026 (room, at the 2.4 s brake).
- Blend 1.30 to 1.70 s: brightness moves at most 0.93 per frame. Whole-frame residual climbs smoothly from 3.5 to
  7.3 with no spike, and room scale stays smooth. The wall residual rises from 9 to 15 while the leaf-shadow texture
  dissolves.
- The gate flagged these. None is a flicker:
  - **Brightness +3.7, +5.9 and +2.7 at 2.27 to 2.33 s.** This is the dark window frame and the sill leaving the
    frame at 4.6% zoom per frame. Brightness rises in one direction only (130 to 143) and MAD has no spike.
  - **Wall scale second difference at 2.10 to 2.23 s.** By then only thin strips of the frame are left, and ECC on
    them cannot fit a scale. The rig's own wall curve is smooth.
  - **3.30 s.** This is the planned cut to the tray close.
- Frames checked at full size: the blend frames show no doubled mullions or edges. A green fringe on the D2 mullion
  edge was fixed with a stronger despill. No black borders, freezes or black frames (freezedetect and blackdetect on
  J5).
- Not fixed:
  - A faint seam where K meets the outpaint, at the top-left of the ceiling. It shows only around 2.0 to 2.6 s while
    the room is still zooming.
  - The son's lip flap shows once the room is large (2.0 to 2.45 s). It follows his line, as in shot 0.
