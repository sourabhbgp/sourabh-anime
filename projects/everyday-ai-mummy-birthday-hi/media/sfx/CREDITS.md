# Sound credits: everyday-ai-mummy-birthday-hi

Made 2026-10-02. Free sources only, no paid or AI generation (no ElevenLabs, no BigSoundBank). All
files are mono 48 kHz MP3, 192 kbps, edge silence trimmed, peak normalised to -3 dBFS unless noted.
The recipes are in `make/build.py` (with `make/lib.py`, the fridge remake's); it expects the
downloaded sources in `make/commons/` and `make/kenney/` (git-ignored; URLs below). The music
recipe is `make/music.sh`; its credit is in `../music/CREDITS.md`.

A file plays once to its end, so file length is the stop time; lengths match the storyboard's
windows. `build_mix.py` looks in this folder first, then the shared library, so a file here named
like a library sound (`riser`, `typing`) overrides it for this reel only.

## Sources

| Key | Source | Author | Licence |
|---|---|---|---|
| C-knock | https://commons.wikimedia.org/wiki/File:Knock_on_door.wav | Asud12 | CC0 |
| C-drawer | https://commons.wikimedia.org/wiki/File:Wooden_desk_drawer.ogg | hugh (pdsounds.org) | Public domain |
| C-garage | https://commons.wikimedia.org/wiki/File:Garage_door_closing.ogg | ezwa (pdsounds.org) | Public domain |
| C-paper | https://commons.wikimedia.org/wiki/File:Book_paper_pages_assorted.ogg | stephan (pdsounds.org) | Public domain |
| K-rpg | https://kenney.nl/assets/rpg-audio | Kenney (kenney.nl) | CC0 |
| K-impact | https://kenney.nl/assets/impact-sounds | Kenney | CC0 |
| K-ui | https://kenney.nl/assets/interface-sounds | Kenney | CC0 |
| K-digital | https://kenney.nl/assets/digital-audio | Kenney | CC0 |
| Fridge | `projects/everyday-ai-fridge-dinner-v2-hi/media/sfx/` (its CREDITS.md has the sources) | | CC0, PD or ours |
| Reel two | `projects/everyday-ai-ac-16-hi/media/sfx/` (its CREDITS.md has the sources) | | CC0, PD or ours |
| Synth | made here with numpy and ffmpeg | this project | ours |

## Files

| File | s | From | Edits |
|---|---|---|---|
| marker-squeak.mp3 | 0.09 | Fridge (Synth) | copied; one short squeak (see marker-strokes for the long strokes) |
| typing-short.mp3 | 0.48 | Fridge (K-ui click_001, 003, 005) | copied; for 48.20 to 48.70 |
| gulp.mp3 | 0.29 | Fridge, from reel two (Commons "Swallowing gulp", gregoryweir, pdsounds.org, PD) | copied; 60.95 |
| water-drop.mp3 | 0.19 | Fridge, from reel two (Synth) | copied; 61.40 |
| stamp-thud.mp3 | 0.54 | Fridge, from reel two (K-impact, Synth) | copied; 22.30, 47.18, 58.40 |
| swish-soft.mp3 | 0.49 | Fridge, from reel two (Synth, K-rpg cloth3) | copied |
| pop-soft.mp3 | 0.07 | Fridge (Synth) | copied; 25.40, 25.75, 26.10, 50.05, 50.50 |
| riser.mp3 | 0.45 | Fridge (Synth) | copied; overrides the library's 10 s riser |
| paper-open.mp3 | 0.63 | Reel two paper-flap (K-rpg bookFlip1) | copied and renamed; 38.85 |
| clock-tick.mp3 | 1.75 | Reel two (Commons "LA2 kitchen clock", LA2, PD) | cut to 4 ticks (tick-tock 0.5 s), 0.15 s fade, for 62.6 to 64.35 |
| clock-tick-fast.mp3 | 0.32 | Reel two (same clock) | cut to 3 fast ticks, for 22.30 to 22.62 |
| amb-night.mp3 | 69.78 | Synth | the hall, the whole reel (cue once at 0.00): low-passed room tone, ceiling fan (air with a 4.1 Hz blade swish, faint 100 Hz motor) 6 dB under, two far crickets 26 dB under with random pauses. Dips 6 dB (0.3 s ramps) for her room, 17.15 to 19.88 and 53.10 to 58.80. 1.0 s fade out. RMS about -17 dBFS: cue it low |
| amb-bedroom.mp3 | 2.75 | Synth, reel two's clock tick | darker room tone with a far clock tick once a second (20 dB under, low-passed); for 17.15 to 19.90 |
| amb-bedroom-dark.mp3 | 5.75 | same | the same, longer, for 53.10 to 58.85 (under the music drop, knock and whisper) |
| game-blips.mp3 | 17.0 | Synth | 8-bit square-wave blips on a pentatonic scale, random rhythm with breaths every 24 notes, low-passed 3.5 kHz; 0.3 s fade out, ends 17.0 (before the door at 17.15). RMS about -17 dBFS: cue it low |
| game-coin.mp3 | 0.37 | Synth | the classic two-note coin (B5 then E6, square wave); peak -6 dBFS; 4.15 |
| game-hit.mp3 | 0.26 | K-digital phaserDown2 | trimmed; peak -5 dBFS; 10.85 |
| saree-swish.mp3 | 0.44 | Synth, K-rpg cloth2 | band-passed noise sweeping 1.2 to 4.5 kHz over a cloth rustle; peak -5 dBFS; 7.30 |
| door-close-soft.mp3 | 0.50 | K-rpg doorClose_2 | low-passed 1.8 kHz; 17.15 |
| earring-tink.mp3 | 0.12 | K-impact impactMetal_light_001, impactGlass_light_000 | pitched up 50% and 20%, layered; peak -6 dBFS; 17.60 |
| soft-drip.mp3 | 0.26 | Synth | a round drop gliding 520 to 1120 Hz with a tiny echo, lower and softer than water-drop; peak -6 dBFS; 19.05 |
| phone-buzz.mp3 | 0.30 | Synth | two vibration pulses (0.12 s at 0.00, 0.13 s at 0.15) of a 170 Hz motor with a band-passed table rattle. Cue ONCE at 19.60: the pulses land on 19.60 and 19.75 |
| shutter-rattle.mp3 | 0.81 | C-garage | 3.9 to 4.65 s of the roll-up door's rattle, band-limited 150 Hz to 1.5 kHz with a short echo so it sounds across the lane; 22.05, low |
| drawer-open.mp3 | 0.89 | C-drawer | 1.9 to 2.9 s: the wooden slide and its stop; 22.58 |
| paper-rustle.mp3 | 0.30 | C-paper | 4.25 s on, high-passed 300 Hz; 27.15 |
| paper-fold-crease.mp3 | 0.42 | C-paper, K-rpg bookPlace2 | a short scrape (5.6 s on, high-passed 800 Hz) then a soft press; 39.55 |
| glue-squelch.mp3 | 0.16 | Synth | a wet click plus a tone dropping 840 to 140 Hz; peak -5 dBFS; 44.40 |
| paper-peel.mp3 | 0.32 | Synth | crackle and noise, band falling 4 to 1.5 kHz; peak -5 dBFS; 45.20 |
| knock.mp3 | 0.07 | C-knock | one soft knuckle knock (1.28 s on), low-passed 2.5 kHz with a 30 ms decay after the hit to drop the quiet source's hiss. Cue twice: 53.60 and 53.85 |
| marker-strokes.mp3 | 1.20 | Synth | three long felt-pen strokes (about 0.32 s each, 0.08 s apart), the fridge's squeak recipe stretched; peak -8 dBFS; for 45.85 to 47.05 |
| marker-strokes-soft.mp3 | 0.75 | Synth | three shorter strokes; peak -12 dBFS; for 52.30 to 53.05 |
| highlighter-swipe.mp3 | 0.30 | Synth, K-ui scratch_002 | felt hiss (band-passed 2.5 kHz) over the scratch, low-passed; peak -7 dBFS; 37.90, 42.65, 43.55, 48.45, 49.30 |
| typing.mp3 | 1.30 | K-ui click_001, 003, 005 | phone taps about 11 a second, peak -5 dBFS; for 35.0 to 36.3 (overrides the library's 1.5 s typing) |
| clock-whir.mp3 | 0.50 | Reel two's clock tick | the tick repeated faster and faster (every 70 ms down to 18 ms) with its pitch rising up to 2x; 47.55 and 52.30 |
| tada-sting.mp3 | 0.45 | Synth | brass-like "ta-daa": G4 (0.10 s) then C5 (0.33 s), low-passed saw with vibrato; 23.60 |
| deflate.mp3 | 0.50 | Synth | slide whistle down, 1400 to 380 Hz with vibrato and a little breath; peak -6 dBFS; 26.75 |
| boing-small.mp3 | 0.35 | Synth | 220 Hz with a fast decaying pitch wobble; peak -6 dBFS; 41.60 |
| soft-chime.mp3 | 0.90 | Synth | two soft bell tones (E6, B6 0.12 s later), sine partials; peak -8 dBFS; 28.50 |
| door-creak.mp3 | 1.14 | Synth (`make/door_creak.py`) | soft wooden door creak: stick-slip pulses gliding 48 to 110 to 48 Hz through wood resonances (430, 910, 1550, 2300 Hz), band-limited 180 Hz to 3.2 kHz, tiny echo; peak -8 dBFS; scene 19 ending (68.85) |

## Names the storyboard uses that are aliases

- "door-close soft" at 17.15: `door-close-soft`.
- "typing-short 35.0 to 36.3" (S17): use `typing` (1.3 s). `typing-short` (0.48 s) is for 48.20 to 48.70.
- "marker-squeak 45.85 to 47.05 (three long strokes)" (S23): `marker-strokes`. "marker-squeak
  (softer) 52.30 to 53.05" (S28): `marker-strokes-soft`. A 0.09 s file cannot fill those windows.
- "amb-bedroom ... 53.10 to 58.8": `amb-bedroom-dark` (the 2.75 s `amb-bedroom` is for 17.15).
- "highlighter swipe (soft scratch)": `highlighter-swipe`.
- "soft-chime 28.50 (low)": `soft-chime` (ours, not the library chime).
- "tick-tock (clock-tick) 62.6 to 64.3": `clock-tick`.
- "phone-buzz (two pulses) 19.60 and 19.75": `phone-buzz`, cued once at 19.60.
- "notification ping" at 19.90: `notification` (library).
- Library, used as is: pop, whoosh-short, sparkle, ping, notification, impact-bass-1 (Pixabay
  content licence, see the library's CREDITS.md).

## Skipped or substituted

- **Rolling shutter**: no rolling-shutter recording on Commons under CC0 or PD; a public-domain
  roll-up garage door (C-garage) stands in, made distant.
- **Kenney "drawerOpen"**: not in RPG Audio; the Commons wooden drawer is used.
- **game-coin**: Kenney Digital Audio has no coin sound by name, so the classic coin is synthesized;
  game-hit is from the pack.
- **LA2 kitchen clock** was not re-downloaded: the far tick and clock-whir reuse reel two's
  `clock-tick.mp3` (made from it).

Nothing in the SFX needs credit (CC0, public domain, or ours). Credit to Kenney is optional.

Reel four S5 (2026-10-02): `make/game-shot-1..3.wav` (muffled distant shots: brown noise, lowpass 900 Hz, a low sine thump,
exponential fade) and `make/game-beep.wav` (880 Hz, 0.12 s) are synthesized with ffmpeg here: ours, no credit needed.
