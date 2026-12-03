# First half motion design pass (worker brief): Scenes 1 and 2

You are a worker agent (motion designer). Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Read memory-level rules in `projects/reel13-story-copy/
HANDOFF.md` and the builds `s1anim/build.py`, `s2anim/build.py` (their MOVE, RAIN and overlay code),
`s1anim/MOTION-PLAN.md`, `s2anim/MOTION-PLAN.md`, `s2anim/out/V1-REPORT.md`.

## Sourabh's note (2026-12-02)
"The rain and everything in Scene 2: I told you to work on the motion design, wherever possible add motion." The
approved renders are `s1anim/out/s1-step2-v4.mp4` and `s2anim/out/s2-step2-v1.mp4`. Everything moves: no still
stretch should feel like a photo. Add motion design wherever it fits, as OVERLAYS and camera only:
- Rain: visible streaks and drops running on every window glass in frame (barred windows), splashes on the sill
  where the window is close (shot 06 window profile: rain up close, drops sliding on the bars), rain beyond in depth.
- Light: soft moving light from the rainy windows (slow cloud shadow drift), the tube light's faint flicker only if
  subtle, dust motes in window light, the fan blades turning where a fan is in frame.
- Camera: every shot keeps a slow push or pull or drift (no dead holds); gentle parallax only where a real foreground
  object exists (a shoulder, a desk edge); handheld-like micro drift on the emotional closes, very small.
- Depth: soft background kids' tiny idle motion is NOT yours (drawn motion stays as approved).
Rules: never change or redraw the approved drawn motion, faces, mouths or timing; no part warps (never rotate or
skew part of a still); no cloth or hair flutter indoors; overlays only inside the glass, light and air; keep it
quiet
and real, never busy. Apply the same treatment to Scene 3 later (the Scene 3 lead builds it), so write your overlay
code as reusable functions in `projects/reel13-story-copy/motionfx.py` and note how to call it.

## Output
Render `s1anim/out/s1-step2-v5.mp4` and `s2anim/out/s2-step2-v2.mp4` (same audio as now; the sound agent is
rebuilding the first-half music separately), a short `projects/reel13-story-copy/HALF1-MOTION-NOTES.md` (what was
added per shot, before/after stills in `qa/half1-motion/`), and check every shot frame by frame for flicker, seams
or anything that looks pasted. Reply with one line: the two render paths.
