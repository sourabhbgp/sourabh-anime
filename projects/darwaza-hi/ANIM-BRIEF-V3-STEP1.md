# Brief: the whole reel, video step 1 (slideshow on the approved v3b audio)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or frames.
Sourabh approved the complete audio `projects/darwaza-hi/audio/V3/darwaza-v3b-mix.wav` (2:05.3) with its timing
`timing-v3b.json` (cuts with audio_start, pads, holds, slow spans). Build the whole reel as step 1: every cut in
`board/konte.json` (v3) on that timing, frames from `board/frames/` (use whatever version is in the slot now; frames
may be redrawn later, so build so a re-render picks them up), camera moves per konte, joins soft (dissolves per
timing-v3b: 1.6 s into Scene 1, 1.3 s into Scene 2, hard cuts only where konte/timing say: the knock, the floor),
holds held, every non-held shot a slow continuous eased push or pull, no shake, nothing flickering. The final E3 move
is the zoom out over its own large drawing (konte says which; eased: slow, then a little faster, slowest at the end).
Reuse your own code: `anim/H/build_slideshow.py`, `anim/S1/`, `anim/S2/` builders.
Skills: `reel-direction`, `reel-qa` (run it on the render, fix what fails).
Output `projects/darwaza-hi/anim/V3/darwaza-v3-step1.mp4` (1080x1920, 30 fps, the v3b audio muxed unchanged),
`V3-TIMING.md`, the build script, `watch.html` (served on 8781 under /V3/). Report in under 8 lines. Then stop.
No em-dashes.
