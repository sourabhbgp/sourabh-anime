# Studio plan: live pipeline UI, step 1 = storyboard

Plan only, no code yet. Answers `docs/plans/studio-brief.md`. Written 2026-11-15 on branch `tool/studio`.

**In one paragraph:** a small local web app in `studio/` (one command, `http://127.0.0.1:4747`). Agents keep doing what
they do today: write `board/frames/<id>.png`. The Studio server notices each file within a second, keeps a copy of
every version, and pushes one small message to the page, which swaps only that picture. You approve or reject (with a
reason) per frame or in bulk; verdicts are written to plain files that agents read. Nothing posts, nothing leaves the Mac.

## 1. Pushback first (where I would not build the request as written)

| # | The request | Problem | What I plan instead |
|---|---|---|---|
| 1 | React mid-way by rejecting frames | If the first 5 frames show a wrong direction, 5 rejects do not stop the other 45 from being drawn | A **Hold** button with one note. Every drawer, and the job runner `codex_image.py`, checks it before each image and starts no new one. This is the real mid-way control |
| 2 | The reason goes back to the agent per reject | Your own rule is "full feedback first"; frames in a scene are chained, so a fixer that starts on reject 1 redraws again after reject 3 | Rejects are saved at once but go to agents as a **round** when you press Send. A switch gives "send each reject at once". **Your pick; default is rounds** |
| 3 | Step 1 is done when every frame is approved | Approving the last frame by reflex would start step 2 on a board you still want to recut; undrawn slots are not "approved" either | Done = every slot drawn + every frame approved + you press **Lock step 1** |
| 4 | Verdict per frame on the board | One picture can sit in two cuts (S1-03a is in S1-02 and S1-03 on reel 8) | The verdict belongs to the **image file**. It shows in both places; counts are per file |
| 5 | Agents read verdicts from files | A file existing is not an agent knowing. An idle pane never re-reads it | The orchestrator (my session) runs one blocking `wait` command that returns when a round is sent, Hold changes or all is approved, then briefs the fixer |
| 6 | SQLite or JSON | A database would be a second copy of what agents must read as files anyway | Plain files (section 3). No native DB module, history readable in git |
| 7 | Later steps, many agents | Risk of building a platform instead of reels (your rule: build backward from pain) | Step rail is cosmetic, steps 2+ are hardcoded grey labels. Phases 1 and 2 already replace `live.py` and the e-konte watch page; stop there if the next reel is waiting |

Assumptions I made: no checker gate in the app (your rule 2026-11-03: you approve images; a drawer self-checks before
it writes into `frames/`; a project that wants a checker runs it before the file enters `frames/`). Later steps are
labelled Sound, Animation, Final cut. Only you give verdicts, so `by` is always "sourabh".

## 2. Architecture

- **Where:** `studio/` at the repo root (`server/`, `web/`, `cli.mjs`, `CONTRACT.md`, `fixtures/`, own `package.json`).
  Start: `npm --prefix studio start` (builds the page if no build exists, then serves page and API from ONE Node
  process on `127.0.0.1:4747`). Vite's dev server runs only while the app itself is being changed. The first run
  needs `npm install` (about 200 MB of packages: your OK needed).
- **Stack:** the same as sourabh-community, copied, never imported: Node 22 + Express 5, Vite + React 19 + Tailwind v4
  + shadcn/ui + Geist + lucide + sonner, its colour tokens (`index.css`) and flat-card style. Plain JS like that repo.
- **Watcher:** chokidar (macOS file events, no scanning loop). It watches only boards you added to Studio and have not
  locked, and per board only three things: `konte.json`, `frames/`, `studio/agents/`. Never `projects/` as a whole.
- **Ingest (one rule):** any new image content for a frame id becomes a new version. The server waits until the file
  stops growing and decodes as an image, hashes it, copies it to `studio/versions/<id>/vNNN.png`, appends one line to
  `events.jsonl`, rewrites `status.json`. On start it compares every frame by hash with its last known version, so
  work done while the server was down is picked up. Limit: if a frame is overwritten twice while the server is down,
  the middle draft is gone (you never saw it, so no verdict is lost). Rule: start Studio before a batch.
