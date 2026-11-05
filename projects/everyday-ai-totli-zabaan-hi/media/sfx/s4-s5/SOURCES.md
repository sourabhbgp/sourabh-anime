# Reel 8, Scenes 4 and 5: sound sources (2026-11-05)

All **CC0** (licence read off each Freesound page by `fs.py`; rows in `src/sources.json`). No caption credit needed for any of these. No ElevenLabs. `make_stems.sh` and `cut_room.py` cut every stem. AST = MIT AST AudioSet top label on the stem. Nobody has heard these.

| Stem | Source (title, author) | Page | AST (stem) |
|---|---|---|---|
| `fan-air-s4s5` | Continues `../s2-s3/fan-air-s1s3-long.wav` from film 49.90, then the same file reversed (ceiling fan high speed smooth.flac, kyles) | https://freesound.org/s/455671/ | broadband air |
| `amb-night-s4s5` | Night time crickets, distant dogs and traffic ambience, SukritSen, 0 to 59.8 s | https://freesound.org/s/482687/ | Cricket, Insect; no Dog in any 3 s window; far horn at 60 s cut off |
| `audio-s4-s5/amb-night-S4S5v6` | Same recording, 0 to 59.8 s, then 63 to 69.8 s, 1 s crossfade, skips the far horn. Built by `build_cues_s4s5_v6.py` | https://freesound.org/s/482687/ | Cricket, Insect; no Dog 56 to 70 s |
| `sp-bike-leaving` | Jerry Honda 125 Kickstart & ride off.wav, 3bagbrew, 13.5 to 21.5 s | https://freesound.org/s/574322/ | Clatter 0.36, Vehicle 0.25, Motorcycle 0.14 |
| `fx4-click-press-1/2`, `fx4-click-rel-1/2` | buttons click pastic.wav, rsellick | https://freesound.org/s/545527/ | weak (0.09 s clicks) |
| `fx4-heel-sheet`, `fx4-cloth-settle`, `fx5-tug` | Bed sheets and blanket rustling, adina.trx | https://freesound.org/s/856380/ | weak, heel reads Door 0.15: check by ear |
| `club-raw`, `club-phone` | Techno 120 E.wav, BaDoink, 8 to 20 s | https://freesound.org/s/575362/ | Music 0.67, Electronic music 0.21 (phone chain) |
| `fx5-step-a/b/c/d` | Footsteps, Tile, Male Sneakers, Slow Pace.wav, SpliceSound | https://freesound.org/s/170506/ | Knock 0.05 to 0.81 |
| `fx5-key`, `fx5-latch` | Door unlocking with keys, Lightnessko | https://freesound.org/s/390328/ | Camera click 0.49, 0.62 (a click, no key class) |
| `fx5-door-swing` | Unlock and lock door on hallway.wav, jakobhandersen | https://freesound.org/s/434770/ | Door 0.46 |
| `fx5-thud` | Body fall_01.wav, deleted_user_2104797 | https://freesound.org/s/346695/ | Door 0.23, Slam 0.14, Knock 0.13 |
| `fx5-phone-clatter` | Phone drop on floor tiles, MainQND | https://freesound.org/s/791870/ | Crackle 0.16 |
| `fx5-zip-give` | ZIPER.wav, nathaliacv | https://freesound.org/s/391502/ | Zipper (clothing) 0.98 |
| `fx5-torch-click` | Small_Flashlight_Click_on_Fast.wav, Rudmer_Rotteveel | https://freesound.org/s/502506/ | Camera click 0.18 |
| `fx5-plastic-hand` | kyles 454115 (Scene 1's button source), 11.25 s | https://freesound.org/s/454115/ | Chopping 0.13 (a tap) |

Phone-small check: `club-phone` centroid 1320 Hz (raw 312), energy under 300 Hz -19.4 dB (raw -0.5).
Downloaded, not used: 684022, 586173, 395075, 232918, 564390, 673424, 568799, 766866, 760624, 560549, 872341, 690300, 770346, 481863.
