# Brief: smooth the ending pull-out from the room to the house (reel eight)

Work in `projects/everyday-ai-totli-zabaan-hi/` (P). Write only new files under `P/build/fix-ending/` and `P/render/fix-ending/`. Never edit existing files, never git commit.

## The problem (Sourabh)
In `P/render/film-FINAL5.mp4`, the ending (about 150 s to the end, 165.97 s; the narrator plays over it) pulls the camera out of her room, through the window, to the house. It is NOT smooth: the room wide, the window shot and the house are joined by dissolves, so two drawings blend and it looks doubled and flickery. The opening of the film (0 to about 3.3 s: the crane down through the canopy into the window) is perfectly smooth. He wants the ending exactly as smooth, with no flicker and no visible blend between frames.

## How the opening does it (study and reuse this method, in reverse)
- Notes: `P/board/DIRECTOR-OPENING.md` (section "Drawings: layers, never a blend of the room"), `P/render/OPENING-NOTES.md`.
- Code: `P/build/s1redo/opening/` (prep.py, masks.py, rig.py, gate.py, geom.json) and how `P/build/s1redo/make_s1p.py` uses it.
- Principle: the room is ONE plate seen through a window HOLE cut (alpha) in the exterior plate; one camera clock; no crossfade between two drawings of the room.

## The current ending
- Builder `P/build/make_s78n2.py` (end section: S8-10c wide, S9-window, S9-house; one log-zoom pull-back clock G; dissolves wide->window and window->house; fade to black). Plates in `P/board/chatgpt/s8-final/` and wherever S9-window / S9-house load from (also `P/build/final/g-S9-*.png`).
- FINAL5's tail is FINAL3's tail shifted (see `P/render/FINAL5-EDL.md`, and `P/build/final5/`).

## What to build
- One continuous eased pull-back, the mirror of the opening: inside the room -> through the window frame -> out to the house, the people visible inside the window throughout, as one camera.
- Layers, not blends: cut the window glass of the exterior plates (S9-window, S9-house) to alpha and show the room plate (the wide, matched in scale and position) behind the hole. If the two exterior plates must hand over, do it where they align exactly (registered on the window corners), so nothing doubles.
- Same length as now and same timing of the narrator: picture only; keep the fade to black at the end.
- No new drawings, no video models, no image generation. If one is truly needed, stop and describe it in the report instead.

## Deliver
1. A re-render of exactly the FINAL5 stretch you change (same frame count, 1080x1920, 30 fps).
2. `P/render/fix-ending/film-FINAL5-ending.mp4`: FINAL5 with only that stretch replaced (copy FINAL5's audio stream as is).
3. Checks: flicker scan (0 flash frames), per-frame luma and a frame-difference curve over the whole move (smooth, no spikes), a contact sheet every 0.25 s, the window edges never show a seam or a doubled figure.
4. Final message: what you did, the replaced frame range, checks, anything not possible. Short, plain English.
