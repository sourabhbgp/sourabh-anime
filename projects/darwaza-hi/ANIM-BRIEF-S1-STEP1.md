# Brief: Scene 1, video step 1 (slideshow on the audio)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or any frame.

Sourabh approved the Scene 1 board (frames S1-01 to S1-08b in `projects/darwaza-hi/board/frames/`). Audio:
`projects/darwaza-hi/audio/S1/S1-mix.wav` (music A; Sourabh may pick B, `S1-mix-B.wav`, same timing: build so the
audio file is one argument), `timing.json` (every line and sound beat; the file runs on the reel clock from the Hook
start, Scene 1 from 5.5 s). Step 1 = the approved frames with camera moves, joins and timing on the audio. NO lip
sync, NO in-betweens, NO motion design yet.

Reuse your own Hook step 1 (`projects/darwaza-hi/anim/H/build_slideshow.py`, `H-TIMING.md`) and its rules: every
join soft (0.4 s dissolve), pose swaps a 10 to 14 frame dissolve, every shot a slow continuous eased push (konte's
camera per cut; S1-07 is the scene's one move: a slow pull back as the taxi leaves), sub-pixel smooth, no shake,
nothing under about 1.5 s (Sourabh hates fast flicker), picture follows the lines and beats in timing.json.

Read: `board/konte.json` (S1 cuts), `board/S1-PLAN.md`, `board/DETAILS.md`. Skills: `reel-direction`, `reel-qa`.

Output in `projects/darwaza-hi/anim/S1/`: `S1-slideshow-v1.mp4` (Scene 1 alone, its audio cut from 5.5 s) AND
`HS1-joined-v1.mp4` (the approved Hook step 2 video `anim/H/H-step2-v1.mp4` followed by Scene 1, one continuous
file, so he sees the join), `S1-TIMING.md`, the build script, and `watch.html` served on the same port (8781). Run
`reel-qa` on both and fix what fails. Report in under 8 lines with the URL. Then stop. No em-dashes.
