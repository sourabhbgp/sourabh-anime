# Brief: Scene 3 FRIENDS talking and laughing (worker "friends", Opus). Never call the advisor. Do not commit.

Load `reel-expression`, `reel-art`, `reel-qa`. Read `anim/S3/INBETWEEN-PLAN-v6.md` section 2, `anim/S3/faces/README.md`
(how the lead's lip flap and mouths were made and installed), `audio/S3/SOUND.md` (rows 3C, 3D, 3F), `audio/S3/timing.json`,
the stems in `audio/S3/stems/` (find the friends' murmur / B's story / A's laugh stems), and look at
`board/frames/S3-06.png`, `S3-08a.png`, `S3-08b.png`, `S3-12.png`. Clock = v4 (`timing-shots-v4.json`).
Sourabh (v4/v5): the friends laugh and talk in the audio but their mouths do not move; "a little movement should be there".

## What to make (faces of the friends were drawn from real photos: only the MOUTH (and for the laugh the eyes/cheeks)
changes; everything else stays the approved pixels; no video model)
- **S3-08a/b (29.1 to 34.1):** B (light-blue shirt, right) tells a story: lip flap on his murmur (3 to 4 mouth states,
  closed in silence). A (olive shirt, middle, already laughing in the drawing): the laugh MOVES: 2 to 3 laugh states
  (mouth wider/narrower, a small shoulder-free head bob is NOT allowed, only the face states) cycling on the laugh
  sound, bigger on the burst 31.47, settling after. The lead's face/smile untouched (his blink/smile swap at 31.64 stays).
- **S3-06 (19.6 to 22.6, small figures):** B talks (2 mouth states on the murmur from 19.9), A answers once.
- **S3-12 (41.6 to 45.6, small):** B talks (2 states on the murmur from 42.0).
Mouth/face states: Codex edits of a tight crop of each face from the approved plate (upscaled), pasted back through a
soft mask; same line weight and colour; check every state at full size. Timing from the stems (scripts/lipflap.py or
an envelope), never open over silence for long, natural laugh rhythm (about 5 to 7 pulses a second on a burst).
Install as a patch like `faces/s3_faces.py` (e.g. `anim/S3/friends/friends.py` with `install(globals())`), hooked into
`build_slideshow_v5.py` AFTER the existing faces patch. Do not touch the lead's faces, `board/frames/`, or layers.
Check: render only the three shots, strip every talking/laughing frame (memory mouths-frame-by-frame), no pops, no
seams. Report `anim/S3/friends/REPORT.md` in 4 lines, stop. The orchestrator does the full render.
