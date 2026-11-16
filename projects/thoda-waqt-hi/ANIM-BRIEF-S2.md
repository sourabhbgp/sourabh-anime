# Anim brief: Scene 2 picture + motion, complete (Thoda Waqt, the morning with Mother)

Worker (builder). Never call the advisor. Do not commit. Load `reel-direction` (the "Joins" section), `reel-qa`,
`hair-wind` (only to know what NOT to do), `reel-expression`. Work in `anim/S2/` (new). Same method and quality bar
as Scene 1: read `anim/S1/VERSION-A.md`, `anim/S1/S1-TIMING-vA.md`, `anim/S1/motion/REPORT-v3.md`, `REPORT-v4.md`,
`LEARNINGS.md` (Scene 1 sections) and reuse Scene 1's build scripts (`anim/S1/build_slideshow_vA.py`,
`anim/S1/motion/build_motion_v*.py`, `layers.py`) instead of writing new ones from nothing.

Sourabh wants the scene FINISHED before he sees it (memory finish-scene-then-show): build it all, check it, then report
to the orchestrator. One QA pass will run after you.

## Inputs

- Audio, APPROVED: `audio/S2/S2-FINAL-A.wav` (Mom's take D; Scene 1's music ring-out in the first 5 s only, then no
  music). Background music for Scene 2 is decided AFTER he sees the picture: build on A; keep the music-free stems
  (`audio/S2/stems-A`) so a score can be added later without re-cutting.
- Timing master: `audio/S2/timing.json` (beats: match cut 0.0, steps stop 3.7, latch 4.4, her line 5.70 to 7.51, his
  turn 8.36, held breath 10.36, her face 12.96, door full open 14.26, first step in 14.76, she sits 16.86, silence to
  19.26, hand lifts 19.26, fingers let go 20.26, swallow 22.71, head to shoulder 24.46, catches 25.11 and 25.91, settled
  hold 26.56 to the end 30.76). Its `cuts` list is from before the frame changes: the picture follows the BEATS.
- Frames, ALL approved (board `board/frames/`): S2-10 (match close), S2-11a/b/c (wide: door shut / Mom in the half
  door / his head lifts), S2-12a/b (12a = eye close-up = the box of 12b, the zoom-out start), S2-13a/b (Mom waist-up in
  the half door / door fully open), S2-14a/b/c (front two-shot: she sits / her hand rises / her hand on his shoulder,
  his hands let go), S2-16a/b/c (he gives way / his temple on her shoulder / END: head on her shoulder, her hand on his
  head). S2-15 and S2-16d/e are DROPPED (Sourabh): S2-14c holds through the swallow (22.71), then S2-16.
- The plan: `board/S2-SECTIONS.md` "Motion, timing and sound per cut (C)" and "Join audit (C)"; the rules there still
  hold (no shot under 1.5 s; at most one picture change per 2.5 s; soft cuts of 6 to 8 frames for same-moment angle
  changes; the camera always moving, pushes 2 to 3.5% a second; the one deliberate pull back at the start).
- Lighting/state truth: `board/DETAILS.md` Scene 2 (soft early sun through the window, drizzle almost over, he is
  still damp, Mother never cries).

## The cut (adjust to the beats; your timing file is the record)

