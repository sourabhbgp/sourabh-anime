# Brief: BUILDER, Scene 1 e-konte animatic v2 (picture only)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Sourabh wants to SEE the new board as a moving film: only the existing board
panels, no new images, no image generation, no sound.

## Source of truth
`board/konte.json`: 42 cuts, 134.5 s, 24 fps, 16:9. Each cut has `secs`, `camera` (shot size, camera code, the move
such as "Push 1.00 to 1.06", "Pull 3.0 to 1.0", "2 degree slow turn", "Locked") and `panels`. Each panel has `img`
(relative to `board/`) and `note` starting "a to b s" = its time inside the cut. Some first panels have `box` and
`end` ([x, y, w, h] in % of the image) = the camera's start and end crop (red box start, blue box end on the page).
Read also `board/out/ekonte.html` once in a browser-free way (it is the same data) and `director/EKONTE-S1.md`
(the director's intent per cut: transitions, black, title at the end).

## Build
- Copy the approach of the old build `video/s1/` (read `video/s1/BUILD-NOTES.md` and `build_s1.py`, `s1-core.js`,
  `tools/`): HyperFrames 0.9.20, every shot a still in a moving window, linear moves across the whole visible span so
  nothing stops under a dissolve, 1.2% safety over cover-fit, `tools/validate.mjs` style check (no image edge in frame,
  no unplanned black). Put the new build in `video/s1-ek/` (do not change `video/s1/`).
- One cut = one camera move over all its panels (panels of one cut share the camera, so the move continues across
  them). Panel to panel inside a cut: a short soft dissolve (4 to 6 frames) so drawn states read as motion, not
  jumps; cut to cut: 6 to 8 frame soft cut unless EKONTE-S1.md says a hard cut, black or fade.
- Panels differ in size (about 800 to 1250 px wide; S1-18-P3c and others): upscale to at least 1920 wide with the
  existing `video/s1/tools/upscale.sh` method (Real-ESRGAN anime) into `video/s1-ek/frames-hd/`. Panels that are not
  16:9 get cover-fit framing chosen so the subject stays in (note your choice per panel).
- Title "DO THALIYAN" where EKONTE-S1.md puts it (S1-42), simple white serif fade, as the old build did.
- Render `render/s1-ek-animatic-v1.mp4`, 1920x1080, 24 fps, silent, 134.5 s. RAM: 16 GB Mac, at most 2 render
  workers, nothing else heavy at the same time.

## Check before you say done
Run the validator and look at a contact sheet of one frame per panel plus every cut boundary at full size: no
black frames except planned ones, no image edge, no frozen stretches, every panel appears in order, total 134.5 s.
Write `video/s1-ek/BUILD-NOTES.md` (short: files, how to rebuild, per-cut choices you made). Print `ANIMATIC DONE`
with the MP4 path and duration.

No em-dashes in any text. **Advisor:** do NOT call the advisor tool. If stuck, stop and report.

## ADDED (Sourabh, after start): the motion pass, from the director's plan
Read `director/EKONTE-S1.md` section 9 "Motion plan" (layers, ambient kit, guards) and each cut's `motion` line in
`board/konte.json`. Implement, as SEPARATE transparent overlay layers on top of the flat panels (HyperFrames/CSS/SVG/
canvas, built once as a small reusable kit, positioned per panel by looking at the panel), every FX and sky item
that does not need the art cut into layers:
- **Bulb glow breathing:** soft radial warm glow over the bulb, brightness 2 to 3% over 5 to 7 s, smooth sine. Never
  a flicker or dropout. All night panels with the bulb or its pool.
- **Moths and their shadows:** 1 to 2 small moth sprites on slow loops near the bulb; a soft small shadow crossing the
  wall or floor now and then (cuts whose motion line names them).
- **Steam:** soft wisps rising and drifting from each HOT plate, full, then thinner across the night, none when the
  ledger says cold. Drawn as soft curling shapes, never particles or straight bars of light (that failed before).
- **Ground mist:** one wide soft band drifting 6 to 10 px/s, night lane and all morning wides.
- **Dust in the light:** a few slow specks only inside the bulb pool or morning sun.
- **Birds crossing, cloud drift, smoke thread:** morning wides and the title wide (the S1-42 bird is drawn; add only
  where the motion line asks and the sky is free).
- **Morning light rising:** each morning cut a touch warmer and brighter than the one before (grade overlay).
Do NOT animate anything that needs layered art: leaves, hair, saree, breathing, blinks, parallax of the post. Never
warp, rotate or skew part of a panel (house rule). Guards: gentle, never horror: no flicker, no sudden shadow,
nothing moving in the dark except mist. Greyscale board, so keep overlays near-neutral (a faint warmth is fine).
List in BUILD-NOTES which kit items each cut got. Then render as before.
