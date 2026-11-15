# Studio UX spec (design only, no code)

Answers `docs/plans/studio-ux-brief.md`. Written 2026-11-15 for the builder. Sizes are CSS px on his laptop
window, 1440 x 813 (the fixture screenshots are 2880 x 1626 at 2x). Measured on all four fixture boards.

## 1. The rule and the decision

**Rule (Sourabh, 2026-11-15): by default the screen shows ONLY what judging a frame needs.** That is: the pictures,
which cut they are, what the picture must show, where he is, and what he just did. Everything else is either shown
only when it is relevant right now, or reached on demand by one key. Section 9 gives every element its class.

**Two views of the same board, one focus that travels between them.**

- **Board**: a contact sheet. Cuts flow left to right like words in a line; the pictures of one cut sit joined in a
  strip, so the states of an action read as a sequence. For overview, bulk approval and steering.
- **Review**: one cut fills the window, pictures as big as fit, nothing scrolls. For judging. This is the fast path.

He lands on the Board with the "To review" filter (or "All" when nothing needs review). `Enter` opens Review on the
focused frame, `Esc` goes back; focus, selection and filter are the same object in both.

**Why Review is the judging path** (Do Thaliyan fixture: 42 cuts, 103 slots, 1 to 4 pictures per cut):

| | Today's page | Board (new) | Review (new) |
|---|---|---|---|
| Chrome above the first picture | 5 rows, about 195 px, plus a 50 px cut header | 1 row, 40 px | 1 row, 40 px + 36 px cut line |
| A 4-picture cut on one screen | no (the card is about 780 px tall, 590 px usable) | yes, one row | yes, 2 x 2, no scroll |
| Picture width | 425 px | about 340 px | 495 px (3 to 4 pictures), 698 px (2), 1047 px (1) |
| Scroll for a full pass | about 45 screens (estimated from the fixture shots) | about 10 screens | none |
| Keys for a clean pass | 82 (`C` then `A` per cut) | 41 (`Shift+A` per cut) | 41 (`Shift+A` per cut) |

The eye stays in one place and the pictures change under it (how photo culling works: grid for overview, loupe for
judging). The Board stays fully usable for judging by eye: the same keys work there.

## 2. What is on screen

```
Board, 1440 x 813, To review filter, 4 columns
+--------------------------------------------------------------------------------------------------------------+
| Do Thaliyan v    To review 82 v                                        2 drawing     Send 3 rejects    ...   |  40
+--------------------------------------------------------------------------------------------------------------+
|  Scene 1: Do Thaliyan                                                                                        |
|                                                                                                              |
|  S1-01  The door opens and the two plates are the first thing through it.         S1-02  Habit: she looks... |
|  +------------------------++------------------------++------------------------+   +------------------------+ |
|  |                        ||                        ||                        |   |                        | |
|  |                        ||                        ||                        |   |                        | |
|  |                        ||                        ||                        |   |                        | |
|  +------------------------++------------------------++------------------------+   +------------------------+ |
|   ========================  ========================  ::::::::::::::::::::::::     ::::::::::::::::::::::::  |
|                                                                                                              |
|  S1-03  Both plates go down on the two mats: hers first, then his. One layout for all four states.           |
|  #========================#+------------------------++------------------------++ - - - - - - - - - - - - -+  |
|  #                        #|                        ||       (dimmed)         |:                          :  |
|  #       (focus)          #|                        ||                        |:                          :  |
|  #                        #|                        ||                        |:                          :  |
|  #========================#+------------------------++------------------------++ - - - - - - - - - - - - -+  |
|   ::::::::::::::::::::::::  :::::::::::::::::::: v2   xxxxxxxxxxxxxxxxxxxxxxxx                               |
|                             was: plate on his mat     her hand hides the lota                                |
+--------------------------------------------------------------------------------------------------------------+
| S1-03  1 of 4   S1-03-P1   to review                              Approved S1-02-P2   U undo        ? keys   |  32
+--------------------------------------------------------------------------------------------------------------+

Strip under a picture:  ==== approved (green)   :::: to review (indigo)   xxxx rejected (red)   none = not drawn
```

Always on screen: the top bar (40 px), the pictures, one text line per cut, the status strips, the status line
(32 px). Nothing else. No cards, no borders around cuts, no pills, no checkboxes, no buttons on pictures, no labels.

### Top bar (40 px, fixed, one row)

Left to right:

