# Brief: Scene 2, video step 1 (slideshow on the audio)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or any frame.

Sourabh approved the Scene 2 board (frames S2-01a to S2-09b in `projects/darwaza-hi/board/frames/`). Audio:
`projects/darwaza-hi/audio/S2/S2-mix.wav` (APPROVED), `timing.json` (reel clock; Scene 2 starts about 40.8 s, see
the file). Scene 1's music is A (Midvinter), approved. Step 1 = the approved frames with camera moves, joins and timing on the audio. NO lip
sync, NO in-betweens, NO motion design yet.

Reuse your own Hook step 1 (`projects/darwaza-hi/anim/H/build_slideshow.py`, `H-TIMING.md`) and its rules: every
join soft (0.4 s dissolve), pose swaps a 10 to 14 frame dissolve, every shot a slow continuous eased push (konte's
camera per cut; S2-08 is the scene's one move: a slow push on her face as the call cuts), sub-pixel smooth, no shake,
nothing under about 1.5 s (Sourabh hates fast flicker), picture follows the lines and beats in timing.json.

Read: `board/konte.json` (S2 cuts), `board/S2-PLAN.md`, `board/DETAILS.md`. Skills: `reel-direction`, `reel-qa`.

Output in `projects/darwaza-hi/anim/S2/`: `S2-slideshow-v1.mp4` (Scene 2 alone) AND `HS12-joined-v1.mp4` (Hook step 2 + Scene 1
slideshow + Scene 2, one continuous file on the reel clock), `S2-TIMING.md`, the build script, and `watch.html` served on the same port (8781). Run
`reel-qa` on both and fix what fails. Report in under 8 lines with the URL. Then stop. No em-dashes.
