# Reel five sound sources (S1 rough bed, v5.2 bed retimed for the v5.3 voice)

Built by `make/bed.py` into `s1-bed.wav` (bed only) and `../voice/s1-mix.wav` (S1 voice + bed). Only CC0, public
domain or our own synthesized sound. No ElevenLabs sound effects, no BigSoundBank, no song (the garba song from the
pandal in SCENES.md is left out: no free, uncopyrighted garba recording was found). No music track in S1.
CC0 and public domain need no credit; the caption needs no line for these.

## Downloaded (Wikimedia Commons), in `src/`

| File | Page | Author | Licence | Used for |
|---|---|---|---|---|
| Sunday_in_the_city_street_noise1.ogg | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg | cori (pdsounds.org) | Public domain | street through the open shop front (19.0 s onward: a vehicle swells); copied from the fridge reel's `media/sfx/make/commons/` |
| Sunday_in_the_city_street_noise2.ogg | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise2.ogg | cori (pdsounds.org) | Public domain | second street layer (145.0 s onward), channels swapped for width |
| 442697-SBssa-Crowd_Talking_003.wav | https://commons.wikimedia.org/wiki/File:442697-SBssa-Crowd_Talking_003.wav | SoundSnap (uploader SBssa) | CC0 | indistinct shop crowd chatter (41 s and 77 s, two layers; Whisper finds no words in it) |
| Car_Horn.wav | https://commons.wikimedia.org/wiki/File:Car_Horn.wav | 15HPanska_Ruttner_Jan | CC0 | scooter horns: pitched up 1.3x and 1.35x, cut into short beeps (far horn at 0.55 s; the pause horn) |
| Bicycle-bell-1.wav | https://commons.wikimedia.org/wiki/File:Bicycle-bell-1.wav | Soundscape_Leuphana | CC0 | cycle rickshaw bell at 1.0 s |

## Synthesized in `make/bed.py` (our own code, no licence needed; treat as CC0)

| Sound | Function | Made from |
|---|---|---|
| Trial-room curtain SRRRK at 0 s | `curtain()` | a run of metal ring clicks (decaying inharmonic sines 2.4 to 6.8 kHz) slowing along the rod, plus a cloth swish (pink noise 0.9 to 6 kHz), small-room tail |
| Scooter engine revving past, 2.4 to 6.0 s | `engine()` | two-stroke pulse train 28 to 50 Hz (rev up, ease off), noise-burst exhaust, panned across |
| Plastic packets rustling (3 one-shots: 1.15, 3.5, 5.3 s) | `packet()` | random short crackle bursts 2 to 9 kHz, small-room tail |
| Dhol far away at the pandal (2.9 s and 7.12 s) | `dhol()` | bass head (pitch-dropping 95 Hz thump) and treble slaps (420 Hz + noise), low-passed, long open-air tail |

Helper functions (pink noise, smooth random drift, band filters, BS.1770 loudness) are adapted from
`projects/everyday-ai-mummy-birthday-2-hi/video-p2/sound-v3/room.py` and `lib.py` (our own code).

## Not used

- `projects/everyday-ai-ac-16-hi/media/sfx/amb-street-heat.mp3`: band-limited to sound distant and has a horn baked in
  at 2.2 s; the raw public-domain street recordings fit an open shop front better.
- Commons dhol recordings (DHOL BEAT.wav CC BY 3.0, Dhol Thap Punjab Folk CC BY-SA 4.0), the Indic hackathon chatter
  and the Cebu market (CC BY-SA 4.0): not CC0 or public domain.
