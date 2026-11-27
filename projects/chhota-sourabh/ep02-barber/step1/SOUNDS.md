# Ep 02 step 1: sound sources (2026-11-28)

Light sound so the rough is watchable. No music (Sourabh picks a song later), no ElevenLabs. Every source is **CC0**
(licence read off each Freesound page by `sfx/fs.py`; rows in `sfx/src/sources.json`), so no caption credit is needed.
Built by `mix.py` from the cues in `timing.json` (written by `build.py`). Nobody has heard these yet.

| Use | Source (title, author) | Page | Cut |
|---|---|---|---|
| Room tone (shop, fan whine, far traffic through the open front) | Fan ceiling whining, blade turning with shop ambience, traffic outside and voices at the end, felix.blume | https://freesound.org/s/705480/ | 36.0 s on (far from the voices at its end), 70 Hz to 5.5 kHz, -34 dBFS RMS before the loudness gain |
| Ceiling fan under it | ceiling fan high speed smooth.flac, kyles | https://freesound.org/s/455671/ | 4.0 s on, 60 Hz to 2.5 kHz, 8 dB under the room |
| Scissor snips (opening, 03Wr1/Wr2, 03g1, 04Wr1; softer on 03r1 and the ending) | Scissor Snips, Colonnades | https://freesound.org/s/792726/ | 7 single snips rotated (onsets 0.70, 3.30, 5.73, 8.03, 9.38, 10.21, 12.26 s) |
| Soft blow (01c) | Various short blows/puffs of air from male mouth, rykenn | https://freesound.org/s/432170/ | 4.48 to 4.82 s |
| Brush picked up (04Wr2) | pickupplasticobject.wav, j1987 | https://freesound.org/s/123011/ | 0.07 to 0.50 s, quiet |
| Brush dusting his own arm, 3 strokes (05r1) | Makeup brush skin.m4a, tea333 | https://freesound.org/s/575858/ | 1.54, 15.44, 9.14 s (0.44 s each) |
| Brush set down (07r1) | phone cordless plastic put down on table.flac, kyles | https://freesound.org/s/637747/ | 0.095 to 1.0 s |

Downloaded, not used: 653484 (snip snip snip, buggly), 655623 (brush.wav, Hankof), 489425 (makeup brush, john9192).

**Loop:** the room beds are read one second past the end and that second is crossfaded over their head, so the bed
runs on without a jump when the reel loops (picture: 08d = 01a at the same zoom as frame 0).

**Levels:** the whole mix is gained to -16.2 LUFS integrated, true peak -1.2 dBTP (soft limiter at -2 dB). With no
voice or music the room bed carries most of that loudness, so the fan is more present than it will be in the final;
it will sit under the song once Sourabh picks it.
