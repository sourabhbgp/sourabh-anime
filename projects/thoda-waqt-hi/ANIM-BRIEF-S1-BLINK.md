# Anim brief: Scene 1, hide the 6.35 s angle change inside a blink (v6)

Worker. Never call the advisor. Do not commit. Load `reel-art`, `reel-expression`, `reel-qa`. Owner of Scene 1's build
now: start from `anim/S1/motion/build_motion_v5.py` (v5 = the FINAL, Sourabh approved) and its REPORT-v4/v5.md.

## Sourabh's idea (2026-11-16)

At about 6.35 s shot 3 (S1-02a, his face frontal, after "Bhool jao mujhe") changes to shot 4 (S1-03c, three-quarter,
his line starts 6.71). The 2-frame dissolve still shows a faint second jaw. Change the picture INSIDE A BLINK: his eyes
close on S1-02a, the frame changes while they are shut, and they open on S1-03c. The cut disappears in the blink.

## How

- Draw with Codex image (`scripts/codex_image.py`, fresh chat per plate), each an EDIT that changes ONLY the eyelids
  (head, hair, drips, mouth, everything else locked): S1-02a half-closed and closed; S1-03c closed and half-closed.
  Natural closed lids (lash line, a soft lid crease), the wet lashes, no tear added, same eye colours (gold on picture
  left). Check each at full size against its plate.
- Timing (24 fps): a real blink is about 4 to 6 frames: 02a open, 02a half (1 frame), 02a closed (1 frame), HARD
  change to 03c closed (1 to 2 frames), 03c half (1 frame), 03c open. Keep the existing eye registration between the
  plates so the eyes sit in the same place across the change, and the camera pushes running through. Place the
  blink so his eyes are open again before 6.71 (his first word). No dissolve at this join any more.
- Everything else stays v5 exactly.

## Output

`anim/S1/S1-motion-v6.mp4` (+ 30 fps), top of `anim/S1/watch.html` as "Scene 1 FINAL (v6): the angle change inside a
blink", REPORT-v6.md short. Check every frame from 5.9 to 7.0 at full size (no double face, lids clean, eyes land in
place); report to the orchestrator in 2 lines.
