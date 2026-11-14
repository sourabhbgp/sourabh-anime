# Brief: lip-sync audit and fix (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md`,
`copy/video/LIPFLAP.md`, `copy/render/FINAL-NOTES.md` and the builder notes `copy/render/*-NOTES.md` first.

Sourabh, watching `copy/render/film02-copy-final.mp4`: at 1:53 (S7 grey memory flash of his angry shout, panel
`s5r-angry-b` reused in `b-s7`) "his lip sync and mouth is not arranged together". The same mouth set is used in
`b-s5` (his scold). Mouth sets live in `copy/new/mouths/<panel>/` (mapped via `src` in `panel-map.d/*.json`).

## Do
1. Audit EVERY talking shot in the film (hook-c, s1, s3, b-s5, b-s7 memory flashes, any other): for each, extract the
   frames of the shot at full size, crop the face at 200%, and check: the mouth sprite sits exactly on the lips
   (position, size, rotation, matches the head angle), no seam or colour edge, mouth0 identical to the art's closed
   mouth, the open shapes belong to that face and that expression (an angry shout open mouth for s5r-angry), opens
   on voiced syllables and closes in gaps (compare with the voice in `copy/audio/copy-audio.wav`). Make a contact
   sheet per shot in `copy/render/lipsync/`.
2. Fix what fails: re-place (two-point registration on the NEW art, `copy/tools/place.py`), or remake the set from
   the current approved face (`codex_image`, at most 2 jobs at once; mouth0 = the art's own mouth), or retime.
   s5r-angry first. Edit only the mouth entries in the relevant `panel-map.d/` fragment (another agent, fix2, is
   editing S3 and S6; do not touch those scenes' panels except mouths, and tell it via `copy/new/FIXES.md` under
   "Lip sync" which files you changed).
3. Rebuild + render the scenes you changed (`python3 copy/tools/to_wide.py <sid>`, plus `python3
   copy/new/derived/phones/patch.py <sid>` for s4/s6/b-s7, then `zsh copy/tools/render.sh <sid>`; renders take turns
   by the lock), re-check the shot frame by frame.
4. Do not join: write `copy/render/LIPSYNC-NOTES.md` (each shot: pass or what you fixed) and reply with a 5-line
   summary. Do not use the advisor tool.
