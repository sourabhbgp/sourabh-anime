# Studio

A small local web app that shows a storyboard live while agents draw it, and takes Sourabh's verdicts.
Spec: `docs/plans/studio-plan.md` (keys: `docs/plans/studio-keys.md`). The rules agents follow: `CONTRACT.md`.

## Start

```
npm --prefix studio install --prefer-offline   # first time only (190 packages, 145 MB)
npm --prefix studio start                      # http://127.0.0.1:4747
```

`start` builds the page if there is no build (or the page source is newer), then ONE Node process serves the
page, the API, the live event stream and the pictures on 127.0.0.1 only. Add a board from the board menu
("Add board" lists every `projects/*/*/konte.json` and the fixture boards).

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
- **Page** (`web/src/`): React 19, Tailwind v4 and shadcn pieces copied from sourabh-community (tokens in
  `index.css`). `lib/store.js` keeps frames outside React; each card listens to its own frame id, so one event
  re-renders one card. `lib/stream.js` is the SSE client. `App.jsx` has the keys (`docs/plans/studio-keys.md`).
- **Verdicts** name the version seen: a redraw that lands first makes the server refuse ("redrawn since, look
  again"). The latest verdict on a version wins, which is how undo works (`cleared` puts it back to needs
  approval). Rejects are saved at once and go to agents as a round when Send is pressed (or at once with the
  switch); a round writes `rejects.json`.
- **Not built yet** (phase 4 and 5): Hold, `cli.mjs wait`, `prune`, `codex_image.py` reading Hold. The Lock
  button exists (on only when every frame is drawn and approved).

## Tests

All tools start their own server on port 4757 with board COPIES in a temp folder (`STUDIO_TMP`, default the OS
temp folder). They never touch `projects/`, the fixtures or a server on 4747/4748. Browser tests use a background
Chrome that never takes focus (the ui-testing skill) and Playwright from `~/Desktop/ecom-extract` (not a Studio
package; set `PLAYWRIGHT_DIR` to use another copy). `STUDIO_HEADLESS=1` runs headless instead.

```
node studio/tools/make-fixtures.mjs        # synth, totli (reel 8 konte), intro (cuts-to-konte), dothaliyan
npm --prefix studio run build
node studio/tools/test-ingest.mjs          # 3 write modes, no browser
node studio/tools/test-phase1.mjs          # burst, layout shift, redraw, kill/restart, reel 8, RAM
node studio/tools/test-phase2.mjs          # verdicts, rounds, filters, restart, stale
node studio/tools/test-phase3.mjs          # bulk, keyboard pass, every key
node studio/tools/rss.mjs do-thaliyan      # server memory with a board
node studio/tools/look.mjs do-thaliyan --cuts S1-01,S1-02   # screenshots in fixtures/shots/
```

`burst.mjs` and `redraw.mjs` also run alone against any board COPY: `--mode atomic|cp|chunks`.
`cuts-to-konte.mjs <folder>` turns an older `cuts.json` into a `konte.json` (run it on a copy).
