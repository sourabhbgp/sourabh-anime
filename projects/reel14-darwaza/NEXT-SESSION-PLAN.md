# Darwaza (reel 14): plan for the next session (written 2026-12-08, end of session)

## Where it stands
- Whole reel exists. r13 is DONE and shown to Sourabh (`~/Desktop/darwaza-r13.mp4`, 2:46, 166.0 s; own check in
  `video/r13/CHECK.md`, incl. its "What he should look at" and still-open art list). He watched it at session end and
  will GIVE HIS r13 NOTES at the start of the next session.
- r13 = r12 + his r12 notes: the flight/foreign airport restored (abroad must be SHOWN), Beta 30 exhausted (scene 5),
  scene 9 re-staged STANDING (the walk read "completely off"), sound perspective per line (`sound/r13/PERSPECTIVE.md`),
  new ElevenLabs takes, 12 drawn fixes (`board/reviews/r13-art.png`, `r13-art-b.png`).
- Scores so far: blind r11 7 / 8, blind r12 7 / 8. Visual and audio QA failed on r11 (fixed in r12/r13).

## Step 1: take ALL his r13 notes first (he brings them; full feedback before acting), log them in HANDOFF.md

## Step 2: the QA loop to 7.5 (his goal: every QA at 7.5 or more)
Briefs are ready: `QA-R13-VISUAL-BRIEF.md` (every frame by script + every risky frame by eye, counts reported, a
picture score), `QA-R13-SOUND-BRIEF.md` (perspective + an audio score), `BLIND-R13-BRIEF-1.md` / `-2.md` (copy each to
its own empty folder under /private/tmp and start the judge there: no project context). Then one fix round (art agent
for drawings, sound agent, one builder), re-score; repeat until all >= 7.5. Fold in his notes from step 1.

## Step 3: what to improve (known weak spots, from the reviews)
1. After about 1:40 it still feels like pictures with moving mouths (both blind judges): the two-shot at the door, the
   face touch, the last picture, the S7 floor face. Re-stage where a move is hard (his rule), add life (light, breath,
   a cut to a new angle), never polish a bad move.
2. Scene 9 to 10 (the swipe point before the climax): check the standing re-stage holds attention; his face must carry it.
3. Expressions: his crying face (stiff), the scene 3 tease and peak faces read the same at phone size.
4. Sound: perspective pass verified by ear; Mummy one woman across ages; music through the door scene (soft bed).
5. Small: the second bell plate on the gate pillar (S10-01), S10-14/17 figure size (about 45 %), porch steps vs the
   flat doorstep of scenes 2/3 (only if it shows), the boys' plate jumps.
6. Length (2:48): only safe cuts if needed; the flight stays (`video/r10/CUT-PLAN.md` minus A8).

## Then
CTA (decided after the video), cover, caption, final QA gate, his MP4 approval; at reel close: delete list, media push
to HF, merge.

## How to work (this session's lessons)
- His chat "ok" on art = I post the Studio verdicts myself at once (agents cannot): `curl -X POST
  localhost:4747/api/boards/reel14-darwaza--board/verdicts`.
- Show sheets with `open` (Preview), never "go to Studio".
- Monitors: one background loop per wait; never wait on a closed pane (the loop spins forever).
