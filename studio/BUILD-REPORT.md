# Studio build report: phases 0 to 3, the UX spec, scale

Branch `tool/studio`. Built to `docs/plans/studio-build-brief.md` and `docs/plans/studio-plan.md`, then to the later
notes, in this order of precedence: `docs/plans/studio-ux.md` (the look and the review flow; it wins), then
`docs/plans/studio-keys.md` and `docs/plans/studio-ekonte-layout.md` (data: any picture folder in the board), plus the
orchestrator's notes (no cut chip strip, picture size control, lazy pictures and virtualized rows, the switcher).

## What works

- `npm --prefix studio start`: one Node process on 127.0.0.1:4747 (builds the page if needed). Up in 0.17 s.
- **Server.** chokidar watches only the folders konte.json names. Every new picture content becomes a version
  (copy in `studio/versions/`, one line in `events.jsonl`); a file is read once, fully decoded (half files refused and
  retried), hashed. Status is derived from the history; `status.json` and `rejects.json` are written for agents. Any
  `img` path in the board is a slot (`frames/`, `ekonte/`, `frames-ek/`), so reel 8's konte.json loads unchanged;
  CONTRACT.md has an update section saying so. SSE with replay by event number (survives a server restart).
- **Verdicts.** Per frame (each panel on its own), bulk in one request, refused on a stale version, rounds with Send
  and the "send each reject at once" switch, undo, changed-after-approval kept and flagged, Lock (only when every
  frame is drawn and approved).
