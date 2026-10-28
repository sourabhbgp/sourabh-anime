# Code-drawn anime frames (Grease Pencil, headless)

Full log: `lab/draw-test/NOTES.md`. Tools in `lab/draw-test/tools/` (gp_render.py takes stroke JSON, gives PNGs).
Run: `/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python script.py`.

## Tool choice
Blender Grease Pencil v3 is the only open-source option fully scriptable headless with real variable-width
strokes and fills. OpenToonz/Krita/Pencil2D need a human in the GUI; Synfig is puppet-like; potrace is a helper.
GP 5.2 gotchas: fills render only with a non-zero `fill_id`; draw in XZ facing a front camera; add `opacity`
and `hide_stroke` attributes yourself; turn off `layer.use_lights`.

## What works
- **Drawing from scratch:** clean but mascot level. Not for the hero.
- **Tracing our key (the useful path):** dark-line mask, skeleton to centrelines, width from the distance
  transform, chain through junctions, smooth, resample 3 px, taper ends, drop specks < 20 px.
- **Paint from a model sheet, not from pixels:** palette per region (base, one hard shadow, highlight), line
  weights (silhouette > inner > detail), designed hair shine fixed to the head, designed eyes (iris in hard steps,
  catchlights fixed to the iris), shadow rules. Example: `model-sheet-example.md` (+ `lab/draw-test/model-sheet/`).
- **Animate by editing matched strokes:** blink = skin eyelid layer sliding down plus one tapered lash line
  (never leave the old lash or eye outline: it reads as a monocle ring); head = rigid group rotation about the
  neck; hair = per-lock spring rotation about each root, tips lag 1 to 3 frames; mouths = 5 shapes swapped on
  twos with a true closed mouth on M/B/P and pauses.

## What breaks
Arm moves smear fills (shirt shears, hair drags): avoid or rebuild that region. A real head turn needs a second
key (2D fake yaw reads as a glance). The traced eyes are only ~25 px in a full frame: rebuild them as vector
shapes. Tracing flattens the source's painted softness: the result is TV cel, a different look from ChatGPT stills.

## Versions (2026-10-29)
A scratch boy; B trace; C blink on trace; D 3 s blink + tilt; E colour/lighting steps; E2 refined toward the
original; F/F2 from the model sheet (eyes clean, expression drifted, fixed by tracing the lid exactly);
G 4.5 s head lift + hair lag + blink + lip sync (mouths too small, outline too heavy, turn too small).
