# Version C = hook + version B (2026-10-03)

Sourabh's idea: her call cut off by his shout, the spoon slips and falls in slow motion, silence, a slow rewind, a 1 s
pause, then the reel as posted (version B) from its first frame. NOTHING in S1 to S8 changes: the hook is joined in front of
`out/final-instagram-b.mp4`.

Audio APPROVED in spirit (Sourabh 2026-10-03: "works better", pauses trimmed a little; fine adjustments while the video is
made): `video-v9c/hook/audio.py` -> `hook.wav` (14.06 s), times in `timeline.json`.

## Shots (hook time, s)

| # | Time | Panel | Move | Sound |
|---|---|---|---|---|
| 1 | 0.00 to 2.90 | `s5k-call` (lip flap, mouths/s5k-call) | slow push 1.00 to 1.04 | stir clinks, "Beta! Aaj kheer banaun ya gajar ka..." |
| 2 | 2.90 to 4.40 | `s5k-hurt` (same panel, face only changed: a straight cut reads as her face dropping) | push continues 1.04 to 1.06 | his shout, off screen |
| 3 | 4.40 to 6.36 | `hk-grip` close-up: her hand still on the spoon in the pot | very slow push; steam keeps rising (our own soft overlay) | shout ends 5.16; silence |
| 4 | 6.36 to 7.30 | `hk-open` + keyed `hk-spoon-cut` sprite | SLOW MOTION: the spoon slides out of her open fingers and falls slowly, turning a little, out of frame | low swell |
| 5 | 7.30 to 8.56 | `hk-floor-empty` + the spoon sprite | the spoon drifts down in slow motion and lands at 8.56 by her feet | swell rises |
| 6 | 8.56 to 9.60 | same, then dissolve 0.3 s into `hk-floor` (drawn landed spoon, drops) | one whole-frame jolt on the clang (3 px, 0.15 s), two small sprite bounces at +0.42, +0.80 | slow-motion clang, ring |
| 7 | 9.60 to 11.06 | `hk-still` (her frozen at the stove, wide) | slow push 1.00 to 1.03 | silence, faint simmer |
| 8 | 11.06 to 13.06 | REWIND: shots 7 to 1 in reverse, fast, the spoon flying back UP into her hand, light sliding warmer to brighter; a thin rewind mark (two left triangles, our own) top left | each shot about 0.25 s, scan-line streaks, the last 0.4 s a soft white wash | rewind sound |
| 9 | 13.06 to 14.06 | the FIRST FRAME of version B (S1 calendar), still, as a lead-in | none (it must match B's frame 0 exactly so the join is invisible) | clock ticks |

Rules: no stickers, no music, no tears, no part warps (body motion only by swapping drawn panels; the spoon is its own
keyed sprite, which is allowed). Faces checked at full size.

Join: `video-v9c/join-c.sh`: render hook (HyperFrames, `video/compositions/hook-c.html`, 1080x1920, 30 fps) with hook.wav,
then concat hook + final-instagram-b.mp4 (re-encode, same settings as join-b.sh) -> `out/final-instagram-c.mp4`.
