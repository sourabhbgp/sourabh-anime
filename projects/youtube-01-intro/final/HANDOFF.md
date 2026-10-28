# Final video: handoff

## End of session 2026-10-29: opening v11, three motion routes tested (skill `anime-motion`)

Watch `render/opening-v11-music.mp4` (30.7 s). Build: `.venv-parler/bin/python tools/build_opening3.py opening-v11`
then `tools/build_opening3_mix.py opening-v11 --music` (venv at the repo root: `../../../.venv-parler/bin/python`).
- v8: turn S1-02n = 8 drawings (`art/graded3/S1-02n-turn/`, old 3 keys in `S1-02n-turn-3key-v7/`).
- v9 walk-in on S1-02d removed (drawings kept in `art/wip/inbetween-gpt/walkin/S1-02d-anim-v9-removed/`).
- v9c/v10/v11: footsteps OFF everywhere (`STEPS_ON = False` in the mix; Sourabh 2026-10-28, replaces the old
  "footsteps mandatory" rule); eye shot S1-02g cut; walking shots 0.8 to 0.9 s; S1-02l 1.8 s.
- His open notes on v11: (1) S1-02ib to S1-02m jumps from the hallway into the room: add 1 to 2 drawings of him
  stepping through the door, or a hidden cut. (2) When he turns, he must talk right away: start the first line on
  the turn's close shot, cut wide during the line, drop the 3 s hold. S1-02m's 3 s pause before the turn: ask.
- His earlier camera notes on walks: less zoomed, 1 to 2 steps per shot, change angle sooner, not fast.

## End of session 2026-10-28: opening v7 = "okay version, about 50%" (Sourabh), paused here

Watch: `render/opening-v7-music.mp4` (B, music, 36.3 s, the version to keep) and `render/opening-v7.mp4` (A).
Build from final/: `.venv-parler/bin/python tools/build_opening3.py opening-v7 && .venv-parler/bin/python
tools/build_opening3_mix.py opening-v7 && .venv-parler/bin/python tools/build_opening3_mix.py opening-v7 --music`
(`--plan` prints the timeline, `--join-test CUT` / `--frames-test CUT:k0:k1` make strips without encoding).
Final frames: `art/graded3/` (+ `S1-02n-turn/` K1, K2, K3 with PLAY.txt). Drafts: `art/wip/`. QA: `reviews/`
(v1 to v6b; v7 QA was stopped). Board: `../board-opening/` (locked + update 2026-10-28) and `../board-reveal/`.

Cut order (v7): hook S1-00/S1-01a, freeze S1-01g, S1-02c foot, S1-02d doorway (mid-step), S1-02l behind him at
Mummy (stop), S1-02e walk past, S1-02g gold eye (stop), S1-02i hallway (mid-stride), S1-02ib, S1-02m/S1-02n look-back
reveal (whole-body turn, 3 keys), S1-03 "Haan... yeh main hi hoon.", S1-03b wave "Chehra naya hai, banda wahi."
Cut this session: S1-02f (perspective broken), S1-02j/S1-02jb (zoom-out reveal rejected).

### Known issues (Sourabh: "walking sound but he is standing still", "lots of issues")
- Footsteps play over legs that hold one pose (S1-02c, d, i): the walk is carried by camera push, step-synced
  camera dip, cut on motion and the step rhythm only. (2026-10-28: footsteps removed by Sourabh.)
- Turn K2 to K3: head grows about 15 percent. K1 to K3 are ChatGPT panels (local redraws failed), so lines shimmer.
- Floor shot S1-01g is a soft crop of part 1; Mummy's hob and the shorts stripe differ across shots.
- No lip flap (motion test; talking is proven and comes back in production).

## NEXT SESSION (same branch): find how to get fluid motion (close consecutive frames)
Sourabh: think it through from scratch; image models alone cannot give near-identical frames. It unlocks the next
level: expressions, body language, walks. Try EVERY approach on THIS opening (same shots: walk, head turn, wave), so
progress is measured on the same video.
Leads already found (read first):
- `docs/research/head-turn-methods.md` (ranked options: keys + timing, Blender 3D proxy + per-frame redraw, small
  rig for idle motion, full 3D toon) and `docs/research/walk-and-face-reveal.md`.
- Test 2026-10-28: a ChatGPT ONE-image 6-panel head-turn sheet came out consistent (same room, body, head size,
  small steps, about 3 percent drift); all local klein sheets failed (`art/wip/turn-sheet/`).
- Blender proxy phase 1 done: 8 even guide frames matched to the reveal camera (`tools/turn3d_proxy.py`,
  `art/wip/turn-3d/`); phase 2 (klein drawing over each guide) never run.
- Chained local region redraws do NOT work for motion (stock angles, size drift, ghosts): see LEARNINGS.md.
Also pending: the speed review (where the time goes, how to make the pipeline faster).

## Previous: 2026-10-27, end of session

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
