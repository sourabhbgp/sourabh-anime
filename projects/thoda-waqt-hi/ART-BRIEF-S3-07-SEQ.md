# Art brief: S3-07 handover as ONE SEQUENCE (worker "seq07", Opus, fresh session). Never call the advisor. Do not commit.

Load `reel-art`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Read memories via LEARNINGS.md: sequence-sheet-first, switch-approach-key-frame, inbetween-method, glass-grip.
Sourabh: 07c v9 is physically right, but A's hand is still frozen in the "giving" pose after the glass is taken. Make
the whole handover as ONE sequence from the approved key frame, so the in-betweens and the end pose come out together.

## Inputs (ONLY these): approved `board/frames/S3-07b.png` (key frame: A holds the glass out, his eyes up to A) and
`board/ref/lead-grip-S3-08a.png` (his two-hand grip). Never any 07c version or older 07 frames.
## The sequence (same locked camera, faces unchanged, only arms/hands/glass move), 6 panels in one image:
1. = 07b: A holds the glass out at chest height; his hands on his thighs, eyes on A.
2. his eyes drop to the glass; both his hands start rising from his thighs.
3. both his hands reach the glass and close round it (backs of hands to camera, like the grip ref) while A still holds it.
4. A's fingers open and slide off the glass; he holds it in both hands.
5. A's hand drawing back toward his own knee; the glass settles low in front of his chest.
6. END pose: A's hand resting back on his knee (relaxed), A still looking at him warmly; he holds the chai in both hands,
   eyes down on it.
## Method
1. Ask Codex for the 6-panel sequence image (3x2) from the key frame crop around both men's torsos/arms (upscaled),
   the grip ref attached, the action written in words per panel. Check the cells for physics (hands, which hand, finger
   counts, the glass in exactly one place, no third hand).
2. Then each needed panel at FULL quality as an edit of 07b (crop, upscaled), pasting back ONLY arms/hands/glass
   through soft masks; faces, hair, background = 07b pixels (assert diff outside masks = 0; his eyes may move down).
   Frames: `S3-07c1` (panel 2-3), `S3-07c2` (panel 4), `S3-07c3` (panel 5), and the final `S3-07c` (panel 6, new
   version). Add the new slots after 07b in the S3-07 cut of `board/konte-S3-full.json` and `board/konte.json`.
3. Check every frame at full size and 4x on hands. One retry per frame; a second fail = stop and report.
Write a timing note `anim/S3/HANDOVER-07.md` (which frame at which time, about 27.3 to 28.6, on twos; the finger sound
27.6 on the first touch) for the builder. Write all into Studio slots (tmp + rename, .json notes). Report in 3 lines, stop.
