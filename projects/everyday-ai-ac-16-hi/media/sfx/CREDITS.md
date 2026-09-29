# Sound credits: everyday-ai-ac-16-hi

Made 2026-09-29. Free sources only, no paid or AI generation. All files are mono 48 kHz MP3,
192 kbps, edge silence trimmed, peak normalised to -3 dBFS unless noted. Beds have 0.3 s edge
fades and their tail is crossfaded into their head where marked "loops". The recipes are in
`make/build.py` (with `make/lib.py`); it expects the downloaded sources in `commons/` and
`kenney/` beside it (they are not kept in the repo; URLs below).

Beds are full length: cue each once. The mixer plays a file once to its end, so file length is the
stop time; lengths above match the storyboard's windows.

Note: `scripts/build_mix.py` looks SFX up by name in `~/.agents/skills/media-use/audio/assets/sfx`
only, so these files must be copied there (or the script given a project-local lookup) before a mix.

## Sources

| Key | Source | Author | Licence |
|---|---|---|---|
| C-cicada | https://commons.wikimedia.org/wiki/File:Cicada_20200619.wav (Western Ghats, Karnataka) | Shyamal | CC0 |
| C-street | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg | cori (pdsounds.org) | Public domain |
| C-horn | https://commons.wikimedia.org/wiki/File:Car_Horn.wav | 15HPanska_Ruttner_Jan (freesound 461679) | CC0 |
| C-gulp | https://commons.wikimedia.org/wiki/File:Swallowing_gulp.ogg | gregoryweir (pdsounds.org) | Public domain |
| C-clock | https://commons.wikimedia.org/wiki/File:LA2_kitchen_clock.ogg | LA2 | Public domain |
| C-paper | https://commons.wikimedia.org/wiki/File:Book_paper_pages_assorted.ogg | stephan (pdsounds.org) | Public domain |
| C-fry | https://commons.wikimedia.org/wiki/File:Frying_fries_going_in_and_out_of_oil.ogg | ezwa (pdsounds.org) | Public domain |
| K-rpg | https://kenney.nl/assets/rpg-audio | Kenney (kenney.nl) | CC0 |
| K-impact | https://kenney.nl/assets/impact-sounds | Kenney | CC0 |
| K-ui | https://kenney.nl/assets/interface-sounds | Kenney | CC0 |
| K-casino | https://kenney.nl/assets/casino-audio | Kenney | CC0 |
| Synth | made here with numpy and ffmpeg | this project | ours |

## Files