- **Push: SSE, not WebSocket.** The page only listens; verdicts are normal POSTs. SSE reconnects by itself and sends
  the last event number, so the server replays what was missed (or says "resync" and the page re-fetches and patches).
  The server groups a burst into one message per 100 ms.
- **Patch one frame:** the page keeps frames in a map by id. Each picture card listens to its own id only, so one
  event re-renders one card. Every slot in `konte.json` has a box with its aspect reserved before any picture exists,
  so a landing frame never moves the page. A new version is loaded and decoded off-screen first, then swapped in (the
  old picture stays until then): no blank, no flicker.
- **Images:** every version has its own URL (`/media/<board>/<id>/v003...`), cached forever by the browser; a redraw
  is a new URL, so there is no stale picture and no `?t=` trick. The board shows 840 px wide WebP thumbnails (sharp,
  two at a time, made once, kept in `studio/.cache/`, outside `projects/` so they never go to HF); the detail view
  shows the full PNG. This is what keeps one tab with 135 frames light on a 16 GB Mac.
- **A verdict names the version you saw.** If a redraw lands a moment before you press A, the server refuses ("redrawn
  since, look again"). Same in bulk: the fresh ones are applied, the stale ones stay selected with that note.
- **Tested here:** Node's copy-on-write flag does not clone on this Mac, so version copies are plain copies (1 to 3 MB
  each). Hard links are not used: a tool that rewrites a frame in place would silently change history.

## 3. Data model

- **Project** = `projects/<slug>/`. **Board** = a folder in it with `konte.json` (usually `board/`). The switcher lists
  boards added to Studio; "Add board" lists every `projects/*/*/konte.json` not yet added.
- **Step:** fixed list in code. Per board: `active` or `locked`. Only Storyboard exists.
- **Cut** (from `konte.json`, read only in the app): id, scene, secs, start, shot, action, camera, dialogue, sound.
- **Panel:** one picture slot of a cut: note, camera boxes and arrows, and `img`, which names the frame.
- **Frame:** one image file, id = file name. Has versions and one current status.
- **Version:** number, hash, size, when, which agent, the agent's note.
- **Verdict:** frame, version, approved or rejected, reason, when. Latest verdict on a version wins (that is undo).

Status is never stored, it is worked out from the history, so it cannot go out of step:

```
TO DRAW (slot in konte.json, no file)
   | file lands
   v
NEEDS APPROVAL <-------------------------------------------+
   | approve               | reject + reason               |  new file lands: tagged REDRAWN,
   v                       v                               |  old picture and old reason kept beside it
APPROVED               REJECTED --(sent in a round)--> agent redraws
   | file changes anyway
   v
NEEDS APPROVAL, tagged CHANGED AFTER APPROVAL (amber; the approved version is kept)
```

Why files and not SQLite: 100 to 500 frames per board fit in memory and replay from `events.jsonl` in milliseconds;
agents need the verdicts as files in any case; the history of reasons is text you can read and that git keeps.

## 4. The studio contract (exact; any brief can say "follow `studio/CONTRACT.md`")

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

## 5. UI

Top bar instead of the community sidebar: the e-konte needs the width (two 420 px pictures plus text on a laptop).

