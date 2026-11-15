---
name: studio
description: Use when a project reaches its storyboard frames (step 1 after script and direction), when Sourabh says "use Studio", asks to see or approve frames live, rejects or approves frames, presses Send or Hold, or when an art agent must draw, redraw or report frames for a board; also when Studio (localhost:4747) is down, a picture does not show, or a reject did not reach the fixer.
---

# Studio (the live storyboard page)

Studio is a local web app (`studio/`, http://127.0.0.1:4747) where Sourabh watches frames land while agents draw and
approves or rejects each one with a reason. It is plain files underneath: agents write pictures, Studio keeps every
version, his verdicts become files agents read. Nobody moves pictures by hand and no agent exists only to relay.
Details: `studio/README.md` (how it works), `studio/CONTRACT.md` (the exact rules every agent follows).

**Roles.** I (the orchestrator) set the board up, brief the art agents, run the wait loop and relay his rounds.
Art agents draw straight into the board's slots. Studio shows and records. Sourabh judges.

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
3. Add it: `curl -s -X POST -H 'Content-Type: application/json' -d '{"path":"projects/<project>/board"}'
   http://127.0.0.1:4747/api/boards` (or "Add board" in the page). Tell him the link and the board name.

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
| `{"event":"all_approved"}` | Tell him everything is approved and Lock storyboard is ready (his click) |
| `{"event":"timeout"}` | Nothing happened; start the wait again |

Default is rounds: his rejects collect until he presses Send (S), so the fixer gets his full notes at once. The menu
switch "Send each reject at once" makes every reject a round of one. `node studio/cli.mjs status <BOARD>` gives the
counts any time.

## 4. What he does in the page (to answer his questions)

- Board (contact sheet) and Review (Enter: one cut fills the screen). J/K move, N next to review, A approve and go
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
- `codex_image.py` exit 3 = held, exit 1 = a job failed or a filled slot without `--force`.
- Port 4747 taken: another Studio is running; use it, or `STUDIO_PORT`.
- Tests and fixtures (never in `projects/`): `studio/tools/test-*.mjs`, boards under `studio/fixtures/` (hidden in
  his switcher unless "Show test boards" is on).
