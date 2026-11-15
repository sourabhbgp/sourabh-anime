# Build report: Studio characters and places, the gate, one project, the drawer (2026-11-16)

Branch `tool/studio`, worktree `~/Desktop/sourabh-anime-studio`. Built to `docs/plans/studio-cast-places-ux.md`
(sections 1 to 10) plus the amendment in section 11 (numbered pipeline steps in the drawer). Nothing in
`~/Desktop/sourabh-anime` was changed; its port 4747 was never used. Tests ran on fixture copies on port 4757.

## What was built

**Server**
- `server/konte.js`: a cut with `"refs": true` is the refs cut (several are merged in file order and moved first). Its
  panels carry `name`, `kind` (`character` | `place`, other words warn), `scenes` (null = every scene) and `aspect`
  (the empty box only). Every cut gets a `sceneKey` (`refs`, the `S<n>` prefix, else the scene name). Warnings for a
  ref without a picture and a `scenes` entry that names no scene on the sheet. `gatesOf()` works out the gates.
- `server/board.js`, `server/hub.js`: `gates` (`{S1: {open, waits, by}}`) in the snapshot and in every `frames`
  stream message; `status.json` gains `frames[id].scene`, `refs` and `gates`. A board with no refs has `gates: {}`.
- `server/registry.js`, `server/index.js`: a board's project is its parent folder. `GET /api/boards` returns only
  `{project: {key, name, folder}, current, boards}` of the open board's project; `candidates`, `recent` and `test`
  are gone. `POST /api/boards` (unchanged) opens a board and makes it current.

**Tools**
- `cli.mjs wait`: `{"event":"refs_approved","scenes":["S1"]}` when gated scenes open; `.wait-state` keeps `open`;
  a scene that closes again leaves it (saved at once), so its next opening reports. Order: hold, round,
  refs_approved, all_approved.
- `cli.mjs status`: `...; refs 1 of 3 approved; gated: S1 (waits for The girl, from behind, The gate, night)`.
- `cli.mjs open BOARD [--port P]`: prints the URL, or `Studio is not running` and exit 1. Help now prints the whole
  header comment.
- `scripts/codex_image.py --board`: a job whose slot is in a closed scene does not start; one log line per scene
  (`gated: 5 jobs not started (S1 waits for: ...): ids`); exit 4 when gated and nothing failed (order 3, 1, 4). Ref
  slots never gated; reject redraws in a closed scene gated too; `--force` ignores the gate and logs it per job;
  `--dry-run` prints `gate: open` / `gate: CLOSED (...)` per job; konte has refs but status.json has no gates = exit
  4, `start Studio once` (fails closed).

