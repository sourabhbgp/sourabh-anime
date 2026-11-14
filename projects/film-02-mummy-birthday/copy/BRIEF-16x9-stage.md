# Brief: 16:9 stage for the copied compositions (builder, Opus)

## Goal
Film 02 is now a frame-by-frame COPY of the posted reel (reel four part 1, `orig/posted.mp4`, 1080x1920), re-rendered
at 16:9 (1920x1080) for YouTube, with new character art. The posted reel's HyperFrames compositions are copied to
`projects/film-02-mummy-birthday/copy/video/` (run everything from that folder; never touch
`projects/everyday-ai-mummy-birthday-hi/`). Every move, cut, timing, overlay and mouth swap must stay exactly as posted.

Each new panel will be a WIDE image (16:9, e.g. 3413x1920 after scaling) whose CENTRE 1080x1920 region is the old
vertical picture (same framing), and whose left and right sides extend the same room.

## Your job: convert the compositions to a 16:9 stage, keeping every animation identical
1. Design ONE mechanical conversion (prefer a Python script `copy/tools/to_wide.py` that rewrites a composition HTML)
   so that:
   - the composition renders at 1920x1080 (`data-width`/`data-height`, root sizes);
   - the old 1080x1920 coordinate system is kept for everything inside a shot (mouth overlays, svg, stickers, screens,
     GSAP x/y values, transform origins), placed in the CENTRE of a 3413x1920 wide shot, the whole wide stage scaled
     by 0.5625 to fit 1920x1080;
   - `img.panel` becomes the wide picture (3413x1920, left = -1166.5 px in the old coordinates) and moves WITH the
     shot's Ken Burns transforms (push/drift around the same origin as before);
   - full-frame UI shots without art (phone screens drawn in HTML) get a soft blurred wide backdrop of the same shot
     so nothing is black at the sides.
   Read the composition and its GSAP timeline first: check how transform origins are set (px vs %), so the push
   centre stays where it was.
2. Prove it on `compositions/s1.html` with PLACEHOLDER wide images: for each panel, make a 3413x1920 file whose centre
   is the old panel and whose sides are the old panel's edges blurred and stretched (`copy/new/placeholder/`). Point
   the converted s1 at those via a path map (a JSON `copy/panel-map.json`: old src -> new src) so the real art can be
   dropped in later by editing only the map.
3. Render s1 (see `package.json`: `npx --yes hyperframes@0.8.78 render`, check `hyperframes --help` for the
   composition/output flags) to `copy/render/s1-wide-placeholder.mp4`. Then compare it against the posted s1
   section (`orig/posted.mp4` from 13.90 s for 19.17 s): pull frames at the same times (every 0.5 s) side by side
   (old vertical vs the centre crop of the new wide frame scaled back) and confirm the moves, cuts and mouth swaps
   match. Write the contact sheet to `copy/render/s1-compare.png`.
4. Run the conversion on every other composition the posted reel used: `hook-c.html`, `s3.html`, `s4.html`,
   `b-s5.html`, `s6.html`, `b-s7.html`, `s8.html` (NOT `b-s2.html`: that scene is being replaced). Do not render
   them yet (art is not ready); just run `npx hyperframes@0.8.78 check` on each if it exists.

## Rules
- Mac is 16 GB: one render at a time.
- Do not change timing, easing, cuts or overlay content. If something cannot convert mechanically, list it.
- Do not commit. When done, write `copy/STAGE-NOTES.md` (how the conversion works, how to point at real art, any
  shot that needs a hand fix) and reply with a 5-line summary.
