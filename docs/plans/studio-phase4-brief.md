# Builder brief: Studio phase 4, the agent loop (Sourabh said yes, 2026-11-15)

Same branch `tool/studio`. Spec: `docs/plans/studio-plan.md` section 4 (contract) and section 6 phase 4, plus
`docs/plans/studio-ux.md` (Hold in the top bar and menu, key `H`). Do NOT use the advisor tool.

## Goal

No extra agent ever moves pictures or relays rejects by hand. Art jobs save straight into the board slot; Studio
shows them; when Sourabh presses Send, the orchestrator's background wait wakes and briefs the art agent; Hold stops
new drawing mid-batch.

## Build

1. **`node studio/cli.mjs`** (no server needed for reading; plain file reads):
   - `wait BOARD [--timeout S]`: blocks until one of: a round is sent (new entries in `rejects.json`), Hold changes,
     every slot approved, or the timeout. Prints ONE line of JSON and exits 0, e.g.
     `{"event":"round","round":3,"frames":["S1-03b","S1-07"],"rejects":"BOARD/studio/rejects.json"}`,
     `{"event":"hold","hold":true,"note":"..."}`, `{"event":"all_approved"}`, `{"event":"timeout"}`.
     Uses fs.watch on `BOARD/studio/`, not a poll loop. Must work when started after the event (compare against a
     `--since <round>` argument, or the last round it printed, stored in `BOARD/studio/.wait-state`).
   - `rejects BOARD`: prints the current work list readable for a brief (frame, version, reason, old version path).
   - `status BOARD`: one line of counts.
   - `hold BOARD "note"` / `release BOARD`: same file the UI writes (so the orchestrator can hold too).
   - `agent BOARD <name> "<doing>"`: writes `BOARD/studio/agents/<name>.json` (agents call this instead of writing
     JSON by hand).
   - `prune BOARD` (phase 5 item, cheap now): lists what it would delete; `--yes` deletes old versions and derived
     files, keeps `frames/` and `events.jsonl`.
2. **Hold in the UI** per the UX spec: `H` opens a one-line note, Enter holds; top bar shows `Drawing held` (amber,
   click releases); the agents popover has the Hold button; menu row.
3. **`scripts/codex_image.py`** (small, careful changes; keep everything else as is):
   - Optional `--board BOARD` (and job-file `"board"` default): before starting EACH job, read
     `BOARD/studio/hold.json`; if held, start no new job (running ones finish), log `held: N jobs not started`, exit
     with code 3 and list the job ids not started.
   - Write every output atomically (tmp name in the same folder starting with a dot, then rename). Today it writes in
     place.
   - When `--board` is given and a job's `out` is inside `BOARD/frames/`, also write the optional
     `frames/<id>.json` note (`{"by": "codex_image", "note": job.get("note",""), "source": "Codex image_gen"}`)
     BEFORE the png, and update `studio/agents/codex_image.json` with what it is drawing.
   - `--force` stays required to overwrite; a job listed in `rejects.json` may overwrite without `--force` (that is
     the redraw).
   - Dry-run must show the hold check and the slot mapping. Do not spend real Codex quota in tests: add a
     `--fake` flag (or env) that writes a generated placeholder picture instead of calling Codex, for tests only.
4. **Tests** (in `studio/tools/`, fixtures only, never `projects/`):
   - End to end with fakes: board of 10 slots; `codex_image.py --fake --board` draws all 10; the test rejects 2 via
     the API and sends the round; `cli.mjs wait` wakes with exactly those 2; a fake fixer redraws them via
     `codex_image.py --fake` jobs; Studio shows them as redrawn with the old reason; approve them; `wait` returns
     `all_approved`.
   - Hold during a 10-job fake run: running jobs finish, no new job starts, exit 3.
   - A real-agent check: start ONE Sonnet agent in a herdr pane with the advisor off
     (`herdr agent start t-fixer --kind claude --pane <id> -- --model sonnet --settings '{"advisorModel":""}'`),
     told only: "follow studio/CONTRACT.md; fix the rejects of board studio/fixtures/<x>/board with
     codex_image.py --fake". It must fix 2 rejects end to end. Close its pane when done.
5. **Docs:** update `studio/CONTRACT.md` (cli commands, codex_image `--board`, hold exit code) and
   `studio/README.md`. Do not edit any skill (the orchestrator writes the `studio` skill after you).

## Finish

Commit by path (`git add studio scripts/codex_image.py docs/plans`), messages end with
`Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Do not push. Append a "Phase 4" section to
`studio/BUILD-REPORT.md` (each test with its result), then create `studio/.done4` as the very last action.
