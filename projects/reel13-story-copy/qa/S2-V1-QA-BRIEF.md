# Scene 2 v1 QA (two independent reviewers)

You are an independent QA worker. Never call the advisor; if stuck, write what blocked you and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Use the method of `projects/reel13-story-copy/qa/S1-V3-QA-BRIEF.md`
(read it first, and its outputs `qa/S1-V3-TECH.md`, `qa/S1-V3-VISUAL.md` for the format) applied to Scene 2:
render `projects/reel13-story-copy/s2anim/out/s2-step2-v1.mp4` (26.5 s) and the joined
`s2anim/out/s1s2-v1.mp4` (Scene 1 v4 + day-two transition + Scene 2). The reference is `ref/dl/ref.mp4` 27.9 to 54.4
(band crop `crop=1080:608:0:654`); the plan `s2anim/MOTION-PLAN.md`, the frames `scene2.html`, Sourabh's lessons in
`HANDOFF.md`. You did not build it: judge it against those, not the builders' notes.

- **TECH reviewer** (load the `reel-qa` skill): black, frozen or flashing frames, loudness and audio continuity
  across both joins, cut timing vs the reference, say-see sync of every line and SFX, mouths closed in silences,
  frame-by-frame scan of every cut and dissolve. Output `qa/S2-V1-TECH.md`.
- **VISUAL reviewer** (load `reel-expression`, `hand-action`, `continuity-check`): lip sync at phone size (bully,
  KID2), hands at full size, faces (no face drift, no ghost mouths, gold eye side), paste boxes, boil or shimmer
  (especially the class in shot 04), motion vs the reference's same moment, continuity (lid, food, tiffin shape).
  Output `qa/S2-V1-VISUAL.md`.
Each: issues ranked, each with timecode, what is wrong, and the exact fix (build tweak or which drawing to redo).
A score out of 10 for "would Sourabh accept this as close to Scene 1 v4 quality". Reply with one line: score and path.
