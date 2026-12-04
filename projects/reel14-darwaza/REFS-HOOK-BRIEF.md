# Reel 14 Darwaza: hook characters and places (Studio step 1)

Never call the advisor. Script and hook plan are APPROVED by Sourabh (2026-12-04). Do not open projects/darwaza-hi
or branch reel/11-darwaza.

Load these skills first: `studio`, `reel-art`, `reel-expression`, `continuity-check`. Follow `studio/CONTRACT.md`.
Board: `projects/reel14-darwaza/board`. Studio is running on 127.0.0.1:4747 (do not start or stop it).
Read: `director/PLAN-hook.md` (the hook) and `director/CAST-PLACES.md` (sources, exact paths, notes).

## Your job

1. Create the board: `projects/reel14-darwaza/board/konte.json` with the refs cut `S0-REF` (refs: true) holding ONLY
   these six refs (all `"scenes": ["S1"]`), plus an S1 cut with the eight hook shots H1 to H8 from PLAN-hook.md as
   empty panels (frames/S1-H1.png ... , so the gate shows). Then `node studio/cli.mjs open projects/reel14-darwaza/board`.
   - `S0-mummy68`: Mummy about 68 (character sheet 16:9)
   - `S0-mummy68-bump`: the same, red bump on her LEFT forehead above the left brow, hair a little untidy
   - `S0-beta7`: our lead at 7 in school uniform (white half-sleeve shirt, navy shorts, white socks, small black
     school shoes, school bag); also used as the framed photo on her stool
   - `S0-laneboys`: three lane boys 8 to 10, Bengaluru, t-shirts, shorts, chappals; the SMALLEST (about 7) clearly
     marked; one sheet, three distinct faces
   - `S0-hall-old`: the hall home frame, old era, dusk (state edit of S0-entrance: door SHUT; dull marked walls,
     dust; her worn plastic chair + stool with phone, glass, pill strips, small framed school photo of Beta at 7;
     Papa's small garlanded photo; coir runner with one curled corner two steps from the chair; old steel trunk
     against a wall)
   - `S0-porch-old`: porch and door from outside, old era, dusk (state edit of S0-gate: dry road, porch lamp ON,
     faded paint, gate ajar; a yellowed old bell switch on the door's right jamb at about 1.4 m)
2. Get the sources: Thoda Waqt and Poora media is on HF (`.venv-voice/bin/python scripts/media.py pull <project>` or
   single files with hf_hub_download at the MEDIA.json commit; read scripts/media.py). Mummy source:
   `projects/thoda-waqt-hi/board/frames/S0-mother.png` (+ `S0-mother-evening.png`); compare with Poora's Maa in
   `projects/reel13-story-copy/art/style/`. Lead: `brand/characters/lead/` and `brand/characters/chhota-sourabh/master.png`.
   Places: `projects/thoda-waqt-hi/board/frames/S0-entrance.png`, `S0-gate.png`. Pull only what you need.
3. Draw with `scripts/codex_image.py` (jobs carry "board" and "out" = the slot). Rules (his, all mandatory):
   - Same cast, same home, same anime style as Thoda Waqt / Poora. Ages and states are EDITS of the approved refs,
     never new designs. Places: the exact frame, state edits only, never re-angled or redrawn.
   - Old looks old: write the aging explicitly (white thin hair in a loose bun, forehead lines, crow's feet,
     nasolabial lines, sagging cheeks and jaw, thin lips, age spots, dull skin, bony veined hands, no makeup, faded
     crumpled cotton saree, worn rubber slippers). Resting face sad and hopeless, never a soft smile. Write a face
     recipe (reel-expression) before drawing her.
   - Lived in, not perfect: a woman alone for years. Messy, dusty, dull; not dirty, not poor-rich-shiny. Nothing new,
     shiny, tiled-polished or modern.
   - The lead's gold RIGHT eye (picture left) on Beta at 7.
   - No text, no stickers, no labels in any picture.
4. Before reporting, check every ref yourself at full size (hands, age read at phone size, same face as the source,
   nothing shiny/new). Redraw what fails (fix fails without asking). Then report: one line per ref, path and what to
   look at. Do NOT draw any S1 frames (the gate will refuse them anyway).
Close every ChatGPT tab you open (if any). Reply with the report only.
