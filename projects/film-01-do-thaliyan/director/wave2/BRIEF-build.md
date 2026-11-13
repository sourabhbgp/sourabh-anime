# Brief: CUT BUILDER, Scene 1 wave 2 (one family of cuts)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. Do NOT start any other agent or checker. No
em-dashes. No Devanagari in the terminal. Never `rm -rf` or `rm` a variable, relative or glob path; delete only
literal paths under `/tmp/`. Load the skills `reel-art` and `continuity-check` (and `reel-expression` if a face
changes). Your cuts are named at the bottom.

## Read (only this)
- Your cut cards `prod/cards/<CUT>.md` (the facts are LOCKED there; if a card is impossible, stop and say so, do
  not invent a new state) and `prod/cards/INDEX.md` lines for your cuts.
- `prod/lib/METHOD.md` (how to build with the shared library; do NOT write a new toolkit; if the library lacks
  something, add a small function to your cut's own folder and say so in NOTES).
- `director/PRODUCTION-S1.md` "Notes from the pilots" (end of file) and your cuts' rows only.
- Images: the masters your cards name, the colour sheet of every character you draw (`prod/look/AMMA-colour-sheet.png`,
  `prod/look/MILKMAN-colour-sheet.png`, attached to EVERY image with any part of that character), and the style
  ref `prod/look/LOOK-A-face.png`. Board panels only if a card says so.

## Method and focus (from the S1-29 pilot, approved by Sourabh)
- Pick the method per cut from `prod/lib/METHOD.md` section "Method choice per cut": body action = GIF approach
  headless (4x4 sprite sheet guide, then in-place edits), face = FACE method, camera only = CAM.
- Name the FOCUS of each cut (the action the eye goes to). It must read right as a viewer at full screen: cause and
  effect visible, every body part visibly joined to its owner on every frame, speed true to the character (Amma is
  70: slow). Small errors outside the focus may pass.
- When the gate and the picture disagree, the picture wins; say so in NOTES.

## Limits
- Codex: `python3 scripts/codex_image.py --jobs <file> --max-parallel 2` (from the repo root). Image budget = the
  card's number; one extra is allowed with a line in NOTES; more needs the orchestrator (stop and say why).
- Render one cut at a time, shared lock `/tmp/s1-render.lock` (s1comp does this).
- Keep your context small: judge on 1:1 crops of the changed region plus one strip per cut; whole frames only
  first and last; do not re-open an image you already judged.
- Second fail on the same drawing = switch method for that part (card fallback), never a third edit.

## Done
`cutcheck.py` green for every cut (paste the PASS lines), the eye check done (10 continuity questions on the crops
and strip), `prod/cuts/<CUT>/NOTES.md` short (images used vs budget, method per moving part, open issues). Print
`BUILD DONE <cuts>` with the MP4 paths, images used and any gate row you could not make green.
