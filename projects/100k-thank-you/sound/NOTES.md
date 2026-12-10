# Sound notes, 100K thank-you (2026-12-10)

No Gemini (Sourabh, 2026-12-10). A generation had been started; its tab was closed before a track came out and nothing from it is used.

| File | What |
|---|---|
| mix-A.wav | Full audio, hero theme A (big orchestra) |
| mix-B.wav | Same mix, hero theme B (rock guitar trailer) |
| stem-no-music.wav | Voices + effects, full 25 s, same level as the mixes. No music, no drum hits, no soft thank-you music |
| timing.json | Every line and cue time. Picture cuts: 2.375 (on the drum) and 6.4, 20.9 |

Rebuild: `.venv-voice/bin/python projects/100k-thank-you/sound/build.py`, measure: `check.py` (run after build, in this folder).

## Sources: all CC0 or public domain, no credit needed (each licence read on its page 2026-12-10, except as noted)

| File | Title, author | Licence | Used for |
|---|---|---|---|
| music/A-fs716385-above-the-sky.mp3 | Epic Heroic Soundtrack - Above The Sky, MusicByMisterbates, freesound.org/s/716385 | CC0 | Theme A; the soft thank-you music in BOTH mixes (drums removed, low-passed, 8% slower) |
| music/B-oga-generic-trailer.mp3 | Generic Trailer Music, Emma_MA, opengameart.org/content/generic-trailer-music | CC0 | Theme B (5% faster, so both themes hit the same times) |
| src/dhol-fs172446.mp3 | Dhol outside, makbulchowdhury, freesound.org/s/172446 | CC0 | Real dhol under both themes |
| src/trailerhit-fs204728.mp3 | Trailer_end_1, DneproMan, freesound.org/s/204728 | CC0 | Big drum hits |
| src/taiko-fs621296.mp3 | Taiko Drums, WelvynZPorterSamples, freesound.org/s/621296 | CC0 | Big drum hits |
| src/Plastic_bag.ogg | Wikimedia Commons, soerena | Public domain (licence as noted in reel five SOURCES.md) | Bag rustle 6.6 and 21.3 |
| src/Car_Horn.wav | Wikimedia Commons, 15HPanska_Ruttner_Jan | CC0 (reel five SOURCES.md) | Truck horn, two far beeps 11.46, 11.80 |
| src/birds_balcony.wav | SoundEnsemble, freesound.org/s/508976 | CC0 (Nani ghost SOURCES.md) | Birds, 7 to 20.5 |
| src/wind_352721.ogg | joseph.larralde, freesound.org/s/352721 | CC0 (Nani ghost SOURCES.md) | Slow wind under the hero music |

## Not settled (needs an ear: checked by measurement and an audio classifier only, nobody has listened)
- Neither theme is a true Indian mass-movie theme: the dhol makes it Indian, the melody does not. No free no-credit one was found, and
  neither has a whistle hook, so the 4-second hummable hook in the brief is NOT met. A real song on stem-no-music in Edits may be the better joke.
- If a real song is used: start it at 0.5, stop it dead at 6.4, restart at 20.9, and keep it low under 2.9 to 5.6.
- Classifier hears the bag, horn and birds as themselves; wind is faint and reads only as soft noise.
