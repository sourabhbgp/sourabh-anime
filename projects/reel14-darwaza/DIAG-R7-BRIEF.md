# Diagnose r7: freeze, blinking, misalignment (find only, change nothing)

You are a worker agent. Never call the advisor. Do not edit any build, mix, frame or src file. Write only into
`video/r7/diag/` (create it) and the report below.

Project: `/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/`. The cut: `video/r7/hook-s4-r7.mp4`
(1080x1920, 30 fps, 1912 frames, 63.73 s). How it is built: `video/r7/build_r7.py`, camera log
`video/r7/hook-s4-r7-cam.json`, the builder's own notes `video/r7/CHECK.md` (read it first: it lists every cut,
dissolve and in-between by frame number). Script: `script-roman.txt`.

Sourabh watched r7 and said (his words, translated):
1. **Freeze:** "when he is pulling the trolley to the car while leaving, it freezes for 1 or 2 seconds" (scene 3,
   the cab / trolley shots, roughly 0:18 to 0:46 in the reel).
2. **Blinking:** "sometimes it feels like the screen is blinking."
3. **Alignment:** "make sure everything is aligned together; everything properly placed in its place."

## What to do

1. **Freeze.** Find every run of 6+ identical or near-identical frames (frame diff, e.g. mean abs diff < 0.3 on
   0-255) across the whole reel, and every shot where the camera push stops or a drawing is held while the action
   should move. For the trolley/cab part, say exactly which frames hold, which drawing, and why (held key, missing
   in-betweens, push capped at 1.04 so it stops, a pause in the timeline). Note which holds are intended (her face
   holds under the score) and which are the bug.
2. **Blinking.** Find every frame where whole-frame brightness or colour jumps for 1 to 4 frames and comes back
   (per-frame mean luma and chroma curve, flag spikes and dips), every fade over an empty plate, every dissolve that
   dips or flashes, any single wrong frame, any frame where the light or colour of the same set changes between
   two drawings shown back to back (one drawing warmer/brighter than the next = a blink). Also hard cuts between two
   drawings of the same set with different exposure. Plot the luma curve to `video/r7/diag/luma.png`.
3. **Alignment.** Inside every shot and across every cut between drawings of the same set: does the set, the door,
   the bell switch, the floor line, a character's head/body jump position or size between consecutive drawings
   (in-betweens, key swaps, features-only swaps)? Measure it (ECC or phase correlation on the background, in px),
   flag anything over ~2 px inside a shot. Also check across cuts that recurring objects (door, bell switch, rack,
   shoes, the cab) sit in the same place as the earlier shot of the same set from the same angle.
4. For each finding, save a small evidence image to `video/r7/diag/` (before/after frames side by side, or a strip)
   and look at it yourself to confirm it is real at phone size.

## Report

Write `video/r7/diag/REPORT.md`: one table, worst first: reel time (s), frame numbers, what the viewer sees, cause
(file/line in build_r7.py or the src drawing), the exact fix, and whether it needs new art or only a build change.
Keep it short. End with a one-line count: freezes / blinks / alignment jumps found. Then reply with only the path.
