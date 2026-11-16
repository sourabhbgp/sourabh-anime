# Brief: Scene 1 version B preview (the director's 6-shot cut), ROUGH

Worker agent: never call the advisor. Do not commit. Do not edit konte.json, any frame, or the audio.

Build a ROUGH preview of the director's plan `anim/S1/RECUT-PLAN.md` (6 shots; section 1 table and section 2 for
shot 6) so Sourabh can SEE version B next to version A. Reuse `anim/S1/build_slideshow_v2.py` as the base (copy to
`build_slideshow_vB.py`). Output `anim/S1/S1-slideshow-vB.mp4` + `S1-TIMING-vB.md`; add it to `watch.html` as a second
video under version A, labelled "Version B (director's 6 shots), ROUGH: shot 6 uses placeholder crops of the
sequence sheet". Server on 8771 is running; another agent is editing the vA build at the same time: touch only vB
files and only add to watch.html (re-read it right before writing).

Frames: approved ones in `board/frames/`; new and not yet approved in `s1-recut/frames/` (S1-03a, S1-03hc, and the
sequence sheet S1-09seq.png with panels a to f in a 3x2 grid). Shot 2 = S1-03a dissolving to S1-03c on "mujhe"
(4.3 to 4.8) then S1-03d as in v2 for the line's end. Shot 3 = S1-03ha to hb (the lift) then hc (her shrug) as the
plan times. Shot 6 placeholder: crop a 9:16 window around him from each sheet panel (same window position in every
panel so the camera does not jump), upscale with LANCZOS to 1080x1920, play a to f with short dissolves at the plan's
times (22.0 to 25.6), then dissolve into the approved S1-08a (scaled so he matches) and continue the plan's slow push
to the end (use S1-08b/S1-08c for the last close part as in v2 if S1-09g/h do not exist). The tear and rain are later
layers. Every join a dissolve, every shot one slow eased push.

Report in 4 lines (and how rough shot 6 looks). Then stop.
