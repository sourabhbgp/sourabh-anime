# First half v2 QA (two independent reviewers)

You are an independent QA worker. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. You did not build it: judge it against the rubric, not
the builders' notes. Video: `projects/reel13-story-copy/media/half1/HALF1-v2.mp4` (80 s: Scene 1 + day-two transition
+ Scene 2 + Scene 3). Method and format: `qa/S1-V3-QA-BRIEF.md`, `qa/S1-V3-TECH.md`, `qa/S1-V3-VISUAL.md`.
Reference `ref/dl/ref.mp4` 0 to 96 s (band crop `crop=1080:608:0:654`). Plans: `s1anim/`, `s2anim/`, `s3anim/`
MOTION-PLAN.md, `S3-PLAN.md`, `HALF1-MOTION-NOTES.md`, `media/half1/REPORT.md`, `HANDOFF.md` (his lessons).

Sourabh's standards for this round: music never drops (only lowers); Scene 3 flows without long pauses but its
emotion still lands (her cloudy eyes, his wet eyes and forced smile; say if it now feels rushed); Maa speaks in one
steady tone, the boy calm and hiding it; everything moves (rain, light, fan, camera); tears only in Scene 3 shot 04,
no red under the eyes; Maa's hand on the cheek looks right; no impossible bodies, no ghost mouths, no paste boxes,
no face drift, poor and matte, gold eye on the picture left.

- **AUDIO+TECH reviewer** (load `reel-qa`, `sound-mix`): loudness and music continuity across all joins, every line
  say-see sync, mouths closed in silences, black/frozen/flashing frames, cut timing, clicks, voice placement.
  Output `qa/HALF1-V2-TECH.md`.
- **VISUAL reviewer** (load `reel-expression`, `hand-action`, `continuity-check`, `cinematic`): lip sync at phone
  size, hands, faces, boil/shimmer, overlays (rain only on glass, fans, drift), continuity across scenes, the story
  read for a first-time viewer. Output `qa/HALF1-V2-VISUAL.md`.
Each: issues ranked with timecodes, what is wrong, the exact fix and who should do it (build/sound/drawing), and a
score out of 10 (would a first-time viewer stay and feel it; would Sourabh accept it). Reply with one line: score, path.

v2 = v1 plus the fix round in `qa/HALF1-FIX1-BOY.md` and `qa/HALF1-FIX1-MAA+BUILD.md` (and Sourabh's notes: Maa
cups his cheek with her LEFT hand, the mirrored hand; the fan gap). Check every v1 issue in `qa/HALF1-V1-*.md` is
fixed (say which are not) and look for anything the fixes broke.
