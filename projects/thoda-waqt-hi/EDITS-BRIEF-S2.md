# Brief: Scene 2 music in Instagram Edits (Mac), the same song as Scene 1, a different part

Worker. Never call the advisor; if stuck, report and stop. Do not commit. You have the Edits MCP (`metapilot-native`).
Read `EDITS-BRIEF-S1.md` (the same HARD LIMITS apply: never share/post/publish/schedule, never touch settings, never
change or delete other projects, never show the token) and `audio/S1/EDITS-TEST-REPORT.md` (how it was done, the
sandbox path, and that Edits has no volume keyframes: two copies of the song cross-fade instead).

## Sourabh's decision (2026-11-17)
The music is "Snehithane x Chupke Se Violin (Instrumental)" by Adharsh Arjun (1:04, licensed, Instagram only): the
SAME track as the Scene 1 Edits test, but Scene 2 uses a DIFFERENT PART of it (different notes). Scene 1 used source
15.2 to 52.5 s. Scene 2 takes a part outside that (the opening 0 to 15.2 s, or the end 52.5 to 64 s, or a quiet
passage you find): listen-check by its waveform/loudness that it is soft, then pick and say why.

## Build: new project "Thoda Waqt S2 music"
- Video: `anim/S2/S1S2-join.mp4` is the join check; build instead from Scene 1's last 5 s + Scene 2:
  make one file with ffmpeg = `anim/S1/S1-motion-v7.mp4` (or v6 if v7 is not there) from 29.67 to 34.67, then
  `anim/S2/S2-slideshow-v3.mp4` (newest Scene 2 slideshow), with the audio = Scene 1's final audio over its part and
  `audio/S2/S2-FINAL-R2-nomusic.wav` over Scene 2 (Scene 1's music fades out 1 s after the cut, then no music).
  Copy it into the Edits sandbox.
- Music: none in the first morning seconds; the song's chosen part enters very softly on his head lift (Scene 2 time
  8.36 = 5 s + 8.36 in this file), stays low under her and the silence, rises a little on head_to_shoulder (24.46 +
  5), still playing at the end. Use the two-copy crossfade for the rise. Keep his catches clear (low volume there).
- Report in 3 lines: the part used (source in/out), the volumes, the project name; leave it open at 0 for him to press
  play. Then stop.
