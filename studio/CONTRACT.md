# Studio contract

Copied exactly from `docs/plans/studio-plan.md` section 4. Any brief can say "follow `studio/CONTRACT.md`".

```
BOARD = projects/<project>/<board>/                      (the folder that holds konte.json)

INPUT, written by the director before step 1; Studio only reads it and watches it
  BOARD/konte.json     every panel has "img": "frames/<frameId>.png". That is the slot.
                       frameId: letters, digits, dot, dash. Unique in the board. Never renamed.
                       One-picture cut: S1-03. Several: S1-03a, S1-03b. A panel with no img is shown as "no slot".

AGENTS WRITE
  BOARD/frames/<frameId>.png    The picture. Write BOARD/frames/.<frameId>.tmp.png, then rename it to the name.
                                A redraw is the same path, the same way. Nothing else to do.
  BOARD/frames/<frameId>.json   Optional. Write it BEFORE the png. Studio reads it with that png and deletes it,
                                so a later redraw never carries an old note.
                                {"by":"drawer-s1","note":"eyes only, pasted back","source":"ChatGPT"}
  BOARD/studio/agents/<agent>.json    Your own file only. Overwrite it at each step.
                                {"agent":"drawer-s1","doing":"drawing S1-07","at":"2026-11-16T10:14:05+05:30"}

AGENTS READ (Studio is the only writer of everything else under BOARD/studio/)
  BOARD/studio/hold.json        {"hold":true,"note":"wrong saree colour in all of scene 2","at":"..."}
                                Read it before EACH image. hold true: do not draw, say so in your status file, stop.
                                Whoever loops over images reads it: an agent drawing one by one, or the job
                                runner itself (scripts/codex_image.py --jobs starts no new job while hold is true).
  BOARD/studio/rejects.json     The fixer's work list (only rejects that were sent):
        {"updated":"...","rejects":[
          {"frame":"S1-03b","file":"frames/S1-03b.png","version":2,"round":3,"sent_at":"...",
           "reason":"eyes look right; must look left at him","cuts":["S1-03"],
           "old":"studio/versions/S1-03b/v002.png"}]}
                                An entry leaves the list when a new file for that frame lands.
  BOARD/studio/status.json      {"frames":{"S1-03a":{"status":"approved","version":1}, ...},
                                 "counts":{"todo":17,"needs_approval":12,"approved":96,"rejected":5},"locked":false}
                                Never overwrite an approved frame unless it is in rejects.json or your brief names it.

HISTORY, Studio only
  BOARD/studio/events.jsonl     One line per event, append only, IN GIT:
        {"seq":41,"t":"...","type":"version","frame":"S1-03b","v":2,"sha":"9f3a...","by":"drawer-s1","note":"..."}
        {"seq":42,"t":"...","type":"verdict","frame":"S1-03b","v":2,"verdict":"rejected","reason":"...","by":"sourabh"}
        {"seq":43,"t":"...","type":"round","n":3,"frames":["S1-03b"]}      (also: hold, lock)
  BOARD/studio/versions/<frameId>/v001.png ...     A copy of every version seen. Not in git.

ORCHESTRATOR
  node studio/cli.mjs wait BOARD     Blocks; returns one line when a round is sent, Hold changes or all is approved.
```

- A file in `frames/` that no panel names is shown in an "Unplaced" tray, not counted, never lost.
- Git and HF: `events.jsonl` is committed; `status.json`, `rejects.json`, `hold.json`, `agents/` are ignored. New
  `.gitignore` lines in phase 0 for those, `studio/.cache/`, `studio/dist/`, `studio/node_modules/` and the fixture
  pictures. At reel close, `cli.mjs prune BOARD` deletes old versions and the derived files (shown in your delete
  list as usual), so `media.py push` uploads only the final `frames/`.
- Old boards that keep pictures in other folders (`ekonte/`, `frames-ek/`) are not supported: none is local now. A
  new board follows the slot rule above.


## Update 2026-11-15: picture folders (docs/plans/studio-ekonte-layout.md)

New boards use `frames/` as above. An older board keeps its folder: any `img` path inside the board is a slot
(`frames/`, `ekonte/`, `frames-ek/`), the frame id is the file name without `.png`, and Studio watches exactly the
folders `konte.json` names (plus `frames/` if it exists). Write a picture into the folder its `img` names, by the same
tmp + rename rule (`<folder>/.<frameId>.tmp.png`), with the optional `<frameId>.json` note in that same folder.
A frame id must be unique across folders; a second panel naming the same id in another folder is shown as "no slot".


