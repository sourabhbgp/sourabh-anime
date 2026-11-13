# Brief: CUT BUILDER, Scene 1 final production, one camera group

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. Do NOT start any other agent or checker (the main
session runs the independent checker after you). No em-dashes. No Devanagari in the terminal. Load the skills
`reel-art`, `reel-expression` (faces) and `continuity-check` (use its 10 questions as your self-check while you work).

## Your job
Build every cut of your group (named at the bottom) end to end: character states as in-place edits on the APPROVED
set masters, in-between and patch sheets, layers, composite with camera and overlay kit, render each cut to
`render/cuts/<cut>.mp4` (silent, 1920x1080, 24 fps, exact length from the plan). Work files in `prod/cuts/<cut>/`,
comps in `video/s1-prod/<cut>/`.

## Read first (all of it)
- `director/PRODUCTION-S1.md`: rules (section 0), your cuts' rows (sections 1 and 2), kit (3B), fallbacks (5), and
  the "Notes from the pilots" at the end (they OVERRIDE older lines: no cloth or hair flutter without wind; parallax
  only with a real foreground object, never sliding the background behind a building; one base drawing per character
  per camera so cloth never changes; S1-14 flat with a slow pull).
- The three APPROVED pilots, your templates: `prod/pilots/s1-06/NOTES.md` (night wide, character cels on a fixed plate,
  pallu KEY, eyes and blink), `prod/pilots/s1-38-40/NOTES.md` (FACE method: locked head, registered patches, drawn swaps
  never fades), `prod/pilots/s1-42/NOTES.md` (nested pull, title). Reuse their code in `video/s1-prod/` and the helper
  scripts in the pilot folders; copy, do not edit the pilot folders.
- `board/STAGE-SHEET.md` (lota and ring lines 14 and 15 are new), `board/LEDGER-S1.md`, the board panels
  `board/frames-ek/` (composition and pose only).
- Approved set masters: `prod/masters/*.png`, plus `prod/pilots/s1-06/SIDE-N.png`, `prod/pilots/s1-42/END-M-mw2-raw.png`,
  `prod/pilots/s1-38-40/CU-M.png`. Never redraw a master; edits go ON it and only the changed region is pasted back.
- The look: characters flat cel (`prod/look/LOOK-A-face.png`), attach `prod/look/AMMA-colour-sheet.png` to EVERY image
  with any part of Amma. Brass lota, steel plates.

## Limits (16 GB Mac, other builders run beside you)
- Codex: `python3 scripts/codex_image.py --jobs <file> --max-parallel 2`.
- Render one cut at a time, `--workers 1`, and only while holding the shared lock:
  `until mkdir /tmp/s1-render.lock 2>/dev/null; do sleep 5; done; <render>; rmdir /tmp/s1-render.lock`.
- Second failure on the same drawing = switch method per the plan's fallbacks, never a third edit.

## Done
Self-check every image at full size and step every render frame by frame (no double head, no plate shimmer, no layer
edge, no flutter, no part warp). Write `prod/cuts/<GROUP>-NOTES.md` (per cut: images used, method per moving part,
timings, open issues, quota). Print `GROUP DONE <GROUP>` with the list of MP4s.
