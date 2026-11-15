# Studio build report: phases 0 to 3

Branch `tool/studio`. Built to `docs/plans/studio-build-brief.md` and `docs/plans/studio-plan.md`, with the
orchestrator's later notes: keys to `docs/plans/studio-keys.md`, data and multi-panel review to
`docs/plans/studio-ekonte-layout.md`, cut chip strip removed, the cut card LOOK on hold for
`docs/plans/studio-ux.md` (see "Look" below).

## What works

- `npm --prefix studio start`: one Node process on 127.0.0.1:4747 (builds the page if needed). Up in 0.17 s.
- Live board: chokidar watches only the folders konte.json names (plus `frames/`, konte.json and
  `studio/agents/`). Every new picture content becomes a version (copy in `studio/versions/`, a line in
  `events.jsonl`); status is derived from the history; `status.json` and `rejects.json` written for agents.
- Any `img` path inside the board is a slot (`frames/`, `ekonte/`, `frames-ek/`); frame id = file name.
  Reel 8's real konte.json loads unchanged. CONTRACT.md has an update section saying so.
- SSE with replay by event number (survives a server restart); one card re-renders per changed frame; a
  picture is swapped only after the new one decoded; every slot reserves its box, so nothing moves.
- Verdicts per frame (a panel is judged on its own), bulk verdicts in one request, stale-version refusal,
  rounds with Send and the "send each reject at once" switch, undo, changed-after-approval flag, filters
  that keep their rows ("N new to review" pill, `.` takes them in), the detail view with old and new side by
  side and V to flip, the Story dialog when konte.json has `story`, Lock (on only when all drawn and approved).
- Keys exactly as `docs/plans/studio-keys.md`, including C (select every panel of the cut), the reason box
  next to the frame with 1 to 9 for the last 9 reasons, and the always-visible key bar.
- `npm --prefix studio run check`: em-dashes anywhere, emojis and exclamation marks in page text (oxc AST).

## Tests and measured results

All run against COPIES on port 4757 (never 4747/4748). Browser: background Chrome per the ui-testing skill,
measured visible at 120 frames/s (not throttled), focus never left the terminal. "Under 2 s" is measured from
the moment the writer finished the file to the moment the page had decoded and shown the new picture.

| Test | Result |
|---|---|
| Phase 0: start, RAM | up in 0.17 s, 82 MB RSS idle |
| Ingest, 3 write modes (`test-ingest.mjs`, 21 checks) | atomic, cp, chunked: 20 in 2 s all reach the page, max 360 ms; redraw 5 each a new version; exactly 25 versions, no duplicate; every stored version decodes and matches its hash; sidecar note read and deleted; thumbnail URL image/webp, full image/png, immutable cache |
| Burst 20 in 2 s (`test-phase1.mjs`) | each visible max 340 ms, median 329 ms; CLS 0; 140 slot and row boxes moved 0.00 px; scroll 2400 -> 2400; exactly 20 cards re-rendered |
| Redraw 5, no blank frame | atomic 0 blank of 1205 samples, cp 0 of 2060, chunked 0 of 2250 (every animation frame) |
| Kill server mid-burst, restart 1.7 s later | page caught up by itself: all 20 shown 1.1 s after restart |
| Reel 8 real konte.json | 72 cuts, 135 slots, 135 pictures shown (133 files; 2 shared by two cuts) |
| Server RAM | 95 MB with reel 8 (133 files); 140 MB with Do Thaliyan (104 real 1920x1080 frames); 138 MB with the intro (47 real). Was 176 MB before ingest was limited to one at a time |
| Phase 2 (`test-phase2.mjs`, 15 checks) | 50 land, 45 approved, 5 rejected in the page and sent (rejects.json: 5 with reason, version, cut, old file), redrawn in place: Needs my approval shows exactly those 5 with REDRAWN and the old reason; counts todo 50 + needs 5 + approved 45 + rejected 0 = 100; restart: identical state and page; stale verdict refused (`current: 2`); changed-after-approval flagged with v1 kept; U undoes |
| Phase 3 bulk | shift-click 30 + A: 1 POST, 30 history lines, counts right, CLS 0, boxes moved 0.00 px, focus to the next frame needing approval |
| Phase 3 keyboard pass | 50 frames in Needs my approval, keyboard only (45 A, 5 R): key to next frame focused average 42 ms, max 604 ms (the typed reason); a repeated reason in two keys (R, 1) four times; filter rows moved 0.00 px. At a person's pace that is well inside 1 s per approval |
| Phase 3 every key (40 checks) | J K arrows N Home End X Space C Shift+J Cmd+A Esc Enter, detail J A U V Esc, Cmd+Z, 1 to 4, ?, R on a selection (one shared reason), S, Esc closes the reason box, `.` takes in 3 late frames |

## Screenshots (`studio/fixtures/shots/`, git-ignored)

`phase0-empty.png`, `phase1-board.png`, `phase1-board-after-burst.png`, `phase1-totli.png`,
`phase2-filter-needs.png` (filter view), `phase2-reason-box.png`, `phase3-reason-box-recent.png` and
`phase3-reason-box-two.png` (the reject box), `phase3-detail.png`, `phase3-detail-redrawn.png` (detail view),
`phase3-filter-after-pass.png`, `phase3-board.png`, `dothaliyan.png`, `dothaliyan-S1-01.png` to `-S1-04.png`,
`dothaliyan-dark.png`, `look-intro-opening.png`.

## Install

`npm install --prefer-offline`: 190 packages, 145 MB on disk, installed in 4 s entirely from the npm cache
(no network download measured). Versions pinned to sourabh-community's lock for shared packages; new:
chokidar 4.0.3, sharp 0.35.5 (sharp works, `sips` fallback not needed). Playwright is NOT a Studio package:
tests load it from `~/Desktop/ecom-extract/node_modules/playwright` (1.57.0).

## Deviations and decisions

- The brief said reel 8 uses `frames/`; it uses `ekonte/` for 133 of 135 panels. Following the e-konte layout
  note, any folder inside the board is now a slot, so the real konte.json is loaded unchanged.
- The intro opening board has 47 top-level pictures for 55 cuts (6 subfolders left out): 8 slots show "to draw"
  and 8 files are in the Unplaced tray.
- One ingest at a time (not two) to keep RSS under 150 MB with real frames; latency unchanged (~330 ms).
- Counts and version labels sit in fixed-width slots (a 9 to 10 change shifted text and scored CLS 0.0002).
- The old modal reject dialog was replaced by the reason box next to the frame (studio-keys.md).
- Toasts sit bottom-left above the key bar so they never cover the reason box or the detail text.
- Thumbnails 404'd from the dot folder `.cache` (found and fixed by the orchestrator in `index.js`); test
  servers now use a `.cache` dot folder too, and a test checks the content types.

## Not done or cut

- Hold, `cli.mjs wait`, `prune`, `codex_image.py` changes: phase 4 and 5, as the brief says.
- Phone width: not tested; Studio is a laptop tool (two 420 px pictures plus text).
