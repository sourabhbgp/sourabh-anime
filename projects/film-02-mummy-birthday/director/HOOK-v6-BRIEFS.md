# Hook v6: three worker briefs (2026-11-15)

Shared: repo `/Users/sourabh/Desktop/sourabh-anime`, branch `film/02-mummy-birthday` (do not commit, do not switch
branch). Read first: `CLAUDE.md`, `projects/film-02-mummy-birthday/director/HOOK-v6-CUTS.md` (the locked cut table),
`projects/film-02-mummy-birthday/STAGE-SHEET.md` section "Kitchen: floor plan". Images via
`python3 scripts/codex_image.py` (read its header). Never mirror an image. Never give the model an image that has the
mistake you are fixing: fixes are a fresh job from clean refs. Time box: about 20 minutes. One check, one fix, then
report. No tears, no blush, she is a mother of about 38 to 40. Ladle always in her RIGHT hand.
Do NOT use the advisor tool at all. Report in 5 lines max: files made, what you checked, anything that failed.

## A. FACE drawer (`face`)

Goal: two more held face drawings for K2 that are pixel-identical to `v4/K2a-stove.png` outside the face, so the
builder can hard-swap whole frames (no compositing).

1. Open `frames/A-hook-s1-s2/h5/v4/K2-hurt-end.png` at full size: is the right cheek edge smudged? If yes, add a
   third job: a clean redo of that hurt state.
2. `v6/K2-mid.png`: edit of `v4/K2a-stove.png`, the instant after her son shouted: the smile has gone, lips closing
   (barely parted), eyes still toward the arch but the light in them gone, brows neutral. No startle, no wide eyes.
3. `v6/K2-hurt-blink.png`: edit of `v4/K2-hurt-end.png`, the same hurt face with the eyes closed (a slow blink).
4. Wording style: copy `v4/jobs-k2end.json` ("Keep EVERYTHING identical ... change ONLY ..."). Expression ref may be
   `projects/film-02-mummy-birthday/chars/expr-cells/`. Load the `reel-expression` skill first.
5. Check each: mean abs diff vs `K2a-stove` outside a face box [640,40,1200,600] must be below about 2 (use
   `.venv-parler/bin/python` with numpy/PIL). Above that, the head moved: redo once. Look at each at full size:
   same face, bindi, hair, same age.

## B. SLIP drawer (`slip`)

Goal: the ladle leaving her hand (close) and the contact plus splash in the FEET shot, all full size 16:9.

1. Release, closer cut-in. Base: `frames/A-hook-s1-s2/h5/v4/mo/crop-release.png` (a crop of K3, upscale it to
   1672x941 as the ref). Motion guide: the 4 cells of `v4/mo/SH-releaseA.png` (low res). Make
   `v6/REL-1.png` .. `v6/REL-4.png` (grip loosening -> fingers open -> ladle slipping straight down, milk drops) and
   `v6/REL-empty.png` (hand open, fingers relaxed, no ladle). Everything except hand, ladle and drops identical.
2. Feet shot. Base `v4/F5-clean.png`. End state target: `v4/K5-final.png` (crop around her feet): the ladle beside
   her RIGHT foot, bowl up, handle pointing back toward her feet, a small plain-milk puddle. Translate that to the
   FEET camera (S side, knee height; see STAGE-SHEET). Make `v6/F6-contact.png` (the bowl just striking the tile beside
   her right foot, a crown of milk splash), `v6/F6-splash.png` (one bounce up, milk spreading),
   `v6/F6-settled.png` (at rest, puddle, matches K5-final). Feet and hem must not move between the three; check
   mean abs diff vs F5-clean outside the ladle/splash area below about 2.
3. Load `reel-art` and `continuity-check` skills first.

## C. BUILDER (`builder`)

Goal: `projects/film-02-mummy-birthday/render/hook-v6.mp4`, 13.90 s, 1920x1080, 24 fps, on the locked audio, exactly
per `HOOK-v6-CUTS.md`. New script `projects/film-02-mummy-birthday/video/cuts/hook-v6/build_hook6.py` (you may import
helpers from `video/cuts/hook-v3/build_hook.py` and `video/lib/motion.py`; run with `.venv-parler/bin/python`).

1. Build NOW from existing assets using the fallbacks in the cut table; the drawers drop files into
   `frames/A-hook-s1-s2/h5/v6/` while you work. Re-render when they land (check the folder, and I will tell you).