- **Page, to studio-ux.md.** Dark screening room (light look in the menu). Top bar: board, filter with its count,
  then only what is relevant (Reconnecting, N drawing, N new, Send N rejects, Lock, another board's "Title: N new"),
  picture size, menu. Status line: where he is, one message slot (no toasts), the selection bar. Board: a contact
  sheet, cuts as joined strips, a 3 px state strip and one fixed line under each picture. Review: one cut fills the
  window by the fit rule, full PNGs, a caption on the focused frame, the rejected version as a thumbnail and V to flip
  in place. Space look closer, T cut text sheet, O camera marks, G go to cut, Shift+A approve a cut, all keys of
  section 8 marked "must" plus G and O.
- **Picture size.** `=` or `+` bigger, `-` smaller (1 to 8 columns, or Auto), per board, also in a grid popover;
  the focused frame stays in view.
- **Scale.** The Board's geometry is computed, so only rows in view plus two screens are rendered, each at its exact
  place; thumbnails are fetched only within a screen of the view; off-screen arrivals change data only; focus moves,
  Up/Down, End and Go to cut reach rows not rendered yet. Review preloads the next and previous cut's full pictures.
- **Switcher.** Test boards hidden unless "Show test boards" is on; real boards grouped Needs you (to review or
  drawing now), Other boards (by latest activity), Done (locked, collapsed); one muted line each. Studio opens on the
  most recently active real board. Add board lists only `projects/*/*`.
- `npm --prefix studio run check`: em-dashes anywhere, emojis and exclamation marks in page text (oxc AST).

## Tests and measured results (final run, all on one build; a second full run passed too)

All tests run against COPIES on port 4757 with their own state and cache (never 4747/4748, never `projects/`).
Browser: a background Chrome per the ui-testing skill, measured visible at 120 frames/s (not throttled); focus never
left the terminal. "Under 2 s" is measured from the moment the writer finished the file to the moment the page had
decoded and shown the new picture.

| Suite | Result | Measured |
|---|---|---|
| Phase 0 | pass | up in 0.17 s, 82 MB RSS idle |
| `test-ingest.mjs` (no browser) | 29 / 29 | 4 write modes (atomic, cp, chunked, stalled 400 ms half way): 20 in 2 s reach the page, max 360 ms; 25 versions, no duplicate, all decode and match their hash; the stalled writer's half file was read and refused 34 times, never stored or shown; thumbnail URL image/webp, full image/png, immutable cache |
| `test-phase1.mjs` | 16 / 16 | burst 20 in 2 s: max 346 ms, median 329 ms; CLS 0; 67 boxes moved 0.00 px; scroll unchanged; exactly the 20 changed slots re-rendered. A burst far below the view: in the page data, 0 pictures fetched, CLS 0, then loaded when scrolled to. Redraw 5: 0 blank of 1160 / 1145 / 4510 animation frames (atomic / cp / chunked). Kill mid-burst, restart 1.7 s later: page caught up 1.1 s after restart. Reel 8 unchanged: 72 cuts, 133 frames (2 shared by two cuts), all 133 shown while scrolling, at most 60 pictures in the page. Server 101 MB |
| `test-phase2.mjs` | 16 / 16 | 50 land, 45 approved, 5 rejected in the page and sent (rejects.json: reason, version, cut, old file), redrawn in place: To review shows exactly those 5 with v2 and `was: <reason>`; counts todo 50 + review 5 + approved 45 + rejected 0 = 100; top bar `To review 5`; restart: identical state and page; stale verdict refused (`current: 2`); changed after approval flagged with v1 kept; two redraws after a reject keep the v1 reason; U undoes |
| `test-phase3.mjs` | 56 / 56 | shift-click 30 + A: 1 request, 30 history lines, CLS 0, 0.00 px moved, focus to the next to review, message `Approved 30 frames  U undo`. Keyboard-only pass over 50 (45 A, 5 R): key to next frame focused average 8 ms, max 23 ms (the typed reason, with its typing, 88 ms); a repeated reason in two keys (R, 1) four times; filter rows moved 0.00 px; end of list says `Nothing left to review. 5 rejects wait: S sends them`. Every key: J K arrows, Down/Up on the Board and by cut in Review, N (wraps), Home End X C Shift+J Cmd+A Esc, a filter change clears the selection, Space look closer, Enter Review, J/A/U in Review, Shift+A, Cmd+Z, two A presses 10 ms apart judge two frames, a held A judges one, 1 to 4, ?, T, O, G, R on a selection, S, V flip on the Board (A refused while the old one shows), the Review caption of a redraw, Esc closes the reason box, `.` takes in 3 late frames |
| `test-review-fit.mjs` | 6 / 6 | every cut of 4 boards fits Review at 1440 x 813 with no scroll, and Down visits every cut (Do Thaliyan 41/41, reel 8 72/72, intro 55/55, made-up 42/42). Sizes: 16:9 1 picture 1047 x 589, 2 698 x 393, 3 and 4 495 x 278, 2 with the text sheet 530 x 298; 9:16 1 to 4 331 x 588, 5 272 x 484 (the spec's table). Review preloads only the next cut's full pictures |
| `test-clickthrough.mjs` | 27 / 27 | Lock off in the menu with its reason, on in the top bar when all approved, `Storyboard locked`; send-at-once switch on and off (a reject goes out at once, `sent in round 1`); R and N in Review; konte.json edited while open (`Sheet changed: 1 cut added`), a half-saved konte.json keeps the last sheet with one amber line; `2 drawing` from agents/*.json with the list, an agent quiet 10 min drops out; server down: `Reconnecting`, A answers `Not saved: Studio is not running`, back by itself; `=` bigger keeps focus in view, `-` smaller, popover 3 columns remembered per board; test boards hidden until the switch is on; Add board lists only projects/; switcher; another board's `Title: 3 new` link switches to it; key sheet; light look |
| `test-big.mjs` (1000 slots, 400 cuts, 9:16) | 5 / 5 | pictures in the page at most 71 while wheel-scrolling the whole board (1000 with every row rendered); frames 9.4 ms average, 0 of 621 over 34 ms, worst 18 ms; burst of 20: shown max 337 ms, CLS 0, 0.00 px moved; test Chrome (all its processes) 1046 MB at load, 1209 MB after scrolling all 1000, against 1756 and 1785 MB with every row rendered; JS heap 8 MB (32 MB rendered); page nodes 1114 at load (13 288 rendered); ingest of 980 frames 41 s; server 112 MB after ingest, 144 MB at the end of both browser runs (earlier run 132 MB) |

Server RAM (target 150 MB): 101 MB with reel 8 (133 files), 140 MB with Do Thaliyan (104 real 1920 frames), 138 MB
with the intro (47 real), 112 to 144 MB with 1000 placeholder frames (close to the limit: it grows while pages fetch
thumbnails; a board of 1000 real 1920 frames was not measured). It was 176 MB before ingests were limited to
one at a time.

## Screenshots (`studio/fixtures/shots/`, git-ignored)

Board: `board.png`, `board-S1-01.png` to `board-S1-04.png` (Do Thaliyan), `board-end.png`, `board-light.png`,
`board-camera-marks.png`, `totli-board.png`, `intro-board.png`, `phase1-board.png`, `phase3-board.png`.
Filter view: `phase2-filter-needs.png`, `phase3-filter-after-pass.png`, `click-all-approved.png`.
Reject box: `reason-box.png`, `phase3-reason-box.png` (recent reasons 1 to 9), `phase3-reason-box-two.png`
(a selection), `click-review-reason-box.png`. Review (the detail view): `review.png`, `review-text-sheet.png`,
`phase3-review.png`, `phase3-review-redrawn.png`, `totli-review.png`; `look-closer.png`; `phase3-flip.png`.
Also `click-menu.png`, `click-agents.png`, `click-keys.png`, `click-size-3.png`, `click-light.png`.

## Install

`npm install --prefer-offline`: 190 packages, 145 MB on disk, installed in 4 s entirely from the npm cache (no
network download measured). Versions pinned to sourabh-community's lock for shared packages; new: chokidar 4.0.3,
sharp 0.35.5 (sharp works; `sips` was not needed). sonner was installed then removed (the spec has no toasts).
Playwright is NOT a Studio package: tests load it from `~/Desktop/ecom-extract/node_modules/playwright` (1.57.0).

## Deviations, decisions, bugs found and fixed

- Reel 8 names 133 of 135 pictures `ekonte/<id>.png`. Per studio-ekonte-layout.md any folder in the board is a slot.
- Ingest is one at a time (RSS under 150 MB with real frames); latency stayed about 330 ms.
- Fixed while testing: fast A skipped a frame (focus now moves when the key is pressed; key repeat ignored); undo was
  recorded only when the server answered (a quick U undid the previous verdict); a selection survived a filter change;
  REDRAWN was lost after a second redraw; Review got stuck on cuts sharing a picture with an earlier cut (reel 8:
  Down visited 2 of 72 cuts); Enter after using a menu reopened it (focus went back to the trigger); a first picture
  was announced as a new version; the message slot shifted layout; the column count ignored a 9:16 board's aspect.
- Thumbnails 404'd from the dot folder `.cache` (found and fixed by the orchestrator in `index.js`); test servers
  now use a `.cache` dot folder and a test checks the content types.
- Picture width: the spec's Board widths (about 340 px at 1440, 164 px for 9:16) replace the plan's 420 px; Review
  is larger than 420 px.

## Not done

- Hold (`H`, `Drawing held`), `cli.mjs wait`, `prune`, `codex_image.py` changes: phase 4 and 5, as the brief says.
- Overview map (`M`): the spec marks it "later"; not built. Go to cut (`G`) is built.
- The "nothing drawn for the first 300 ms" loading rule: not built (boxes are reserved, pictures fade in).
- The switcher's grouping (Needs you, Other, Done) and "opens on the most recent board" apply to real boards only;
  tests never touch `projects/`, so they were checked by reading the code and on test boards, not on real boards.
- Phone width: not designed (spec: 1280 px and wider).

## State at the end

The live server on 4747 belongs to the orchestrator's pane (node --watch plus Vite on 4748); it was left alone (so I
did not start my own there) and its `dist/` is current. It has the intro-opening, big and synth fixture boards added;
`make-fixtures.mjs` would wipe their `board/studio/` history, so it was not re-run on those after they were added.
No test server, test Chrome or scratch board copy is left.

## Phase 4: the agent loop (docs/plans/studio-phase4-brief.md)

### Built

- **`node studio/cli.mjs`** (plain file reads and writes, no server, no npm packages): `wait` (fs.watch on
  `BOARD/studio/`, one JSON line: `round` with its frames and the rejects path, `hold` with its note, `all_approved`,
  `timeout`; what it reported is kept in `BOARD/studio/.wait-state`, so a wait started after the event still returns it
  and the next one never repeats it; `--since ROUND` overrides; order when several are true: hold, round,
  all_approved), `rejects` (readable work list, says HELD first when held), `status` (one line), `hold` / `release`
  (the same `hold.json` the page writes), `agent` (`studio/agents/<name>.json` with local time), `prune` (lists;
  `--yes` deletes only on a locked board unless `--force`; keeps every picture folder and `events.jsonl`).
- **Server:** `hold.json` is read at start and watched; the page's Hold (`POST /api/boards/:id/hold`) and a CLI write
  both become ONE `hold` line in `events.jsonl` (by `sourabh` or `cli`) and one SSE `hold` message; the hello message
  and the board snapshot carry the hold, so a reconnecting page is right.
- **Page:** `H` opens a one-line note box (Enter holds, Esc cancels; `H` again releases); `Drawing held` (amber) in the
  top bar's relevant zone, its note in the tooltip, click releases; menu row `Hold drawing H` / `Release drawing H`;
  `Hold drawing` at the bottom of the agents popover; the message slot says `Drawing held. Running pictures finish, no
  new one starts. H releases`; `H` in the key sheet.
- **`scripts/codex_image.py`:** `--board BOARD` (or `"board"` in the job file, top level or in defaults): Hold read
  before each job (no new job, running ones finish, `held: N jobs not started: <ids>`, exit 3); every output written as
  `.<name>.tmp.png` then renamed (also without `--board`); for an `out` in `BOARD/frames/` the note
  `frames/<id>.json` before the png and `studio/agents/codex_image.json` (`drawing S1-03b (3 of 10)`, then `finished`
  or `held`); a frame in `rejects.json` may be overwritten without `--force`; `--dry-run` prints the hold check and
  each job's slot (empty, reject, needs `--force`); `--fake` (tests: a placeholder picture with the id, no Codex call,
  `CODEX_IMAGE_FAKE_SECS`, default 0.5). Everything else unchanged.
- **Fixtures:** `make-fixtures.mjs loop fixer` (10 slots, 6 cuts each; only when named). `.gitignore`: only their
  konte.json is tracked.
- **Docs:** `CONTRACT.md` update section (cli commands, `--board`, exit codes, a 5-step fixer recipe); README.

### Tests (all on fixture copies or `studio/fixtures/fixer`, port 4757, background Chrome per the ui-testing skill)

| Test | Result | Measured |
|---|---|---|
| `test-phase4.mjs` | 47 / 47 | dry-run shows the hold check and all 10 slots, writes nothing. `codex_image.py --fake --board` draws all 10 in 0.8 s (exit 0): 10 `.<id>.tmp.png` names seen then renamed, 0 half reads in Studio (retries 0, badDecode 0), each version `by codex_image`, its note, `source Codex image_gen`; notes deleted on ingest; agent file `finished 10 of 10`. `wait` blocks through approvals and unsent rejects, wakes 210 ms after Send with exactly the 2 frames (round 1); a wait started after (`--since 0`) returns in 39 ms; the next wait times out (no repeat). `rejects` and `status` text right. An approved frame without `--force`: exit 1, still v1. The fake fixer's 2 jobs overwrite the rejects without `--force`; Studio: v2, to review, redrawn with the old reason; rejects.json empty; the page's To review shows exactly the 2 with `was: <reason>`. Hold: H + note + Enter writes hold.json and wakes `wait` with the note; `Drawing held` amber; a job run while held starts nothing, exit 3; click releases (wait wakes, hold false); `cli hold` shows in the page with its note; menu row `Release drawing H`; agents popover Hold opens the box with focus in it; H releases; Esc holds nothing; 6 hold changes = 6 history lines (page and cli). Approving the 2 in the page: `wait` says `all_approved`, once. `prune --yes` refused while not locked; after Lock it lists 12 version files, status, rejects, agents, thumbnails, then leaves `studio/events.jsonl` only, frames untouched. **Hold during a 10-job run** (2 at once, 1.5 s each, `cli hold` when the 2nd job starts): exit 3, 2 started, 2 finished, 2 pictures, 8 not started and listed, agent status `held: 8 jobs not started`, Studio shows the hold and exactly 2 pictures |
| `agent-check.mjs` (a real agent) | 7 / 7 | One Sonnet agent in a herdr pane, advisor off (`--settings '{"advisorModel":""}'`), prompted only "follow studio/CONTRACT.md; fix the rejects of board studio/fixtures/fixer/board with codex_image.py --fake". It fixed both rejects in 0.47 min: both v2 and redrawn with the old reasons, no other frame touched, rejects.json empty, notes `eyes now look out of the window` / `steel glass moved to her right hand`, its own status `done: fixed S1-01b S1-04b`, used the old versions as refs, jobs file in the board folder (outside frames/), nothing written outside the fixture board. Pane closed after |
| Earlier suites, rerun on this build | all pass | ingest 29/29, phase 1 16/16, phase 2 16/16, phase 3 56/56, review-fit 6/6, clickthrough 27/27. `npm run check` clean. test-big not rerun (no change on that path) |

Screenshots: `fixtures/shots/phase4-redrawn.png`, `phase4-hold-box.png`, `phase4-held.png`, `phase4-agents-hold.png`.

### Decisions and notes

- `wait` reads `rejects.json` (not only the round line in `events.jsonl`), so it never wakes before the work list it
  points at is written. A round whose rejects were all redrawn before anyone waited is not reported (nothing to do).
- On a first wait (no `.wait-state`) a board that is held now reports `hold` at once; not held reports nothing.
- `all_approved` fires on the change to all approved, once; a frame that reopens arms it again.
- `prune --yes` needs a locked board (or `--force`): pruning an open board would delete the versions the page shows.
- `codex_image.py` still checks "exists, use --force" AFTER the Codex call, as before (kept as is per the brief; it
  costs quota when a job targets a filled slot by mistake; checking before the call would be a small later change).
- The plan's phase 4 row also names "rough-board skill points at the contract; live.py pages retired": not done here,
  the brief says the orchestrator writes the studio skill.
- Hold changes restarted nothing on 4747/4748; the build in `dist/` was refreshed (the page on 4747 picks up the Hold
  UI on reload; its server reloads itself under `node --watch`).

## Orchestrator checks after phase 4 (2026-11-15)

- **Hold race fixed** (`web/src/App.jsx`): `test-phase4` failed 6 of 47 on a rerun: an `H` pressed right after holding
  saw the old state (the server had not answered yet) and opened the box again instead of releasing. The page now
  sets the hold state at once (rolled back if the server refuses). After: 47/47 twice; clickthrough 27/27; phase 3 56/56.
- **Flake seen once:** "writes went through .<id>.tmp.png" counted 9 of 10 tmp names in a 0.8 s fake burst (the
  watcher can miss a tmp name that lives a few ms); the two reruns passed. The check is about observation, not the write.
- **`codex_image.py`** now refuses a filled slot BEFORE the Codex call (no quota spent): checked, 0 s. One real image
  (not `--fake`) made after the phase 4 changes: 1254x1254 PNG and its jsonl line written, 30 s.
- **Wait loop in the orchestrator's harness:** a background `cli.mjs wait` stayed blocked through two rejects and woke
  with exactly those 2 frames when Send was pressed; `cli.mjs rejects` printed the work list.