## Update 2026-11-15: the agent loop (phase 4)

All of this works with or without a Studio server running: it is plain files under `BOARD/studio/`.

### `node studio/cli.mjs`

```
wait BOARD [--timeout S] [--since ROUND]   Blocks (fs.watch on BOARD/studio/, no polling). Prints ONE line, exits 0:
    {"event":"round","round":3,"frames":["S1-03b","S1-07"],"rejects":"BOARD/studio/rejects.json"}
    {"event":"hold","hold":true,"note":"wrong saree colour"}        (also {"event":"hold","hold":false,...})
    {"event":"all_approved"}          {"event":"timeout"}
  What it reported is kept in BOARD/studio/.wait-state, so a wait started after the event still returns it,
  and the next wait does not repeat it. --since ROUND reports rejects of rounds after ROUND (0 = all waiting).
  Order when several are true: hold, then round, then all_approved.
rejects BOARD                  The work list, readable: frame, version, round, reason, the file to redraw, the old version.
                               Starts with "Drawing is HELD" while held.
status BOARD                   One line: slots, to draw, to review, approved, rejected (sent, not sent), HELD, locked.
hold BOARD "note"              Hold drawing. Writes BOARD/studio/hold.json, the same file the Hold button writes.
release BOARD                  Release it.
agent BOARD <name> "<doing>"   Writes BOARD/studio/agents/<name>.json (use this, never hand-written JSON).
prune BOARD [--yes] [--force]  Lists old versions, derived files, thumbnails, leftover tmp files; --yes deletes them
                               (a locked board only, unless --force). Keeps every picture folder and events.jsonl.
```

The orchestrator runs `wait` in the background and is woken by its one line: a round means brief the fixer
(`rejects BOARD` gives the text), a hold means tell the drawers to stop, all_approved means the step can be locked.

### `scripts/codex_image.py --board BOARD`

- `--board BOARD` (or `"board"` in the job file, top level or in `defaults`) makes the job runner a Studio drawer:
  - **Hold:** before starting EACH job it reads `BOARD/studio/hold.json`. While held no new job starts (running ones
    finish), the log ends with `held: N jobs not started: <ids>`, and the **exit code is 3**.
  - **Writes:** every output is written as `.<name>.tmp.png` in the same folder, then renamed (with or without
    `--board`). For an `out` in `BOARD/frames/`, the note `frames/<id>.json`
    (`{"by":"codex_image","note":<job "note">,"source":"Codex image_gen"}`) is written before the png.
  - **Status:** `BOARD/studio/agents/codex_image.json` says what it is drawing, then `finished N of M` or `held: ...`.
  - **Overwrite:** an existing file still needs `--force`, EXCEPT a frame listed in `rejects.json` (that is the redraw).
- `--dry-run` shows the hold check and, per job, its slot and whether it is empty, a reject, or needs `--force`.
- `--fake` is for tests only: no Codex call, no quota; a placeholder picture with the job id is drawn instead.
- Exit codes: 0 all done, 1 a job failed (or was refused: exists without `--force`), 3 held.

### Fixing rejects (what a fixer agent does)

1. `node studio/cli.mjs rejects BOARD`. Nothing listed: stop. "Drawing is HELD": stop and say so.
2. `node studio/cli.mjs agent BOARD <your-name> "fixing S1-03b S1-07"`.
3. One job per reject: `id` = the frame id, `out` = the redraw path it printed, `prompt` = the picture as it should be
   (fix exactly what the reason says; keep everything else), `note` = one line on what changed. Refs as your brief
   says (the old version is one useful ref). Put the jobs in a file OUTSIDE the picture folders, for example
   `BOARD/jobs-fix-r3.json` with `"board": "BOARD"` at the top, and run
   `python3 scripts/codex_image.py --jobs BOARD/jobs-fix-r3.json` (no `--force`: rejects may be overwritten).
   Exit 3 = held: stop. Exit 1 = read the FAILED lines.
4. `node studio/cli.mjs rejects BOARD` again: a frame leaves the list once Studio (running) has read its new picture.
5. `node studio/cli.mjs agent BOARD <your-name> "done: fixed S1-03b S1-07"`. Never touch a frame not in the list.