1. **Board name** with a chevron: the switcher (boards, "Add board"). 14 px semibold, max 320 px, truncates.
2. **Filter control**: the active filter and its count, for example `To review 82`. A click opens the four filters
   with their counts (To review, Approved, Rejected, All); keys `1` to `4` switch without opening it. Only the active
   filter's count is on screen: it is the one number that matters.
3. Space.
4. **The relevant zone.** Each item exists only while its condition is true, in this order from the left:
   - `Reconnecting` (amber text) while the stream is down. There is no "Live" dot: live is the silent normal.
   - `Drawing held` (amber) while Hold is on. Click or `H` releases it.
   - `2 drawing` (muted, small green dot) while at least one agent reported in the last 2 minutes. Click opens a
     popover with one line per agent (name, what it is doing, how long ago) and a `Hold drawing` button.
   - `5 new` (indigo pill) when frames landed that the current filtered list does not hold yet. Click or `.` takes
     them in.
   - `Send 3 rejects` (the only filled button on the page) while unsent rejects exist. Key `S`.
   - `Lock storyboard` (filled, replaces Send) only when every slot is drawn and approved. `Storyboard locked`
     (green text) after.
5. **Menu** (`...`): Story (if the board has one), Go to cut, Overview map, Cut text, Camera marks, Send each
   reject at once (switch), Hold drawing, Lock storyboard (off with the reason until it can be pressed), Light
   look, Keys. Every row shows its key on the right.

### Status line (32 px, fixed bottom, one row)

- **Left, where he is:** cut id, `2 of 4`, frame id, version if above 1, and the state in words (`to review`,
  `approved`, `rejected, not sent`, `rejected, waiting for redraw`, `redrawn, to review`, `changed after approval`,
  `not drawn yet`). This is the only place a status word appears, and only for the focused frame.
- **Right, what he just did:** one message slot. Each new message replaces the last; it dims after 4 s but stays
  until the next action. Verdicts end with `U undo`. Before the first action of a session it shows the starter
  keys: `A approve   R reject   Enter look closer`.
- **Far right:** `? keys`.

There are no toasts anywhere. Remove sonner. Every message that is a toast today goes to the message slot:

| Today (toast) | New message slot text | Tone |
|---|---|---|
| Approved / Rejected + undo button | `Approved S1-03-P2   U undo` / `Rejected 3 frames   U undo` | normal |
| Undone | `Undone: S1-03-P2` (focus returns to it) | normal |
| Stale version | `S1-03-P2 was redrawn since you looked. Look again` (focus stays, picture swaps) | amber |
| Bulk, partly stale | `Approved 28. 2 were redrawn since and stay selected` | amber |
| Sheet changed | `Sheet changed: 2 cuts added` | normal |
| Sent round | `Sent 3 rejects to agents, round 3` | normal |
| Nothing to undo / nothing else to review / no rejects waiting | the same words | muted |
| Locked | `Storyboard locked` | green |
| Any server error | the error text, stays until the next action | red |

## 3. The cut on the Board (1 to 4 pictures)

**Flow.** The board is a grid of equal columns. A cut takes as many columns as it has pictures and is never broken
across rows (a cut with more pictures than columns takes the full row and wraps inside). Cuts follow each other left
to right, then down, in time order (`grid-auto-flow: row`, never dense). Two 2-picture cuts share a row; four
single cuts share a row. This matters on boards like the intro opening (55 cuts, all single): 14 rows instead of 55.

- Columns: `cols = clamp(floor((W - 48 + 12) / (minW + 12)), 2, 8)`, `minW` = 280 for landscape boards, 150 for
  portrait. At 1440: 4 columns of about 340 x 191 (16:9), or 8 columns of about 164 x 291 (9:16).
- Page padding 24 px. Column gap 12 px. Inside a cut the pictures are 4 px apart, so one cut reads as one strip.
  Row gap 28 px.
- Every slot has its box from the start (aspect from `konte.json`), so arrivals never move anything.

**Cut line (above the strip, one line, 20 px high):** cut id (15 px, semibold, tabular), then 10 px, then the cut's
words in 13 px muted: the dialogue line if there is one (in the normal text colour, it is what is heard), then the
action sentence. One line, cut off with an ellipsis at the width of the cut. No duration, no time range, no picture
count, no "2 of 4 approved": the strips already say it.

**Picture:** radius 4 px, a 1 px inner hairline at white 8% (keeps dark night frames visible on the dark room).
No number badge on the Board: the order is the reading order.

