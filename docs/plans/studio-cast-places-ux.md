# Studio: characters and places, the gate, one project, the drawer (UX spec, design only)

Answers `docs/plans/studio-cast-places-brief.md` parts A, B, C, E and F. Written 2026-11-16 for one builder. It adds
to `docs/plans/studio-ux.md` (the rules there stay: one focus, strips for state, one message slot, no toasts). Sizes
are CSS px. Seen first on the real Scene 1 data on port 4848: a 16:9 sheet sits in a 9:16 tile at 170 x 96 px, the
standing figures' heads are 13 px wide; Review shows all three refs side by side in 9:16 boxes with grey bands.

## 1. Decisions in one screen

| Part | Decision |
|---|---|
| A | Refs stay a normal cut in `cuts`, marked `"refs": true`. The page draws that cut as a section "Characters and places", first, each ref in its own real shape, every ref the same picture area |
| A | Review shows ONE ref at a time, as big as the stage allows (refs are separate decisions, not a sequence) |
| B | A scene is open when every ref that gates it is approved at its current version. The gate stops drawing (agents), never judging. A gated scene with nothing drawn collapses to one waiting line |
| C, F | A board belongs to a project (its parent folder). Studio shows the project of the open board and nothing else. The page has no switcher, no "Add board", no test switch. The orchestrator opens a project |
| E | A left drawer, 240 px, closable with `\` or `Cmd+\`, remembered: project name, then one group per pipeline step. Today one group, "Storyboard" |

## 2. Frame of the page

```
1440 x 813, drawer open, filter All (the real Scene 1 board)
+------------------------+-------------------------------------------------------------------------------------+
| Thoda Waqt             | [=]  All 23 v                                                Send 1 reject    ...   |  40
+------------------------+-------------------------------------------------------------------------------------+
| Storyboard             |  Characters and places                                                              |
|     Characters and   3 |  Characters                                                                         |
|     places             |  Him, soaked  every scene               The girl, from behind  Scene 1              |
| [L] Scene 1            |  +-----------------------------------+  +-----------------------------------+       |
|                        |  |             570 x 321             |  |             570 x 321             |       |
|                        |  +-----------------------------------+  +-----------------------------------+       |
|                        |   :::::::::::::::::::::::::::::::::::    ===================================        |
|                        |  Places                                                                             |
|                        |  The gate, night  Scene 1                                                           |
|                        |  +-----------------+                                                                |
|                        |  |    315 x 560    |                                                                |
|                        |  +-----------------+                                                                |
|                        |  Scene 1                                                                            |
|                        |  [L] Waits for: The girl, from behind (to review); The gate, night (to review)      |
|                        +-------------------------------------------------------------------------------------+
|                        | Him, soaked   S0-lead-wet   to review              A approve   R reject     ? keys  |  32
+------------------------+-------------------------------------------------------------------------------------+
   240                      content = window - 240 (or the whole window when the drawer is closed)
