# Builders: scenes 3, 4, 5, one builder per scene (your scene number is in your prompt)
You are a worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Commit nothing, post nothing. Paths from `projects/reel16-kitne-aaye/`; `docs/`, `.claude/`, `brand/`, `scripts/` in the repo root. Load `reel-qa`, `continuity-check`, `cinematic`, `hand-action`.
**Which file wins:** `DECISIONS-S3-S5.md` (last entries: Sourabh's words) > the locked sound > the plan (`director/PLAN-S3-R3.md`, `PLAN-S4-R2.md`, `PLAN-S5-R4.md`). SAFETY block of `script/script-v10.txt` binds.
**His rule for these scenes:** few things happen, each is held. Slow, even pushes; nothing hurried; a face that is held stays alive by its blink, its eyes and the push only (NO breath, sway or stretch of a still). Never add a move the plan does not have.
| Scene | Length, frames | Sound (LOCKED, never change) | Cues | Stills and layers |
|---|---|---|---|---|
| 3 | 13.60 s, 408 | `sound/s3/s3-r2.wav` (+ `s3-lead-in.wav` under scene 2's last 0.30 s) | `sound/s3/cues-s3-r2.json` | `board/FRAMES-S3.md`, konte S3-* |
| 4 | 17.50 s, 525 | `sound/s4/s4-r3.wav` | `sound/s4/cues-s4-r3.json` | `board/FRAMES-S4.md`, konte S4-* |
| 5 | 16.90 s, 507 | `sound/s5/s5-r3.wav` | `sound/s5/cues-s5-r3.json` | `board/FRAMES-S5.md`, konte S5-* |
Stills in Studio (`board/konte.json`) are the only pictures: never redraw one; a still that does not work goes in the report. Reuse the code of `video/s2r3d/work/` and `video/s2r3b/work/`, never its outputs. Folder `video/s3r1/`, `s4r1/`, `s5r1/` (work in `work/`). No `rm`: new folders.
**16 GB Mac, other builders beside you: one full render at a time.** Take the lock with `mkdir video/.render-lock` (it fails when taken: wait in a background until-loop), `rmdir` it right after your render, also when it failed. Small test renders (up to 60 frames at half size) need no lock.
1. `TIMING.md`: every still to its frame range, the push per shot, mouths (only on the words, strip-checked frame by frame), blinks, cuts. The picture follows the sound.
2. `SN-r1.mp4`: 1080x1920, 30 fps, silent, high quality; and `SN-r1-sound.mp4` with the locked sound.
3. Check at full size and at 360 px: no flicker, pop at a still change, ghost or double hand in a dissolve; hands thumb + four fingers; the room and locked heads do not move inside a shot except by the push; no brightness flash; eyes never white or crescent. Print the still-frame runs: no run without any motion longer than 0.5 s. One improvement round on what you find.
4. `strip.jpg` (about 24 frames with times, phone size), then `REPORT.md` LAST (max 12 lines: what you did, honest weak spots with times). Reply only with that path.
Joining the scenes to the film is a later job.