```
+------------------------------------------------------------------------------------------------------------------+
| [Totli Zabaan v]    (1) Storyboard --- (2) Sound --- (3) Animation --- (4) Final cut            [Hold drawing]  |
|                      active             later         later             later                                    |
| NOW  drawer-s2: drawing S2-04 (20 s ago)  |  fixer: redrawing S1-03b  |  drawer-s1: quiet for 6 min              |
+------------------------------------------------------------------------------------------------------------------+
| [Needs my approval 12]  Approved 96   Rejected 5   All 135          118 of 135 drawn         [Lock step 1] off   |
| Scene 1 The hook | Scene 2 Dinner | Scene 3 Night                   3 rejects not sent yet   [Send to agents S]  |
+------------------------------------------------------------------------------------------------------------------+
| S1-03        |  +----------------------+   +----------------------+   | DIALOGUE                                 |
| lasts 1.5 s  |  |                      |   |                      |   |   Beta (irritated): Dawai bhi khaani hai |
| 1.5 to 3.0 s |  |       picture        |   |       picture        |   | ACTION                                   |
| two-shot     |  |       420 px         |   |       420 px         |   |   He glances down, eyes back on the phone|
|              |  |                      |   |                      |   | CAMERA                                   |
|              |  +----------------------+   +----------------------+   |   Lands from the dive and stops          |
|              |  [x] S1-03a  v1             [ ] S1-03b  v3  REDRAWN    | SOUND                                    |
|              |  Approved                   Needs approval             |   Fan comes in                           |
|              |  1 start                    2 "Dawai": her hand lifts  |                                          |
|              |                             was: "eyes look right"     |                                          |
+------------------------------------------------------------------------------------------------------------------+
| S1-04        |  +----------------------+   + - - - - - - - - - - - +  | DIALOGUE                                 |
| lasts 2.0 s  |  |       picture        |   :        to draw        :  |   No words                               |
+------------------------------------------------------------------------------------------------------------------+
| 7 selected     [Approve A]    [Reject with one reason R]      Select all in view (Cmd A)      Clear (Esc)        |
+------------------------------------------------------------------------------------------------------------------+
```

- **Card states:** to draw (dashed box), needs approval (accent dot; REDRAWN also shows the old reason), approved
  (quiet green tick), rejected (picture dimmed, reason shown, "waiting for redraw" or "not sent yet"), changed after
  approval (amber). Colour is used for status only, as in the community app. Pictures sit on a neutral dark mat.
- **Filters without jumps:**
  - All: every slot already has its box, so arrivals fill in place and nothing moves.
  - A filtered view keeps its rows from the moment you open it. A frame you just judged stays where it is, dimmed
    with its verdict; counts update live. Frames that arrive later do not push in: a pill says "5 new to review" and
    one key (`.`) or a click on the filter refreshes the list.
  - A filtered view shows the whole cut row; the other pictures of that cut are dimmed (you need the neighbours to
    judge continuity).
  - If `konte.json` changes (cuts added), rows are patched by id and a toast says "Sheet changed: 2 cuts added".
- **Reject dialog:**

```
+ Reject 3 frames -------------------------------------+
| S1-04b, S1-05a, S1-05b                               |
| What is wrong? (the fixer reads this as written)     |
| [ her eyes look right; must look left at him       ] |
|                        [Cancel Esc]  [Reject Enter]  |
+------------------------------------------------------+
```

- **Detail view** (one result at a time; after a verdict it moves to the next frame in the current filter):

```
+------------------------------------------------------------------------------------------------------------------+
| S1-03b    cut S1-03, picture 2 of 2       Needs approval, redrawn            4 of 12 to review          [Esc]    |
+------------------------------------------------------------------------------------------------------------------+
|  v2  rejected                  |  v3  now                       |  Why v2 was rejected                           |
|  +--------------------------+  |  +--------------------------+  |    "eyes look right; must look left at him"    |
|  |                          |  |  |                          |  |  Fixer's note on v3                            |
|  |       old picture        |  |  |       new picture        |  |    "eyes only, pasted back"                    |
|  |                          |  |  |                          |  |  History                                       |
|  +--------------------------+  |  +--------------------------+  |    v3  10:14  fixer      now                   |
|                                |                                |    v2  09:58  drawer-s1  rejected              |
|  V: flip old and new in place (best for spotting what changed)  |    v1  09:41  drawer-s1  rejected              |
|                                                                 |  Cut text: dialogue, action, camera, sound     |
+------------------------------------------------------------------------------------------------------------------+
|  < previous (Left)        [Approve A]     [Reject R]        next (Right) >       before: S1-03a   after: S1-04a  |
+------------------------------------------------------------------------------------------------------------------+
```

