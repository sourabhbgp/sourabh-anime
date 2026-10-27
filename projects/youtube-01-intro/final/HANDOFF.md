# Final video: handoff (2026-10-27, end of session)

## Decided today (Sourabh)
- Pipeline: ChatGPT = storyboard + references + fallback only where the local model fails; the local model (FLUX.2
  klein 4B, mflux, full HD with tiled decode) draws every film frame. Never put a ChatGPT image itself in the film.
- Opening = the part 1 hook copied as it was (render/hook-v5.mp4: part 1's own panels, lip flap, steam, spoon, in
  16:9 with drawn sides, QA pass), then the mystery tap, then the hero reveal; board in board-opening (S1-00 to S1-03).
- Pause look: grey world, the new Sourabh alone in colour (mock-ups art/pause-looks/). No glow or halo on him.
- His face stays hidden until S1-02h, by framing only (never a shadowed or blurred face).
- Mouth sets: four distinct shapes copied from a reference face; check every talking cut frame by frame.

## Where the frames are
- art/film/: local film frames S1-01c to S1-03 (+ rejected ones with notes in notes.json; glow/ = old glowing ones).
- art/graded/: frozen frames graded grey (S1-02e, S1-02f, S1-02j, S1-03) using a ChatGPT grey edit of OUR frame only
  as a map of where the hero is (scratchpad script grade_frozen.py; copy it here before reuse).
- art/refs/: ChatGPT reference grids and panels (v2-* = the grey-world set).
- live.py --watch -> live.html: the live work page (latest 24 thumbnails).
- M2 Pro worker: ~/Desktop/sourabh-anime-worker on sourabhkumar@192.168.1.12 (key login), README inside.

## Next (agreed)
1. PHASE 2 FIRST, on its own branch: the lead's face model v1 looks too young. Sourabh approves the aged master face
   (brand/characters/lead/master-face-phase2.png), then the training set, train v3 on Modal, test against v1.
2. Then back here: redraw the face shots (S1-02h, S1-02i, S1-02j, S1-03) with the new face model. Frames without his
   face stay (spoon, tap, foot, doorway from the chest down, walk, over the shoulder).
3. Small fixes pending: S1-01d almonds missing, S1-01f pot handle missing, S1-02b grey pass, S1-03 old one's track
   pants stripes and a slight warm split on the left, S1-02h hair brownish.
4. Then: the new Sourabh's voice ("Pause." is his first word; design in ElevenLabs Voice Design, needs his OK), the
   render of the opening, QA, Sourabh watches.
