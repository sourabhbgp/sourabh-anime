# Brief: Scene 2's complete audio (Darwaza, two calls, two bells, about 27 s)

You are a worker agent. Never call the advisor; if stuck, write what blocks you and stop. Do not commit.

## Goal
The COMPLETE audio of Scene 1, one file on a local listening page, for Sourabh to approve (complete audio only).
The picture will follow its timing.

## Read first
- `projects/darwaza-hi/script-roman.txt` (APPROVED; section S2, all its lines) and `board/S2-PLAN.md`, `board/konte.json`
  (S2 cuts, planned seconds and sound notes).
- Scene 1's audio and how it was made: `projects/darwaza-hi/audio/S2/` (timing.json, mix_s1.py, CREDITS.md, the
  `S1-tail.wav` hand-off). Scene 2 starts on Scene 1's door shut; reuse the same room sound family and her theme.
- Skills: `reel` (section 4 Voice: eleven_dialogue.py, split_take.py), `reel-sound`, `sound-ambience`, `sound-mix`.
  `brand/voice/cast.json`, `brand/voice/README.md`. Memory rules: voices sound their age, emotion in every line.

## Voices (ElevenLabs, voices ONLY)
- MUMMY = Kahani (rung one about 48, glowing; rung two a few years on and ill: a slightly heavy, tired voice that
  she makes sweet for him). BETA = Chinku on the PHONE (filtered as a phone call: rung one excited and laughing, rung
  two rushed, in an office). COURIER: none (hands only, no line in S2).
- ONE Text to Dialogue take for the whole scene (natural hand-offs), 2 to 3 takes, keep the best per line; fix single
  lines inside the scene, never alone. Moods and pace as written in the script. "Bilkul theek hoon, beta. Abhi so ke uthi thi."
  is a sweet lie: bright on top, tired underneath.

## Sound (free sources only, generic User-Agent, CREDITS.md)
- The hall by day: a fan, a far lane, a pressure cooker somewhere; rung two quieter and emptier. Never a looped hum.
- Foley only where the picture does it: the plate drawn back, the doorbell (the same bell as the Hook, rung twice in
  this scene), the door opening, the box handed over, the thermometer put down face down (tiny), the call cutting off
  (a phone beep), the box set on the stack.
- Music: her theme from Scene 1 (the same track as Scene 1's mix; if Sourabh picks the other candidate it is swapped
  later, so build with the music as a separate stem), losing a note each rung, almost gone by the unopened box.
- Real pauses as written (HOLD lines): before her lie (the thermometer), the phone still at her ear, the unopened box.

## Output
`projects/darwaza-hi/audio/S2/`: takes, `timing.json` (every line and sound beat), layers, `CREDITS.md`, mix script,
`S2-mix.wav` + mp3, and `listen.html` that plays Scene 1 THEN Scene 2 joined (so he hears the join), with the lines in
Latin letters. Gates: edges quiet, no dropouts, loudness to the sound-mix target, phone and mono check, voices never
buried. Report in under 10 lines with the file path. Then stop. No em-dashes, no Devanagari.
