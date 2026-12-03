# Ep 02 final v5: plan to reach 7.5/10 on both independent QAs (orchestrator, 2026-11-28)

Inputs: `reviews/QA-V4-BLIND.md` (visual, 5.5/10), `reviews/QA-V4-CODEX-BLIND.md` (visual, "irritation weak"),
`reviews/QA-V4-TECH.md` (technical, FAIL: 2 major, 3 minor).

## What the QAs found, and what we do about each

| # | Finding | Source | Decision |
|---|---|---|---|
| 1 | Irritation weak, close to missing. The opening is a slow fill-up with reactions too small to see at phone size (puff = 6 px dot, half-lid "twitch" reads drowsy), no single cause, no escalation, barber static, sound flat | both visual QAs | **FIX (A).** Rebuild the opening with a readable cause-and-reaction gag. The faces must be visible at 360 px wide but still LIGHT: Sourabh rejected v1's big cross-eyes and blown cheeks (2026-11-28). Medium, not big |
| 2 | Hair on the face reads as dirt or whiskers in places | visual QAs, v4 CHECK | **Stretch (A).** Never reduce the amount: Sourabh asked for LOTS. Only make it read more as loose clippings if there is time |
| 3 | Dissolve 03W to 03c shows two heads, four eyes (frames 249-252) | tech, visual | **FIX (B).** Match the heads across the dissolve, or cut on a push |
| 4 | Dissolve 02 to 03W double-exposes the brush (202-207) | tech | **FIX (B)** |
| 5 | Brush head inside Instagram's bottom 420 px in 03W and 03c | tech | **FIX (B).** Reframe |
| 6 | Open-mouth smile at the pickup breaks STORY's "never smiles" | tech, my blind QA | **KEEP.** Sourabh's addendum in `BETRAYAL-TEST-BRIEF.md` (2026-11-28) overrides it: "A small real smile is right HERE." The QA rubric is corrected |
| 7 | Barber's hand rests on the cape over the boy's lap in the set-down | tech (minor) | Keep. Acceptable per the QA, and the rework risk is not worth it |
| 8 | Scissors on the counter appear without being put down | my blind QA (minor) | Keep. STORY has him lay them down off screen |
| 9 | No sound tells us "this is annoying" (ticks and puff were dropped in the preview) | visual QAs | **FIX (C).** Sparse, clean irritation sounds on the preview, no bed |

## Agents (herdr panes, Claude with the advisor off, flat: the orchestrator runs every one)

- **A `v5-open` (Opus):** the opening rebuild, brief `V5-OPEN-BRIEF.md`. Writes `final/open/frames5/` and
  `final/open/timing-open5.json`. Only touches `final/open/`.
- **B `v5-cuts` (Sonnet):** dissolves and safe zones, brief `V5-CUTS-BRIEF.md`. Only touches `final/build.py` (a
  `CUT=v5` path) and new files under `final/v5/`. Assembles v5 once A and C are done.
- **C `v5-sound` (Opus):** irritation sounds, brief `V5-SOUND-BRIEF.md`. Only touches `final/mix*.py` (v5 paths) and
  `final/v5/sound/`. It works against the cue contract below, so it can run in parallel with A.

All three start in parallel. No two agents write the same file.

**Cue contract (`final/open/timing-open5.json`, written by A, read by C and B):**
`fps`, `frames` (= 176, unchanged), `snips` [frames], `ticks` [frames of featured landings only, at most 5],
`tuft_lands`, `sniff` (the nose scrunch), `blow` (the puff), `tuft_off`, `reactions` {name: frame}.

## Loop

1. A, B and C build, then B assembles: `final/out/final-v5-nomusic.mp4`, `final-v5-nomusic-clean.mp4`,
   `preview-sarjo-v5.mp4`, `final-v5-sheet.jpg`.
2. I check the cut myself (frames at phone size, the cue list) before any QA sees it.
3. Two NEW independent QA agents, fresh sessions, each scores /10:
   - **Visual QA** (Opus): blind first (video only), then intent.
   - **Technical QA** (Opus): `reel-qa` + `continuity-check`. Its rubric names Sourabh's overrides (smile at the
     pickup, light faces, lots of hair).
4. Both at 7.5 or more: done, and I report to Sourabh. Below 7.5: their ranked fixes go back to A, B or C, then new
   QA agents score again (fresh sessions every round, never the same reviewer twice). At most three rounds, then I
   stop and show him what blocks it.