```

- The drawer is fixed, full height, left. The top bar, the board, Review, the text sheet and the status line live in
  the content area to its right. Look closer (`Space`) still covers everything but the status line.
- Build: `App` keeps `navW` (240 or 0). Root div `padding-left: navW`; `StatusLine` `left: navW`; `useColumns`
  and Review's `stageBox` use `window width - navW` (Board's `W` already comes from `main.clientWidth`). After a
  toggle call `reveal(getFocused(), 'auto')`, as `setCols` does. No slide animation: the board relays out on width.

## 3. The drawer (E)

```
+------------------------+
| Thoda Waqt             |  40 px header, 14/600, 16 px side padding, hairline under it (lines up with the top bar)
+------------------------+
| Storyboard             |  group label: 12 px muted, 28 px high, 16 px left
|  v  Characters and     |  rows: 32 px, 13 px text, 8 px from the drawer edges, radius 6
|     places             |
|     Scene 1         4  |
|  L  Scene 2            |
+------------------------+
```

- **Row**: a 16 px mark column, 8 px, the name (one line, ellipsis), then one right-hand item. Names: "Characters
  and places", then each scene's name as the board shows it ("Scene 1: Do Thaliyan").

  | State of the section | Mark | Right | Text |
  |---|---|---|---|
  | Frames to review | none | the count to review, 12/600 indigo | normal |
  | Nothing to review, not all approved | none | `2/9` approved of slots, 12 px muted | normal |
  | All slots approved | green check 14 px | none | normal |
  | Gated (scene only) | lock 14 px muted | none | muted |

  `title` on every row gives the full line: `4 to review, 2 of 9 approved`, or `Waits for: ...` (section 5 wording).
- **Active row** = the section of the focused frame (Board and Review): `--sidebar-accent` fill, 500 weight.
- **Click** = go there: focus its first frame to review, else its first frame (`goLive`); if the current filter does
  not list that section, switch to All first. A collapsed gated scene has no frame: the Board scrolls to its line;
  in Review the message slot says `Scene 2 waits for: ...` and nothing moves.
- **Open and close**: `\` and `Cmd+\` (the community key), the `[=]` button (28 px, `PanelLeft` icon, far left of
  the top bar, always there), and a menu row "Project drawer". Stored in `localStorage` `studio.nav`; first run:
  open when the window is 1280 px or wider. Closed means gone (0 px), not an icon rail: scenes have no icons.
- **Project name**: in the drawer header. When the drawer is closed the same name shows in the top bar after the
  button (plain text, 14/600, max 320 px). It is on screen exactly once, never a menu.
- **Structure for later**: one group per pipeline step, in pipeline order (Storyboard, then Sound, Animation,
  Final cut when they exist), each with its own rows. Project-wide rows (drafts, renders) go in a last group. No
  placeholder rows now. If the project has two or more boards, a first group "Boards" lists them (title and count
  to review, the open one active, click opens it); with one board that group does not exist.
- **Look**: the existing `--sidebar*` tokens in `index.css` (dark: the bench colour `oklch(0.275 0 0)`; light:
  `oklch(0.985 0 0)`), right edge `--sidebar-border`, check `--success`, count `--primary`, lock and labels
  `--muted-foreground`. No new colours. The list scrolls inside the drawer when it is longer than the window.
- Build it as one small `features/Nav.jsx` (a fixed `<aside>`), not the 500-line shadcn sidebar: Studio needs no
  phone sheet and no rail. Copy only the look.

## 4. Characters and places on the Board (A)

**Order and names.** The refs section is always first. Title line "Characters and places" (the scene line style,
14/600). Under it two groups, each only if it has refs: "Characters", then "Places" (12 px muted label, 24 px high,
20 px between groups). The words "Scene 0" and "S0-REF" never show.

**One ref** (top to bottom): a 26 px label line (name 15/600, 10 px, then 13 px muted `every scene`, `Scene 1` or
`Scenes 1, 2`), the picture, then the same 24 px strip and line every slot has. Radius, hairline, focus ring,
selection, dimming and arrival effect are the slot's, unchanged.

**Size: every ref gets the same picture area, in its own shape.** `a` = real width / height. `usable` = content
width - 48.

```
two = usable >= 1132                                  (two 16:9 sheets of at least 560 px fit one row)
W2  = min(720, two ? floor((usable - 12) / 2) : usable)     the width a 16:9 sheet gets
w   = round(W2 * sqrt(a / (16 / 9)));  h = round(w / a)
if h > 560: h = 560, w = round(560 * a)               (a tall picture never passes one screen)
```

Refs of a group flow left to right, 12 px apart, top aligned, 28 px between rows; a ref that does not fit starts a
new row.

| Window | Drawer | Content | 16:9 sheet (1672 x 941) | Head of a standing figure | 9:16 place | Scene tiles (9:16 board) |
|---|---|---|---|---|---|---|
| 1440 | open | 1200 | 570 x 321, two per row | 43 px | 315 x 560 | 7 columns, 154 x 274 |
| 1440 | closed | 1440 | 690 x 388, two per row | 52 px | 315 x 560 | 8 columns, 164 x 291 (as today) |
| 1280 | open | 1040 | 720 x 405, one per row | 54 px | 315 x 560 | 6 columns, 155 x 276 |
| 1280 | closed | 1280 | 610 x 343, two per row | 46 px | 315 x 560 | 7 columns, 166 x 295 |

Today the same head is 13 px. The close-up head on the lead sheet is 170 px or more in every row of the table.
Scene cuts keep their layout rule; only the width they are given changes with the drawer.

**Shape.** Real shape = the pixel size of the latest version (`s.w`, `s.h`, already in the frame state). Before a
picture exists the dashed box uses the panel's `aspect`, else 16:9 for a character and the board aspect for a
place. If the picture lands in another shape (or a redraw changes it), that ref takes the real shape and its row
reflows once.

**Sharpness.** Refs load the full PNG on the Board (`fullUrl`), lazily like every slot. The 840 px thumbnail
(`THUMB_WIDTH` in `server/media.js`) stays for scene tiles and for the old-version thumbnail. No server change.

**Filters.** The refs cut follows the cut rule: listed while it holds a matching frame, non-matching refs dimmed.
When every ref is approved, "To review" no longer shows the section; All does.

**Build.** `layoutBoard` gets a branch for a refs cut that returns one box per ref (`x, y, w, h`); `where` keeps
that box and `boxOf` returns it, so `reveal`, Up and Down, the reject box and Go to cut need no other change. `Slot`
takes an `aspect` prop that wins over `BoardCtx.aspect`, and `full` to load the PNG.

## 5. The gate (B)

**Rule.** A ref gates the scenes its `scenes` names; with no `scenes` it gates every scene. A scene is **open** when
each of its gating refs has status `approved` on its current version. Not drawn, to review, rejected or changed
after approval all mean closed, so a gate can close again. A board with no refs has no gates and behaves as today.

**On the Board.**

```
Scene 1                                                                        14/600, muted while gated
[L] Waits for: The girl, from behind (to review); The gate, night (not drawn yet)      13 px muted, 20 px high
```

- The lock is 14 px. Each name is a text button (underline on hover): click focuses that ref. The words in
  brackets are the status-line words (`not drawn yet`, `to review`, `rejected, waiting for redraw`, `changed after
  approval`): they tell him whether it waits for him or for an agent. Names are joined with `; `.
- **Nothing drawn in the scene (the normal case): the scene collapses to these two lines.** No dashed boxes, its
  cuts are left out of the list, the keys do not walk them. The line shows in the All and To review filters.
- **Some frames already drawn** (drawn before the gate, forced, or the gate closed again): the scene shows in full
  as today with the waiting line under its title; its frames can be judged.
- **When it opens:** the line goes, the scene appears in full (empty slots as dashed boxes), the drawer lock goes,
  and the message slot says `Scene 1 is open for drawing` (green). This is the one live change of height on the
  page; it happens below the refs he is looking at. When it closes again: `Scene 1 waits again: Him, soaked
  changed after approval` (amber).

**Server.** The server works the gates out and the page only shows them: the snapshot and every `frames` stream
message carry `gates`; `status.json` carries them for the tools.

```
status.json (new keys)
  "frames": {"S1-01": {"status": "todo", "version": 0, "scene": "S1"}, ...},      (scene added; refs have "scene": "refs")
  "refs":   {"S0-lead-wet": {"name": "Him, soaked", "kind": "character", "scenes": null, "status": "approved"}, ...},
  "gates":  {"S1": {"open": false, "waits": ["S0-girl-back", "S0-gate"]}, "S2": {"open": true, "waits": []}}
