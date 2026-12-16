# Reel 16: continuity QA, hook + scene 1 (0.00 to 29.60). You did not make any of this; find what is wrong.

Never call the advisor. Load `continuity-check`, `reel-qa`. You only report: change no picture, video or plan. Sourabh, 2026-12-16: "run some proper continuity QA so that everything should be handled in a proper order."
Know the order: `director/PLAN-S1-R2.md`, `S1-05-HANDOVER-BRIEF.md`, `S1-05H-V2-BRIEF.md`, `BUILD-S1-R2-BRIEF.md`, sound times in `sound/s1/REPORT-R2.md` and `REPORT-R3.md`. SAFETY block: `script/script-v4.txt`.
Look at pictures at full size, zoomed, and always as PAIRS: the last picture before a join beside the first after it.

## The table (make it first)
One row per shot (H1, H2, 00, 01, 02, 03, 04, 05, 05h, 06, 07), one column each for:
- **who is where:** left/right, kneeling, sitting or standing, distance; can each person get from the last place to the next in the time given (Papa: sofa, behind the children, almirah; the boy: table, rug, passage view)?
- **every object, who holds it, which end is up:** bat (tape on the toe, blue grip), ball, 82 sheet, Papa's cup, Mummy's cup, school bag, phone. It may never be in two places, vanish or change hands unseen.
- **the taking of the bat:** sister to brother (04), in his hands (04, 05), Papa's hand on the grip, the pull, the letting go, empty hands, the almirah. Is every step seen?
- **body:** Papa's watch on the LEFT wrist, boy's gold RIGHT eye, hands and thumbs, hair, Mummy's bangles, bindi, sister's plait and ribbon.
- **clothes and place:** same clothes, sock or bare feet, rug, sofa, plant, arch, almirah and door order, wall colour, lamp light, window darkness.
- **feeling:** the boy's face never goes back to full joy after 11.5 s; the others never look cold.
- **eye-line and camera side:** does each person look toward the other one; does left stay left?
- Time jumps between the hook (after) and scene 1 (100 days before): is every difference meant (clothes, ball, phone, light)?

## Stage 1, now
The stills in `board/frames` (S1-00, 00b, 01, 02, 03, 03b, 04b, 05b, 05h-A, 06, 07a, 07b) and finished files in `video/s1r2/shots`. Write `qa/CONTINUITY-1.md`: the table, then faults in order of how likely a viewer on a phone notices
them: A must fix, B should fix, C leave. Each with shot, time, what is seen, what it should be, the smallest fix, and which builder (A: 00 to 03 and the join; B: 04 to 07). Maximum 8 A and B faults; no taste notes.
## Stage 2, when `video/s1r2/REPORT.md` exists (the orchestrator will call you)
The same on `video/s1r2/hook-plus-s1-r2.mp4`: every join frame by frame, every hand contact, every mouth against the sound. `qa/CONTINUITY-2.md`.
Reply only with the path.
