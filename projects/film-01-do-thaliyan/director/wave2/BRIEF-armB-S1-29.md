# Brief: ARM B builder, S1-29 by the ONE-IMAGE KEY-FRAME SEQUENCE method (an A/B test)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit. Do NOT call the
advisor tool. Do NOT start other agents. No em-dashes. No Devanagari in the terminal. Never `rm` a variable,
relative or glob path; delete only literal paths under `/tmp/`. Load `reel-art` and `continuity-check`.

## Why
Wave 2 tests build methods side by side to find the most efficient one. Arm A (layered library: base figure layer,
door leaf layer, part edits) is being fixed in another session. You build the SAME cut by arm B and we compare cost,
images, time and the independent check. Work ONLY in `prod/cuts/S1-29-B/` and `video/s1-prod/s1-29-B/`; render to
`render/cuts/S1-29-B.mp4`. Do not touch arm A's files (`prod/cuts/S1-29/`, `video/s1-prod/s1-29*/`), but you may READ
them and reuse its door leaf rectangle numbers and its `prep.py`/plate.

## Arm B method
Draw the cut's character states as ONE Codex image (a grid on the locked camera) from ONE key frame, so the person,
print, size and set stay the same across every cell (memory: switch-approach-key-frame-sequence). Key = the base
drawing arm A made (`prod/cuts/S1-29/` base, the best approved-looking frame of her in the open doorway) or a fresh
key if that one is unusable (say why). Cells: door closed; leaf opening states with her hand on the free edge;
standing in the doorway, feet ON the sill line; a real step (one foot ahead, hem over it, weight with a small head
dip); stopped at the edge; head tipped 6 deg; head tipped 12 deg with the eyes still LEVEL. Pre-fill every cell with
the empty set so registration holds. Then register and composite the cells with the shared library
(`prod/lib/METHOD.md`, `s1comp.py`), mattes local (rembg via `uv run --with "rembg[cpu]"` as `prod/cuts/g2/rb.py`).

## The facts
`prod/cards/S1-29.md` (locked), the 6 fails arm A got in `prod/cuts/check-S1-29.md` (avoid every one), the colour
sheet `prod/look/AMMA-colour-sheet.png` on every image, `prod/masters/DOOR-M.png`. Budget: 3 images, 1 extra allowed.

## Done
`cutcheck.py` run (paste rows; where the gate and the picture disagree, the picture wins, say so), your eye check on
1:1 crops plus one strip, `prod/cuts/S1-29-B/NOTES.md` (images, minutes from start to render, method notes, what was
easier or harder than arm A). Print `ARMB DONE`.
