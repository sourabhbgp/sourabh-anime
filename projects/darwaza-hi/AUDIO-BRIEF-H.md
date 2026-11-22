# Brief: the Hook's complete audio (Darwaza, 0:00 to about 0:05.5)

You are a worker agent. Never call the advisor; if stuck, write what blocks you in your report and stop.
Branch `reel/11-darwaza` (checked out). Do not commit; the orchestrator commits.

## Goal
The COMPLETE audio of the Hook, ready for Sourabh to approve as one file on a local listening page (he approves
complete audio only, never samples). The picture will follow this audio's timing.

## Read first
- `projects/darwaza-hi/script-roman.txt` (APPROVED; section H, and the first line of S1, which starts under H-04).
- `projects/darwaza-hi/board/konte.json` (cuts H-01 to H-04, planned seconds, sound notes) and `board/H-PLAN.md`.
- Skills, load before the matching work: `reel` (section 4 Voice: eleven_dialogue.py, split_take.py, timing.json),
  `reel-sound`, `sound-ambience`, `sound-sfx-comedy` (timing of the hits; this is a SAD reel: no comic sizing),
  `sound-mix`. `brand/voice/README.md`, `brand/voice/cast.json`. Model of a finished job:
  `projects/thoda-waqt-hi/AUDIO-BRIEF-S1.md` and `projects/thoda-waqt-hi/audio/S1/`.

## Voice (ElevenLabs, voices ONLY: never sound effects or music from ElevenLabs)
- Old Mummy (about 60) = cast key `MUMMY` (Kahani), the same voice young Mummy uses later in the reel: age it by
  delivery only (a little breathier, warm), never another voice.
- Her one line: `[MUMMY, excited, fast] Sourabh? Aayi beta, aayi!` The name is a hopeful question that turns to joy;
  "Aayi beta, aayi!" already moving, breath in it (she is getting up and running). Not shouted, not whispered.
- 3 to 4 takes inside a short context (record the line with a throwaway line after it as a guard, cut at the pause);
  keep one that Whisper hears right and that sounds like a real mother hearing the bell she has waited years for.

## Sound (free sources only: Freesound CC0/CC BY, Wikimedia Commons, Sonniss GDC; generic User-Agent, no personal
email; licences in `CREDITS.md` next to the files)
- 0.0 s: a real Indian home doorbell (a two-note electronic chime or a ring), clean and close-ish: frame 0.
- Room: an evening home, quiet, varied, never a looped hum (memory: no hum beds); a fan, a far lane. No music at all.
- Chair pushed back as she gets up; 2 or 3 quick bare-foot slaps on tiles at most; the saree hem catching and pulling
  taut on the chair leg (cloth snag); the fall: her glasses clatter and skid on the tiles (the clear hero sound), a
  soft body thud under it. Real and small, never comic, never a horror sting.
- After the thud: the world goes muffled (low-pass, the room far away, her ears ringing a little), and the second
  doorbell rings far and muffled. Hold the muffled room into the end so S1's first line can enter over it.
- Timing: follow konte (about 2.2 s to the run, impact about 3.5 s, end about 5.5 s); the voice decides the exact
  times. Write them into `timing.json` (line start/end, chair, run, snag, impact, bell 2).

## Output
- `projects/darwaza-hi/audio/H/`: takes, `timing.json`, sound layers, `CREDITS.md`, the mix script, `H-mix.wav` and an
  mp3 for the page.
- A listening page `projects/darwaza-hi/audio/H/listen.html` (player, the line in Latin letters, the timing markers).
  Give the file path.
- Gates before you report: edges quiet (no clicks), no dropouts (`scripts/dropout_scan.py`), loudness to the
  sound-mix target, phone and mono check, the voice never buried.
- Report (short): total length, timings, takes tried and the one kept, credits, anything unsure. Then stop.
No em-dashes, no Devanagari in any file you write.
