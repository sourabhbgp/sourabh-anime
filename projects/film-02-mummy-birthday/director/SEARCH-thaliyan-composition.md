# Search: composition and camera-angle research from Do Thaliyan

Searched: branch `film/01-do-thaliyan` (one commit not on main, 8357b84), untracked `projects/film-01-do-thaliyan/`
on disk, `docs/research/` on main, `~/Desktop/ai-filmmaker/`, the memory folder. Nothing was edited except this file.

## The answer in one line

The REAL reference films are three reels on disk (untracked). The research written around them is
`OPENING-DIRECTOR.md` section 1, on the branch only.

## Finds

### 1. The three real reference reels (the ones Sourabh gave)
- Path: `projects/film-01-do-thaliyan/refs/reels/` ON DISK, untracked, not in any branch or commit, not on main.
  Files: `De8cSIFM8sH.mp4` (16:9, 30 s, 9 composition techniques), `Db2SWnsTPPf.mp4` (16:9, 15 s, 4 composition
  techniques), `DfMAPj3MtTw.mp4` (9:16, 29 s, 9 camera moves). Names are Instagram shortcodes.
- What: technique catalogues, one idea per ~3 s shot, label on screen. Real footage, not our art.
- Risk: heavy media, untracked, and Film 01 media may be pushed to HF and freed. Copy or note them before that.

### 2. The research on those reels: the main find
- Path: `projects/film-01-do-thaliyan/director/OPENING-DIRECTOR.md` on BRANCH `film/01-do-thaliyan` only (175 lines;
  `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/director/OPENING-DIRECTOR.md`).
  A copy already sits here: `projects/film-02-mummy-birthday/director/ref-do-thaliyan-opening-director.md`.
- What: director pass 2026-11-12. Section 1 "What the three reference reels teach" plus a table "Borrowed, and where",
  a "Not borrowed" list and "From wider research" (Ozu pillow shots, Miyazaki ma, Shinkai light carries feeling).
- Rules:
  - One subject per frame built on one geometric idea. Figure often from behind or in silhouette so the place
    carries the feeling. Emotion in posture and space, not faces.
  - Depth is always 3 layers: soft dark foreground, subject, glowing background. One warm source in a cool field.
    Every shot has a slow push or drift, never a locked still.
  - Over the shoulder = we look WITH someone. Each move says one thing: push in = into a mind, pull back = leaving
    someone alone in a big place, tilt down = arriving. Start and end frames of a move are both composed.
  - Not borrowed: whip pan, crash zoom, FPV, dolly zoom (too loud), strict symmetry, tracking a walker.
- On main: NO (branch only; only the ref copy above exists in this film's folder).

### 3. Shot-vocabulary and density rules for the same film
- Path: `projects/film-01-do-thaliyan/director/EKONTE-S1.md` (708 lines), BRANCH only. Camera set table (DOOR, LOW,
  P2, FACE-N, WIDE, HIGH): height, lens, who sits on which third.
- Rules: face on right third ~45% of frame width looking into empty two thirds; floor-height camera for anyone
  sitting; density rule: held insert 1 panel, acting cut 3 to 4 panels, camera move marks start and end frames;
  feature cuts average 4 to 5 s. Density source is Claude's memory of Ghibli/Shinkai/Hosoda e-konte, unchecked.
- On main: NO.

### 4. Angle limits that came from review
- Path: `projects/film-01-do-thaliyan/director/PLACE-ISOLATION.md` (119 lines), BRANCH only.
- Rules: no top, map or aerial view, no high angle beyond a neighbour's roof height three quarter with a horizon;
  no tree or glow singling the house out; lane runs out of frame edge, not a winding path. Mostly film-specific.
- On main: NO.

### 5. Parallax and one-floor-plan rules
- Path: `projects/film-01-do-thaliyan/director/PRODUCTION-S1.md` (271 lines), BRANCH only, lines ~258 to 270.
- Rules: parallax only with a real foreground object; wides with none = flat picture + slow centred push; lock the
  floor plan in one approved master before any camera master. Also memory `parallax-and-cloth-motion.md`,
  `fixed-set-move-camera.md` (memory folder, already global).
- On main: NO (memory notes are global).

### 6. Older general research (already on main)
- `docs/research/camera-and-cutting.md` (137 lines): shot-length numbers, when to hold, how to move. Main + Film 01.
- `docs/research/filmmaking-shorts.md` (119), `docs/research/pov-eyeline-storytelling.md` (253),
  `docs/research/direction-learning/notes-stills-vertical.md` (180 rule, eyelines, 9:16 staging),
  `notes-geography-transitions.md`, `notes-comedy-dialogue.md`. All on main.
- Skill: `.claude/skills/reel-direction/SKILL.md` on main (the studio's shot and staging rules).

### 7. ai-filmmaker project
- `~/Desktop/ai-filmmaker/research/filmmaking-course-2026-11.md` (1873 lines, disk): Module 1 shot sizes (1.2),
  angle and camera height (1.3), lens (1.4), vertical frame (1.5); Module 5 Composition (5.1 focal point, 5.2 depth
  front/middle/back, 5.3 shape, balance, empty space, 5.4 value); Module 6 camera movement (6.1 to 6.4 incl. moving
  over drawings). Marked [source]/[opinion]/[memory]; scene references unchecked.
- `~/Desktop/ai-filmmaker/research/from-sourabh-anime/`: copies of item 6 files. `references/`, `notes/`,
  `course/` are EMPTY. Not on main (separate project).

### 8. Not found
- No `docs/research/` file about the three reels exists on either branch. No composition research in
  `prod/lib/METHOD.md` (it is a pipeline doc). No `.claude/skills` diff about composition (the only skill diffs are
  continuity-check and a rough-board script). `projects/film-01-do-thaliyan/board/refs/` is empty.
- Old Codex Shot 001 (`refs/old-shot-001-not-final.png`, disk): the NEGATIVE example. Eye-level wide, evenly lit,
  subject ~8% of frame, no foreground. Do not repeat.

## Worth bringing to main
- Item 2 section 1 (reel lessons, borrowed table, "from wider research"): rewrite as a short
  `docs/research/composition-from-reference-reels.md` or add to `reel-direction`, with the 3 mp4s kept on HF.
- Item 3 camera-set idea and density rule (panels per action, start and end frame of every move).
- Item 5 parallax rule and "lock the floor plan first" (check it is not already in `reel-direction`).
- Item 7 Modules 1.3, 5.1 to 5.4, 6.1 to 6.3 as the checklist source (verify claims before making rules).

## Film-specific (leave on Film 01)
- Item 4 (no aerial view, lane, bamboo, bulb), the Borrowed table's shot numbers (S1-xx), the Amma bulb motif,
  the night/morning palette, pilot approvals in item 5.
