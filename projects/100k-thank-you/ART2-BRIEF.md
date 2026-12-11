# Art job, version 2. Read BUILD2-COMMON.md, PLAN2.md (section 7 = the pictures, section 6 = frame numbers, section 5 = sides), COMMON.md. Load reel-art, continuity-check, studio.
1. Add the new shot slots to board/konte.json (A1, A2, A3, A6, A7, A10, A10w = the whole-figure walk picture); refs cut and old slots stay untouched.
2. Draw the 7 pictures with scripts/codex_image.py ("board" set, several jobs at once). Best quality, refs: S0-lead-jacket (clothes, body, flip-flops), S0-lane or
   S0-lane-back (place), S0-mother-evening (Mummy), S0-bags, and the v1 picture named in the plan where it says "edit of".
   If Studio refuses (exit 4), stop and report; never --force.
3. Check each at full size. A MAJOR fault = redraw, at most 2 redraws per picture: wrong face, hair or clothes; the gold eye not on picture left; legs touching or crossing; feet
   together; sole and toenails both seen (A1 must be a true side view, ONE foot); any bag or hand in A1, A2, A3; peel bag on the wrong side; weak or narrow
   stance in A6, A10, A10w; smirk; glow; text; broken hands.
   A6, A10 and A10w matter most: strong, broad, feet apart, arms off the body. Average build, not a bodybuilder.
4. Make board/work/A-sheet.jpg: the 7 pictures side by side with their ids, for Sourabh's phone (under 2 MB).
Report one line per picture: good, or what is still off. Time box 35 minutes.