**Under each picture, a fixed 24 px slot** (reserved even when empty, so a verdict never changes a height):
a 3 px strip the width of the picture, 4 px, then one 12 px line.

| State | Picture | Strip | The 12 px line |
|---|---|---|---|
| Not drawn | empty box, 1 px dashed border at white 22%, no words | none | empty |
| To review | full brightness | indigo | empty |
| Redrawn, to review | full brightness | indigo, and `v3` in indigo at its right end | `was: <old reason>` muted, one line |
| Approved | full brightness | green | empty |
| Rejected, not sent | dimmed to 40% | red, dashed (4 px on, 3 px off) | the reason, one line |
| Rejected, waiting for redraw | dimmed to 40% | red, solid | the reason, one line |
| Changed after approval | full brightness | amber | `changed after you approved v2` |
| Panel names no picture | empty box, dotted border | none | `no picture named` |

A cut with no panels (one exists in Do Thaliyan) shows its cut line only, one column wide, and cannot take focus.
A picture used by two cuts (totli and Do Thaliyan have two each) shows in both with the same state; focus order
visits it once, at its first cut; the focus ring shows on both copies.

**In a filtered view** only cuts that hold a matching frame are listed (kept from the moment the filter opened, as
in the plan). Inside them, pictures that do not match, or that he has just judged, are dimmed to 45% and stay in
place.

**Scenes:** a plain 14 px semibold line where a scene starts (`Scene 1: Do Thaliyan`), 40 px above it. Not sticky.

**Unplaced pictures:** only when there are some, one muted line after the last cut: `8 pictures are not on the
sheet   Show`. Show opens them as a grid in place.

### A 4-picture cut, both views

```
Board: one row, read left to right          Review: 2 x 2, numbered, no scroll (495 x 278 each at 1440 x 813)

S1-03  Both plates go down on the two...    +-------------------------+  #=========================#
+---------++---------++---------++-------+  |                         |  #                         #
|    1    ||    2    ||    3    ||   4   |  |            1            |  #        2 (focus)        #
+---------++---------++---------++-------+  |                         |  #                         #
 =========  ::::::::: ::::::::::  :::::::   +-------------------------+  #=========================#
                                            1 =======================    2 :::::::::::::::::::: v2
                                            +-------------------------+  +-------------------------+
                                            |                         |  |                         |
                                            |            3            |  |            4            |
                                            |                         |  |                         |
                                            +-------------------------+  +-------------------------+
                                            3 :::::::::::::::::::::::    4 :::::::::::::::::::::::
```

## 4. Focus, selection, verdict, arrivals

Three signals, three places, never the same colour:

| Signal | Where | Look |
|---|---|---|
| Focus (where he is) | around the picture | 2 px outline in the text colour (white on the dark room), 3 px offset. The brightest thing on the page. Exactly one frame has it, always |
| Selection (what a bulk key will hit) | on the picture | indigo check badge 18 px in the top left corner, 2 px indigo inner border, 12% indigo veil |
| State (what was decided) | under the picture | the 3 px strip of section 3 |

Today focus, selection and "needs approval" are all the same indigo: that is why the page is hard to read.

- **Moving focus** scrolls only when the focused cut is not fully visible, and then just enough to show the whole
  cut (150 ms). Slots without a picture are skipped.
- **A verdict:** the strip changes colour with a 120 ms wipe from the left, the message slot names it, focus moves
  to the next frame to review. Nothing else moves or appears.
- **Mouse:** click = focus. Double click = Review. Cmd click = toggle select. Shift click = range. On hover, and on
  every picture while a selection exists, an empty select box shows in the top left corner. No other hover effect.
- **Arrivals:** the picture fades into its reserved box in 200 ms and carries a 1 px indigo outline for 1.5 s. No
  sound, no message, no scroll. If the current filtered list does not hold it, the `5 new` pill counts it.
- **A redraw landing on the focused frame:** the picture swaps (decoded off screen first), the outline pulses, the
  message slot says `New version of S1-03-P2 landed. Look again`, and `A` and `R` do nothing on that frame for
  800 ms. He never approves a picture he has not seen.
- **Selection bar:** while anything is selected, the status line becomes the selection bar (same place, same
  height, indigo 14% ground). `A` and `R` then act on the selection.

```
+--------------------------------------------------------------------------------------------------------------+
| 7 selected      A approve      R reject with one reason      Esc clear                              ? keys   |
+--------------------------------------------------------------------------------------------------------------+
```

