# Brief: Scene 1 complete audio (Thoda Waqt)

You are a worker agent. Never call the advisor; if stuck, write what blocks you in your report and stop.
Branch `reel/10-thoda-waqt` (already checked out). Do not commit; the orchestrator commits.

## Goal

The COMPLETE audio of Scene 1 (rain breakup, 0:00 to about 0:43, 9:16 short film), ready for Sourabh to approve as
one file on a local listening page. He approves complete audio only, never samples. The audio sets the picture timing
later, so it must carry the real pauses and holds.

## Read first

- `projects/thoda-waqt-hi/script.md`, Scene 1 (Hindi and English versions): the three lines, the pauses, the beats.
- `projects/thoda-waqt-hi/LEARNINGS.md` ("What is left for Scene 1").
- `projects/thoda-waqt-hi/board/konte.json` and `board/S1-PLAN.md`: cut order and planned seconds (picture follows the
  audio, but use them to know where the knees, the splash and the drop fall).
- `projects/thoda-waqt-hi/board/FACES-S1.md`: he holds it in; no tear until his knees; first tear = one drop on his hand.
- Skills, load before the matching work: `reel` (section 4 Voice: eleven_dialogue.py, split_take.py, timing.json),
  `reel-sound`, `sound-ambience`, `sound-mix`. `brand/voice/README.md` and `brand/voice/cast.json`.

## Voices (ElevenLabs, voices ONLY: never sound effects or music from ElevenLabs)

- **Him (the lead) = Chinku, cast key `BETA`.** Sourabh's decision 2026-11-16. Do not recast or redesign him.
  His line: quiet, broken, the lips part before the words come, a real pause inside the line ("...").
- **Her = a new cast key `GIRL`** (add to cast.json with a `why`). Young adult woman (about 22 to 25), cold, flat,
  no warmth; the second line irritated ("Kaha tha to? ...ab mann badal gaya."). She must sound clearly different from
  Mummy and Neha in cast.json, and adult (check pitch against `character-voices` rules in the README). Pick from the
  ElevenLabs library; keep the candidates you tried in your report (name, why rejected).
- Every line gets a valid v3 mood tag and pace (memory: emotion in script). No whisper for emotional face-to-face
  lines. Plain spoken Hindi. No em-dashes anywhere.
- One file per line (easy to swap later).

## Sound (free sources only: Freesound CC0/CC BY, Wikimedia Commons, Sonniss GDC; generic User-Agent, no personal
email; licences listed in a `CREDITS.md` next to the files)

- Rain at night by a house gate, a lane: never a looped hum; varied, never-looping (memory: no hum beds). Rain on her
  umbrella when near her, rain on the ground, a gutter or drip near the gate.
- The stunned beat after "ab mann badal gaya": rain goes muffled for a moment, then snaps back (Aiden Guo lesson).
- After she leaves: the world a little colder and emptier (rain thins in detail, not louder).
- Her steps leaving in the wet lane are allowed (one exit, a few steps fading); no other footsteps.
- His knees hitting wet ground: one soft knee splash. Uneven breathing, one breath that catches, held-in crying
  (no wailing, no calling her). The single drop on his hand: a tiny, intimate sound, almost nothing.
- No music, no narrator (the script says only rain, breath and held-in crying).
- The 5 to 7 s emotional hold on his knees must exist in the audio.

## Output

- `projects/thoda-waqt-hi/audio/S1/`: line takes, `timing.json` (each line's start and end, plus the beat markers:
  her exit, knees, splash, the drop), the sound layers, `CREDITS.md`, the mix script (reuse `scripts/build_mix.py`
  if it fits), the final `S1-mix.wav` (and an mp3 for the page).
- A listening page `projects/thoda-waqt-hi/audio/S1/listen.html` (player, the line texts in Latin Hinglish, the
  timing markers). Serve it locally and give the URL.
- Gates before you report: edges quiet (no clicks), no dropouts (`scripts/dropout_scan.py`), loudness to the
  sound-mix target, phone and mono check, voices never buried under rain.
- Report (short): total length, the line timings, the girl voice chosen and why, credits used, anything you were
  unsure of. Then stop.
