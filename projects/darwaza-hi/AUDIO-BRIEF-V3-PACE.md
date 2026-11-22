# Brief: audio director, fix the pace of the Hook and every transition (Darwaza v3)

Worker agent: never call the advisor. Do not commit. Skills: `sound-mix`, `reel-sound`, `sound-ambience`,
`reel-direction` (joins, held frames), `reel-script` (Hook section). Memory in
`~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`: `soft-transitions-slow-zoom.md`,
`emotion-held-frames.md`, `emotional-scene-pace-face.md`, `smooth-music.md`.

## Sourabh (2026-11-22, after listening to `audio/V3/listen.html`)
"The hook and the transition, everything is too fast for the audio. As soon as the hook happened it was very fast.
In just 1 second she falls, and the next second she has moved to the previous version (the past)."

## Your job
1. Listen-check by measurement the whole v3 mix (`projects/darwaza-hi/audio/V3/`: mix_v3.py, timing.json, stems,
   takes) and write a short table of every join: Hook to S1 (present to past), S1 to S2, S2 to S3a, S3a to S3b,
   S3b to the floor, the floor to the call, the call to the days, the days to the sweater: how long the old scene's
   last sound rings, how long any silence or hold is, how the next scene enters. Mark every one that feels rushed.
2. Fix the Hook's end and the jump to the past FIRST. Keep the first 2.7 s punch exactly (bell 0.00, "Sourabh?",
   the run, the box thump breaking "aay...", the 0.3 s air, the knock at 2.72). AFTER the knock, give the fall room:
   glasses, body, a held stunned stillness with the world muffled and her ears ringing, the second bell far away,
   a slow breath; she lies there long enough for a stranger to feel it (about 3 to 4 s of hold, your call). Then a
   SLOW way into the past: her young voice must not arrive on top of the fall; a gentle sound bridge (the muffled room
   melting into the golden house of Scene 1, birds and lane fading up) over a longer dissolve (about 1.5 to 2 s).
3. Fix every other rushed join the same way (a breath of room or a ring-out before the next scene; the music never
   cut, it crossfades). Do not stretch inside lines; do not slow any voice.
4. Total length: may grow by a few seconds; 2:06 is the wall (it is 2:00.3 now). If you must take time back, take it
   from inside a scene's dead air, never from a join or the fall's hold.
5. Output: keep v3 as is; write `mix_v3b.py`, `darwaza-v3b-mix.wav` + mp3, `timing-v3b.json`, a `PACE-NOTES.md`
   (the join table before and after), and update `listen.html` to play v3b with the scene markers (v3 kept as a
   second player). Run the same gates. Report in under 10 lines with the page path and the new length. Then stop.
No em-dashes, no Devanagari.