The three actions are also buttons (ghost style, the key shown inside). No count pills, no "Select all in view"
button: `Cmd+A` is in the key sheet.

## 5. Review

```
Review, 1440 x 813, a 2-picture cut, the focused frame was redrawn
+--------------------------------------------------------------------------------------------------------------+
| Do Thaliyan v    To review 82 v                                                      Send 3 rejects    ...   |  40
+--------------------------------------------------------------------------------------------------------------+
| S1-08   Two moths at the only warm light awake in the village.                                               |  36
|                                                                                                              |
| +---------------------------------------------------+  #===================================================# |
| |                                                   |  #                                                   # |
| |                                                   |  #                                                   # |
| |                                                   |  #                                                   # |
| |                     picture 1                     |  #                 picture 2 (focus)                 # |
| |                     698 x 393                     |  #                                                   # |
| |                                                   |  #                                                   # |
| |                                                   |  #                                                   # |
| +---------------------------------------------------+  #===================================================# |
| 1 =================================================    2 ::::::::::::::::::::::::::::::::::::::::::::: v2    |
|                                                                                                              |
|  +--------+  Rejected v1: the moth is on the bulb, it must be on the wall beside it                          |  64
|  | old v1 |  Fixer on v2: moth moved to the wall, shadow added                                               |
|  +--------+  1.0 to 2.0 s  BULB  One moth has LANDED on the wall beside the bulb, its shadow big and soft... |
+--------------------------------------------------------------------------------------------------------------+
| S1-08  2 of 2   S1-08-P2 v2   redrawn, to review                    Approved S1-08-P1   U undo      ? keys   |  32
+--------------------------------------------------------------------------------------------------------------+
```

- **Same top bar and status line as the Board.** Review replaces only the board area; it is not a dialog.
- **Cut line (36 px):** cut id 18 px semibold, then the cut's words (dialogue first, then action) at 14 px, one
  line. Full text is on demand (`T`).
- **Stage:** all pictures of the cut, at once, as large as fit, never scrolling. Stage box = window minus top bar
  40, cut line 36, caption 64, status line 32, and 16 px padding all round; minus 336 px on the right when the text
  sheet is open. Layout rule: try every column count from 1 to the number of pictures; for each, the picture width
  is the smaller of (stage width split into that many columns with 12 px gaps) and (the width that lets all rows
  fit the stage height, each row being the picture plus its 20 px line, rows 12 px apart); take the column count
  with the widest picture. Results at 1440 x 813 (stage 1408 x 609, text sheet closed):

  | Pictures | 16:9 board | 9:16 board |
  |---|---|---|
  | 1 | 1047 x 589 | 331 x 589 |
  | 2 | 698 x 393, side by side | 331 x 589, side by side |
  | 3 | 495 x 278, two rows (2 + 1) | 331 x 589, one row |
  | 4 | 495 x 278, two rows (2 + 2) | 331 x 589, one row |
  | 5 | 461 x 260, two rows (3 + 2) | 272 x 484, one row |

  With the text sheet open a 2-picture 16:9 cut is 530 x 298; 1, 3 and 4 pictures keep their size.
  Review loads the full PNG, not the board thumbnail. Under each picture, one 20 px line: its number (12 px,
  muted), the strip, `v3` when redrawn. The focus ring is the same as on the Board.
- **Caption (64 px, fixed height, three 20 px lines, 13 px):** about the focused frame only, so the eye has one
  place for words. Normally: the panel's note as written in `konte.json`, muted, up to three lines. When the frame
  was rejected, redrawn or changed after approval, the reason lines come first (section 6) and the note takes what
  is left.
- **Moving:** `J` `K` and Left, Right move frame by frame; when focus leaves the cut the stage swaps to the next
  cut (120 ms cross-fade, and the cut id brightens for 600 ms so a swap is never missed). Up, Down move by cut.
- **Which frames the keys walk (both views):** `J`, `K` and the arrows walk every picture of the cuts in the
  current list, dimmed ones included. `N`, the move after `A` and the move after `Shift+A` look at the live board:
  the next frame to review in board order from the focus, wrapping. If that frame's cut is not in the list yet (it
  arrived since), the Board first takes in the new frames (as `.` does) and then moves; Review just shows the cut.
- **Auto-advance:** `A` approves the focused frame and moves to the next frame to review, inside the cut first.
  `Shift+A` approves every frame of the cut that needs review and moves to the next cut that has one. `N` jumps to
  the next frame to review and wraps to the start, so frames that arrive behind him are reached without a refresh.
