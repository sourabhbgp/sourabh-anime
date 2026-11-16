# Anim brief: Scene 3 step 2 (lip sync + motion design), Sourabh approved v3 (2026-11-17)

Base: `anim/S3/S3-slideshow-v3.mp4` (step 1 LOCKED: cut, timing, audio, Simple Duet music). NO video model in this scene
(Sourabh: no complex visuals). No drawn in-betweens unless a move truly needs one (memory inbetween-method). No wind.
Two workers, patches merged by the S3 builder (like Scene 1/2: `anim/S1/lipsync/`, `anim/S2/step2/`, `anim/blinks/S2/`).

## Worker FACES (art): `anim/S3/faces/`
1. Lip flap on his line "Haan maa, rakh do" (S3-01b, the close profile at the window): Codex-drawn mouths off his face
   crop (closed / slight / open / o), `scripts/lipflap.py` on the line's timing in `audio/S3/timing.json`, method of
   `anim/S1/lipsync/`. Small mouth (quiet, flat). Friend A's line is spoken with his face hidden: no lip sync.
2. Blinks ONLY where a same-face picture change happens (cut inside a blink): S3-03, S3-07a>b>c, S3-08a>b (the smile),
   S3-10 (as `anim/S3/REPORT-v1.md` / `REPORT-v2.md` list), plus at most ONE slow blink (S3-03c while she talks, if it
   helps). No idle blinks (memory cut-inside-blink). Lids-only Codex edits, his gold eye = his right eye = picture left.
3. One slow tear on the crying night (S3-10/S3-11, where his face shows), slow and small like Scene 1's tear method
   (`anim/S1/cryface/`).
Check every drawing at full size; strips of every change. Deliver a patch module + README.

## Worker LAYERS (the S3 builder): code layers in the build
- Afternoon (S3-01, 01b, 02): soft sun patches shimmering faintly through leaves on the floor/wall; steam from the plate.
- Night (S3-03, 03c, 05): the phone's cool glow flickering very slightly on his face; S3-04 the screen layer (our
  design: the waveform/progress moving while her voice plays, freezing at the stop, the thumb tap); S3-05 the screen
  glow dying at the phone's edges on the tiles (17.6 as planned).
- Tea stall (S3-06 to S3-08, S3-12): steam from the kettle and the glasses; leaf shadows drifting slowly on the ground;
  S3-12 the bare bulb's warm glow breathing very gently.
- Crying night (S3-09 to S3-11): rain running down the window glass, soft moving rain shadows on him and the wall;
  nothing on his body.
- Merge the FACES patch when it lands; render S3 v4 (+30 fps), check every layer at full size (no shimmer on faces, no
  edges), top of `anim/S3/watch.html`. Report in 3 lines.
