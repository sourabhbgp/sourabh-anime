# Reel 16 hook: draw the five reference pictures into Studio

Never call the advisor. Load `studio`, `reel-art`, `reel-expression`, `continuity-check`. Read `director/CAST-HOOK.md` (your spec: follow it
exactly) and `director/PLAN-HOOK.md`, plus the SAFETY block in `script/script-v4.txt`. ONLY the hook refs: no scene frames, nothing else.

1. Write `board/konte.json` with the refs cut only: S0-sister, S0-papa-45, S0-mummy-shawl (character), S0-hall-sofa-day (place),
   S0-hook-props (character kind if no props kind exists). Names in plain words ("Little sister", "Papa, 45, not slept"...).
2. Pull the reference files that are on HF (paths and MEDIA.json in CAST-HOOK.md), single files only, into `board/refs/`. Look at each first.
3. Draw in this order with `scripts/codex_image.py` (board = this board, out = the slot): sister, Papa, hall, Mummy, props. Attach the
   named approved refs to every job. One style for all: the Thoda Waqt look, people and place alike.
4. Before reporting, check each at full size yourself: age reads right (sister 8, a child; Papa about 45), both her eyes brown, realistic eye
   size beside Mummy, five fingers and correct thumb side, nothing white at any shawl edge, no text, no brand, no garland, hall unchanged
   except the listed edits. Redraw what fails (max 3 tries each, then report it).
5. Write `board/REFS-REPORT.md`: per picture, pass or what is still weak, in one line each. Reply only with that path.
Other agents: none touch this board. Do not open or drive Chrome.