- **End of the list:** the stage shows one centred line, for example `Nothing left to review. 3 rejects wait: S
  sends them` or `All 103 approved. Lock storyboard` with the button.
- **Look closer (`Space`):** the focused picture alone, full PNG, fit to the whole window on the room colour; only
  the status line stays. All judging and moving keys work; `Space` or `Esc` returns. For hands and faces.

## 6. Rejecting, and what comes back

**The reject box** opens under the focused picture (in both views), 380 px wide, at most 300 px high, its left
edge on the picture's left edge, over the page: nothing moves. If there is not 300 px free under the picture it
opens above it; if neither side has room (a full-height Review picture) it sits with its bottom edge 8 px above
the status line. With a selection it opens above the selection bar, centred.

```
+ Reject S1-03-P2 ---------------------------------------+        + Reject 3 frames ---------------------------+
| What is wrong? The fixer reads it as written.          |        | S1-04b, S1-05a, S1-05b                     |
| [                                                    ] |        | What is wrong? The fixer reads it as...    |
| [                                                    ] |        | [ her eyes look right; must look left    ] |
|                                                        |        |                                            |
| 1  her eyes look right; must look left at him          |        |                     Esc cancel   Reject    |
| 2  plate 1 is on his mat, must be on hers              |        +--------------------------------------------+
| 3  hand has six fingers                                |
|                                    Esc cancel   Reject |
+--------------------------------------------------------+
```

- The text field has focus when it opens. `Enter` rejects, `Shift+Enter` is a new line, `Esc` cancels.
- While the field is empty, the last reasons used on this board are listed, numbered 1 to 9 (one line each,
  newest first); the digit rejects with that reason at once. The list goes away at the first typed character.
- `Reject` is the only button (red, off while the field is empty). No "Shift Enter" hint line, no Cancel button:
  the key sheet has them.
- After saving: focus moves to the next frame to review; the rejected picture dims and shows its reason line.

**Rejected frame (waiting):** dimmed picture, red strip, the reason under it. The reason is the only thing kept
bright, because that is what he checks when the redraw comes.

**Redrawn frame (back for approval):**

- Board: indigo strip with `v3`, and `was: <old reason>` under the picture.
- Review caption: a thumbnail of the rejected version on the left (56 px high, width from the board aspect), then line 1 `Rejected v2: <reason>`
  (red text), line 2 `Fixer on v3: <agent note>` (muted, only if the agent wrote one), line 3 the panel note.
- `V` flips the focused picture between new and old **in place** (best way to see what changed; the eye does not
  move). While the old one shows, the picture has a 2 px red outline and a chip `v2, old` in its top left corner,
  and `A` and `R` are off with the message `Showing the old one. V goes back`. Clicking the thumbnail is the same
  as `V`.
- There is no permanent old and new side by side: on a 2 x 2 cut it would halve every picture. The thumbnail plus
  the flip gives both without a second layout.
- Version history (every version, time, agent, verdict) is on demand, at the bottom of the text sheet (`T`).

**Changed after approval:** treated like a redraw. Amber strip; caption line 1 `Changed after you approved v2. v2
is kept`; `V` flips to the approved one.

## 7. On demand (hidden until asked)

| Thing | Key | What opens |
|---|---|---|
| Cut text | `T` | A 320 px sheet on the right edge (Review narrows the stage; on the Board it lies over the page). The focused cut in full: Dialogue, Action, Camera, Motion, Sound, then Timing (`lasts 4.0 s, from 5.5 to 9.5 s`, shot), then Versions of the focused frame, then Continuity (the `ledger`, closed by default). Labels are 12 px muted sentence case, text 13 px, no coloured blocks. When `camera` repeats `motion` after the word `MOTION:` (all of Do Thaliyan), Camera is cut at that word and Motion shows it once. Stays open until `T` again; remembered |
| Go to cut | `G` or `Cmd+K` | A 420 px box, centred, 20% from the top: one field. Empty: the scenes. Typing `12` or `s1-12` lists matching cuts (id, first words of the action), up to 8. `Enter` goes there, `Esc` closes |
| Overview map | `M` | One 20 px row under the top bar: one tick per picture slot, coloured like the strips (hollow = not drawn), 1 px apart inside a cut, 4 px between cuts, 12 px between scenes. Tick width `clamp(2, floor(free width / slots), 10)` px, 10 px high; a second row if it still does not fit (above about 400 slots at 1440). The focused tick is white and 14 px high. Click jumps; hover names the cut. Off by default; remembered |
| Camera marks | `O` | The start box (red dashed), end box (blue dashed) and arrows drawn on the pictures. Off by default: they cover the art he is judging. The legend is one line in the text sheet while marks are on |
| Story | menu | The story text, as today's dialog |
| Agents | click `2 drawing` | The popover of section 2 |
| Keys | `?` | The key sheet (section 8) |
| Light look | menu | Section 10 |

