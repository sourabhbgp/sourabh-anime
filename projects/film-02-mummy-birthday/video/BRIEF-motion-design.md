# Brief: a motion design plan that makes Film 02 fluid and alive (independent designer)

You are an independent motion designer. Sourabh: "in the whystorio project we used lots of motion design and made
everything look fluid, and the storytelling was very good. Here we only use frames. Use motion design at many places
and make this video more alive." Read only, except your output file.

## Study first

1. `~/Desktop/whystorio/` (a separate faceless documentary channel; Remotion): `pipeline/remotion*`,
   `pipeline/tools`, `videos/02-*` (Kodak, live and liked) and `videos/03-*`, any DESIGN or skill notes. Extract every
   motion design technique that made it fluid: how stills move, transitions, parallax, masks and reveals, light and
   texture overlays, type and graphic motion, timing and easing, how motion follows the narration. Write each with
   where it is in their code.
2. Our film: `projects/film-02-mummy-birthday/render/rough-v1.mp4` (watch by sampling frames; 217 s, 1920x1080),
   `audio/timeline.json` (every cut), `director/DIRECTOR-PLAN.md`, `director/S2-STRUGGLE.md`, `EXPRESSION-ARC.md`,
   `DETAILS.md`, `video/ANIMATION-PASS.md` (drawn motion already planned), and the build engine
   `video/lib/engine.py` (+ `comp.tpl.html`; our cuts are HyperFrames HTML compositions with GSAP-style per-frame rows).
3. Our rules (must hold): no warping, rotating or skewing PART of a still (whole layers only); no camera shake; no
   stickers or info text on screen; no comic motion in sad beats; two different face drawings never dissolve into
   each other; it is an emotional family film, not an explainer: motion must serve feeling, never decorate it.

## Then write `projects/film-02-mummy-birthday/video/MOTION-DESIGN.md`

1. **What whystorio does** (10 to 20 techniques, each one line + code pointer).
2. **Which of them fit an emotional 2D anime film** and why; which do not.
3. **Our toolkit:** each technique as a buildable recipe in our engine (layers, what is cut out or painted separately,
   timing, easing, how to make it from one still: depth layers by masking the plate into 2 to 4 planes for parallax,
   light leaks, dust and bokeh, steam, rain on glass, window light sweeps, rack focus, match cuts and match moves
   between scenes, push-ins through doorways, whip-free time transitions, the rewind, light turning across a room,
   motion-blurred passes, screen glow, the clock, title and end card, etc.).
4. **Per scene and cut:** where each technique goes in Film 02 (cut id, technique, exact parameters: depth planes,
   move in px or %, duration, ease, overlay opacity), so the film feels continuously alive between the drawn actions.
   Mark the 10 places with the biggest gain. Include the scene transitions (how S1 flows into S2, the struggle
   montage, the S4 light turn, into S5, into S6, the hard cut into S7, S8).
5. **Effort:** what is a quick engine addition (shared for all cuts) vs per-cut work; the order to build it.

Plain words, no em-dashes. When done, reply DONE.
