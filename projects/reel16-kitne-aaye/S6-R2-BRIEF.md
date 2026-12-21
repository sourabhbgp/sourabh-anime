# Scene 6 round 2: the bat first, then straight to the morning. Two jobs: SOUND and PICTURE (yours is in your prompt)
Worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Commit nothing, write no Studio verdict. No `rm`, never write over an existing file (Studio slots excepted, for PICTURE). Paths from `projects/reel16-kitne-aaye/`; `.claude/`, `scripts/`, `studio/`, `brand/` in the repo root.
Why: the last two entries of `DECISIONS-S6-S8.md`. S6-2 (night door) is out. The rest of `director/PLAN-DOOR.md` stays.
## The new S6-1, one picture, 10.2 s (targets; SOUND's cues are final)
| Time | Seen | Heard |
|---|---|---|
| 0.00 to 1.00 | CLOSE on the bat: wooden blade, navy handle, her two small sleeping fists. It almost fills the width. No face of the parents | room, her soft breath, piano on from scene 5 |
| 1.00 to 3.40 | one slow, even pull back that eases into the wide: first the sleeping child, the ball and Papa's hand, then Papa smiling and Mummy | PAPA "Yeh kisne utaara?" about 1.10 to 2.52, then MUMMY "Usne khud de diya." about 2.85 to 4.31 |
| 4.30 to 4.75 | his smile goes, AFTER her last word, plain to see on a phone | |
| 4.85 | his eyes to Mummy | PAPA "Khud?" 4.85 to 5.27 |
| 5.30 to 6.85 | his eyes go back to the bat; nothing else | silence of the room, no breath sound right after "Khud?" that could be Papa's |
| 6.90 to 9.60 | warm again, not worried: it is only an exam | PAPA "Exam hi toh hai." (0.4) "Subah baat karta hoon." |
| 9.60 to 10.20 | held on him, straight cut to the bright morning door | |
Then S6-3 3.50, S6-4a 4.00, S6-5 2.60, S6-4b 2.60, black 1.00: total about 23.9 s.
## SOUND
Load `sound-mix`, `sound-ambience`, `reel-script`. Base `sound/s6/` (`stems-r1/`, `parts_mix.py`, `join_s6.py`, `cues-s6.json`). Papa's voice exactly as in `brand/voice/cast.json` and the takes in use.
- New takes of "Exam hi toh hai. Subah baat karta hoon." as one line: warm, light, a father who is sure there is time; not sad, not heavy, no whisper; same tone as "Khud?" and "Yeh kisne utaara?" beside it. 4 to 6 takes, pick by measured pitch, pace and a transcript check of every word; keep the best two.
- Mix `sound/s6/s6-r4.wav` and `cues-s6-r4.json` (same format, all pictures and words). The piano runs on from scene 5 without a cut and still stops dead with all sound at 0.95 s into S6-4a, on a musically good place: not in the middle of an ornament. From the morning door on, all else stays as in `s6-r1.wav`, only moved.
- Write the cues file FIRST (as soon as the takes are chosen), because PICTURE waits for it. `sound/s6/REPORT-R4.md` LAST, max 10 lines.
## PICTURE
Load `studio`, `reel-art`, `continuity-check`, `cinematic`, `reel-qa`. Base `video/s6bed/` (`work/` code, `FIXES.md`, `REPORT.md`) and the fixed stills S6-1-*.
- **The bat reads as a cricket bat at once:** the quilt lies lower, so that a good length of the plain wooden blade shows on top of it next to the navy handle. The same bat as scenes 1 and 5 (`S5-3-*`). One patch, the same on all S6-1 stills; knob still clear of her neck; fists, faces, ball, Papa's hand unchanged. Max 6 images.
- The close start must be sharp at 1080 wide: if the 2x still is too soft there, make one detail drawing of that area that registers on the wide picture, and let it hand over unseen during the pull back.
- The pull back is one smooth move, no step, no wobble. End a little closer than r1 if his smile then reads better on a phone (his head 34 to 38 % of the width), all three still in frame, nobody cut badly.
- Mouths, blinks, the drawn breath as in r1, re-timed to `sound/s6/cues-s6-r4.json`. Start the art and the move now; wait for that file with a background until-loop for the mouths.
- `video/s6bed-r2/S6-1-r2.mp4`, then `scene6-to-palm-r4.mp4` = it + S6-3 (frames 156 to 260 of `video/s6door/S6-23-r1.mp4`) with the new sound up to the palm. Render lock: `mkdir video/.render-lock`, `rmdir` after, also on failure.
- Cold test, 3 calls, muted, 5 frames of the first 3.5 s: "What is this about? What does the man look at?" Wanted: the bat. One improvement round.
- `strip.jpg`, `REPORT.md` LAST, max 10 lines, weak spots with times.
Reply only with the path of your report.
