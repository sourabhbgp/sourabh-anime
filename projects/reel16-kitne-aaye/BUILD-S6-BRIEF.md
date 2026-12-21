# Builders: scene 6 and the morning door. Two jobs: BED (S6-1) and DOOR (S6-2 and S6-3). Your job is in your prompt
Worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Commit nothing, post nothing. No `rm`: new folders. Paths from `projects/reel16-kitne-aaye/`; `.claude/`, `scripts/`, `studio/` in the repo root. Load `continuity-check`, `hand-action`, `reel-qa`, `cinematic`, `studio`, `reel-art`.
**Which file wins:** last entries of `DECISIONS-S6-S8.md` > the locked sound `sound/s6/s6-r1.wav` with `sound/s6/cues-s6.json` > `director/PLAN-DOOR.md` (S6-3 = 0.00 to 3.50) > `director/PLAN-S6-S8-R2.md` (S6-1, S6-2). Times in `board/FRAMES-S6-1.md` and `-2.md` give way to the cues. SAFETY block of `script/script-v10.txt` binds: the little one is plainly asleep, warm, safe, alive.

## Part 1: fix the stills. The faults and their smallest fixes are in `qa/CONTINUITY-S6.md`; do exactly these, change nothing else
| Job | Fix | Notes |
|---|---|---|
| BED | A1, B3, B7, B8 | A1 first and most important: the knob lies on cloth, clear of her neck and chin, with skin or collar visible between, the same patch on every still that shows it (also in the layers you use). B3: features only, head locked; 12 must read as "she tells him and wonders too", never caught, never accused. B8: the drawn breath (still 13), larger, never a stretch of the picture |
| DOOR | B4, B5, B6 | A2 is timing: 04 at 3.13, 05 at 3.23, 06 from 3.33 to the cut at 3.50 |
- C faults stay. Code first; an image edit (`scripts/codex_image.py`) only where the report says so or code fails, at most 6 images per job.
- Put each fixed still in its own slot at 1882x3344 (Studio must be running, tmp file + rename); Studio keeps the old version. Never write a verdict.
- Look at every fixed place at full size, then at 300 px. Then `video/s6bed/FIXES.md` or `video/s6door/FIXES.md` (max 10 lines) and one before/after picture `fixes.jpg` (at most 1400 px wide). Go on to part 2 without waiting.

## Part 2: build
| Job | Length | Sound window of `s6-r1.wav` | Folder, files |
|---|---|---|---|
| BED | 9.20 s, 276 frames | 0.00 to 9.20 | `video/s6bed/`: `S6-1-r1.mp4`, `S6-1-r1-sound.mp4` |
| DOOR | S6-2 5.20 s, 156 frames + S6-3 3.50 s, 105 frames, straight cut | 9.20 to 17.90 | `video/s6door/`: `S6-23-r1.mp4`, `S6-23-r1-sound.mp4` |
- His rule: few things happen, each is held. Even, slow pushes from the plan; a held face lives by its blink, its eyes and the push only. No breath, sway or stretch made from a still. Add no move the plan does not have.
- Mouths only on the words, checked frame by frame against `word_groups`.
- BED: the little one's drawn breath rises with her breath in the sound (1.81, 4.82, 7.29), so the breath after "Khud?" is clearly hers and not Papa's. Say in the report whether it reads so; do not change the sound.
- BED: her fists and the bat do not move with the breath. "Khud?" then 1.8 s in which nothing happens but his eyes going back to the bat.
- DOOR: the hand never touches the door at night. The toss: the ball leaves and lands in the same palm on 0.45 and 0.80 of S6-3, no slide between hand and ball.
- Reuse the code of `video/s5r2/work/` and `video/s4r3/work/`, never their outputs. 1080x1920, 30 fps, high quality.
- **16 GB Mac, another builder and an artist beside you: one full render at a time.** Lock: `mkdir video/.render-lock` (fails when taken: wait in a background until-loop), `rmdir` it right after the render, also when it failed. Tests up to 60 frames at half size need no lock.
- `TIMING.md`: every still to its frame range, pushes, mouths, blinks.
- Check at full size and 360 px: no flicker, pop, ghost or double hand; room and locked heads move only by the push; no brightness flash; no run without any motion longer than 0.5 s. One improvement round.
- `strip.jpg` (about 20 frames with times, phone size), then `REPORT.md` LAST (max 12 lines: what you did, honest weak spots with times). Reply only with that path.
