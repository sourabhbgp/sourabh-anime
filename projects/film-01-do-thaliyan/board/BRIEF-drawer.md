# Brief: DRAWER, Scene 1 e-konte rebuilt with the continuity pipeline

You are the drawer for "Do Thaliyan" Scene 1. Repo `/Users/sourabh/Desktop/sourabh-anime`, project
`projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do not commit, do not switch branches, touch only this
project's board and director files). Sourabh deleted every old board image; you rebuild all panels FAST with parallel
generation, following the adopted pipeline `director/CONTINUITY-PROCESS.md` (read it fully: sections 1 to 4 are law).

## Read
`director/CONTINUITY-PROCESS.md`, `director/EKONTE-S1.md` and `board/konte.json` (42 cuts, panels, grid plan),
`director/PLACE-ISOLATION.md` (the place), `board/reviews/expressions-s1.md` (her faces), `board/CHANGES.md` Round 8
(what went wrong last time), `.claude/skills/reel-art/SKILL.md`, `.claude/skills/rough-board/SKILL.md`,
`scripts/codex_image.py` header. References kept: `board/chatgpt/amma-face-master.png` (Amma's face, the ONLY picture
of her to attach), `refs/amma-approved.png`, `refs/amma-house-approved.png` (house design: tin roof).

## Steps (stop where marked)
1. **Stage sheet** `board/STAGE-SHEET.md` (about 15 lines, section 2A): floor plan in screen terms, door hinge side and
   swing (decide), mats one step from the door (hers nearest the door, his toward the post and lane end at the edge of
   the bulb light), post, bulb, step, the gap and the padlocked house to the left, camera codes, the never list, face file.
2. **State ledger** (section 2B): one row per cut in fixed vocabulary. Write `board/LEDGER-S1.md` AND a `ledger` object
   per cut in `konte.json`. A cut inherits the row above unless something on screen changes it.
3. **Set masters, wave 0** (section 3): clean, EMPTY pictures of the set (no people, no plates, no stool clutter that
   prompts would have to ignore): one 2x2 sheet of 16:9 panels at NIGHT (front wide of verandah and door; floor-level
   side-on along the mats; straight overhead of the two empty mats; her view down the lane to the gap) and the same
   four at MORNING as a second image (attach the night sheet, "same place, morning mist"). Japanese 2D anime storyboard
   style, greyscale, clean line art, flat tones. Save `board/chatgpt/set-night.png`, `set-morning.png`, crop to
   `board/set/`. Then print `SET MASTERS READY` and continue (Sourabh may object later; do not wait).
4. **Grid plan + prompts** (section 2C): one grid = one camera and one unbroken stretch of time; one continuous action
   paragraph, "exactly N panels", one short end-state line per panel; destination in frame; every visible plate's
   fill, door, steam and the side a hand enters from written from the ledger. 4x2 grids for action, 2x2 for big faces.
   Write a small script `board/build_prompts.py` that builds each prompt from STAGE-SHEET facts + that grid's ledger
   rows + the action, and writes `board/chatgpt/jobs-v3-wave1.json` and `jobs-v3-wave2.json` (wave 1: first grid of each
   camera; wave 2: later-in-time or morning rhymes, attaching the approved wave 1 panel). Attachments per section 3: at
   most 4 files: the set master for that camera, the face master if Amma is in it, the previous approved panel (wave 2),
   a style sample with no story props. Never attach a picture showing a state the grid must not have.
   **STOP here: print `PROMPTS READY FOR PREFLIGHT` and wait.** A checker agent reads your prompts; the orchestrator will
   send you its fails to fix.
5. After the orchestrator says GO: generate wave 1 with `--max-parallel 6`, crop into `board/frames-ek/<cut>-<P>.png`,
   rebuild the page (`python3 .claude/skills/rough-board/scripts/ekonte.py projects/film-01-do-thaliyan/board`), then
   wave 2 the same way. Print `WAVE 1 DONE` / `WAVE 2 DONE`. If the model's panel split differs from ours, map by
   content and fix the captions in `konte.json`.
6. Wait for the post-check fails from the orchestrator; redraw only failed panels per section 4 (single-panel edit for a
   state fail, small same-camera grid for a space fail), one round. Print `REDRAWS DONE`.
7. Log everything in `board/CHANGES.md` as Round 9 (images, time, quota, fails). Print `ALL DONE`.
No em-dashes in any text. Watch RAM (16 GB): at most 6 jobs at once.

**Advisor:** do NOT call the advisor tool. If stuck, stop and report to the orchestrator.
