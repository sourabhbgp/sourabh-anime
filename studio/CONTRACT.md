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
