# Brief: trim the head of scene 4 by under 1 s (builder). 2026-12-21
Worker agent: never call the advisor, start no agents, generate no new images or voice. Free RAM is short: one render at a time.
Film: `video/join/hook-to-s5-r2.mp4` (96.867 s, 30 fps), joined by `video/join/join.sh` from `video/s4r3/S4-r3.mp4` and `sound/s4/s4-r3.wav`. Read `video/s4r3/REPORT.md`, `sound/s4/build_s4_r3.py`, `sound/s4/cues-s4-r3.json`.
Scene 4 opens on the boy standing by the sofa (film 62.47 to about 67.4). "Mummy..." is at scene 0.35 to 1.05, "thodi der aapke paas baith jaaun?" at 1.90 to 3.84. It drags. Take out dead air only: the lead-in (leave about 0.15 s) and the gap after "Mummy..." (0.85 s, leave about 0.35 to 0.4 s so it is still a hesitation). About 0.6 to 0.7 s in all, whole frames.
- No word shortened, no take changed. Mouths stay on the words. The slow push stays even, with no jump in size at the splice (re-render the shot from its own build script if the push would jump). Room sound continuous, needles never cut in the middle.
- Everything after the shot is unchanged and only starts earlier: same pictures, same sound, piano included, and scene 5 follows with the piano unbroken.
- Never overwrite: new names `video/s4r4/S4-r4.mp4`, `sound/s4/s4-r4.wav`, `video/join/hook-to-s5-r3.mp4` (copy join.sh to `join-r3.sh` with the new frame count and offsets).
- Check: before the splice identical to r2, after it identical to r2 moved by the cut (compare frames, and the audio by cross-correlation); no click or level jump at the splice and at 4>5; A/V length equal; same loudness as r2 (about -15.7 LUFS). Look at a small strip of the shot, each image 800 px or less.
Write `video/s4r4/REPORT.md` LAST (max 20 lines: exact cut points, new length, check numbers, anything weak).
