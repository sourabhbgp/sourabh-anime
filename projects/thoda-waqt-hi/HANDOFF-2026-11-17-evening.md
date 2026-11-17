# Thoda Waqt: handoff, evening 2026-11-17 (READ FIRST on "resume", then docs/STATE.md and LEARNINGS.md)

Branch `reel/10-thoda-waqt`. All 7 scenes are drawn and approved (Studio 119/119). The film is about 2:30.

## Where each scene stands

| Scene | Status | Final file / notes |
|---|---|---|
| 1 Rain breakup | FINAL | `anim/S1/S1-motion-v10.mp4` (scratch reprise music = reference only). +1 s slower last push was asked then **cancelled** ("leave 1 sec for now") |
| 2 Morning with Mother | FINAL v12 | `anim/S2/S2-slideshow-v12.mp4`: 2.67 s trimmed from the pause before the head-on-shoulder (his note) |
| 3 Passing days | FINAL v5c | `anim/S3/S3-slideshow-v5c.mp4` (`anim/S3/FINAL.md`): video-model chai handover, walk, friends' mouths, 07b eyes, Mom's hands in-between. Open taste items: glass settles fast; 07c holds 0.42 s before the dissolve |
| 4 Months pass | FINAL v4 | `anim/S4/S4-v4.mp4` (`anim/S4/FINAL.md`): corner camera (director's option), seasons, Devanagari title (toned-down B, Eczar), soft staggered entrance |
| 5 Tea stall later | FINAL v2 | `anim/S5/S5-v2.mp4` (`anim/S5/FINAL.md`): after-rain evening, denim jacket, fallen pink flowers, drawn lip sync + laughs, uncle wiping |
| 6+7 Homecoming + kitchen | **v2 in progress / needs finishing** | `anim/S6-S7/` (worker vid67): see below |

## Scenes 6+7: what is in, what is open (HIS NEXT-SESSION AGENDA: "the last scene needs finishing; quality first")
- Audio APPROVED v2 + "Chal hat" = **option A** ("sarcastic but fond, smiling", one quick phrase): `audio/S6-S7/S6S7-FINAL-music.wav`,
  `timing.json`, `CHAL-FINAL.json`. No narrator (his rule now: viewers leave when a narrator starts). The closing line
  "Waqt ke saath dheere-dheere sab theek hone lagta hai" goes in the CAPTION (`copy/CAPTION-NOTES.md`).
- Video: v1 done (`S6S7-v1.mp4`, `REPORT-v1.md`); v2 being rendered with option A + the two video-model moves
  (walk through the gate, reach + ladle tap: `anim/S6-S7/moves/`, READY.md). Moves 3 (feet at the door) and 4 (his
  turn) = plain CUTS (his call). **Move 5 = Mother leaning her head onto his shoulder: OPEN.** My recommendation (he
  asked my view, not decided): NOT the video model (her face would come from it); GIF approach (3-4 drawn frames of her
  head/neck, time-boxed), else a cut on the action from the laugh close-up to the wide. Ask him.
- Outside shots = Scene 1's own pixels (his rule: copy Scene 1's environment; no relight, no new window).
- Things to check with him: the 5 moves look, lip sync on all 4 lines, the laugh length, the pull-back + house fading,
  the last chord at the cut.

## Full film
- `anim/JOIN/thoda-waqt-FULL.mp4` (+`-30fps`), 2:30.25, `join_s1_s7.py`, `JOINS.md`, `watch.html` (http://127.0.0.1:8771/JOIN/watch.html).
  Worker join7 re-renders it after S6S7 v2. `thoda-waqt-FULL-for-edits.md`: the 30 fps file is what Edits imports.
- Loudness of the master about -16.6 LUFS (set the delivery level after the Edits music).

## Edits (Instagram music for Scenes 1 and 2 only)
- One project only: **"THODA WAQT FINAL (S1-S4 music)"** (old ones deleted). Its video = `anim/JOIN/thoda-waqt-S1-S4-30fps.mp4`.
- Scene 1 = **"Dil Ki Khamoshi" by alonesinghkdm** (the song in the approved scratch; NOT Snehithane). Placed by
  envelope matching + beat grid: part A from song 127.4 s (reel 14.3 to 23.4), part B ONE continuous stretch
  (source = reel + 108.967; returns at 0:30.0, song peak on the 36.43 match cut, tail copies the approved fade:
  near-full 1 s into Scene 2, gone 39.1). Levels matched to the approved mix (+8 dB). Notes: `audio/EDITS-FINAL-NOTES.md`,
  song map `audio/EDITS-SONG-MAP.md`, research `docs/research/edits-music-placement-2026-11-17.md`.
- Scene 2 = "Kadhal Rojave x Roja Jaaneman Violin": entry on the head lift (44.52), rise on head-to-shoulder (58.23,
  downbeat), gone by the S2>S3 dissolve; +3 dB. Scene 2 is v12 now: the Edits project still uses the OLD S1-S4 file?
  CHECK: the S1-S4 30fps file was rebuilt with S2 v12 at 16:4x; Edits imported it at ~16:57 (after), so it is v12.
- Open choice (his): Scene 1's music return at 0:30 (current, continuous) vs earlier (would bring a repeat/section change).
- FINAL STEP: swap the Edits video to the FULL 30 fps master (S1 to S7), re-check every music clip's offset (Scenes 1-2
  are at the start, so times do not change), he listens, he shares FROM EDITS (exported files lose licensed songs).
  Instagram's share sheet: read its warning (two licensed songs, 20-track rule says OK).
