# QA brief: Thoda Waqt Scene 1, motion v4 (the ONE QA pass before Sourabh sees it)

Worker (QA). Never call the advisor. Do not commit. Do not edit anything in the project: you only review. Load the
`reel-qa` skill and follow it, adapted to one scene of a 9:16 short film (no stickers, no safe-zone captions).

## Inputs

- Render: `anim/S1/S1-motion-v4.mp4` (24 fps; also the 30 fps copy). Short report of what changed:
  `anim/S1/motion/REPORT-v4.md`, earlier `REPORT-v3.md`.
- Timing: `anim/S1/S1-TIMING-vA.md` (shots), `audio/S1/timing.json` (lines and beats), `audio/S1/FINAL.md`.
- What is new in v4 (check these hardest):
  1. Lip sync on his line, shot 4 (6.35 to 9.70), ONE plate S1-03c: mouth closed in the pause after "tha...",
     shapes small (soft held-in voice), one mouth per frame, no ghost or patch edge, mouth stays on the face in the push.
  2. The living quiet cry on the final shot (from ~30.95): mouth/chin states as hard swaps (no double mouth), never
     more teeth than the plate, reacting on the exhale 31.4 and the catch 33.6; one tear bead forming ~31.6 and
     leaving the chin ~34.3 (slow like a real tear, not a stream); a second tear after 38.3.
  3. Shot 14 (hands) now 29.0 to ~30.95: the tear lands on the hand at 30.37, the grip tightens after the cry 30.52.
  4. The framing at 34.67 (the cut to Scene 2) is the match frame for Scene 2's S2-10: report the head position and
     size at 34.67 against `board/frames/S2-10.png` (box 7, 7, 83.3, 83.3, see board/DETAILS.md "Scene 2, the match").
- Sourabh's standing notes for this scene: everything moves (no frozen picture, also at the end); no wind wave on
  close hair/cloth/leaves; no camera shake; he is strong (no wail, no big open mouth); smooth joins.

## Output

`anim/S1/motion/QA-v4.md`: PASS or FAIL per item, each problem with a timecode, a frame image path and the exact fix.
Order by what a viewer would notice first. Then report to the orchestrator in 3 lines and stop.
