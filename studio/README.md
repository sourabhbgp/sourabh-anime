# Studio

A small local web app that shows a storyboard live while agents draw it, and takes Sourabh's verdicts.
Spec: `docs/plans/studio-plan.md` (keys: `docs/plans/studio-keys.md`). The rules agents follow: `CONTRACT.md`.

## Start

```
npm --prefix studio install --prefer-offline   # first time only (190 packages, 145 MB)
npm --prefix studio start                      # http://127.0.0.1:4747
```

`start` builds the page if there is no build (or the page source is newer), then ONE Node process serves the
page, the API, the live event stream and the pictures on 127.0.0.1 only. The orchestrator opens a project:
`node studio/cli.mjs open projects/<project>/board` (or `POST /api/boards {"path": ...}`). Studio then shows that
project only (the board's parent folder and its boards); the page has no switcher and no "Add board".

- `npm --prefix studio run dev`: Vite on 4748 (proxies to 4747), only while the page itself is being changed.
- `npm --prefix studio run check`: fails on an em-dash anywhere in Studio, or an emoji or exclamation mark in
  any text the page shows (string literals and JSX text, parsed with Vite's oxc parser).
- Environment: `STUDIO_PORT` (4747), `STUDIO_STATE` (`studio/.state/`: which boards are added, the "send each
  reject at once" switch), `STUDIO_CACHE` (`studio/.cache/`: thumbnails).

## How it works

```
agent writes BOARD/frames/S1-03b.png (tmp + rename, or in place)
  -> chokidar event (only the folders konte.json names, plus konte.json and studio/agents/)
  -> wait 120 ms for the file to settle; read it ONCE; size/mtime must not change while reading
  -> full decode with sharp (a half-written PNG fails and is retried every 150 ms, up to ~6 s)
  -> same hash as the last version? nothing to do. Else:
     copy to BOARD/studio/versions/S1-03b/v002.png, 840 px WebP thumbnail to studio/.cache/,
     read and delete the optional S1-03b.json note, append one line to BOARD/studio/events.jsonl
  -> status.json and rejects.json rewritten (150 ms debounce), one SSE message per 100 ms burst
  -> the page patches that frame only; the card loads /media/<board>/S1-03b/v002.webp off-screen,
     decodes it, lays it over the old picture, then drops the old one (no blank, no flicker)
```

- **Server** (`server/`): `board.js` (one board: watch, ingest, events, verdicts, rounds, lock), `derive.js`
  (status is worked out from the history, never stored), `konte.js` (reads konte.json; any `img` inside the
  board is a slot, frame id = file name), `hub.js` (SSE: a page that reconnects sends its last event number and
  gets every frame changed since), `registry.js` (boards added, settings), `media.js` (decode, thumbnails;
  one ingest at a time, sharp cache off, keeps RSS under 150 MB with real 1920x1080 frames), `index.js` (routes).
- **Page** (`web/src/`), built to `docs/plans/studio-ux.md`: React 19, Tailwind v4 and shadcn pieces copied from
  sourabh-community, dark screening-room tokens in `index.css` (light look in the menu). `lib/store.js` keeps frames,
  focus and selection outside React; each picture slot listens to its own frame id, so one event re-renders one slot.
  `lib/stream.js` is the SSE client. `App.jsx` holds the views and every key (studio-ux.md section 8).
  - **Board** (`features/Board.jsx`): a contact sheet. Its geometry is computed (row flow like CSS grid, heights from
    the aspect and the column count), so only the rows in view plus two screens are rendered, each at its exact place;
    `lib/lazy.js` fetches a thumbnail only when its box is within a screen of the view. Picture size: `=` or `+`
    bigger, `-` smaller (1 to 8 columns, or Auto), per board, also in the grid popover. `?novirtual=1` renders
    every row (for comparison only).
  - **Review** (`features/Review.jsx`): one cut fills the window by the spec's fit rule, full PNGs, a caption about
    the focused frame; the next and previous cut's full pictures are preloaded. Space looks closer, V flips old and
    new in place, T opens the cut text sheet.
  - **Status line** (`features/StatusLine.jsx`): where he is, one message slot (no toasts), the selection bar.
  - **Project drawer** (`features/Nav.jsx`, 240 px, left, `\` or Cmd+\, remembered in `studio.nav`): the project name,
    then the pipeline as numbered steps: 1 Characters and places (count to review, "Approve before scenes" until all
    are approved), 2 Scenes (locked until step 1 is done; each scene with its count, a lock while gated). A "Boards"
    group appears when the project has two or more boards. Later steps (Sound, Animation, Final cut) go in as numbered
    steps when they exist.
  - **Characters and places** (docs/plans/studio-cast-places-ux.md): a konte cut with `"refs": true` is drawn first as
    "Step 1: Characters and places", Characters then Places, each ref LARGE in its own real shape (every ref the same
    picture area: `refSize` in `Board.jsx`), full PNG. Review on a ref shows that ref alone. **The gate**: the server
    works out per scene whether every ref that gates it is approved (`gates` in the snapshot, every `frames` message
    and `status.json`); a closed scene with nothing drawn collapses to one "Waits for" line. Details: `CONTRACT.md`.
- **Verdicts** name the version seen: a redraw that lands first makes the server refuse ("redrawn since, look
  again"). The latest verdict on a version wins, which is how undo works (`cleared` puts it back to needs
  approval). Rejects are saved at once and go to agents as a round when Send is pressed (or at once with the
  switch); a round writes `rejects.json`.
- **Hold** (`H`, a one-line note, Enter): writes `BOARD/studio/hold.json` and one `hold` line in the history; the top
  bar shows `Drawing held` (amber, click or `H` releases); also in the menu and the agents popover. Studio watches
  hold.json, so `cli.mjs hold` from a terminal shows up in the page the same way.
- **Lock** exists (on only when every frame is drawn and approved). Phase 5 (the step rail) is not built.

## The agent loop (phase 4): `cli.mjs` and `codex_image.py --board`

```
node studio/cli.mjs wait BOARD [--timeout S] [--since ROUND]   one JSON line: round | hold | refs_approved | all_approved | timeout
node studio/cli.mjs rejects BOARD          the fixer's work list, readable
node studio/cli.mjs status BOARD           one line of counts (refs and gated scenes too)
node studio/cli.mjs open BOARD [--port P]  show this board's project in the running Studio
node studio/cli.mjs hold BOARD "note"   /   release BOARD
node studio/cli.mjs agent BOARD <name> "<doing>"
node studio/cli.mjs prune BOARD [--yes]    reel close: old versions, derived files, thumbnails (locked boards)
python3 scripts/codex_image.py --board BOARD --jobs jobs.json [--fake]
```

`cli.mjs` reads and writes plain files under `BOARD/studio/` (no server needed, no npm packages). `wait` uses
fs.watch on that folder and remembers what it reported in `BOARD/studio/.wait-state`, so it also works when started
after the event. `codex_image.py --board` checks Hold before each job (exit 3 when held), then the gate (a closed
scene's jobs do not start, exit 4), writes by tmp + rename,
writes the note and its agent status, and may overwrite a frame in `rejects.json` without `--force`. The whole loop
with commands is in `CONTRACT.md` (update "the agent loop"); a fixer agent needs only that file.

## Tests

All tools start their own server on port 4757 with board COPIES in a temp folder (`STUDIO_TMP`, default the OS
temp folder). They never touch `projects/`, the fixtures or a server on 4747/4748. Browser tests use a background
Chrome that never takes focus (the ui-testing skill) and Playwright from `~/Desktop/ecom-extract` (not a Studio
package; set `PLAYWRIGHT_DIR` to use another copy). `STUDIO_HEADLESS=1` runs headless instead.

```
node studio/tools/make-fixtures.mjs        # synth, totli (reel 8 konte), intro (cuts-to-konte), dothaliyan, big
node studio/tools/make-fixtures.mjs refs   # the refs board: the 3 real refs in docs/plans/cast-places/ (local media)
npm --prefix studio run build
node studio/tools/test-ingest.mjs          # 3 write modes, no browser
node studio/tools/test-phase1.mjs          # burst, layout shift, redraw, kill/restart, reel 8, RAM
node studio/tools/test-phase2.mjs          # verdicts, rounds, filters, restart, stale
node studio/tools/test-phase3.mjs          # bulk, keyboard pass, every key
node studio/tools/test-review-fit.mjs      # every fixture cut fits Review at 1440 x 813, Down visits every cut
node studio/tools/test-clickthrough.mjs    # sheet edits, agents, one project + drawer Boards group, Lock, size control, server down
node studio/tools/test-phase4.mjs         # agent loop: codex_image --fake --board, wait, fixer, Hold (page + cli), prune
node studio/tools/test-refs.mjs           # characters and places: sizes, gate, drawer, Review on a ref, wait, exit 4, one project
                                          # (make-fixtures refs first; screenshots in docs/plans/cast-places/shots/)
node studio/tools/agent-check.mjs          # a real agent: sets up fixtures/fixer, then start one in a herdr pane (below)
node studio/tools/test-big.mjs             # 1000 slots: pictures in the page, memory, scroll, burst (make-fixtures big first)
node studio/tools/rss.mjs do-thaliyan      # server memory with a board
node studio/tools/look.mjs do-thaliyan --cuts S1-01,S1-02   # screenshots in fixtures/shots/
```

`agent-check.mjs` rebuilds `fixtures/fixer/board`, draws it with `codex_image.py --fake`, rejects and sends 2, prints
READY and waits (up to `--minutes`, default 20) while you start ONE agent in a herdr pane
(`herdr agent start t-fixer --kind claude --pane <id> -- --model sonnet --settings '{"advisorModel":""}'`) and prompt
it only "follow studio/CONTRACT.md; fix the rejects of board studio/fixtures/fixer/board with codex_image.py --fake".
Then it checks the result. `make-fixtures.mjs loop fixer` builds the two 10-slot boards (only when named).

`burst.mjs` and `redraw.mjs` also run alone against any board COPY: `--mode atomic|cp|chunks|stall`.
Careful: `make-fixtures.mjs <name>` deletes and rebuilds that fixture folder, including any `board/studio/` history a
running Studio on 4747 keeps there (the intro fixture is in use on 4747 now).
`cuts-to-konte.mjs <folder>` turns an older `cuts.json` into a `konte.json` (run it on a copy).