- Edits MCP needs Edits for Mac running with Settings > Automation on; a fresh worker session connects.

## Rules learned today (all in memory)
- Video model = LAST option: in-betweens first; video model only for complex necessary motion (walks, a shaky
  handover); never faces. For time-critical runs: H100 + clips split across parallel containers (A100 one container is
  cheapest but slow). He has not yet answered whether that becomes the default.
- No ending narrator / lesson / CTA in reels. Mother's playful lines: funny, teasing, never stern. Voice work goes to an
  agent with a one-box pick page.
- Ask a director (honest view, may disagree) for camera/title calls; he wants disagreement with reasons.
- Characters/places from Scene 1 are the master for later outside shots. Months-passing = seasons, not just days.

## To resume
1. Read this file, `docs/STATE.md`, LEARNINGS.md last section.
2. Servers: Studio 4747 (`npm --prefix studio start`), work pages 8771 (`python3 scripts/serve_listen.py projects/thoda-waqt-hi/anim 8771`),
   listen pages 8772 (`... projects/thoda-waqt-hi/audio 8772`). Edits app open for the music step.
3. Show him S6S7 v2 + the full film; collect ALL his notes on the last scene; decide move 5; finish; then the Edits swap
   and his final listen; then the YouTube version (free music for Scenes 1-2), caption, cover, the friends' consent.

## If the session closed while workers were still running
Workers run in their own herdr panes and keep going without the orchestrator. On resume: `herdr agent list` (look for
`vid67` = Scenes 6+7 v2, `join7` = the full film), read each with `herdr agent read <name> --source recent-unwrapped
--lines 40`, and check the files: `anim/S6-S7/REPORT-v2.md` + `S6S7-v2*.mp4`, and `anim/JOIN/thoda-waqt-FULL*.mp4`
newer than 19:33 + `anim/JOIN/REPORT.md`. If both are done, close their panes; then do the session's batch commit
(code/text only; media is git-ignored) on `reel/10-thoda-waqt` and push.
UPDATE: `join7` was CLOSED on purpose before the final full-film render (Sourabh: recreate it in the new session). On
resume, once `anim/S6-S7/S6S7-v2*.mp4` + `REPORT-v2.md` exist, start a fresh join worker with
`ANIM-BRIEF-JOIN-S1-S7.md` step 2 (the script `anim/JOIN/join_s1_s7.py` is written and tested): full render 24 + 30
fps, full QA, watch.html. The current `thoda-waqt-FULL*.mp4` (19:00) is the OLD one (v1 of Scenes 6+7, soft Chal hat).
UPDATE 19:36: `vid67` CLOSED too (Sourabh). State at close: `anim/S6-S7/S6S7-v2.mp4` (+30fps) rendered with Chal hat
option A, the walk + reach moves, moves 3+4 as plain cuts; scripted checks PASS (-15.7 LUFS, -1.8 dBTP, no
black/freeze/flash); her "Chal hat" mouth checked (open on "cha" 11.01-11.32, shut 11.37-11.45, open on "hat"
11.45-11.59). OPEN, found by its frame QA: **the WALK (S6-01) reads as three held poses ~0.5 s each (freezes mid-stride,
then jumps)**: it was drawing three PASSING poses between the stride poses (`anim/S6-S7/inbetweens/jobs2.json`, job
'walk-1' base) to make a walk cycle at ~7 frames a drawing; unfinished. Reach and bite clean. No REPORT-v2.md yet.
Next session: finish the walk passing poses (or re-check the video-model walk timing on twos), full QA, REPORT-v2, then
a fresh join worker (FULL film), then Sourabh's notes on the last scene, move 5 decision, Edits swap.