## 8. Keys

Kept from `studio-keys.md` unless marked. "Must" is built with the views; "later" can wait without hurting a pass.

| Key | Does | Change | |
|---|---|---|---|
| `J` / `K`, Right / Left | next / previous frame | kept (arrows split, see next row) | must |
| Down / Up | Board: the picture below / above (nearest by its centre in the next row). Review: next / previous cut (its first frame to review, else its first frame) | **changed**: on a grid, Down meaning "one frame right" is wrong for the eye; in Review a cut step was missing | must |
| `N` | next frame to review, wraps | kept, now wraps | must |
| `Home` / `End` | first / last frame | kept | must |
| `A` | approve the focused frame, or the selection; go to the next to review | kept | must |
| `Shift+A` | approve every frame of the focused cut that needs review; go to the next cut | **new**: the commonest act on a board of multi-picture cuts; 41 keys instead of 82 on Do Thaliyan | must |
| `R` | reject: reason box; `1` to `9` pick a recent reason | kept | must |
| `U` or `Cmd+Z` | undo the last verdict, focus returns | kept | must |
| `X` | select the focused frame | kept | must |
| `C` | select every picture of the focused cut | kept (for `C` then `R`: reject a whole cut with one reason) | must |
| `Shift+J/K`, `Shift+arrows` | extend the selection | kept | must |
| `Cmd+A` | select all in view | kept | must |
| `Esc` | one step per press, in this order: close an open box (reason, go to, keys, menu); leave look closer; clear the selection; leave Review. The text sheet and the map are switches (`T`, `M`) and Esc does not close them | kept, order fixed | must |
| `Enter` | open Review on the focused frame | kept (the "detail view" is now Review) | must |
| `Space` | look closer: the focused picture fills the window | **changed** (was a second key for select; `X` stays). Space is the habit for "show me this" (Quick Look) | must |
| `V` | flip old and new in place | kept, now also on the Board | must |
| `1` to `4` | To review, Approved, Rejected, All | kept | must |
| `.` | take in frames that arrived since the filter opened | kept | must |
| `S` | send rejects | kept | must |
| `T` | cut text sheet | new | must |
| `G` or `Cmd+K` | go to cut | new | later |
| `M` | overview map | new | later |
| `O` | camera marks | new | later |
| `H` | hold drawing (opens a one-line note box, `Enter` holds; again releases) | new | later (with the agent loop) |
| `?` | key sheet | kept | must |

No collisions with the handler in `App.jsx`: `t g m o h` are free today; `Shift+A` needs its own branch before the
plain `a` branch; Space moves from the select branch to its own; `Cmd+K` needs its branch before the early
return on meta keys. In the reason box and the go-to box every key
belongs to the box. The key sheet groups them under Move, Judge, Select, See more, and is the only list of keys.

## 9. Every element and its class

Always = on screen by default. Relevant = appears only while its condition holds. On demand = one key or the menu.