1. 0.0: HARD match cut from Scene 1's last frame (S1-08c4q at zoom 1.019) onto S2-10 (its box 7, 7, 83.3, 83.3 = the
   first frame). Still 0.4 s, then the slow pull back (the scene's one deliberate move) and a soft cut into S2-11a
   around the steps stopping (3.7).
2. S2-11a to S2-11b: the door opens to half on the latch/hinge (4.4 to 5.3); her line from the door 5.70 to 7.51
   (S2-11b). No answer. His head lifts on the turn (S2-11c around 8.0 to 8.36), cut on the action into his eyes.
3. S2-12a to S2-12b: zoom-out from the eye close-up, his eyes filling, the held breath 10.36; no blink storm, one
   slow blink at most.
4. S2-13a (her face, 12.96) to S2-13b (door fully open on 14.26).
5. S2-14a (she sits, 16.86), the silence, S2-14b (hand rises 19.26), S2-14c (hand on his shoulder, fingers let go
   20.26), held through the swallow 22.71.
6. S2-16a, S2-16b (head to shoulder 24.46), S2-16c from about 25 s to the end (30.76): the settled hold under his two
   catches and her breath, a slow push in. Scene 3 will dissolve from S2-16c.

## Motion design (everything moves; light and calm)

- The window: thin drizzle streaks and drops on the glass, wet leaves outside a little moving (distant only), the
  soft sun patches and grille shadows on bed/wall/floor, with the faint moving shadows of water running down the
  glass (DETAILS.md "added later in motion design"). Subtle, never busy.
- People: no warps of body parts (memory no-part-warps); no wind on hair or cloth indoors (no wind). Slow camera moves
  carry every hold.
- Mom's line (5.70 to 7.51): if her mouth is visible and big enough in S2-11b, a small lip flap with drawn mouths
  (Codex image off her face crop, same method as `anim/S1/lipsync/`); if it is too small to read, a few very small
  mouth changes are enough. Never more teeth than the plate.
- His crying at the end (S2-16c): Sourabh wants his shoulders to move a little there (keyframes, drawn frames, later
  step). For now: the slow push, her breath, nothing faked by warping. Write in your report what drawn frames that
  step will need.
- Silent faces: at most ONE small change per face beat (memory alive-crying-face: a silent face moves once, then
  stays still).

## Output and checks

- `anim/S2/S2-motion-v1.mp4` (24 fps, 1080x1920, audio S2-FINAL-A) and a 30 fps copy; `anim/S2/watch.html` with v1
  on top and a shot table; `anim/S2/S2-TIMING.md` (one line per shot: frames, start, length, move); a short
  `anim/S2/REPORT-v1.md`.
- Also `anim/S2/S1S2-join.mp4`: the last 6 s of Scene 1 v4 (`anim/S1/S1-motion-v4.mp4`, cut at 34.67) into the first
  8 s of Scene 2, with the joined audio, to check the match cut.
- Checks yourself before reporting: no frozen stretch over 1 s, every join frame by frame (no double faces, no ghost
  hands), the match cut lands head on head, sizes and light consistent. Fix what you find. Report to the orchestrator
  in 4 lines, then stop.

## CHANGED by Sourabh (2026-11-16, wins over everything above)

STEP 1 ONLY now, the same as Scene 1's version A slideshow: the cut, camera angles and camera moves, the joins
(transitions) and timing, on the approved audio (room sound and her line; music added later after he sees it).
NOT now: no lip sync, no in-betweens, no motion design (no window rain, no water shadows, no sun flicker, no layers).
Output = `anim/S2/S2-slideshow-v1.mp4` (+ 30 fps), `S2-TIMING.md`, `watch.html`, the S1-to-S2 join check. Skip the
"Motion design" section entirely.

## Round 3 (Sourabh 2026-11-17): the MATCH CUT does not work; fix it
Rules of a graphic match cut (research: Wikipedia "Match cut", StudioBinder, Melies "match motion"): match the
SUBJECT'S POSITION, SIZE, ANGLE and POSE at the cut, AND carry the camera's MOTION DIRECTION and SPEED across it, so
the cut rides one movement while place and time change. Ours breaks the motion: Scene 1 creeps IN, Scene 2 starts
still for 0.4 s and then pulls BACK at 5.4%/s.
- Carry Scene 1's push in across the cut at the same speed (read it from `anim/S1/motion/build_motion_v*` / REPORT-v6:
  the final creep), keep creeping in on S2-10 for about 1 to 1.5 s, then ease through zero into the slow pull back
  (no hard reversal, no still frames).
- Registration: the last Scene 1 frame (S1-motion-v6 at 34.67) and the first S2-10 frame must overlay: head outline,
  collar, shoulder line within about 1% of the frame. Make `anim/S2/work/match-overlay.png` (50% blend) and a
  6-frames-each-side strip.
- Cut ON something: the tear leaving his chin in Scene 1 (about 34.45) is the natural moment: cut on the drop. If the
  Scene 1 end needs a tiny retime for that, say so, do not change Scene 1 yourself.
- Audio across the cut comes from the new music round (another agent): use `audio/S2/S2-FINAL-R2.wav` when it lands,
  else A.
Render v3 (same outputs as v2 pattern; watch.html: v3 on top; the S1S2 join rebuilt from v6), report in 3 lines.