- **Keys:** `J`/`K` or arrows move; `X` select; Shift+click or Shift+arrows select a range; `Cmd A` select all in
  view; `A` approve; `R` reject (type the reason, Enter); `Enter` or Space open the detail view; `V` flip versions;
  `1` to `4` filters; `.` refresh the filter; `U` undo the last verdict; `S` send rejects; `?` shows this list.
- **Words:** short, no em-dashes, no emojis, no exclamation marks. A check in `npm run check` fails on an em-dash.

## 6. Build order (each phase ends with something you open and judge)

Checks run on a made-up fixture board (40 cuts, 100 slots, generated pictures with the id on them) with two scripts:
`burst` (drops N frames in T seconds) and `redraw` (overwrites K frames). The one real board with a `konte.json`
(reel 8) is freed to HF. For real pictures in phase 1 I convert a COPY of the YouTube intro opening (53 frames,
local) into the fixture area; the real project folder is not touched.
Builder: one Opus agent per phase in a herdr pane; browser checks follow the `ui-testing` skill; I review each gate.

| Phase | You see | Check that proves it |
|---|---|---|
| 0 Skeleton | `npm --prefix studio start` opens an empty Studio in the community look; `CONTRACT.md` written | Starts in under 2 s; server under 150 MB RAM |
| 1 Read-only live board | The e-konte sheet of a board, pictures 420 px, filling in live; project switcher; NOW line | `burst 20 in 2 s`: each appears in under 2 s, zero layout shift (measured), scroll position unchanged, only 20 cards re-render. `redraw 5`: no blank frame. Kill and restart the server mid-burst: the page catches up by itself |
| 2 Verdicts | Approve, reject with reason, the four filters with counts, version history kept | Script: 50 land, reject 5, redraw 5: "Needs my approval" shows exactly those 5, each with its old reason; counts add up to the total; restart the server: same state; a verdict on a stale version is refused |
| 3 Speed | Multi-select, bulk approve and bulk reject, all keys, the detail view with old and new side by side | Shift-select 30, approve: one request, 30 history lines, counts right, nothing jumps. A full pass over 50 frames with the keyboard only. Filter rows do not move while judging |
| 4 Agent loop | Send round, Hold, `wait`; `codex_image.py` reads Hold between jobs and writes by rename; rough-board skill points at the contract; `live.py` pages retired | A fixer in a herdr pane, told only "follow studio/CONTRACT.md", fixes 2 rejected fixture frames end to end. Hold during a 10-job `codex_image.py` run: running jobs finish, no new job starts |
| 5 Lock and close | "Lock step 1" when all is drawn and approved; step rail shows it done; `prune` for reel close | Lock is off while 1 frame is open; a frame that changes after the lock reopens the step and is flagged; after `prune` only `frames/` and `events.jsonl` remain |

Phases 0 to 2 are about one session and already beat today's pages. Each later phase is about half a session.

## 7. Risks

- **Tool instead of reels.** The pain is real (flicker; a batch found wrong at the end; film 02 needed 45 approvals).
  Guard: if phase 1 does not feel clearly better than the e-konte page after one session, stop and say so.
- **Half-written files** shown as broken pictures: rename rule plus the "stopped growing and decodes" wait.
- **An agent overwrites an approved frame:** cannot be prevented from a web app; it is flagged amber, never silent,
  and the approved version is kept.
- **Frame ids renamed in `konte.json`** orphan their history. The rough-board rule "ids are stable" becomes hard law.
- **Studio not running during a batch:** middle drafts are not kept. The orchestrator starts Studio first, always.
- **RAM:** one browser tab with thumbnails, one small Node process, no dev server in daily use. The Mac limit on how
  many agents draw at once is not something this app changes.
- **Native module:** sharp ships a prebuilt Mac binary; if it ever fails, macOS `sips` makes the thumbnails.

## 8. Not building now

Steps 2 and later; editing board text in the app; drawing or circling on a frame; comment threads; starting or
stopping agents from the app (herdr stays the place); a checker gate; "posted frame vs new frame" compare (film 02
style); sign-in, phone or remote access; a database; audio or video preview; WhatsApp or other notifications;
automatic dispatch of fixers; settings pages; virtual scrolling (not needed under about 500 frames).
