# Brief: Scene 4, plan fixes + the drawings (worker "s4", Opus). Never call the advisor. Do not commit.

Load `reel-art`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Read `board/S4-PLAN.md`, the Scene 4 section of `board/DETAILS.md`, `board/konte-S4-full.json`, and both reviews
`board/QA-S4-PLAN-opus.md`, `board/QA-S4-PLAN-codex.md`. Sourabh approved the orchestrator's decisions below.

## 1. Update the plan files first (S4-PLAN.md, DETAILS.md Scene 4, konte-S4-full.json)
- NO sleeper: the room is empty in every state; drop him, the phone and both dark dips.
- MORNING (the pink bloom) about 1.0 s in first warm sun, the text "Kuch mahine baad" lands on it and stays fully
  readable about 2 s; take the time from afternoon and night 2. Keep the whole scene about 6 s.
- One NIGHT base made from `board/frames/S3-09.png` by region edits only (rain off the glass, the bed made and empty,
  him and the phone gone); DAY, DUSK, MORNING are each ONE relight of that base (never relight a relight), registered
  to it (2 px rule). One window-glass mask: the bloom, sky grades, clouds, streetlight live behind the untouched
  grille/curtain pixels. Clouds only where real sky shows; else a gentle sway of the distant tree.
- Camera: keep the very slow push (about 1% a second); no other camera move.
- Sound: 4 or 5 overlapping sounds (day birds + traffic, one temple bell carrying dusk into night, crickets from
  night, one koel at the bloom, then the stall bed leading into Scene 5); Simple Duet continues; no dog.
- Text: Baloo 2 700 about 64 px, no box, just under the window (about 60% down), Latin only.
- 24 fps. Fix DETAILS.md naming S3-10 as Scene 3's last frame (it is S3-12). Note the S3-12 camera must keep easing
  through the 0.7 s dissolve overlap.
## 2. The refs (Studio gate S4): replace the two planned ref slots with what the new plan needs
- `S0-window-night` = the NIGHT base (from S3-09 by region edits) and `S0-window-bloom` = the MORNING relight with the
  tree in pink bloom (warm first sun). Draw these two, put them in their ref slots in `board/konte.json` S0-REF
  (`"scenes": ["S4"]`), tmp + rename. Check at full size: grille/curtain/desk/bed pixels identical to the base outside
  the edited regions; no drift. He approves them in Studio.
- Then, WITHOUT waiting, prepare the DAY and DUSK relights in `anim/S4/work/` (not in Studio slots yet), same checks.
Report in 4 lines (what changed in the plan, the two refs, the two relights, any problem), stop.
