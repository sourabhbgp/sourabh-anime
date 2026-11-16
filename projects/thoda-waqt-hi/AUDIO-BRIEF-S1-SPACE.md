# Brief: Scene 1 audio, voice DIRECTION and distance (Sourabh 2026-11-17)

Worker. Never call the advisor. Do not commit. Load `sound-mix`, `reel-sound`. Base: the approved Scene 1 mix
(`audio/S1/mix_s1.py`, `trim_end_s1.py`, `FINAL.md`, stems, `timing.json`). Change ONLY where each voice sits in
space; levels of rain/music, timing and takes stay.

## His note
"When the scene starts it sounds like the girl is speaking from the back. Her voice should come from the girl: she is
far away, we hear her, but from her direction. The direction of sound is important."

## Do
- For every line, read which shot is on screen at that moment (`anim/S1/S1-TIMING-vA.md`, `anim/S1/motion/REPORT-v7.md`
  and the frames in `board/frames/`) and where the speaker is in the picture (or off screen, and on which side).
- Place the voice to match: stereo pan to her screen position (she is screen RIGHT in the lane-side shots), distance
  by size on screen (the opening wide = far: lower level, less low end, a touch more rain-masked and a short outdoor
  reflection; over her shoulder = close, slightly behind/right), and keep it consistent when the shot changes
  mid-line (move smoothly, no jumps). His line: where he is on screen. Off-screen lines from her side when the camera
  is on him.
- Keep it natural and subtle for a phone (mono-safe: check the mono fold-down keeps every line clear); headphones
  should clearly show the direction.
- Output `audio/S1/S1-FINAL-space.wav` (+ a no-music stem as before), a short note in FINAL.md, and re-mux the newest
  Scene 1 video with it: `anim/S1/S1-motion-v8.mp4` if it exists when you finish, else v7, as `...-space.mp4`, added
  on top of `anim/S1/watch.html`. Gates as before. Report in 3 lines, stop.
