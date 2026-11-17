# Brief: Scene 6+7 audio, the director's ending option A (worker "aud7", Opus). Never call the advisor. Do not commit.
Sourabh (21:2x) chose the director's option A: `anim/S6-S7/DIRECTOR-ENDING.md` (read all; section 4 "Audio" is your
spec). Mix: `audio/S6-S7/mix_s67.py` (+ `timing.json`, `CHAL-FINAL.json`, `stems/`, `takes/`, `check_s67.py`,
`SOUND.md`); current approved mix `S6S7-FINAL-music.wav` (keep it; write the new one as `S6S7-v3-endingA.wav` + mp3).
Do exactly:
- his laugh `hislaugh2-1`: take 0.00-0.95 only (cut in the gap at 0.9), 0.15 s fade, -4.5 dB (was -3), placed as now.
- her laugh `herlaugh3-4`: take 0.00-1.10 only (cut in the dip 1.0-1.1), 0.2 s fade, -5.5 dB (was -4), placed as now.
- music: the rise starts at 13.8 (was 14.4), same shape 0.6 s earlier (points in section 4); cadence 19.19 and end
  20.99 unchanged, no new music edit.
- kitchen sizzle low to 17.2, thinned 17.2-18.4; rain/eave up through the same dissolve; no hum loop; no footsteps.
- everything before 12.2 byte-identical in sound to the approved mix (prove it with a null test).
- write the new timing (laugh ends 13.18 / 13.70, music points) into `timing-v3.json` beside timing.json (do not
  overwrite timing.json) and recompute the laugh level per frame for the mouths.
Checks (sound-mix skill): loudness/true peak like the approved one (~-15.7 LUFS, TP <= -1.5), no click at the trims,
phone/mono. Make a listening page like `audio/S6-S7/listen.html` with ONE box: the new full S6+S7 audio (and the old one
under it for comparison), served on http://127.0.0.1:8772/S6-S7/ (server already running). Report in 2 lines.
