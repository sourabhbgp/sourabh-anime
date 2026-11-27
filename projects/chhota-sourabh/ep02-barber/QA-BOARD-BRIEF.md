# Visual QA brief: ep 02 storyboard frames (read-only)

Do not call the advisor. Change no file except your output. Board frames: `board/frames/S1-*.png` (21 panels, order in
`board/konte.json`). Plan: `SHOTS.md` (cameras, hands, face plan F1 to F15), `STORY.md`. Refs: `board/frames/S0-*.png`.

Sourabh's notes so far (2026-11-27), now rules:
- The brush NEVER touches the boy (not his face, neck, ear, cape). S1-06a is being removed for that.
- Eye-lines: when he looks at something, both irises point at where it is drawn IN THAT FRAME (pupil-line test).
  S1-03a reads as "looking down", not at the brush bottom-left.
- The barber's arms must connect to his body: S1-04a has a giant hand with the brush coming from the bottom-right
  corner with no visible shoulder or sleeve link ("some hand emerging from some other place").

Open EVERY frame at full size (crop and zoom on faces and hands). For each frame check:
1. Eye-line: what should he look at (SHOTS.md), where is it drawn, do both pupils point there?
2. Barber arms: each hand traceable to a sleeve and the barber's body at picture-right; size right for the camera
   distance; five fingers; kada + red thread on the LEFT wrist only; RIGHT hand holds the tool; no third arm.
3. Brush: never touching the boy; same size and look as `S0-brush.png`; in the right place (bottom-left on the
   counter when put down).
4. Boy: gold eye on picture-left when he faces us; hands hidden under the cape; hair map same as `S0-boy-barber.png`;
   the face matches that beat's face (F-number) and reads at phone size (shrink to 360 px wide).
5. Continuity with the frame before and after: head position, cape, chair, light, the barber's stance, set.
6. Anything odd: extra limbs, broken objects, text, floating parts, a wrong scale.

Write `reviews/QA-BOARD-VISUAL.md`: a table, one row per frame: PASS or FAIL, and for FAIL the exact problem and the
exact fix in one line each. Faces you are unsure about: mark `FACE?` (the orchestrator judges). Then a 3-line summary.
