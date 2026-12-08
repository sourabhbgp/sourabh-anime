# Reel 14 Darwaza r14h: finish the round (wait for the art agents, then build ONE candidate), then STOP

Never call the advisor. Time box 4 h. You are the last builder of this session; the orchestrator's context is nearly
full, so you work alone: Sourabh reviews everything next session. Do NOT post Studio verdicts (frames stay
needs_approval: he reviews them with this video).

## 0. Wait for the three art agents (they run in herdr panes now)
`s10lost-a` (ART-R14-S10-LOST-A-BRIEF.md), `s10lost-b` (…-B-…), `s8art` (ART-R14-S8-BRIEF.md, step 2). Use
`herdr agent wait <name> --timeout 10800000` in the background (one per agent), then read each one's reply
(`herdr agent read <name> --source recent-unwrapped --lines 60`) and its sheet/notes. If one reports a failure it could
not fix, build without that shot and list it. When each is done: `herdr pane close <its pane id>`.

## 1. Build `video/r14/darwaza-r14h.mp4` from `video/r14/darwaza-r14g.mp4` (164.133 s, 4924 frames)
Method as this session: `video/shot_splice.py` (GOP splice + `--verify`), render helpers `video/r14/render_r14*.py`,
reports `video/r14/SPLICE-*.md` (read them all first: r14g removed 57 frames at 124.00 s, so r13 frame numbers after
that shift by -57; r14f changed the sound file to `sound/r14/reel-r14g.wav`).
a. SHOES v3 (true size): `S2S3-c1/c2/c3` new versions (`art/` notes of ART-R14-SHOES-V3-BRIEF.md, sheet
   `board/reviews/r14-shoes-v3.png`) replace the v2 ones in [396, 553), same timing as `render_r14b.py`.
b. SCENE 10 lost-mind redraws (s10lost-a/b sheets and notes): replace her drawings shot by shot per
   `director/R14-DEMENTIA-PLAN.md`, lip flap on the EXISTING audio (her lines do not move), Beta untouched.
c. SCENE 8 new shoe beat (`director/R14-S8-PLAN.md`, s8art's drawings): replaces the old 3.3 s beat with 7.8 s
   (LIFT / POLISH / SET), so everything after shifts +4.5 s. Picture: render the new beat (scene 7 > shot 1 0.7 s time
   dissolve as the plan, hard cut, soft 6-frame cut, hard cut to the gate), insert, the rest stream-copied/shifted.
   Sound: open a 4.5 s gap in `sound/r14/reel-r14g.wav` at the beat (load `sound-mix`, `sound-ambience`): room tone at
   dusk (varied, never looped), the plan's foley (tin knock, three cloth rubs, two taps, a scrape), the score extended
   musically (repeat a phrase with equal-power joins; no audible loop), the lane J-cut kept; no dialogue moves relative
   to its picture. PCM proof outside the gap (before = identical, after = master shifted).
d. Verify each step, one strip per step in `reviews/r14/`, Whisper every line on the final mix (no word lost), loudness
   -14 LUFS / -1 dBTP. Copy to `~/Desktop/darwaza-r14h.mp4`.
## 2. Report `video/r14/R14H-REPORT.md`
First 10 lines: what is in r14h (each change, time range), the new length, verify results, every shot skipped or weak
and why, what Sourabh must look at first (times). Then a contact sheet `reviews/r14/r14h-changed.png` (one frame per
changed shot, labelled time + id). Append 5 lines to `HANDOFF.md` with the paths. STOP (do not close your own pane).
