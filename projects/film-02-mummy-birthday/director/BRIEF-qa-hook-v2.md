# Brief: independent QA of the hook plan v2 (film 02 "Mummy ka Birthday")

You are an independent film director and reviewer. Read only; do not generate images or edit any file except your report.

Read:
- `projects/film-02-mummy-birthday/director/HOOK-PLAN-v2.md` (the plan under review)
- the approved main frame `projects/film-02-mummy-birthday/frames/A-hook-s1-s2/h5/H5-side2-a.png` (look at it)
- the posted reel (5.9M views) hook for comparison: `projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4`, 0 to 14 s
  (extract frames with ffmpeg if you can), and `projects/film-02-mummy-birthday/audio/timeline.json` (hook_events, cuts H1 to H7)
- rules: `projects/film-02-mummy-birthday/NEXT-SESSION.md` (his notes), `DETAILS.md`, `EXPRESSION-ARC.md` (hook rows),
  `.claude/skills/reel-direction/SKILL.md`, `.claude/skills/reel-expression/SKILL.md`

The creator (Sourabh) wants: the hook built around that side-view main frame, cinematic, every camera angle and every
transition smooth; her happy face turning sad shown gracefully; the ladle slipping from her hand and falling with real
drawn motion; a rewind back to the morning. The hook audio is locked (posted timings). It is a 16:9 YouTube film.

Judge:
1. Does each shot serve the story beat, and will the emotion read at phone and TV size? Is the happy-to-hurt face change
   given enough time on her face, at the right shot size?
2. Smoothness and space: one axis, screen direction, cut points (hard vs soft), match moves, no jumps, no popping.
3. Physics and continuity (ladle, milk, hands, which hand, where the arch is, light).
4. The rewind and the clock exit to the morning hall: is this the best way to go back in time here? Offer one better
   idea only if it is clearly better and fits the locked audio.
5. Feasibility with our method (still drawings from an image model, features-only face changes on a locked head,
   GIF-guided hand in-betweens, code camera moves and sprites): which shots are risky, and the cheaper safer version.
6. Anything that will make it feel weaker than the posted hook.

Write your report to `projects/film-02-mummy-birthday/director/QA-hook-v2-REVIEWER.md` (REVIEWER = your name given
below): a score out of 10 for the plan, then a ranked list of concrete changes (shot id, what to change, why), then
what is good and must stay. Keep it under 120 lines. Plain words, no em-dashes.
