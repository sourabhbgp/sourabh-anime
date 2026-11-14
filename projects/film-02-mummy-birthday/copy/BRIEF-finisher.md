# Brief: finisher for the film 02 copy (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Work in `projects/film-02-mummy-birthday/copy/`.
Read `STAGE-NOTES.md`, `BRIEF-scene-builder.md`, every `render/*-NOTES.md`, `new/PHONE-SHOTS.md` and `new/FIXES.md` first.

## State
Four builders made draft renders of every scene (`render/<sid>-wide.mp4`), measured in `panel-map.d/b1..b4.json`.
Since then many frames in `new/w/` were redrawn or face-fixed and Sourabh approved them (`new/sourabh/<id>.txt` =
APPROVED, newer than the image). The phones agent rebuilt the phone shots (S4, S6, b-s7): after `to_wide.py` on those
scenes run `python3 new/derived/phones/patch.py <sid>` before rendering. s5k-call (+ s5k-hurt) is still being fixed:
do hook-c and b-s5 LAST and only after `new/sourabh/s5k-call.txt` says APPROVED newer than the image (ask Claude if
it is not approved when everything else is done).

## Do
1. For every panel whose image mtime is newer than the builder's measurement (each NOTES file lists the mtimes it
   used), re-measure place/origin/overlays in that builder's fragment (`panel-map.d/bN.json`; you are the only
   writer now).
2. Mouth sets: remake for every talking panel whose face changed (at least s1a-twirl, s1b-ask, s3h-give, s3h-wave,
   s5r-door, s5k-call): follow `video/LIPFLAP.md` and the builder notes; mouth0 = the approved closed mouth exactly;
   check every mouth frame at 200% (no seam, sits on the lips, same expression). At most 2 image jobs at once.
3. Use ONLY approved art: before rendering a scene, list its panels and confirm each is APPROVED and current; if not,
   stop and tell Claude.
4. Rebuild and render each scene (`python3 tools/to_wide.py <sid>`, patch for phone scenes, `zsh tools/render.sh
   <sid>`), check the first frame of every shot at full size and the mouths frame by frame on talking shots.
5. Join: `zsh tools/join_draft.sh` but write the result to `render/film02-copy-final.mp4` (copy the script to
   `tools/join_final.sh` with that output). Check the joins (frames either side of each scene start) and the audio
   offset (lips on the words at 3 talking moments).
6. Write `render/FINAL-NOTES.md` (what changed vs the drafts, anything left) and reply with a 6-line summary.
Mac 16 GB: renders only through `tools/render.sh` (one at a time). Do not use the advisor tool.
