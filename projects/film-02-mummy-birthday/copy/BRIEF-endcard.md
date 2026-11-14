# Brief: end card (Opus)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` and
`copy/render/FINAL-NOTES.md`. Load `frontend-design:frontend-design` (typography/layout) and `reel-expression`
(the face) first. The end card is the last part of `s8` (`copy/video/wide/s8.html` built by `copy/tools/to_wide.py`
from `copy/video/compositions/s8.html`; builder notes in `copy/new/derived/b4/` and `render/` notes). Final film:
`copy/render/film02-copy-final.mp4` (end card at about 2:13 to 2:20).

## Sourabh's notes (2026-11-15, on the final)
1. "Work on some regret face, face is completely not visible" (the card uses s7b-guilt2: head in hands, face hidden).
2. "Improve the UI of text and all, make it better, improve the font."
3. Use "Subscribe karo" (YouTube), not "Follow".

## Do
1. **New plate** `copy/new/w/endcard-regret.png` (16:9) via `python3 scripts/codex_image.py`, job file
   `copy/new/jobs-endcard.json` (same format as jobs-w1.json; it shows on Sourabh's live page; he must APPROVE it in
   `copy/new/sourabh/endcard-regret.txt` before you use it in the final; you may build with it meanwhile).
   Same night room, desk, lamp, uncovered thali (kheer + two kaju katli), dead game on the monitor as the approved
   `copy/new/w/s7b-guilt2.png`; the lead (lead-sheet-C: spiky hair, yellow left eye, brown right eye, navy ringer
   tee, black shorts, headphones round his neck), on the RIGHT third, face CLEARLY visible, three-quarter to camera,
   lit warm by the lamp: REGRET (brows pulled up and together, eyes lowered to the thali, lips pressed, one hand on
   the back of his neck, shoulders sunk). Eyes DRY (no tears in this film). Left two-thirds dark and calm for text.
   Check the face at phone size: it must read regret/guilt, not tired, not angry, not sulky. Hands: count fingers.
2. **Redesign the card UI** (end-card text block only; timing of the card stays):
   - The question "Aap Sourabh hote toh kya karte?" as the hero: a better display face (free, OFL, Google Fonts,
     downloaded into `copy/video/assets/fonts/`), warm off-white, tight leading, at least 84 px, a soft shadow so it
     reads on the dark room.
   - The asks as clean pills/rows with simple line icons, same family, smaller: "Comment karo", "Us bhai ya behen ko
     bhejo", "Part 2 jald aa raha hai".
   - The button: "Subscribe karo" as a red (#FF0033 family) rounded pill with a white bell icon, the strongest
     element after the question.
   - One composed block on the left third, aligned on a grid, comfortable spacing, nothing touching the plate's
     subject; a gentle staggered entrance (fade + 12 px rise, sine.out), no bounce, no em-dashes.
   - Text must read at 1080p and on a phone (minimum 34 px for the smallest line).
3. Rebuild s8 (`python3 copy/tools/to_wide.py s8`, plus any b4 patch step its notes name), render with
   `zsh copy/tools/render.sh s8`, look at the last 7 s frame by frame, then re-join with `zsh copy/tools/join_final.sh`.
   Put a still of the finished card at `copy/render/endcard-preview.png`.
4. Reply with a 5-line summary. Do not use the advisor tool.