**Page**
- `features/Nav.jsx` (new): the left drawer, 240 px, `\` or Cmd+\ or the top-bar button or the menu row "Project
  drawer"; remembered in `studio.nav`, first run open at 1280 px and wider. Project name, then (section 11) numbered
  steps: `1 Characters and places` (count to review, sub-line "Approve before scenes" until all approved, then a green
  check), `2 Scenes` (lock while step 1 is not done, title "Opens when step 1 is approved"), each scene under it
  (count to review, or approved/total, green check when done, lock and muted while gated). "Boards" group only with
  two or more boards in the project. Click goes to the section (a collapsed gated scene: the Board scrolls to its
  line; in Review the message says what it waits for). Counts sit in a fixed column so a count going from 9 to 10
  never shifts the layout.
- `features/Board.jsx`: `layoutBoard` has a refs branch ("Step 1: Characters and places", Characters then Places,
  each ref its own box by `refSize`, full PNG) and the gated scene line (lock, "Waits for: name (state); ...", each
  name focuses that ref; the title muted). A closed scene with nothing drawn collapses to that line (no dashed boxes,
  keys skip it; shown in All and To review). `boxOf` returns a ref's own box; `sceneTop` for the drawer.
- `features/Slot.jsx`: `aspect` (per-slot shape), `full` (full PNG on the Board), no camera marks on refs; the stray
  `0` under an empty slot is fixed (`!!s?.v`).
- `features/Review.jsx`: on a ref, Review shows that ref alone in its own shape (name, then `Character, every scene`);
  the stage subtracts the drawer; preloads the next and previous ref; the old-version thumbnail in the ref's shape.
- Status line (name replaces the cut id for a ref, `left` follows the drawer), text sheet for a ref (Name, Kind,
  Used in, the note, Versions), Go to cut ("Characters and places" first, typing matches a ref name), Shift+A on a ref
  = A, Up/Down in Review on refs = K/J, the gate messages ("Scene 1: ... is open for drawing" green, "... waits again:
  ..." amber), the key sheet line for `\`.
- Removed from the page: the board switcher, "Add board" and its dialog, "Show test boards", the "Title: N new" link,
  the "No board in Studio yet" button. With no project: "No project open" and the `cli.mjs open` line.

**Docs**: `studio/README.md`, `studio/CONTRACT.md` (new section "Update 2026-11-16"), `.claude/skills/studio/SKILL.md`
(new step 0 Characters and places first; `cli.mjs open` instead of Add board; exit 4; the refs_approved line in the wait
table). `.gitignore`: `projects/*/*/studio/.wait-state`, the refs fixture pictures, `docs/plans/cast-places/*.png` and
`shots/` (media, local only), and `studio/node_modules` (a symlink here, which `studio/node_modules/` did not match).

## Tests

Before any change (fixtures rebuilt: synth, totli, loop with `make-fixtures.mjs`; Do Thaliyan and intro pictures
copied read-only from the main checkout's fixtures, their `studio/` history left out), on the old build:
ingest 29/29, phase1 16/16, phase2 16/16, phase3 56/56, review-fit 6/6, clickthrough 27/27, phase4 47/47 (a first run
stopped at a timeout at line 229, a timing flake; the rerun passed).

After (final build, `STUDIO_TMP` in the scratch folder, port 4757, background Chrome per the ui-testing skill):

| Test | Result |
|---|---|
| test-ingest | 29 of 29 |
| test-phase1 | 16 of 16 (the run before the drawer fix failed 2 CLS checks: a drawer count going from "2" to "11" moved by a few px; fixed with a fixed-width count column) |
| test-phase2 | 16 of 16 |
| test-phase3 | 56 of 56 |
| test-review-fit | 6 of 6 (now with the drawer open: every cut still fits) |
| test-clickthrough | 27 of 27 (changed, below) |
| test-phase4 | 47 of 47 (changed, below). Of 3 runs on the final build, 2 failed one check, "writes went through .<id>.tmp.png and a rename": the test's own fs.watch saw 8 and 9 of 10 tmp names. The old and the new codex_image.py both show 10 of 10 every time when timed alone (4 runs each), so this is macOS fs.watch dropping events under load, not the write path |
| test-refs (new) | 50 of 50 |

Tests changed and why:
- `test-clickthrough.mjs`: the board switcher, Add board, "Show test boards" and "Title: N new" checks are gone with
  those features. In their place: none of them is on the page; one board has no "Boards" group; a second board under
  the same folder shows both in the drawer's "Boards" group (project named by the folder) and a click opens it; a board
  under another folder, opened by the orchestrator, makes the page follow and drops the old project.
- `test-phase4.mjs`: before the "Esc closes the box" step it now waits until the page shows the release (a late "held"
  stream message could turn that H into a release; the same flake hit the baseline).
- `test-refs.mjs` (new; `make-fixtures.mjs refs` builds its board): konte ref fields and order; `status.json` gates,
  refs and scenes; `/api/boards` one project only; `codex_image --dry-run` gate lines; exit 4 with one gated line per
  scene; the section-4 size table at 1440 and 1280, drawer open and closed (570x321, 690x388, 610x343, 720x405, place
  315x560); labels, full PNG, the collapsed "Waits for" line; the drawer's numbered steps and locks; Review on a ref
  (1047x589 and 331x589 at 1440x813, the same with the drawer closed, 882x496 and 279x496 at 1280x720, 672x378 with the
  sheet and drawer open; within 1 px because the real sheets are 1672x941, a hair off 16:9), its cut line, status line
  and text sheet; G by ref name; `wait` refs_approved for S2 then S1, `.wait-state` open list, the scene opening
  without moving the refs, the green and amber messages, the gate closing again and reporting again; `--force`;
  `cli status`; scene tiles 154x274 (drawer open) and 164x291 (closed, as today); a drawer click; two boards of one
  project; `cli open` (URL, and exit 1 with no Studio); no page errors.

A board without refs: `layoutBoard` takes the same path as before (the refs branch and gate lines only run when a refs
cut or a closed gate exists), and the old layout tests (phase1 boxes, phase3 keys, review-fit) all pass.

## Screenshots (docs/plans/cast-places/shots/, local only, looked at)

All 12 opened and checked by me. Faces readable at both widths (the standing figures' heads on the lead sheet are
43 to 54 px wide depending on the width, per the spec table; the close-up head 170 px or more; 13 px before), no grey bands (each ref box is its picture's shape),
scene tiles as before.

- `board-1440-drawer-open-dark.png`, `board-1440-drawer-closed-dark.png`, `board-1280-drawer-open-dark.png`,
  `board-1280-drawer-closed-dark.png`: the refs section at each width
- `board-1440-gated-scenes-dark.png`: both scenes collapsed to "Waits for" lines; drawer step 2 locked
- `board-1440-drawer-open-dark-scenes.png`, `...-scenes-scrolled.png`: step 1 done (check), scenes open and drawn
- `board-1440-drawer-open-light.png`: the light look with the drawer
- `review-ref-sheet-1440-dark.png`, `review-ref-sheet-1440-light.png`, `review-ref-place-1440-dark.png`,
  `review-ref-1280-sheet-drawer-dark.png`: Review on a ref (sheet, place, sheet with the text sheet and drawer)

## Left / notes

- Not committed (media rule, now in `.gitignore`): the real ref pictures `docs/plans/cast-places/*.png` and the
  screenshots `docs/plans/cast-places/shots/`. `make-fixtures.mjs refs` needs the three ref pictures, so on another
  machine they must be copied there first (or pulled from HF if they are pushed with the reel's media).
- Fixture pictures for Do Thaliyan and the intro are no longer in this worktree's `projects/`; I copied them from
  `~/Desktop/sourabh-anime/studio/fixtures` (read only). `make-fixtures.mjs intro|dothaliyan` would fail here.
- In the drawer a long scene name is cut with an ellipsis (the full name is in the row's title). The fixed count
  column takes 28 px even on rows with no count; that is what keeps counts from shifting the layout.
- Not done (outside the spec): the overview map (`M`), Studio phase 5 (step rail). Later pipeline steps (3 Sound, 4
  Animation, 5 Final cut) are not shown, as the spec says, until they exist.
- Not merged, not pushed. The live Studio on 4747 (`~/Desktop/sourabh-anime`) still runs the old code; it picks this
  up only after the branch is merged there and Studio is restarted (his `.state/boards.json` keeps working; the page
  will show only the project of his current board).
- Files that were already changed before I started (`CLAUDE.md`, `studio/FEEDBACK.md`, reel, reel-art and
  reel-direction skills) are left as they were, not in my commits.
