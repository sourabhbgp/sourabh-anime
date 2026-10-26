# hook-v2 sound credits

All sources are public domain: no caption credit is needed. Built by `hook-test/make_sfx_v2.py`
(exact cut times in `BUILD-LOG.txt`). Originals in `src/` (git-ignored, like every `media/sfx/*/src/`).

| Source file (in `src/`) | Author | Licence (Commons template, checked via the API `extmetadata`, 2026-10-26) | Page | Used for |
|---|---|---|---|---|
| `Storm_thunderbolts.ogg` | stephan (pdsounds.org, 2007-06-06) | Public domain (`pd`), released by the author on pdsounds.org; transferred to Commons by Fæ | https://commons.wikimedia.org/wiki/File:Storm_thunderbolts.ogg | thunder1 to thunder5 (cracks at 52.86, 35.21, 272.44, 67.96, 6.26 s; thunder5 added in v9.7 by `hook-test/make_thunder5.py`), dread_bed (rumble 68.56 to 72.56 s, Paulstretched), hit_rush (crack at 88.45 s) |
| `Thunderstorm_after_hot_summer_day_17_minutes_01_of_04.ogg` | stephan (pdsounds.org, 2007-05-27) | Public domain (`pd`), same origin | https://commons.wikimedia.org/wiki/File:Thunderstorm_after_hot_summer_day_17_minutes_01_of_04.ogg | rain_window (22 to 56 s, no thunder in that stretch) |

Edits (all ours): trimming, high/low-pass filtering, fades, an envelope-following low noise layer under each
thunder, Paulstretch (random-phase time stretch) for the dread bed, saturation and a synthesized noise body,
52 Hz thump and 6 ms click layered under the hit.

Synthesized (no source, no licence): `room_tone.wav` (shaped steady noise).

Not used, considered: `Nosferatu thunderclap - Richard Humphries.wav` (CC BY 4.0) and
`Rhumphries - rbh-thunder-storm.ogg` (CC BY 3.0) are good thunders but would need a caption credit;
the PD recording was enough. Never BigSoundBank.

## Laugh candidates (`laugh/`, built by `hook-test/make_laughs.py`)

All real recordings from Wikimedia Commons (licence read from the API `extmetadata`, 2026-10-26), originals in
`laugh/src/`. Our edits: trimming, filtering, varispeed and pitch shift (rubberband), a reversed reverb swell
(3 and 6), room reverb, and darker, farther copies for the triples. **CC BY files need a caption credit** if used:
the line to add is given in the table.

| Candidate | Source file | Author | Licence | Page | Caption credit if used |
|---|---|---|---|---|---|
| laugh-1, laugh-6 | `Four_Years_Old_child_laughing.ogg` (3.10 to 3.92 s; 9.22 to 9.84 s) | morgantj (via Freesound) | CC BY 3.0 | https://commons.wikimedia.org/wiki/File:Four_Years_Old_child_laughing.ogg | "Laugh: morgantj (Freesound), CC BY 3.0, edited" |
| laugh-2 | `Baby_Laugh.ogg` (0.02 to 1.07 s) | reinsamba (via Freesound) | CC BY 3.0 | https://commons.wikimedia.org/wiki/File:Baby_Laugh.ogg | "Laugh: reinsamba (Freesound), CC BY 3.0, edited" |
| laugh-3 | `Short_clip_of_girl_laughing.wav` (0.35 to 1.25 s) | lmbubec (via Freesound) | CC0 | https://commons.wikimedia.org/wiki/File:Short_clip_of_girl_laughing.wav | none |
| laugh-4 | `Evil_laugh.ogg` (6.5 to 8.3 s) | Freesound group recording, Ghent | CC0 | https://commons.wikimedia.org/wiki/File:Evil_laugh.ogg | none |
| laugh-5 | `Scotcampbell_-_clown_laugh_(cc0)_(freesound).mp3` (1.0 to 3.0 s) | scotcampbell (via Freesound) | CC0 | https://commons.wikimedia.org/wiki/File:Scotcampbell_-_clown_laugh_(cc0)_(freesound).mp3 | none |

Looked at, not used: `Horror_laugh.ogg` (CC BY 3.0, already a rhythmic "ha ha ha", too close to the rejected
muahaha), `Bursting_out_laughing.ogg` (PD, a happy guffaw), cartoon and "evil laugh" game emotes (comic).