| Element (today) | Class | Where it lives now |
|---|---|---|
| Pictures | always | Board strips, Review stage |
| Cut id + action or dialogue line | always | the cut line |
| State of each picture | always | the 3 px strip (no words) |
| Focus | always | the white ring; in words in the status line |
| Board name / switcher | always | top bar left |
| Active filter + its count | always | top bar; the other three counts open on click |
| Last action + undo | always | status line message slot |
| Panel note | always in Review (caption), on demand on the Board (`T`) | |
| Reject reason on rejected and redrawn frames | relevant | under the picture, and the Review caption |
| Version number | relevant (only above v1) | at the strip, and the status line |
| Selection bar | relevant (a selection exists) | replaces the status line |
| Send rejects | relevant (unsent rejects exist) | top bar |
| `No rejects waiting` text | removed | absence of the button says it |
| Agents NOW line | relevant (an agent reported in the last 2 min) | top bar `2 drawing`; detail in its popover |
| `No agent has reported yet` | removed | |
| Live dot | relevant, inverted | `Reconnecting` only when the stream is down |
| New arrivals pill | relevant | top bar `5 new` |
| Lock step 1 | relevant (all drawn and approved) | top bar; else in the menu, off, with the reason |
| `konte.json could not be read` banner | relevant | one amber line under the top bar |
| Unplaced tray | relevant (some exist) | one line at the end, opens on click |
| Step rail (Storyboard, Sound, Animation, Final cut) | removed | three dead labels; comes back when step 2 exists |
| Filter pills (four, with counts) | on demand | inside the filter control; keys `1` to `4` |
| `82 of 103 drawn` | on demand | first line of the filter list, and the map |
| Scene row (tabs) | on demand | Go to cut (`G`) lists scenes; scene lines stay in the board |
| Cut chip strip (S1-01 2.5 s ...) | on demand | the overview map (`M`) and Go to cut (`G`) |
| Cut pills: lasts, from to, n pictures, shot | on demand | Timing in the text sheet (`T`) |
| `0 of 3 approved` pill | removed | the strips show it |
| Text column: Dialogue, Action, Camera, Motion, Sound | on demand | text sheet (`T`); one line stays in the cut line |
| Ledger | on demand | Continuity, closed, at the end of the text sheet |
| Legend (red box, blue box, arrow) | on demand | in the text sheet while camera marks are on |
| Camera boxes and arrows on pictures | on demand | `O` |
| `Open` button on every picture | removed | `Enter`, double click |
| Checkbox, frame id, `v1`, dot, `Needs approval` under every picture | removed | status line (focused frame only), hover select box |
| Panel number badge | relevant | Review only, when the cut has 2 or more pictures |
| Bottom key bar (9 key hints) | removed | starter keys in the empty message slot; `? keys` |
| `Send each reject at once` switch | on demand | menu |
| Story | on demand | menu |
| Hold drawing | on demand | agents popover, menu, `H`; `Drawing held` shows while on |
| Detail view (old, new, history, footer buttons) | replaced | Review (section 5 and 6); history in the text sheet |
| Toasts | removed | status line message slot |
| Add board dialog, Story dialog | kept | restyled by the tokens only |

## 10. Look

**Dark by default: a neutral screening room.** He looks at pictures for hours; on a dark, hue-free ground the art is
the brightest and most coloured thing on the page, and a grey with zero chroma does not tint how a colour reads.
It is not black: Do Thaliyan frames are dark night scenes and need a ground lighter than their shadows, plus the
hairline edge. Family with the community app is kept through the same font, radius, indigo and status colours.
Light look stays as a menu choice (the community light tokens, unchanged); the choice is stored. The system
setting is no longer followed.

| Token | Value | Use |
|---|---|---|
| `--background` (room) | `oklch(0.235 0 0)`, about `#1e1e1e` | the page, behind pictures |
| `--card` (bench) | `oklch(0.275 0 0)` | top bar, status line, sheets, boxes |
| `--border` | `oklch(1 0 0 / 9%)` | the two bar edges, sheet edge, picture hairline |
| `--foreground` | `oklch(0.94 0 0)` | cut ids, dialogue, focus ring |
| `--muted-foreground` | `oklch(0.68 0 0)` | action lines, notes, status line |
| `--primary` (indigo) | `oklch(0.673 0.182 276.935)` | to review, selection, the Send button |
| `--success` | `oklch(0.765 0.177 163.223)` | approved |
| `--danger` | `oklch(0.704 0.191 22.216)` | rejected, reasons |
| `--warning` | `oklch(0.828 0.189 84.429)` | changed after approval, refusals, reconnecting |

- Colour means state and nothing else. Delete the five `--k-*` text colours and `--mat`.
- **Type:** Geist Variable only. 18/600 cut id in Review; 15/600 cut id on the Board; 14/400 Review cut line and
  sheet dialogue; 13/400 cut lines, caption, sheet text, status line; 12/400 the line under a picture and sheet
  labels. Numbers tabular. No capitals-only labels, no monospace, no bold inside sentences.
- **Density:** 24 px page padding, 12 px column gap, 4 px inside a cut, 28 px between rows, 40 px before a scene
  line. Radius 4 px on pictures, 8 px on boxes and sheets.
- **Motion:** only the five named above (strip wipe 120 ms, arrival fade 200 ms and outline 1.5 s, focus scroll
  150 ms, Review cross-fade 120 ms, cut id flash 600 ms). All off under reduced motion.
