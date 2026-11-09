# Brief: build the new Scene 1 "light" picture (reel eight), version S1L-v1

Work in the repo. Write only new files under `projects/everyday-ai-totli-zabaan-hi/build/s1-light/` and `projects/everyday-ai-totli-zabaan-hi/render/s1-light/` (P = projects/everyday-ai-totli-zabaan-hi). Never edit existing files, never git commit.

## Read first
- The shot plan: `P/board/s1-light/DIRECTOR-ANGLES.md` (section 1 shot list; images are named M1, M2, C1, C2, G1, G2, H1, H2 there = files `P/board/chatgpt/s1-light/S-<name>.png`). The director's older plan and locked notes: `P/board/s1-light/DIRECTOR-S1-LIGHT.md`.
- Audio (fixed, picture is cut to it): `P/audio-s1-light/mix-S1-L2.wav` (23.15 s) and its event/word times `P/audio-s1-light/timing-L2.json`. Mux it as the soundtrack.
- The current Scene 1 build, to REUSE its crane opening, the button insert and the walk-out: `P/build/s1redo/make_s1p.py` (+ `P/build/s1redo/opening/`, notes `P/render/OPENING-NOTES.md`). FINAL5's Scene 1 is `P/render/film-FINAL5.mp4` 0 to 43 s (button/finger insert about 27 to 33 s, over-her-shoulder walk out about 33 to 38 s, lone pats after). Find the source frames and timing code in make_s1p.py and reuse them (the crane's window content must become the new master S-M1/S-M2 instead of the old room frame, matched in scale and position).
- Skills: `.claude/skills/reel-direction/SKILL.md` (movement), `.claude/skills/reel-qa/SKILL.md` (checks).

## Changes the creator added on top of the director's list (they win)
1. Eye movements and expression changes happen slowly INSIDE shots, from in-between drawings (3x2 grids, read left to right, top row first; each cell = 1 drawing; cut cells apart at the white gutters):
   - Shot 4 (G) starts on `S-G0` (eyes down, same G framing), then her eyes lift slowly to him: `ib/ib-lift.png` (6 drawings from S-G0 to S-G1), about 0.7 to 0.9 s, eased, starting just before the first pat (3.96). Then S-G1/S-G2 for her "bai" mouth flap.
   - Shot 6 (G again, under "Kuch samajh nahi aa raha!"): her hope drains: `ib/ib-fade.png` (S-G1 to S-G3), about 0.8 s, ending on S-G3 by the hard cut at "RA-".
   - Shot 7 (H): starts on `S-H2` (the hard blink and shrug) on the cut, then her eyes open slowly, already down, shoulders sink: `ib/ib-open.png` (S-H2 to S-H1), about 1.0 to 1.2 s, then hold S-H1.
   The in-between cells are face crops: S-G0/G1/G3 crop box (0,0,840,840) of the 941x1672 plate; S-H2/S-H1 crop box (50,0,941,891). Scale each cell to its box and REGISTER it on the static background (headrail, lamp, curtain, picture frame) before pasting, so the room never jumps; paste with a feathered mask around head, hair and shoulders only. S-H2 is framed tighter than S-H1: register it to S-H1 (scale/translate the whole S-H2 image so the room matches) so the cut-in and the crossfade do not jump.
   Play the in-betweens on twos (each drawing about 2 frames, eased longer holds at the ends), short crossfades (2 to 3 frames) between drawings, never a long blend.
2. The bed pat in G is being made in parallel by another agent into `P/board/chatgpt/s1-light/pat/` (`layers/pNN.png` RGBA aligned to S-G1, `cycle.json` with contact frames, `mask.png`). Composite it so the CONTACTS land on the audio pats (timing-L2.json: 3.96, 4.56, 5.23, 5.96); the hand stops flat when his voice cuts in. If `pat/cycle.json` does not exist when you reach that step, render with the still hand, write the pat compositing as a separate script `build/s1-light/add_pat.py` that can be re-run later, and say so.
3. Lip flap: his lines on M1 (open)/M2 (closed) and C1 (open)/C2 (closed); her "be.. be.. bai.. bai.." on G1 (closed, also "b")/G2 ("ai"). Mouth state from the voice envelope of the stems in `P/audio-s1-light/stems-S1-L2/voices.wav` or the per-line layers; true closed in pauses; no flicker faster than 2 frames.
4. Every shot has a slow eased camera move (whole-frame scale/translate only; never warp part of an image). One hard cut only (on "RA-"); other joins as the director says (cuts on looks/motions, short crossfades). No shot under about 1 s.
5. Output 1080x1920, 30 fps, H.264 (crf 16), AAC 320k, length = the audio (23.15 s). Upscale the 941x1672 frames with a good filter (lanczos) once, before moves.

## Checks
Frame-by-frame contact sheet every 0.25 s; every join; flicker scan (no flash frames); registration of every in-between (background diff near 0 around the head); mouth strip for each talking cut; her hand and fingers at full size; caption-safe zone (nothing important in the bottom 20 percent).

## Deliver
`P/render/s1-light/S1L-v1.mp4`, the build script(s) in `P/build/s1-light/`, a contact sheet PNG, and a final message: shot table as built (start, end, frames used, move), checks, anything not done. Short, plain English.
