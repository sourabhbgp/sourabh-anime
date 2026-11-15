# E-konte layout: match the Do Thaliyan page (Sourabh 2026-11-15)

Reference: `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/board/out/ekonte.html` (layout) and
`git show film/01-do-thaliyan:projects/film-01-do-thaliyan/board/konte.json` (42 cuts, 105 panels, 1 to 4 panels per
cut, pictures in `frames-ek/` which IS local: `projects/film-01-do-thaliyan/board/frames-ek/`, 104 files).
A screenshot of that page's layout (pictures failed to load in the shot, the layout is what counts):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/3b185365-ea42-4983-b73b-88dff3649e8c/scratchpad/dt/shot.png`

Sourabh's question: "a dog barking has 4 frames, how does that fit?" Answer to build: one cut = one card holding all
of its panels; each panel is its own frame with its own verdict.

Cut card
- Head: cut id big, then pills: "lasts 3.5 s", "from 2.5 to 5.5 s", "4 pictures", and the cut's review state
  ("2 of 4 approved").
- Pictures: panels in a grid, 2 per row on a laptop (4 panels = 2x2, like the reference), more per row on a wide
  screen, each panel at least about 420 px wide. Under each panel: a numbered badge (1, 2, 3, 4), the panel's time
  and note (the `note` text, e.g. "0.0 to 0.8 s . DOOR . Door CLOSED..."), its frame id and version, its status and
  its own select tick. The camera overlay on the picture: `box` red dashed (start frame), `end` blue dashed (end
  frame), `arrows` as arrows (same as ekonte.py). A Zoom/open control per panel.
- Text column on the right with coloured blocks like the reference: DIALOGUE (blue), ACTION (purple), CAMERA
  (amber), SOUND (green); also MOTION when present. "No words" when the dialogue list is empty. Keep the community
  look (tokens, type), only borrow the structure and the colour coding.
- Top: a scene row with a strip of cut chips per scene (id + seconds, coloured by review state), click to jump;
  a "Story" tab when konte.json has `story`; a one-line legend (red box start, blue box end, arrow movement).

Review with several panels
- Every panel is approved or rejected on its own (the dog's 4 states can have 1 bad one).
- Key C = select all panels of the focused cut; then A approves them all, R rejects them with one reason.
- In the "Needs my approval" filter, a cut card shows all its panels; the ones not needing approval are dimmed (you
  judge continuity across the 4 states).
- The detail view steps through panels in order (1/4, 2/4 ...), with the cut's text beside it.

Data
- Any `img` path inside the board is a slot (`frames/`, `frames-ek/`, other subfolders): frame id = file name
  without extension; watch exactly the folders that konte.json names. Update CONTRACT.md: new boards use `frames/`,
  old ones keep their folder.
- Make a fixture copy of the Do Thaliyan board (konte.json + frames-ek, copied, never written in projects/) and use it
  as the main look check: screenshots of S1-01 to S1-04 in `studio/fixtures/shots/`.
