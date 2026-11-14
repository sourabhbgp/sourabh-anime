# Brief: build your scenes' cuts as video (Film 02 part 1). TIME BOX: 35 minutes.

Wave 2 method: build every cut of your block from the drawn frames, render each cut to its exact length, use a
placeholder where something is missing, write what is missing, finish on time. One build, one look, one fix. Repo root
/Users/sourabh/Desktop/sourabh-anime. Work only in `projects/film-02-mummy-birthday/video/cuts/<CUT-ID>/` folders of
your block (and your notes file).

## Read (fast)

- `projects/film-02-mummy-birthday/audio/timeline.json`: THE timing. Each cut's start, length and `frames` (24 fps).
  Render every cut to exactly that frame count. Lines' in and out points are there for lip flap.
- `projects/film-02-mummy-birthday/director/DIRECTOR-PLAN.md`: your cuts' rows (size, what we see, move and motive,
  method). Timing comes from timeline.json, not the plan.
- `projects/film-02-mummy-birthday/frames/<block>/FRAMES.md`: which file is the final for each cut (judge the newest:
  `X-fix.png` over `X-b.png` over `X.png`; ignore `*-rej*`). Mouth sheets are `<cut>-mouths.png`.
- `projects/film-02-mummy-birthday/EXPRESSION-ARC.md` and `DETAILS.md` (what must read).
- The engine: `projects/film-02-mummy-birthday/video/lib/engine.py` + `comp.tpl.html` + `index.tpl.html` (one fixed
  plate, drawn states swapped on frames, kit overlays, one camera; everything a pure function of the frame). A worked
  cut: `video/ref/example-cut-s1-29/` (spec.json, compositions, hyperframes.json). How cuts were joined:
  `video/ref/ASSEMBLY-NOTES.md`. Lessons: `video/ref/LEARNINGS-wave2.md`. Lip flap tools: `scripts/lipflap.py`,
  `scripts/align_mouths.py`, `scripts/align_patch.py`.

## Rules for every cut

- 1920x1080, 24 fps, exact frame count from timeline.json, H.264 crf 14, NO audio in the cut file (the film mix is
  added at assembly). Output: `video/cuts/<CUT-ID>/out.mp4`.
- Upscale the 1672x941 frame to cover 1920x1080 times the largest zoom of the move (lanczos), so a push never goes soft.
- The camera move from the plan row (push, pull, drift, pan, near-locked), log-space smoothstep ease, visible on a phone
  (about 1.5 % per second or more) unless the row says near-locked.
- State swaps on one plate: crossfade 8 to 12 frames under the move. Two different drawings of a face never dissolve
  into each other: hard cut instead.
- Lip flap on talking cuts where a mouth sheet exists and the speaker's face is on screen: mouths aligned to the face
  (align tools), driven by the line's in/out from timeline.json (amplitude of `audio/stems/voice.wav` if you need it),
  a closed mouth in pauses. No mouth sheet, or it is wrong: hold the mouth closed and list it as MISSING-MOUTHS.
- Our HTML screens inside the shot where the plan says (phone lock screen with the class 2 photo
  `brand/characters/beta-class2-photo.png`, the wishes cards, the game on the monitor with "SQUAD: 1 LEFT" and
  "ELIMINATED", the clock hands at 11:05, the rewind effect in the hook): simple, clean, no real logos.
- Kit overlays: steam from the pot (soft rising wisps), dust in the morning light, phone glow on a face, monitor flicker.
  Never warp, rotate or skew part of a still. No camera shake.
- Missing frame: use the closest existing frame of that cut or a plate with a text-free hold, render it, and list it
  as PLACEHOLDER in your notes.
- Render one cut at a time (three builders share a 16 GB Mac). Check each `out.mp4` once by grabbing 3 frames (start,
  middle, end); fix only clear breaks (black frames, the wrong frame count, a jump, a soft image).

## Output

`projects/film-02-mummy-birthday/video/NOTES-<block>.md`: one line per cut: `cut | frames | built from | method used |
OK / PLACEHOLDER / MISSING-MOUTHS / issue`. At 35 minutes stop, write the notes with what is done, reply DONE. Do not
assemble the film (the orchestrator does). Do not commit. No em-dashes.
