# Scenes 6 + 7 v2: the full motion pass, drawn in-betweens, "Chal hat!" option A (worker vid67, 2026-11-17)

`S6S7-v2.mp4` (24 fps) and `S6S7-v2-30fps.mp4`, 1080x1920 H.264 + AAC 48 kHz stereo, scene t -0.35 to 20.99 (21.33 s),
on the CURRENT mix `audio/S6-S7/S6S7-FINAL-music.wav` (19:22: "Chal hat!" option A, take chalfun-3). `S5S6-join-v2.mp4`
= Scene 5 v2 + this, as v1's join. Builder `build_s6s7.py --no-moves --tag v2`; motion layers `layers_s67.py`; drawn
in-betweens `inbetweens/` (`composite.py`, `composite2.py`, states + boxes.json); charts `work/charts-v2.json`.

## What changed from v1

**1. The full motion design pass (`layers_s67.py`, as rich as Scene 5 v2; nothing on faces, no wind, no part warps).**
- Lane (S6-01): 12 drip sources (eaves, vines, the tree, the gate bars): a bead swells, falls under gravity with a
  streak, then a splash crown with two droplets on the pavement; 7 puddle ring sites (double rings); the kneel-spot
  ripple in three rings on his step (1.5); the lamp and streetlight reflections running and glinting (three drifting
  fields); the porch lamp, a pillar lamp and the streetlight breathing with a halo; three birds gliding in and settling
  into the tree.
- Threshold (S6-02): 6 drips off the porch eave and the plants with rings on the wet porch; the porch shimmer; the lamp.
- Hall (S6-03, S6-04): drips past the open door with splashes; the porch lamp seen through the door breathing.
- Kitchen (S7-01, S7-03a, S7-02): the blue flame flickering per tongue and its light flickering on the stove, the
  kadhai and the tiles; the kadhai steam in two layers (dense wisps + thin long curls); the bulb breathing with a warm
  halo; clouds drifting in the small back window's evening sky.
- Last wide (S7-03x): 8 drips off the porch slab, the window slab and the vines (one at 19.79 on its sound), 6 ring
  sites (one at the kneel spot), the reflections running, the porch lamp and the far streetlight breathing, the warm
  window breathing and spilling a little light on the wall below it.
- Every layer is undone inside a soft mask on every face (`FACES` in `layers_s67.py`).

**2. Drawn in-betweens (Codex edits of crops, moving parts only, backgrounds and faces from the approved plates; the
video-model run was stopped by the orchestrator, `moves/READY.md`: no model moves exist).**
- Walk (S6-01): two drawings of him on Scene 1's clean lane (one third, two thirds of the way, gate closed, his
  reflection with him) at 0.80 and 1.30, the gate drawing (S6-01b) at 1.80 for the latch (1.95). Replaces the dip.
- Feet (S6-02): his left foot slipping out of the flip-flop on its sound (3.15).
- Reach (S7-01): his hand darting to the kadhai and her ladle lifting at 10.40 (the reach sound), the tap drawing
  (S7-01b) at 10.73.
- Bite (S7-01): his hand up out of the kadhai (11.42), the potato at his lips on the bite sound (11.58), down to his
  chest (11.92, as S7-02a), her ladle back to stirring.
- Lean (S7-02): two in-betweens (2 frames each) instead of the a > b jump at 13.6.
- NOT added: the turn keeps its cut inside a blink (clean); her head onto his shoulder keeps the cut (the drawn
  in-between left a fragment of her old cheek against his jaw: a double image, dropped).

**3. "Chal hat!" option A, re-charted on the new stem:** ee 10.96 (ch), aa 11.01 to 11.32 (cha, al), closed in the gap
11.37, aa 11.45 (hat), slight 11.59, closed 11.68, the t 11.78, smile 12.02. His lines, the laughs (each take's level as
the mix placed it) and the blinks (7.3 smile, 8.4 turn) as v1.

## QA (quick, as asked: joins, the mouths around "Chal hat!", the moves)
See the end of this file (appended after the render).
