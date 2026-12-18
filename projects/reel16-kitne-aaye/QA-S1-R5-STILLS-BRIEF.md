# Fresh check of the new bat stills (reel 16, scene 1 round 5). You made none of this; find what is wrong

You are a worker agent: never call the advisor, start no other agents, change no picture, video or plan, commit nothing. Paths are relative to `projects/reel16-kitne-aaye/`.
Load `continuity-check`, `hand-action`. Read part B of `director/PLAN-S1-R5.md`, `video/s1r5/workB/STILLS.DONE`.
**First, before the plan:** look at the 11 pictures of `video/s1r5/workB/stills-sheet.png` in order and write in 3 lines what you think happens and whether the hands look like someone taking a cricket bat. Sourabh rejected the old version with "Hand of the lead looks off".
Then every still at full size in `board/frames/` (S1-04-take1, take2, swing30, swing62, stand, lift, S1-05-hold, slip) and the neighbours before and after, always as PAIRS:
- five fingers, left or right hand, thumb side, back or palm, forearm joined to the right shoulder, arm length, size of the hand against the face and from picture to picture;
- the grip touches the handle, no floating bat, no hand behind what it should be in front of; the bat's length, tape on the toe, blade shape, free handle for Papa;
- the sister's hand and ball, Papa's hand and watch, gold eye, collar, shirt folds, rug, almirah, door, wall: what jumps that should stand still;
- the step from 561 to 567 (cut) and 582 to 588 (the hand drops about 170 px): does it read, or is an in-between needed?
Write `qa/STILLS-S1-R5.md` (max 25 lines): verdict for each still PASS or FIX; faults in order of what a viewer on a phone sees: A must fix before animation, B fix if cheap, C leave; for each the smallest fix. No taste notes, no more than 6 A and B together. LAST line: `VERDICT: GO` or `VERDICT: FIX FIRST`. Reply only with the path.
