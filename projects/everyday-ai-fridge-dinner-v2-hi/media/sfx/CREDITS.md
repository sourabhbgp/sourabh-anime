# Sound credits: everyday-ai-fridge-dinner-v2-hi

Made 2026-09-30. Free sources only, no paid or AI generation. All files are mono 48 kHz MP3,
192 kbps, edge silence trimmed, peak normalised to -3 dBFS unless noted. The recipes are in
`make/build.py` (with `make/lib.py`, reel two's); it expects the downloaded sources in
`make/commons/` and `make/kenney/` (git-ignored; URLs below). The music recipe is `make/music.sh`.

A file plays once to its end, so file length is the stop time; lengths below match the storyboard's
windows. `build_mix.py` looks in this folder first, then the shared library, so a file here named
like a library sound (`riser`, `typing`) overrides it for this reel only.

## Sources

| Key | Source | Author | Licence |
|---|---|---|---|
| C-fry | https://commons.wikimedia.org/wiki/File:Frying_fries_going_in_and_out_of_oil.ogg | ezwa (pdsounds.org) | Public domain |
| C-street | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg | cori (pdsounds.org) | Public domain |
| K-rpg | https://kenney.nl/assets/rpg-audio | Kenney (kenney.nl) | CC0 |
| K-impact | https://kenney.nl/assets/impact-sounds | Kenney | CC0 |
| K-ui | https://kenney.nl/assets/interface-sounds | Kenney | CC0 |
| Reel two | `projects/everyday-ai-ac-16-hi/media/sfx/` (its CREDITS.md has the sources) | | CC0, PD or ours |
| Synth | made here with numpy and ffmpeg | this project | ours |

## Files

| File | s | From | Edits |
|---|---|---|---|
| paper-slap.mp3 | 0.24 | Reel two (K-rpg bookPlace1, K-casino card-place-1) | copied |
| record-scratch.mp3 | 0.55 | Reel two (Synth) | copied; cued twice (11.95, 52.60) |
| gulp.mp3 | 0.29 | Reel two (C-gulp, pdsounds.org, PD) | copied (the storyboard has the gulp in the voice; spare) |
| water-drop.mp3 | 0.19 | Reel two (Synth) | copied |
| swish-soft.mp3 | 0.49 | Reel two (Synth, K-rpg cloth3) | copied |
| cushion-puff.mp3 | 0.57 | Reel two (K-impact, Synth) | copied |
| sizzle.mp3 | 1.68 | Reel two (C-fry) | copied; the "sizzle loud" at 42.55 |
| stamp-thud.mp3 | 0.54 | Reel two (K-impact, Synth) | copied |
| crickets.mp3 | 1.60 | Reel two (Synth) | cut to 1.6 s for 52.80 to 54.40, 0.2 s fade out |
| clock-tick.mp3 | 0.95 | Reel two (LA2 kitchen clock, Commons, PD) | cut to 2 ticks (0.0, 0.5) for 36.3 to 37.2 |
| amb-evening.mp3 | 17.0 | Synth, C-street | low-passed room tone plus the street (60 to 69 and 120 to 129 s of the source, crossfaded, band-limited 120 Hz to 2.5 kHz, level ridden) 9 dB under; 1.0 s fade out so it ends by 19.98 (cue 2.98). No pressure-cooker whistle, see Skipped. RMS about -15 dBFS: cue it low |
| amb-kitchen.mp3 | 42.0 | Synth | fridge hum (100 Hz with 200/300 Hz harmonics and a slow wobble) over low room tone; 1.5 s fade out (cue 19.72, ends 61.72). RMS about -15 dBFS: cue it low |
| sizzle-bed.mp3 | 6.5 | C-fry | the steady 17 to 28.5 s stretch, played forward, backward, forward with 1 s crossfades, high-passed 400 Hz, level ridden; 0.5 s fade out (cue 38.30, ends 44.80). RMS about -26 dBFS (crackle peaks) |
| sizzle-bed-end.mp3 | 11.3 | C-fry | same recipe, 1.0 s fade out (cue 60.21 to the end). RMS about -31 dBFS |
| marker-squeak.mp3 | 0.09 | Synth | squeaky 1.9 kHz tone with a 45 Hz wobble over paper friction; peak -8 dBFS (tonal); one per stroke (2.70, 2.80) |
| fridge-open.mp3 | 0.50 | Synth, K-rpg creak1 | seal pop (band-passed noise and a 110 Hz thump) then the creak pitched up 30% |
| camera-shutter.mp3 | 0.12 | K-ui click_002, click_004, Synth | click, 35 ms noise burst, second click 70 ms later |
| gas-lighter.mp3 | 0.80 | Synth | piezo click then a soft low-passed whoosh of flame |
| spatula-clank.mp3 | 0.15 | K-impact impactMetal_light_002 | trimmed; cued twice (42.62, 43.02) |
| egg-crack.mp3 | 0.18 | K-impact impactSoft_medium_002, Synth | tap, shell crackle, wet drop |
| plate-clink.mp3 | 0.59 | K-impact impactPlate_light_001 | trimmed; also the spoon on the kadhai at 48.55 |
| sniff.mp3 | 0.20 | Synth | one sniff = two quick band-passed inhales; peak -5 dBFS; cued at 44.20 and 44.50 |
| phone-grab.mp3 | 0.40 | Reel two swish-soft, K-ui click_001 | first 0.35 s of the swish plus a low-passed click at 0.3 |
| phone-scroll.mp3 | 0.045 | K-ui scroll_001 | one tick of the scroll, low-passed; peak -6 dBFS; cue low at 3.2, 10.4, 11.0 |
| pop-soft.mp3 | 0.07 | Synth | round sine blip gliding 900 to 380 Hz; peak -6 dBFS (5.50 and the x6 at 34.00 to 34.75) |
| typing.mp3 | 0.70 | K-ui click_001, 003, 005 | phone taps about 11 a second, peak -5 dBFS; overrides the library's 1.5 s typing (24.3 to 25.0) |
| typing-short.mp3 | 0.48 | same | for the second typing, 25.22 to 25.70 (ends before the click at 25.74) |
| drumroll.mp3 | 1.15 | Synth | snare roll (190 Hz body plus noise wires), 14 to 30 hits a second, rising 14 dB; peak -5 dBFS; 30.90 to 32.05 |
| riser.mp3 | 0.45 | Synth | noise sweep 800 Hz to 4 kHz with a tone gliding 300 to 1200 Hz; overrides the library's 10 s riser (25.85 to 26.30) |

## Names the storyboard uses that are aliases

- "tick x3 (soft click)" at 28.95, 29.15, 29.35: `click-soft` (library).
- "ting (ping, low)" at 52.90: `ping` (library).
- "ding (chime)" at 37.27: `chime` (library).
- "sizzle loud" at 42.55: `sizzle`.
- The second typing (25.22 to 25.70): `typing-short`.
- Library, used as is: whoosh-short, pop, ping, chime, sparkle, click, click-soft, impact-bass-1,
  impact-bass-2 (Pixabay content licence, see the library's CREDITS.md).

## Skipped

- **Pressure-cooker whistle** (in amb-evening at 0.4 s): no pressure-cooker whistle on Commons, and
  every kettle whistle there is CC BY-SA ("Kettle whistle", "Tea kettle whistle") or CC BY
  ("WWS Whistlingkettle", would need a credit). The storyboard says CC0 or PD, else skip: skipped.
- **Sniff and egg crack from Commons**: none (the only PD "sniff" hit is a Tom Lehrer song); both
  made with the storyboard's fallbacks.

Nothing in the SFX needs credit (CC0, public domain, or ours). Credit to Kenney is optional.
The music credit is in `../music/CREDITS.md`.