2. Do NOT inherit: feathered-ellipse feature pastes, any dissolve between face states, AniSora clips (`ANI` off), the
   old K4/K5 split at 8.41, the cross-blended rewind-to-clock.
3. Alive: steam (soft rising wisps drawn in code, slow, never looping visibly), gas flame flicker (small brightness
   and scale jitter on the blue flame area), a very small warm light breathing. Camera: eased pushes only, no shake.
4. Hard cuts exactly on the table frames; the clang contact frame = frame 202.
5. Calendar overlay text: crisp, large (readable on a phone), dates in the grid, "Mummy" in 19 and a red heart.
6. Export a contact sheet of each cut's first and last frame to `render/hook-v6-cuts.png` and look at it at full size
   before reporting. Load the `reel-qa` skill for the frame checks (black/frozen/flash frames, cut timing).

## B2. SLIP drawer, METHOD CHANGE (Sourabh, 2026-11-15): GIF approach, headless

The first REL/F6 frames were separate single-image edits: they drift (fingers change, ghost smudges near the ladle,
F6-splash redrew her feet and hem). Body actions with contact and weight use the GIF APPROACH. Recipe:
`director/METHOD-from-do-thaliyan.md`, "Focus = a body action" (and memory note gif-approach).

1. RELEASE guide: ONE codex_image.py job -> `v6/GUIDE-release.png`, a 4x4 sprite sheet (16 frames, left to right, top
   to bottom) on the locked camera of `mo/crop-release.png` (upscaled): grip loosening -> fingers open -> the ladle
   slips straight down and leaves the frame bottom, milk drops. Slow motion, the hand stays at her side.
2. FALL guide: ONE job -> `v6/GUIDE-fall.png`, 4x4 on the locked camera of `v4/F5-clean.png`: the ladle enters from
   the top, falls with about half a turn, the bowl strikes the tile beside her RIGHT foot (contact), one small bounce,
   milk splash spreads, settles bowl up, handle toward her feet (end state = `v6/F6-settled.png`, which is OK).
3. Pick 8 to 12 frames from each guide. Each = an in-place edit of OUR sharp plate ("change ONLY the hand/ladle, pose
   as image 2"), named `v6/REL-g01.png`... and `v6/FALL-g01.png`... Start every edit from our own plate.
4. Write `v6/MASKS.md`: ONE fixed mask region per move (release: hand + ladle path; fall: the floor right of her feet,
   never the feet or hem). The builder pastes only that region, so pleats, feet and cabinets never change.
5. Write `v6/TIMING.md`: which frame on which video frame (release 6.212 to 7.400; fall 7.400 to 8.950, contact
   exactly on frame 202 = 8.412), drawings held 2 to 4 frames, no crossfades.
Do NOT use the advisor. Report in 5 lines.

### B2 addendum: how it worked on Do Thaliyan (read with `git show film/01-do-thaliyan:<path>`)
- S1-29 door, round 6 (Sourabh: "much better"): `projects/film-01-do-thaliyan/prod/cuts/S1-29-B/NOTES.md` section
  "Round 6 (GIF)", scripts `r6a.py r6b.py r6d.py build_r6.py`, jobs `jobs-r6-guide.json`, `jobs-r6-edits.json`.
  1 guide (4x4, 75 s) + 13 edits + redraws = 20 images, about 18 min.
- S1-17 rise and steps: `projects/film-01-do-thaliyan/prod/cuts/G2-NOTES.md` row S1-17 (32 drawings from guide frames).
- What made it work: (a) guide refs = our own key frame + colour sheet, locked camera in all 16 cells; (b) every
  drawing an in-place edit of OUR picture, and where size drifted they PRE-FILLED the base (our plate with the figure
  already placed) so the model kept size and place; (c) each drawing registered on a part that never moves (ECC
  affine on the door jambs; here: cabinet edges / tile lines), shift under 2 px; (d) pasted through ONE fixed mask
  (here: release = hand + ladle path only; fall = floor right of the feet, never the feet or hem), 0 px changed
  outside it; (e) holds 2 to 4 frames, no crossfades; (f) gate `prod/lib/cutcheck.py` on that branch.
- What failed there: edits started from a different base drew her smaller and skipped steps; fix = pre-fill.