- **Window:** designed for 1280 px and wider. Narrower drops to 3 then 2 columns. No phone layout.
- **Words:** sentence case, no em-dashes, no emojis, no exclamation marks, no middle dots in our own text (the
  dots inside panel notes are data and stay as written).

**Empty and loading states**

| When | Shows |
|---|---|
| Loading a board | The top bar with the board name at once; the board as reserved boxes filled with the bench colour, no shimmer, no spinner; pictures fade in. Nothing is drawn for the first 300 ms, to avoid a flash |
| No board added | Centred: `No board in Studio yet`, one line `A board is a folder with a konte.json`, button `Add board` |
| Board with nothing drawn | All slots as dashed boxes; message slot `Nothing drawn yet. Pictures appear here as agents write them` |
| To review is empty, rejects unsent | Centred line `Nothing to review. 3 rejects wait: S sends them` |
| To review is empty, rejects sent | `Nothing to review. 3 frames are being redrawn` |
| Everything approved | `All 103 approved` and the `Lock storyboard` button |
| Approved or Rejected filter empty | `No approved frames yet` / `No rejected frames` |
| Stream down | `Reconnecting` in the top bar; verdict keys answer `Not saved: Studio is not running` (red) and change nothing |
| Picture file fails to load | The box keeps its place with `could not load, retrying` in the 12 px line |

## 11. Pushback (where this departs from the plan, the keys doc and the e-konte doc)

| Asked | Why not | Instead |
|---|---|---|
| Pictures at least 420 px on the board, 2 per row (e-konte doc) | A 4-state action then needs two rows and does not fit one screen; that is the problem in today's S1-03 shot | Board 340 px in one row (sequence first), Review 495 to 1047 px (bigger than asked). If 340 is too small for him on the Board, raise `minW` to 400: 3 columns, 4-picture cuts wrap |
| Coloured text blocks: dialogue blue, action purple, camera amber, sound green (e-konte doc) | Five tinted blocks beside every cut are louder than the pictures and collide with the state colours (green, amber, indigo already mean something) | One quiet line by default; full text in the sheet with plain labels |
| Cut chip strip per scene (e-konte doc) | Sourabh: clutter, does not help approving | Overview map and Go to cut, both on demand |
| A slim bar that always shows the main keys (keys doc) | Nine hints, read once, then noise for every later hour | Starter keys in the empty message slot, `? keys` always |
| One undo toast (keys doc) | Toasts stack, move and cover pictures | One fixed message slot with `U undo` |
| `X or Space` both select (keys doc) | Wastes the best key | Space = look closer |
| Down and Right both mean next frame (keys doc) | Spatially wrong on a grid | Left, Right by frame; Up, Down by row on the Board, by cut in Review |
| Detail view with old and new side by side (plan) | Halves the picture and hides the rest of the cut | Review shows the cut; old version as thumbnail plus `V` flip in place |
| Step rail and NOW line always on (plan) | Dead labels; an idle line saying nobody reported | Rail removed; agents shown only while drawing |
| Reason box "next to the frame" (keys doc) | Beside the picture it covers the neighbour he compares with | Under the focused picture |
| Camera boxes always drawn (e-konte doc) | They cover the art being judged | Off by default, `O` |
| Hide everything else on demand (Sourabh's rule) | Agreed, with one guard: hidden things are lost if there are many doors | Each hidden thing has exactly one key and one menu row; the key sheet is the only index. The count to review stays always on: it is the job |

## 12. Build order for the builder

1. Tokens and dark default; remove sonner, step rail, NOW row, key bar, pills, checkboxes, Open buttons, text column.
2. Top bar (with the relevant zone) and status line with the message slot and selection bar.
3. Board flow grid, cut line, strip states, focus and selection looks, arrival effect.
4. Review stage with the fit rule, caption, redraw thumbnail and `V`, end states; reject box in its new place.
5. Keys marked must (`Shift+A`, Up and Down by cut, Space look closer, `T` sheet).
6. Later keys: `G`, `M`, `O`, `H`.

Checks to keep from the plan: zero layout shift on arrivals and verdicts (every height above is fixed), a 50-frame
keyboard pass at about 1 s per approval, a repeated reason in two keys. New check: every fixture cut (1 to 5
pictures, 16:9 and 9:16) fits the Review stage at 1440 x 813 with no scroll bar.
