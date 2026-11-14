# Brief: scene builder for the film 02 copy (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Work in `projects/film-02-mummy-birthday/copy/`.

## Context
We remake the posted reel (reel four part 1, `copy/orig/posted.mp4`) frame by frame at 1920x1080 with new 16:9 art for
both characters. The stage is built: READ `copy/STAGE-NOTES.md` fully first. The converted compositions keep every
posted timing, cut, ease and scale; you re-aim them on the new art. New art: `copy/new/w/<name>.png` (old name, new
picture). Its checker verdict is in `copy/new/check/<name>.txt`; art may still change (a fixer is working): if a
panel's file mtime changes after you measured it, re-measure it.

## Your scenes and the panels you own: see the line Claude gave you in the prompt.
Write ONLY `copy/panel-map.d/<your-name>.json` (never panel-map.json or another builder's file). Panels shared with
other scenes: the owner measures them; you read their fragment.

## Steps per scene
1. Point every panel at its new art (`src`), measure `place` with `tools/place.py` (two matching feature points per
   subject: eyes, a hand, a prop), set `measured: true`.
2. Fill `todo/<sid>.md` top to bottom: every Ken Burns origin aimed at the subject in the NEW art (the push must end
   on the same thing the posted push ended on: her face, the earbud, the phone), drift factors, every overlay place,
   every px glow.
3. Remake art-derived assets the TODO lists, from the NEW art, under `copy/new/derived/`: cut-out layers (front
   layers over screens, box layers, spills, hands), screen masks and their quads (refit on the new art).
4. Mouth sets for talking panels: the old method is in `copy/video/LIPFLAP.md` (4 mouths per talking face, pasted
   over the face). Make the 4 mouth shapes from the NEW face (image model: `python3 scripts/codex_image.py`, at most 2
   jobs at once; feed a tight crop of the new face; mouth0 closed exactly as the art, 1 to 3 opening; same lips,
   skin, line weight) under `copy/new/mouths/<panel>/`, map them via `src`, place them on the face. Check frame by
   frame that the mouth sits on the lips with no seam (zoom 200%).
5. `python3 tools/to_wide.py <sid>`, then render with `zsh tools/render.sh <sid>` (it waits for the lock: one render at
   a time on this Mac). Output goes to `copy/render/<sid>-wide.mp4` and shows on Sourabh's live page.
6. Compare with the posted section (`tools/compare_wide.py`): same cuts, same moves, same mouth timing. Look at the
   first frame of every shot yourself at full size: subject in frame, nothing cut off, no overlay floating off its
   target, no black edges during pushes (if a push shows an edge, scale the panel slightly).
7. Write `copy/render/<sid>-NOTES.md` (what you measured, what you could not fix) and reply with a 5-line summary.

Rules: do not change timing, eases, or the art itself (art problems -> write them in `copy/new/FIXES.md` under
"Builders" and carry on). No text drawn by the image model. Mac has 16 GB: at most 2 image jobs, renders via the lock.
Do not use the advisor tool.
