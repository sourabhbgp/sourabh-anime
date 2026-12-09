# Darwaza r14 fix rounds: handoff (2026-12-09 ~13:45, orchestrator context 82 %)

## Where it stands
- Cuts this session: r14i (opening -16 s) > r14j (scenes 5-10 trims) > r14k (scene 6 fall restored, his ask) >
  r14l (mouths re-laid s5/s8/s9). QA r14l: blind 7/7.5/7, visual 6.5, audio 7.8 (`reviews/r14l/QA-SUMMARY.md`).
- Round 1 (r14m, `video/r14m/R14M-REPORT.md`, 2:21.03): packages s5, s6 (fall re-cut from hook drawings), s9 (her face
  through her line), s10 + s10b (2:03 mouths, bell right side, child shoes, bow, last picture), music swell, ending note.
  QA r14m: blind 7/8/7 (median 7.0), visual 7.2 (`reviews/r14m/qa-visual.md`, `reviews/blind-r14m/`).
- Round 2 (r14n) IN PROGRESS. Packages in `video/r14n/parts/`:
  - `nearly` DONE, orchestrator OK (cab wave, airport head, age flare, Mummy 55 phone, trunk dip).
  - `n10` DONE, Sourabh ALL YES (`video/r14n/N10-YES.md`): two-shot re-staged with cut-ins, coat pop, chair rise,
    bell insert, bow rise, pallu wipe, last picture heave + pull-back, -21 silent frames.
  - `n9` DONE (rev 2 final, N9-YES.md). Integrator `integ14n` started 13:5x with R14N-INTEG-BRIEF.md.
    with the tiny child school shoes (v1 had adult boots). Then the orchestrator checks the shoes at full size and
    writes `video/r14n/N9-YES.md` final. Sourabh approved cutting "Rakhti hoon, Beta..." + the colleague wide; scene 9
    ends on "...Mummy?" + disconnect tone + phone drop. Scene 5 trims at shot edges. n9 = -191 frames.
- NEXT: start the integrator with `R14N-INTEG-BRIEF.md` (agent in a herdr pane, advisor off) > r14n (~2:14). Then
  3 fresh blind judges (`BLIND-R14M-BRIEF-*.md` with r14m > r14n paths, cwd /private/tmp/blind-r14n-jN, accept the
  folder-trust prompt) + visual QA on changed ranges (adapt `QA-R14M-VISUAL-BRIEF.md`).
- THEN (his rule, memory blind-qa-score-gate update): show him the r14n VIDEO and the SCORE together and WAIT for
  his feedback before any next round, whatever the score.

## Rules learned this session (all in memory)
One watcher per agent (file-based until-loops; `herdr agent wait` returns early when an agent pauses on a background
job). Fixers deliver clips keyed to master frames; one integrator splices latest-first with verify; heavy jobs under
`/private/tmp/r14m-heavy.lock`. New body poses need his yes (sheet); small frames I check at full size. Shoes in any
door shot = the tiny dusty child pair (`video/r14m/parts/s10/art/shoe-master.png`). Bell = right of the door from the lane.

## 2026-12-09 ~14:40: r14n DONE and scored, shown to Sourabh; WAITING for his notes (no next round before them)
r14n 2:13.97 (`~/Desktop/darwaza-r14n.mp4`, report `video/r14n/R14N-REPORT.md`). Blind 7.5 / 7.5 / 7 (median 7.5,
gate is ABOVE 7.5: not yet), visual 7.6 (`reviews/r14n/qa-visual.md`: 1 critical watch on wrong wrist at 1:56.9,
phone-drop matte line 1:28.5, shoe size behind her in scene 9). Judges' main ask: 23-53 s (her sad face hold, plane,
airport, office call) is the slow stretch; 6.2-9.3 boy at door and 13-15 shoes still; style gap of the painted fall.

## 2026-12-09 ~15:30: TRIAL staged in Edits (he picked: post r14n as is, cover A, caption 3)
Edits project "Darwaza r14n trial" (MP4 unchanged). Cover `cover/cover-A-final.png` (copy ~/Desktop/darwaza-cover.png),
caption `CAPTION.md`. The Edits MCP has no share/cover/caption tool: he fills the share sheet (cover, caption, Trial ON)
and taps Share. After posting: Automation Server off; read the trial at ~24 h (reel-analytics), graduate or re-cut.
Open fixes noted for a later round: watch wrist 1:57, phone-drop matte 1:28.5, shoe size behind her scene 9.

## 2026-12-09 15:35: he held the post. His notes on r14n: crying close face cut 1:48-1:52, her lip sync 1:52-1:57, last picture heave too big (r14m's was fine). Agent fix14o does R14O-FIX-BRIEF.md (+ 3 QA defects) > r14o. Then blind + visual QA, show him video + score, then the Edits trial with r14o.

- r14o (2026-12-09): small fix round, no blind check (his call): show him directly.
- r14o DONE 16:07 (~/Desktop/darwaza-r14o.mp4), shown to him; waiting his notes. If OK: Edits trial with r14o (new project, cover A final, caption 3).
- r14p: whole-reel mouth sweep at 1:1 (agent mouth14p, R14P-MOUTH-BRIEF.md); I check the crop sheets before showing him.
- r14p DONE by orchestrator (~16:55): whole-mouth pastes (video/r14p/build/p10fix.py + dot_clean.py), his close + her finger line; splice PASS (0 frames/packets differ outside, audio identical); 1:1 crops reviews/r14p/. ~/Desktop/darwaza-r14p.mp4 shown to him. Next if OK: Edits trial with r14p.
- 16:33 Edits: r14n project deleted, 'Darwaza r14p trial' set up; he fills cover/caption/Trial ON and taps Share.
- YouTube Short staged UNLISTED: https://youtube.com/shorts/9SMLkU35q0k (he makes it Public).
