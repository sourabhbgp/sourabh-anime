# Reel 14 Darwaza: r5 = r4b with a calm camera and fewer end frames, then STOP

Never call the advisor. Time box: 60 minutes. Start from `video/r4/build_r4.py`, `video/r4/CHECK.md` and the r4 sound
scripts; new names only (`video/r5/build_r5.py` > `video/r5/hook-s2-s3-r5.mp4`). No drawing, no new art.

## Sourabh on r4b (2026-12-05)
"The transitions between frames are too wide; camera movement should be slow. Sometimes it moves very fast, sometimes
very slow, like instant zoom, instant zoom. We don't need that many frames." Approved fix:

1. ONE camera rule for every shot of the whole cut (hook included unless a hook move was approved as part of its
   action; if so, keep it and say which): a slow push 1.00 > 1.03-1.04 over the whole shot, constant speed (linear, or
   a very gentle ease only at the very start/end), no speed changes, no creeps that stop. Report the push per shot.
2. NO camera travel between framings: delete every zoom-through (wide > close-up crop and the pull-out back). Changes
   between shots are only soft dissolves of one fixed length, 0.7 s (hard cuts only where r4 had hard cuts on a sound:
   the thud, the slam, the cab honk; list them).
3. Fewer frames at the end:
   - Slam beat: `S3-03a` (arms open on the empty step) > SLAM > 0.7 s dissolve straight to `S3-03c-cu`, hold 2.2 s with
     the slow push > 0.7 s dissolve to `S3-03b` (tease, lip flap). Drop the medium `S3-03c` and the pull-out.
   - Switch beat: "ungli nahi hataunga!" on `S3-05a` > 0.7 s dissolve to `S3-05b-cu` (smile) > features dissolve (0.7 s)
     to `S3-05c-cu`, hold to the planned end with the slow push > dissolve to black. Drop the medium `S3-05b` and both
     catch frames.
   Keep the reel clock of r4 where possible (lines and score unchanged); if dropping a frame changes a hold, keep the
   time on the remaining face, not shorter.
4. Score/mix: unchanged from r4 unless the clock moves; then retime with the score build and keep the same mix rules.

## Check before you stop (`video/r5/CHECK.md`)
Measure the camera scale per frame from the build and plot/print speed per shot: every shot within the 1.00-1.04 range,
no frame-to-frame jump; every transition frame-stepped (no ghost, no pop); safe zone; loudness -14 LUFS, TP <= -1;
length. Fix once if needed. Reply: path, length, list of transitions (type + length), 4 lines of checks. STOP.
