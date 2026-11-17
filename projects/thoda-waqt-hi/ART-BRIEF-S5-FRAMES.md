# Art brief: Scene 5 frames (worker "draw5", Opus). Never call the advisor. Do not commit.

Load `reel-art`, `reel-expression`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Read `board/S5-PLAN.md`, `board/S5-CAMERAS.md`, the Scene 5 section of `board/DETAILS.md`, `board/konte-S5-full.json`,
LEARNINGS.md (sequence sheet first, one master per character, hands at full size, glass grip, body turns with the head,
no near-duplicates, the left/right rules: they face the road, A on HIS LEFT = picture right).
Approved refs only: `board/frames/S0-stall-spring.png`, `S0-stall-spring-reverse.png`, `S0-friends.png`,
`S0-lead-jacket.png` (he wears the denim jacket as on his first visit: Sourabh's pick), face `refs/lead-s2-master.png`;
camera rhymes from the approved `S3-07a.png` / `S3-08b.png`. Every ref is approved; the S5 gate is open.
## Steps (show Sourabh early: batches of 1 to 2 frames)
1. ONE sequence image per cut (the plan's cuts), 4 to 6 panels, with the plan's staging; check the cells for physics
   (hands, which hand, the bench, the bicycle basket clear of his shins in S5-01).
2. Then full-quality frames, KEY FRAME FIRST: draw S5-02 (the S3-07 rhyme: he turned to A, asking, open hand across his
   chest) and put it in Studio; then S5-01 and S5-03 (the smile) as batch 2; then S5-04. Add each frame slot to the S5
   cuts in `board/konte.json` as you draw it. Edits of one master per camera; faces from the master; the smile per the
   reel-expression recipe (a real, warm smile, eyes soft, no teeth-heavy grin).
3. Check every frame at full size and 4x on hands before writing. One retry per frame; a second fail = switch method
   (key frame sequence) and if that fails, report and stop.
Write frames into Studio slots (tmp + rename, .json notes). After each batch, write one line to
`board/studio/agents/draw5.json` and continue only when Studio shows that batch approved (poll `studio/status.json`
every 2 min; on a reject in `studio/rejects.json`, fix it first). Report in 4 lines when all frames are approved, stop.
