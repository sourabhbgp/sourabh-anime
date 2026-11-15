# Builder brief: Studio phases 0 to 3

You build. Branch `tool/studio` (checked out). Read `docs/plans/studio-plan.md` fully: it is the spec. Build its
phases **0, 1, 2 and 3 only**, all code inside `studio/` (plus `.gitignore` lines). Do NOT touch
`scripts/codex_image.py`, any skill, or the `live.py` pages (phase 4 and 5 wait for Sourabh's yes).

## Fixed decisions (do not reopen)

- Stack and look: copy from `~/Desktop/sourabh-community/` (read `web/README.md`, `web/src/index.css`,
  `components.json`, `web/src/components/`), never import from it at runtime. Use the exact versions in its
  `package-lock.json` for shared packages. Only new packages: chokidar and sharp (if sharp fails, use macOS `sips`).
  Install with `npm install --prefer-offline` and write the download size in your report.
- Default for rejects: rounds (saved at once, sent on Send). Build the Send button and the `rejects.json` write in
  phase 2/3 since it is just a file write, plus the "send each reject at once" switch. Lock button: show it, disabled
  unless all drawn and approved (simple version is fine). Hold button and `cli.mjs wait`: phase 4, skip.
- Port 4747, `npm --prefix studio start`, one Node process serving the built page and the API.
- No em-dashes, emojis or exclamation marks in any UI text; add the check to `npm --prefix studio run check`.

## Real data the loader must handle

- Real board: `projects/everyday-ai-totli-zabaan-hi/board/konte.json` (72 cuts, `panels[].img = "frames/<id>.png"`,
  also `t`, `box`, `end`, `arrows`, `dialogue` as a list). Its frames are on HF, not local: copy the konte.json into a
  fixture board and generate placeholder pictures for it. A phase 1 check: every one of its cuts and slots renders.
- Second real source: `projects/youtube-01-intro/board-opening/` (`cuts.json` + local `frames/`). Write a small
  converter `studio/tools/cuts-to-konte.mjs` (one panel per cut, `img: frames/<id>.png`) and run it on a COPY in the
  fixture area, so phase 1 shows real pictures. Never write into `projects/`.
- Fixtures live in `studio/fixtures/` (pictures git-ignored). Studio's board list for testing points there.

## Tests that must pass (write them as scripts in `studio/tools/`)

- `burst` and `redraw` scripts, each in TWO write modes: atomic (tmp + rename, the contract) and in place (plain
  `cp` over the file, and a PIL-style slow write in chunks), because today's drawers save in place. No broken
  picture and no flicker in either mode.
- Phase 1: burst 20 in 2 s, each visible in under 2 s, zero layout shift (measure CLS / bounding boxes in the
  browser), scroll position unchanged, only the changed cards re-render. Redraw 5: no blank frame. Kill and restart
  the server mid-burst: the page catches up by itself.
- Phase 2: 50 land, reject 5, redraw 5: "Needs my approval" shows exactly those 5 with the old reason; counts add up;
  restart: same state; a verdict on a stale version is refused.
- Phase 3: shift-select 30, approve: one request, 30 history lines, counts right, nothing jumps. A full keyboard pass.
- Browser checks: follow the `ui-testing` skill (`.claude/skills/` or `~/.claude/skills/ui-testing/`): do not
  disturb Sourabh's screen. Take screenshots of the board, a filter view, the reject dialog and the detail view, in
  `studio/fixtures/shots/`.
- Server RAM under 150 MB with 135 frames.

## Work style

- Plain JS, small files, readable. `studio/README.md` (how to start, how it works) and `studio/CONTRACT.md` (section 4
  of the plan, exact).
- Commit by path only (`git add studio docs/plans .gitignore`), never `git add -A` (main has untracked lab media).
  One commit per phase, message ending with: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Do not push.
- Leave the server running on 4747 at the end with the intro-opening fixture board loaded.
- When finished (or blocked), write `studio/BUILD-REPORT.md`: what works, each test with its measured result, what
  failed or was cut, screenshots list, install size. Then create the file `studio/.done` as the very last action.
