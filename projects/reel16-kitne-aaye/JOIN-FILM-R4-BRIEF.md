# Brief: join the whole film, r4 (2026-12-22)
CLAUDE.md rules bind. Never call the advisor, start no other agents, no rm, overwrite nothing. Skills: reel-qa, sound-mix.
Parts in order (picture + its own final sound):
1. Hook: `video/hook-push/hook-push-v1-alone.mp4`, `sound/hook-push/hook-push-r7*.wav`. The old hook is out, no frame of its phone.
2. `video/film/film-r3.mp4` from film second 4.60 ("100 din pehle") to the end of scene 2, sound `film-r2.wav`; the join as in `hook-push-v1.mp4`.
3. Scene 3 `video/s3r3/`, `sound/s3-r3/`. 4. Scene 4 `video/s4r5/`, `sound/s4-r8/`. 5. Scene 5 `video/s5r3/`, `sound/s5-r4/`.
6. Scene 6 and the ending: `video/s6bed-r3/S6-1-r3.mp4`, then the ending pictures of film-r3 untouched (HANDOFF, "Files of the ending"); sound `sound/s6-r7/s6-r7.wav`.
Piano, room and loudness must run through every join without a jump (reports of s4-r8, s5-r4, s6-r7 say how). Whole film about -14 LUFS, peak under -1.
Give `video/film/film-r4.mp4` (1080x1920, 30 fps, h264, aac), `film-r4.wav`, `cues-film-r4.json` (every spoken line, sound and cut in film seconds), and the full text as built: `script/script-v16.txt` (romanized, like v15).
Check: total length to the frame, sound offset 0 at every scene, 3 frames and 1 s of sound round every join, no black, flash, freeze, dropout; "entrance" is spoken exactly three times, "result" never. Render only when no other render runs. `video/film/REPORT-r4.md`, max 20 lines, weak spots first. Then stop.
**Start now, two parts are still rendering:** `video/s4r5/REPORT.md` and `video/s5r3/REPORT.md` do not exist yet. Build the whole sound, the cue list, script v16 and the join script first, test the picture joins that are already possible, then wait (background until-loop, max 9 min each time). Do not render while they do.
