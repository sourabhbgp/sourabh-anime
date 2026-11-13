# Brief: PILOT, Scene 1 final production (one pilot cut through the whole pipeline)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. No em-dashes. No Devanagari in the terminal.
Load the skills `reel-art` and `reel-expression` (faces) and follow them; `hair-wind` if you move hair.

## The job
`director/PRODUCTION-S1.md` is the approved production plan: read ALL of it (rules section 0, your cut's rows in
sections 1 and 2, its set master in 3A, kit in 3B, fallbacks in 5). Your pilot (named at the bottom) goes through the
WHOLE pipeline: set master, character states as in-place edits on the master, in-between and patch sheets, layers,
composite with camera and overlay kit, render. It proves the method before 38 more cuts are built, so quality and
honesty matter more than speed. Sourabh approves images: he sees your result; you do not need his approval mid-way.

## The look (approved, never change it)
Characters flat TV-anime cel (`prod/look/LOOK-A-face.png`), backgrounds painted cinematic (`prod/look/LOOK-B-night.png`
or `LOOK-B-morning.png`). Attach `prod/look/AMMA-colour-sheet.png` (approved master) to EVERY image with any part of
Amma. Brass lota, steel plates. The board panel named in the plan (`board/frames-ek/`) fixes composition and pose; also
read `board/STAGE-SHEET.md` and `board/LEDGER-S1.md` for what is where and what state.

## Tools
- Images: `python3 scripts/codex_image.py --jobs <file> --max-parallel 2` (at most 2 at once: other pilots run too).
  In-place edits: attach the master FIRST and say "change ONLY <region>; every other pixel identical".
- Crop grids: `uv run -q --with numpy --with pillow python scripts/crop_grid.py <grid> <outdir> <names...>`.
- Register patches on features: `scripts/align_patch.py` (read its header). Paste only the moving region with one
  fixed feathered mask per cut, so the plate never shimmers.
- Upscale: `video/s1/tools/upscale.sh` method (Real-ESRGAN anime).
- Composite: copy the approach of `video/s1-ek/build_ek.py` + `ek-core.js` (HyperFrames 0.9.20, camera per cut, overlay
  kit) into YOUR folder `video/s1-prod/<pilot>/` (do not edit video/s1-ek). Layers as separate images; parallax = each
  layer its own camera factor. Drawn loops played on twos. Never warp, rotate or skew part of a still; no optical flow.
- Render: `npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output <mp4> .` (1 worker: RAM).
  Use `hyperframes snapshot --at ...` for stills while iterating.
- Work files in `prod/pilots/<pilot>/` (jobs, crops, sheets), the MP4 in `render/pilot-<pilot>.mp4` (silent).

## Check before you say done (yourself, at full size)
Open every image you will use at full size, one at a time (thumbnails miss errors): face matches the master, same
size and clothes across states, hands joined to a body, plate unchanged under every edit, nothing painted that the
kit does (steam, moths, mist, dust). Step the render frame by frame through every change: no double head or ghost
under a change, no plate shimmer, no layer edge, nothing frozen longer than the plan's hold, timing as the plan.
Second failure on the same drawing = switch method per the plan's fallbacks, not a third edit.

Write `prod/pilots/<pilot>/NOTES.md` (short): images made (count, quota after), method per moving part, what worked,
what failed and the switch, timings measured, open issues. Print `PILOT DONE <pilot>` with the MP4 path.
