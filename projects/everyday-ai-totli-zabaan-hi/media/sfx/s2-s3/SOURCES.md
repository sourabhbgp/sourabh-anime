# Reel 8, Scenes 2 and 3: sound sources (2026-11-03)

All **CC0** (licence read off each Freesound page by `fs.py`; rows in `src/sources.json`), plus our own synthesized phone
tones (`synth_phone.py`). No caption credit needed for any of these. No ElevenLabs SFX, no BigSoundBank. `make_stems.sh` cuts
every stem (trims, mono fold, fixed filters, edge fades). AST = MIT AST AudioSet top labels on the stem.

| Stem | Source (title, author) | Page | Edits | AST (stem) |
|---|---|---|---|---|
| `amb-street-base-58` | Exterior Residential Area Ambiance Bangalore India, seventhsamurai | https://freesound.org/s/404900/ | S1's cut, same start (24.0 s), 58 s | (S1) Bird, Crow |
| `fan-air-s1s3` | ceiling fan high speed smooth.flac, kyles | https://freesound.org/s/455671/ | S1's cut forward 3.0 to 37.35 s, then the same file reversed from 37.35 s (0.3 s pivot) | (S1) broadband air |
| `amb-night` | Night time crickets, distant dogs and traffic ambience, SukritSen | https://freesound.org/s/482687/ | 16 to 40 s; LP 2.5 kHz in the mix (behind the glass) | Insect 0.90, Cricket 0.89 |
| `sp-dog-far` | Dog Barking Distance - 2, SpaceJoe | https://freesound.org/s/485961/ | as v1 | Bow-wow 0.08, Dog 0.06 |
| `fx2-hand-over-edge`, `fx2-lean-rustle`, `fx2-arm-slack`, `fx2-hand-to-chest`, `fx2-lie-back`, `fx3-clothes-in/out` | Bed sheets and blanket rustling, body turning over, fabric friction, adina.trx | https://freesound.org/s/856380/ | 53.0, 11.4, 47.6, 74.6, 41.0, 67.6, 49.4 s | weak (Rustling leaves, Waves): fabric always scores weak |
| `fx2-rail-creak` | Toe Nail Clipper on Bed Frame, norehouse1230 | https://freesound.org/s/627027/ | 2.24 s, 0.30 s | Coin 0.31, Mechanisms 0.12 (metal frame) |
| `fx2-tablet-tick` | Pills hit floor_adams.wav, adafdf | https://freesound.org/s/523697/ | the 1.34 s single tick | weak (0.1 s) |
| `fx3-glass-lift` | steel plate dragging on wooden floor B, MeanRaccoon | https://freesound.org/s/844755/ | 1.00 s, 0.25 s, HP 400 | weak (Scrape 0.04) |
| `fx3-spill-cloth` | Water spilling .wav, buzbe20 | https://freesound.org/s/389754/ | 4.70 s, LP 3.2 kHz (onto cloth) | Liquid 0.11, Water 0.07 |
| `fx3-glass-rim` | Metal Cup Drop, AlecCorday | https://freesound.org/s/181115/ | first contact | Clang 0.15, Ding 0.11 |
| `fx3-glass-down` | Liam_Ryan_002_MetalCup.wav, lmryan3 | https://freesound.org/s/619960/ | 1.60 s hit, ring cut | Clang 0.10, Chink 0.03 |
| `fx3-dab-1/2` | Torka skor pa matta.wav, Ryding | https://freesound.org/s/97170/ | 0.55 and 1.00 s | Scratch 0.25 / Zipper (clothing) 0.22 |
| `fx3-towel-drop` | misc fabric pats, hemogobblin | https://freesound.org/s/660851/ | 10.58 s, LP 1.6 kHz | Bang 0.25 (kept at A-31) |
| `fx3-door-bump` | Door Closing, Foxfire- | https://freesound.org/s/702169/ | the knock, LP 2.5 kHz | Door 0.22, Knock 0.22, Thunk 0.19 |
| `fx3-plug-out` | Pulling Out the Plug from Electrical Socket, _MC5_ | https://freesound.org/s/594300/ | 0.10 s | camera-like click (no plug class) |
| `fx3-plug-floor` | Test-Data Cable of Xvive 1-R Drops 3, CAT-FOX_ALEX | https://freesound.org/s/866986/ | whole | Coin 0.11, Crack 0.09 |
| `fx3-charger-in` | Charger being plugged in, Charisma_Vigoureux_241085 | https://freesound.org/s/764806/ | the 0.88 s click | weak |
| `fx3-cable-off` | Unplug plug from socket.wav, greatsoundstube | https://freesound.org/s/631538/ | 0.54 s click | Single-lens reflex camera 0.36 (a click) |
| `fx3-cable-tap` | Unplug, Maajora | https://freesound.org/s/432906/ | the 2.23 s tap | weak |
| `fx3-deo` | single-deo-spray-stero.flac, BeneGe | https://freesound.org/s/453176/ | 0.12 s, 0.55 s | Spray 0.51 |
| `fx3-switch` | Light Switch Turn Off Sound, ChrisTutorials | https://freesound.org/s/440499/ | whole | Finger snapping 0.10 (a click) |
| `fx3-front-door` | door close distant 1.wav, IanStarGem | https://freesound.org/s/478076/ | 1.70 s close, LP 1.2 kHz | Door 0.24, Slam 0.16 |
| `sp-bike-start` | Jerry Honda 125 Kickstart & ride off.wav, 3bagbrew | https://freesound.org/s/574322/ | engine catch 11.4 s on, 6 s, LP 1.5 kHz | Clatter 0.20, Motorcycle 0.15 |
| `fx3-lowbatt-chirp`, `fx3-charging-chirp` | our own (synth_phone.py) | | sines through a small-speaker band | Ringtone 0.26 to 0.40, Beep |

Downloaded, not used: 477641, 348225, 496329, 369911, 189334, 540972, 871185 (reads Bleat), 272022, 528898 (its slide reads Gasp), 547517.

Music (CC BY 4.0, needs the caption credit): "In This Moment" by Scott Buckley, https://www.scottbuckley.com.au/library/in-this-moment/
(file from the reel-four audition set, never used in a posted reel). Alternates on the page: "Adrift Among Infinite Stars" (Scott Buckley,
CC BY 4.0) and "Memory Lane" (Kevin MacLeod, incompetech.com, CC BY 4.0).
