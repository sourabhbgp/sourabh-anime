---
name: studio
description: Use when a project reaches its storyboard frames (step 1 after script and direction) or its characters and places need approval before scenes, when Sourabh says "use Studio", asks to see or approve frames live, rejects or approves frames, presses Send or Hold, or when an art agent must draw, redraw or report frames for a board; also when Studio (localhost:4747) is down, a picture does not show, or a reject did not reach the fixer.
---

# Studio (the live storyboard page)

Studio is a local web app (`studio/`, http://127.0.0.1:4747) where Sourabh watches frames land while agents draw and
approves or rejects each one with a reason. It is plain files underneath: agents write pictures, Studio keeps every
version, his verdicts become files agents read. Nobody moves pictures by hand and no agent exists only to relay.
Details: `studio/README.md` (how it works), `studio/CONTRACT.md` (the exact rules every agent follows).

**Roles.** I (the orchestrator) set the board up, brief the art agents, run the wait loop and relay his rounds.
Art agents draw straight into the board's slots. Studio shows and records. Sourabh judges.

## 0. Characters and places first (mandatory, before any scene frame)

Sourabh, 2026-11-16: every character and place a scene uses is approved by him BEFORE that scene's frames are drawn.
Studio shows this as pipeline step 1 "Characters and places" (the drawer and the top of the Board), step 2 "Scenes".

- The director's konte.json gets one refs cut, first: `{"id": "S0-REF", "refs": true, "secs": 0, "panels": [...]}`.
  Each panel: `"img": "frames/S0-<name>.png"`, `"name"` (the label and the word in every "Waits for" line, e.g.
  "Him, soaked"), `"kind"`: `character` or `place`, optional `"scenes": ["S1"]` (which scenes it gates; without it:
  every scene), optional `"aspect"` (the empty box only; character sheets are 16:9, places the board's aspect).
  Format and edge cases: `studio/CONTRACT.md`, "Characters and places".
- Draw the refs first (codex_image jobs with `out` = their slots). He sees each ref large in its own shape and
  approves or rejects it like any frame.
- **The gate.** A scene is open when every ref that gates it is approved at its current version. `codex_image.py
  --board` refuses jobs of a closed scene: log `gated: N jobs not started (S1 waits for: ...)`, **exit 4**. Ref jobs
  always run. A ref redrawn or un-approved closes its scenes again. `--force` ignores the gate: only on his word.
- `wait` prints `{"event":"refs_approved","scenes":["S1"]}` when scenes open: then start that scene's drawing jobs.

## 1. Start (before any picture is drawn)

1. Running? `curl -s http://127.0.0.1:4747/api/health`. If not: a herdr pane named "Studio server",
   `npm --prefix studio start` (first time on a Mac: `npm --prefix studio install --prefer-offline`). Studio must run
   BEFORE a batch: a frame overwritten twice while it is down loses the middle version.
2. The board = the folder with `konte.json` (`projects/<project>/board/`). The director's cut sheet must give every
   panel `"img": "frames/<frameId>.png"` (`S1-03`, or `S1-03a`, `S1-03b` for several pictures in one cut). Ids are
   never renamed once drawing starts: his verdicts point at them. A board that has only a rough-board `cuts.json`
   (one picture per cut): `node studio/tools/cuts-to-konte.mjs projects/<project>/board` writes its `konte.json`
   (adds that one file, touches nothing else). Several pictures per cut: the director writes konte.json panels
   directly (format at the top of `.claude/skills/rough-board/scripts/ekonte.py`).
3. Open it: `node studio/cli.mjs open projects/<project>/board` (prints the URL; `Studio is not running` = exit 1,
   start it first). Studio shows ONE project: the open board's folder `projects/<project>/` and only its boards. The
   page has no switcher and no "Add board"; the orchestrator opens the project, the page follows within 5 s. Tell him
   the link.

## 2. Drawing

- Every art brief says: "Follow `studio/CONTRACT.md`. Board: `<BOARD>`." Jobs for `scripts/codex_image.py` carry
  `"board": "<BOARD>"` and `out` = the slot path (`<BOARD>/frames/<id>.png`), plus a one-line `note`. Then the
  picture lands in its slot, Hold is checked before each job, and the agent line ("2 drawing") is written for free.
- An agent drawing some other way (ChatGPT in Chrome, a crop script) saves to the slot path itself (tmp + rename)
  and reports with `node studio/cli.mjs agent <BOARD> <name> "drawing S1-07"`.
- Never overwrite an approved frame. A filled slot needs `--force`; a frame in `rejects.json` does not.
- Worker agents start with the advisor off (`--settings '{"advisorModel":""}'`); close each pane when done.

## 3. The wait loop (how his verdicts reach agents without him messaging me)

Right after the batch starts, run in the background (Bash `run_in_background`):

```bash
node studio/cli.mjs wait <BOARD> --timeout 3000
```

It costs nothing while it waits and prints ONE line when something happens. Handle it, then start the next wait:

| Line | Do |
|---|---|
| `{"event":"round",...}` (he pressed Send) | `node studio/cli.mjs rejects <BOARD>`; give that list to the art agent that drew those frames (same pane, same ChatGPT chat per scene) or a fixer; brief = "fix exactly what each reason says, keep everything else, follow studio/CONTRACT.md, Fixing rejects". Redraws land in place and return to his To review |
| `{"event":"hold","hold":true,"note":...}` | Running images finish, codex_image starts no new job (exit 3). Tell the drawers to stop, read his note: it is a direction change; rewrite the briefs before release |
| `{"event":"hold","hold":false}` | Restart the jobs that were not started (codex_image listed them) |
| `{"event":"refs_approved","scenes":["S1"]}` | His characters and places for those scenes are approved: start their drawing jobs |
| `{"event":"all_approved"}` | Tell him everything is approved and Lock storyboard is ready (his click) |
| `{"event":"timeout"}` | Nothing happened; start the wait again |

Default is rounds: his rejects collect until he presses Send (S), so the fixer gets his full notes at once. The menu
switch "Send each reject at once" makes every reject a round of one. `node studio/cli.mjs status <BOARD>` gives the
counts any time.

## 4. What he does in the page (to answer his questions)

- The left drawer (`\` or Cmd+\ shows or hides it): the project name, step 1 Characters and places (count to review,
  "Approve before scenes" until done), step 2 Scenes (locked until step 1 is approved; a lock on each gated scene).
  A click jumps there. A gated scene with nothing drawn shows on the Board as one line "Waits for: <ref> (<state>)".
- Board (contact sheet) and Review (Enter: one cut fills the screen; on a ref: that ref alone). J/K move, N next to review, A approve and go
  on, Shift+A approve the whole cut, R reject with a reason (1 to 9 reuse a recent one), X or C select, Cmd+A all in
  view, U undo, Space look closer, V flip old and new, T cut text, G go to cut, `-`/`=` picture size, S send, H hold,
  1 to 4 filters, ? all keys.
- Redrawn frames return to To review with `v2` and `was: <reason>`; Review shows the rejected version as a thumbnail;
  V flips; T lists every version.

## 5. Close (end of step 1)

He presses Lock storyboard. Then `node studio/cli.mjs prune <BOARD>` lists old versions and derived files; show him
the list (reel-close delete rule), `--yes` deletes; `events.jsonl` (the verdict history) is committed, the final
`frames/` go to HF with `media.py push`.

## Feedback on Studio itself

Studio is not final. Any note he makes about the page, the keys or the flow while working on a project: add one line
to `studio/FEEDBACK.md` at once (date, project, his words, fix idea) and carry on. Do not change Studio mid-project
unless it blocks the work; the log is fixed later on its own branch.

## Problems

- A picture does not show: was Studio running? A restart re-reads every frame by hash. Check `curl
  .../api/boards` counts and the server pane for errors.
- Reject not reaching the fixer: he has not pressed Send (top bar shows `Send N rejects`), or no wait is running.
- `codex_image.py` exit 3 = held, exit 1 = a job failed or a filled slot without `--force`, exit 4 = gated (the
  scene's characters and places are not all approved: `node studio/cli.mjs status <BOARD>` says which). konte.json
  has refs but Studio never read the board: exit 4 with "start Studio once".
- Port 4747 taken: another Studio is running; use it, or `STUDIO_PORT`.
- He sees another project's board: the orchestrator opened it (`cli.mjs open`); open his project again.
- Tests and fixtures (never in `projects/`): `studio/tools/test-*.mjs`, boards under `studio/fixtures/` (a fixture is
  its own project, so it never shows beside a real one).
