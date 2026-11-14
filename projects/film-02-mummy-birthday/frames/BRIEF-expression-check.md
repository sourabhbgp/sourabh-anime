# Brief: the special expression check (film 02 part 1). TIME BOX: 20 minutes.

Sourabh asked for a special check on expressions: the feelings must come out, at the right amount, never too much.
You did not draw these frames. Read only; write only your report. Repo root /Users/sourabh/Desktop/sourabh-anime.

Read: `.claude/skills/reel-expression/SKILL.md` (Mode B: review), `projects/film-02-mummy-birthday/EXPRESSION-ARC.md`
(the rubric: every cut's feeling, dose and "hidden from him", the dose table and the "too much" signs),
`projects/film-02-mummy-birthday/DETAILS.md` (ornaments by time of day, no tears), and each block's `FRAMES.md`.

Frames: `projects/film-02-mummy-birthday/frames/A-hook-s1-s2/`, `B-s3-s5/`, `C-s6-s8/` (ignore files named `*-rej*`;
where both `X.png` and `X-fix.png` or `X-b.png` exist, judge the newest). Old reel frames for the floor:
`projects/film-02-mummy-birthday/chars/floor/` (the feeling only).

For every face frame (Mummy and the son), in story order:
1. Phone size: `python3 .claude/skills/reel-expression/scripts/face_check.py phone <out.png> <frames...>`; name the
   feeling you see before reading the row.
2. Grade: PASS (reads as the row, right dose), WEAK (too little, or a neighbour feeling), TOO MUCH (over-acted: any
   sign in the dose table), FAIL (wrong feeling, smile on a sad beat, the son kind or smiling at her, a tear, wrong age,
   jewellery in the evening or at night).
3. Mummy hiding beats: the hurt must read underneath a calm face (pressed lips, eyes away). Son: never warm to her.
4. Arc: read each block's faces in order: does her face change from happy to hidden hurt to alone and sad, and his
   from careless to rude to guilt? Flag two neighbouring cuts with the same face where the feeling changes.
5. For each WEAK, TOO MUCH or FAIL: the exact fix wording (body parts, dose, "eyes dry, no tears") and whether it is a
   full redraw or a feature edit on the same frame.

Output `projects/film-02-mummy-birthday/frames/EXPRESSION-CHECK.md`: one line per face `cut | intent | reads as
(phone) | grade | fix`, grouped by block, then the arc notes, then a verdict per block (READY / FIX FIRST). Reply DONE.
No em-dashes.