| File | s | From | Edits |
|---|---|---|---|
| amb-cicadas.mp3 | 6.5 | C-cicada | the heat opening (cue once at 0.0, full gain): starts at full level with no fade in, 1.5 s fade out |
| amb-cicadas-bed.mp3 | 42.0 | C-cicada | the faint window bed under the fight (cue once at about 4.4, low gain; do not re-cue every 10 s). Both cicada files: three steady stretches (0 to 6.8, 22.5 to 35.5, 46.5 to 60 s) crossfaded and repeated, high-passed 180 Hz, level ridden steady (about +/-2 dB) |
| amb-street-heat.mp3 | 6.5 | C-street, C-horn | first 6.5 s of the street, band-limited 90 Hz to 3.5 kHz to sound distant, level ridden, 1.5 s fade out; the far horn (low-passed, echo, 16 dB down) is built in at 2.2 s, so cue the file at 0.0 and the horn lands on the storyboard's 2.2 |
| amb-fan-hum.mp3 | 60.0 | Synth, K-rpg creak1-3 | low-passed noise with a 14.4 Hz blade swish and a faint 100 Hz motor hum; a slowed creak every 7.5 s at -15 dB; loops |
| ac-hum.mp3 | 20.0 | Synth | airy band-passed noise with slow drift and a faint 100/300 Hz tone; loops (the bed from 46.7 to the end) |
| ac-hum-short.mp3 | 4.0 | Synth | the same hum, 0.3 s in and 0.8 s out, for the short uses at 30.2 and 33.4 (a 20 s file cued there would run on for 20 s) |
| door-bang.mp3 | 0.53 | K-rpg doorClose_4, K-impact impactWood_heavy_000, Synth | layered with a 55 Hz thump |
| bag-drop.mp3 | 0.51 | K-rpg dropLeather, K-impact impactSoft_heavy_000 | layered |
| gate-creak.mp3 | 0.98 | K-rpg creak2, metalLatch | latch clank then the creak pitched down 20% for an iron gate |
| footsteps-scuff.mp3 | 0.34 | K-impact footstep_concrete_001, Synth | one step plus a short band-passed noise drag |
| water-drop.mp3 | 0.19 | Synth | upward-gliding "plink" with a tiny splat |
| belan-tap.mp3 | 0.11 | K-impact impactWood_light_002 | low-passed 2.5 kHz so wood on palm lands soft |
| paper-flap.mp3 | 0.63 | K-rpg bookFlip1 | trimmed |
| sofa-squeak.mp3 | 0.32 | Synth, K-rpg creak3 | cartoon spring squeak with the creak pitched up; peak -7 dBFS (tonal, reads loud) |
| gulp.mp3 | 0.29 | C-gulp | high-passed 80 Hz |
| clock-tick.mp3 | 2.5 | C-clock | one tick cut out and re-sequenced as tick-tock every 0.5 s (tock pitched down), 5 ticks for 14.75 to 17.0 |
| clock-tick-fast.mp3 | 1.5 | C-clock | same tick pitched up 15%, every 0.14 s, for 40.8 to 42.1 |
| remote-beep.mp3 | 0.07 | Synth | 2.4 kHz beep; peak -12 dBFS (pure tone) |
| ac-start-chirp.mp3 | 0.46 | Synth, K-ui switch_002 | two-note "on" chime (G6, C7) plus a soft relay click; peak -9 dBFS |
| ac-flap-motor.mp3 | 1.1 | Synth | stepped buzz of the louvre motor |
| ac-strain.mp3 | 6.2 | Synth | wobbling 72 Hz motor with rattle and wheeze, for 37.5 to 43.5 (0.4 s fade out); peak -8 dBFS |
| meter-whir.mp3 | 2.6 | Synth | disc whir rising 60 to 300 Hz with a ticking mark, faster and faster; peak -8 dBFS |
| paper-unroll.mp3 | 1.6 | C-paper, Synth | 58 to 59.6 s rustle, high-passed, over a receipt-printer feed buzz |
| paper-slap.mp3 | 0.24 | K-rpg bookPlace1, K-casino card-place-1 | layered |
| shoulder-pat.mp3 | 0.32 | K-impact impactSoft_medium_000 | two pats 0.2 s apart, low-passed |
| cushion-puff.mp3 | 0.57 | K-impact impactSoft_heavy_001, Synth | with a soft air puff |
| swish-soft.mp3 | 0.49 | Synth, K-rpg cloth3 | sweeping band-passed noise with a cloth rustle under it |
| sizzle.mp3 | 1.68 | C-fry | 1.9 to 3.6 s, high-passed 1.5 kHz, 0.5 s fade out |
| record-scratch.mp3 | 0.55 | Synth | a bright chord read forward then back at a changing speed, with crackle |
| gavel.mp3 | 0.53 | K-impact impactWood_heavy_001, impactPlank_medium_001 | one hit and a lighter second 0.22 s later |
| stamp-thud.mp3 | 0.54 | K-impact impactPlank_medium_000, impactSoft_heavy_002, Synth | with a 70 Hz thump; meant to sit under impact-bass-2 |
| cash-register.mp3 | 1.1 | K-impact impactMetal_light_000, K-rpg handleCoins, Synth | "ka" clunk, synthesized bell "ching", coins at -10 dB |
| crickets.mp3 | 2.0 | Synth | two crickets (4.6 and 4.15 kHz), three-pulse chirps, for 54.9 to about 56.7 |

## Skipped

- **crow-caw**: every house crow or carrion crow recording on Commons is CC BY-SA (not allowed
  here). The one CC0 candidate (Shwedagon pagoda ambience) has bells, chanting and voices, and its
  bird calls could not be confirmed as crows. A synthesized caw would sound fake, so none is made.
  The cicada and street beds carry the outdoor scene.

## Music (`../music/`)

The storyboard wants one file: track A (plucky) to 45.4, a 0.6 s crossfade, track B (lighter) to 59.43.

| File | s | Source | Licence |
|---|---|---|---|
| music-ab-weasel-cheerymonday.mp3 | 59.43 | built here from the two below | CC BY 4.0 (both) |
| scheming-weasel-faster-kevinmacleod.mp3 | 89.1 | https://incompetech.com, Kevin MacLeod, "Scheming Weasel faster" | CC BY 4.0 |
| cheery-monday-kevinmacleod.mp3 | 80.2 | https://incompetech.com, Kevin MacLeod, "Cheery Monday" | CC BY 4.0 |

How `music-ab` is built (ffmpeg): 0 to 4.17 is filler from Weasel 40 s (muted by the `music-drop`
at 0.00 d 4.17; it must not be silence, or `build_mix.py` trims it off the front and shifts every
cue); Weasel from its first note (0.38 s) starts at 4.17 on the door bang and runs to 45.72;
`acrossfade` 0.6 s (qsin) centred on 45.42 into Cheery Monday from its first note (0.13 s) to 59.43.
Both halves matched to -20 LUFS, limiter at -1 dBFS. Being exactly the video's length, the mixer
skips nothing from the front.

Nothing in the SFX needs credit (CC0, public domain, or ours). Credit to Kenney is optional.

## Caption credit (copy exactly; only the music needs it)

```
Music: "Scheming Weasel faster" and "Cheery Monday" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```