```

**Tools.**

- `cli.mjs wait`: `{"event":"refs_approved","scenes":["S1"]}` when one or more gated scenes become open (one line
  for all that opened). `.wait-state` keeps `open: [...]`; a scene that closes again leaves it, so its next opening
  reports. First wait on a board reports scenes already open. Order: hold, round, refs_approved, all_approved.
- `cli.mjs status` adds `refs 2 of 3 approved; gated: S1 (waits for The gate, night)`.
- `codex_image.py --board`: a job whose slot belongs to a closed scene does not start. Log:
  `gated: 4 jobs not started (S1 waits for: The gate, night): S1-01 S1-02a ...`. Other jobs run. **Exit code 4**
  when jobs were refused for the gate and nothing failed (order: 3 held, then 1 failed, then 4 gated). Ref slots are
  never gated. A reject redraw in a closed scene is gated too. `--force` ignores the gate and says so. `--dry-run`
  prints the gate per job. If konte.json has refs but `status.json` has no `gates`, refuse with 4 and say
  `start Studio once`: it fails closed.

## 6. Review and keys on refs

- **Enter on a ref**: Review shows that ref alone, full PNG, sized by its own shape with the existing `fit` rule
  (one picture). Sizes: 1440 x 813: sheet 1047 x 589, place 331 x 589. 1280 x 720: sheet 882 x 496, place
  279 x 496. Same with the drawer open or closed (the height is the limit). With the text sheet and the drawer both
  open at 1280: sheet 672 x 378.
- **Cut line**: the name (18/600), then 14 px muted `Character, every scene` or `Place, Scene 1`. No number
  under the picture. **Caption**: the panel note, with the reject and redraw lines first, as for any frame; the
  old-version thumbnail is 56 px high in the ref's own shape. The neighbours preloaded are the next and previous ref.
- **Status line, left**: `Him, soaked   S0-lead-wet v2   to review` (the name replaces the cut id and `1 of 3`).

| Key | On a ref |
|---|---|
| `J` `K`, Left, Right | next, previous frame (ref by ref, then into the first open scene) |
| Up, Down | Board: the picture above, below, as today. Review: the same as `K`, `J` (each ref is its own stop) |
| `A` | approve, go to the next frame to review (the next ref first: refs are first in board order) |
| `Shift+A` | the same as `A`: one ref. Approving all refs is `C` then `A`, on purpose |
| `R`, `1` to `9`, `U`, `X`, `C`, `V`, `Space`, `N`, `Home`, `End`, `Cmd+A`, shift ranges, clicks | unchanged |
| `T` | text sheet: Name, Kind, Used in, the note in full, Versions |
| `O` | camera marks are never drawn on refs |
| `G` | "Characters and places" is the first entry; typing also matches a ref's name |
| `\` or `Cmd+\` | **new**: show or hide the drawer. Add it to the key sheet under "See more". `Cmd+\` needs its branch before the early return on meta keys |

## 7. konte.json (the data shape)

Refs stay in `cuts`, so slots, verdicts, Send, `rejects.json`, versions and frame ids work unchanged.

```json
{"id": "S0-REF", "refs": true, "secs": 0, "panels": [
  {"img": "frames/S0-lead-wet.png",  "name": "Him, soaked",           "kind": "character", "aspect": "16:9", "note": "..."},
  {"img": "frames/S0-girl-back.png", "name": "The girl, from behind", "kind": "character", "aspect": "16:9", "scenes": ["S1"], "note": "..."},
  {"img": "frames/S0-gate.png",      "name": "The gate, night",       "kind": "place",     "aspect": "9:16", "scenes": ["S1"], "note": "..."}
]}
```

| Field | Where | Meaning | Missing |
|---|---|---|---|
| `refs` | cut | `true` = its panels are refs. Several such cuts are merged in file order, shown first | an ordinary cut |
| `name` | panel | the label and the word used in every "Waits for" line | the frame id |
| `kind` | panel | `character` or `place` (the group) | `character`, with a konte warning if it is another word |
| `scenes` | panel | scene keys it gates. A key is the cut id prefix (`S1`, any case) or the scene's exact name | gates every scene (an empty list too) |
| `aspect` | panel | the shape of the empty box only | 16:9 for a character, the board aspect for a place |

`server/konte.js` passes these through, gives the refs cut `scene: "Characters and places"`, and gives every cut a
`sceneKey` (`refs`, or its `S<n>` prefix, or the scene name when the id has no such prefix).

## 8. One project in view (C and F)

- **Project of a board**: `projects/<project>/<board>/` gives `<project>`; any other folder (a fixture, a test
  copy) gives the name of its parent folder. Its name on screen: the board's `title` when the project has one
  board, else the folder name.
- **The page shows the project of the open board, nothing else.** `GET /api/boards` returns `project`, `current`
  and only that project's boards; `candidates`, `recent` and `test` go. The page opens `current` (no longer the
  most recently active board of any project).
- **Removed from the page**: the board switcher menu, "Add board" and its dialog, "Show test boards", the
  `<other board>: 5 new` hint. Nothing in the page can name another project.
- **Who opens a project**: the orchestrator. `POST /api/boards {path}` (exists: adds the board, makes it current)
  and a new one-line wrapper `node studio/cli.mjs open BOARD [--port 4747]`, which prints the URL, or
  `Studio is not running` and exit 1. The page polls `/api/boards` every 5 s as today: when the project changed it
  opens the new `current`; a new board of the same project just appears in the drawer's "Boards" group.
- **No project yet**: centred `No project open` and one muted line
  `The orchestrator opens one: node studio/cli.mjs open projects/<project>/board`. No button.
- **Tests** keep adding copies by `POST`. A fixture is its own project, so it can never show beside a real one and
  no test flag is needed. Tests that used the switcher, Add board, Show test boards or the "new" hint
  (`test-clickthrough.mjs`) change: two boards under one parent folder for the "Boards" group; a board under
  another parent to check that the page follows `current` to the new project.

## 9. Edge cases

| Case | What happens |
|---|---|
| Board without a refs cut | No section, no gates, drawer lists the scenes. Exactly today's board |
| Board with refs and no scene yet | The section alone; one drawer row |
| `scenes` names a scene that is not on the sheet | Gates nothing now, gates it when the scene is added; a konte warning |
| Ref panel without `img` | Dotted "no picture named" box in its declared shape; it gates nothing; a konte warning |
| Approved ref redrawn, or its approval undone (`U`) | The gate closes again (section 5); pictures already drawn stay |
| Gated scene that already has pictures | Shown in full with the waiting line; judging works; agents are refused |
| Picture lands in another shape than declared | The ref takes the real shape, its row reflows once |
| Very wide or very tall ref | `h` capped at 560, `w` capped at `usable`; the other side follows |
| A frame id used by a ref and by a scene panel | The shared-picture rule: it is the ref; focus visits it once, there |
| Many refs | Rows wrap inside each group; nothing collapses |
| Hold | Separate from the gate. `codex_image.py` checks Hold first (exit 3), then the gate |
| konte.json edited while open (`scenes` added or removed) | Gates recomputed on the konte event; the page follows |
| Lock storyboard | Unchanged: every slot, refs included, drawn and approved |
| Window under 1100 px | The drawer starts closed; open, it still pushes the board (2 columns minimum) |
| More scenes than the drawer is tall | The list scrolls inside the drawer; the header stays |

## 10. Build order and checks

1. `konte.js` (ref fields, `sceneKey`), gates in `board.js` (snapshot, stream, `status.json`), project in
   `registry.js`, `/api/boards`.
2. `cli.mjs` (`wait` event, `status`, `open`), `codex_image.py` (gate, exit 4, `--dry-run`).
3. Page: drawer and `navW`; remove the switcher, Add board, test switch and hint; refs section in `layoutBoard`
   and `Slot`; gated scene line; Review on one ref; status line and text sheet for refs; `\` key and key sheet.
4. One-line fix seen on port 4848: an empty slot prints `0` (`Slot.jsx`, `frame && s?.v && ...` must be `!!s?.v`).

Checks beyond the brief's list: the table in section 4 holds at 1280 and 1440 with the drawer open and closed
(measure the boxes); a ref in Review is 1047 x 589 at 1440 x 813; drawer screenshots in the dark and the light
look; approving the last gating ref opens the scene without moving the refs above it; a board without refs gives
the same boxes as before this change.

## 11. Amendment (Sourabh, 2026-11-16): the gate is a visible PIPELINE step

"This should be seen in the pipeline also, it is mandatory: once it is confirmed, then only we proceed with the
scenes creation." Replace the single "Storyboard" group in the drawer with numbered pipeline steps:

```
| Thoda Waqt             |
| 1  Characters and   3  |   step 1. Under it, while not all approved: 12 px muted "Approve before scenes"
|    places              |   all approved: green check, the sub-line goes
| 2  Scenes          [L] |   step 2 header; lock while step 1 is not done, title "Opens when step 1 is approved"
|      Scene 1           |   scene rows as in section 3 (muted with a lock while gated)
```

- Step numbers 12/600 muted in the mark column. Later steps (3 Sound, 4 Animation, 5 Final cut) are added as numbered
  steps when they exist, same pattern, never as empty placeholders now.
- On the Board, the section title reads "Step 1: Characters and places" and the first scene line "Step 2: Scenes"
  is not needed (scene titles stay as they are); the gated "Waits for" line stays as in section 5.

## 12. Amendment (Sourabh, 2026-11-16): the drawer's hierarchy

"Section and sub section is not clearly defined." Built from `docs/plans/studio-drawer-hierarchy-brief.md`:

- **Heading** ("Boards"): 11 px uppercase, letter-spaced, muted, 12 px above it, not clickable.
- **One row style** for boards, steps and scenes; a long name takes two lines, then an ellipsis (full name in `title`).
- **Nesting**: with two or more boards, the open board's steps hang under its row; scenes hang under the "Scenes" row
  (with or without refs, "Scenes" has step number 2 only when step 1 exists). Each level sits on a 1 px
  `--sidebar-border` guide line under the parent's mark column (24 px from the drawer edge, then 16 px further).
- **Parent rows** (boards, "Scenes") end in a chevron; clicking the open board or "Scenes" collapses or opens its
  rows (remembered in `localStorage` `studio.nav.closed`); clicking another board opens it.
- **Active**: the open board = `--sidebar-accent` fill and a 2 px `--primary` bar on the left; the focused section =
  half that fill. A collapsed "Scenes" takes the section fill when the focused frame is in one of its scenes.
- **Names**: a board titled "<Project>: <rest>" shows "<Rest>". The project of two or more boards is named by the
  title they share ("Thoda Waqt" for "Thoda Waqt" and "Thoda Waqt: character options"), else by the folder.
- Shots: `docs/plans/cast-places/shots/drawer-1440-{refs,norefs}-{dark,light}.png`; checks in `test-refs.mjs`.
