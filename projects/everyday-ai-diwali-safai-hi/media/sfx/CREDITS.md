# Reel six sound sources

Only CC0 recordings and our own synthesized sound. No ElevenLabs sound effects or music, no BigSoundBank, no
ringtone or caller tune. CC0 needs no credit; the caption needs no line for these. Freesound files are the site's HQ
previews of CC0 sounds, fetched with a generic User-Agent into `src/freesound/` (gitignored, re-downloadable from the
page). Every used file was checked with the AST classifier (`MIT/ast-finetuned-audioset-10-10-0.4593`) on the segment
used. Build script: `make/s1_mix.py`.

## S1 hook (2026-10-21)

| File | Page | Author | Licence | Used for (segment) | AST on the segment |
|---|---|---|---|---|---|
| fs-537738_11976230.mp3 | https://freesound.org/people/steeltowngaming/sounds/537738/ | steeltowngaming ("iPhone Vibrate on Wood Table") | CC0 | Mummy's phone buzzing on the tiles: three pulses (file 0.98, 1.93, 2.91 s), each with a 25 % tanh copy band-passed 1 to 4 kHz for the hard-tile rattle | Beep 0.16, Buzzer 0.11 (AudioSet has no phone-vibrate class) |
| fs-431627_2363418.mp3 | https://freesound.org/people/Daen23/sounds/431627/ | Daen23 ("Water, Gentle Movement") | CC0 | small bucket lapping, file 3.0 to 5.75 s, top cut 3.5 kHz | Drip 0.21, Water 0.19, Liquid 0.14 |
| fs-845132_13307919.mp3 | https://freesound.org/people/AardsReal/sounds/845132/ | AardsReal ("4 Small Splashes") | CC0 | two drips on the tile, file 0.90 and 3.35 s | Drip 0.33, Plop 0.36 |
| fs-488507_9195864.mp3 | https://freesound.org/people/03Thib/sounds/488507/ | 03Thib ("splash.wav") | CC0 | her hands into the bucket, whole file | Slosh 0.35, Water 0.26 |
| fs-842637_6775466.mp3 | https://freesound.org/people/Wigglesworth/sounds/842637/ | Wigglesworth ("Hands through water in ceramic bowl") | CC0 | hands moving under the water, file 8.0 to 8.55 s | Water 0.07, Drip 0.07 |
| fs-585731_3288322.mp3 | https://freesound.org/people/seventhsamurai/sounds/585731/ | seventhsamurai ("Ext Mumbai City Traffic Ambience") | CC0 | far city traffic from the balcony, file 112.0 to 114.9 s, 120 Hz to 5 kHz | Traffic noise 0.42; horn, beep, speech, music each at most 0.03 |
| fs-553079_2161107.mp3 | https://freesound.org/people/kalhan/sounds/553079/ | kalhan ("Raigarh Village Early Afternoon") | CC0 | Nani's courtyard base (birds, village air), file 457.0 to 463.5 s | Bird 0.2 to 0.3, Chirp 0.2, Environmental noise 0.2 (no speech window) |
| fs-865353_15375955.mp3 | https://freesound.org/people/Valerie-Vivegnis/sounds/865353/ | Valerie-Vivegnis ("26.07.17- Wind in Tree Leaves") | CC0 | wind in the neem, picture-right, file 0.0 to 6.5 s | Rustling leaves 0.11, Wind 0.10 |
| fs-488011_4763661.mp3 | https://freesound.org/people/BenDrain/sounds/488011/ | BenDrain ("Tractor_Drive_Distant_01.wav") | CC0 | far tractor, picture-left, fading out by 5.2 s, file 2.0 s on, top cut 1.2 kHz | Vehicle 0.3, Truck 0.08 |
| fs-628949_3311539.mp3 | https://freesound.org/people/Kimskell/sounds/628949/ | Kimskell ("Sparrows01.wav") | CC0 | one sparrow chirp in Nani's pause, file 5.90 to 6.07 s | Chirp 0.6, Bird 0.5 |
| fs-498823_2769056.mp3 | https://freesound.org/people/dkcu/sounds/498823/ | dkcu ("phone call click off.wav") | CC0 | call-end click in Nani's earpiece, file 0.17 to 0.29 s, 500 Hz to 3.4 kHz | weak (0.04, too short for AST); a plain click |
| fs-696021_14953219.mp3 | https://freesound.org/people/Funky_Audio/sounds/696021/ | Funky_Audio ("LIQImpt_clay subtle movements and plops") | CC0 | Nani's thumb pressing wet clay, file 5.86 to 6.10 s, top cut 4.5 kHz | Plop 0.51 (window 5 to 6 s); AudioSet has no clay class |
| fs-517849_11074083.mp3 | https://freesound.org/people/mf_gloom/sounds/517849/ | mf_gloom ("TELV 152 Burlap Bag Rustles") | CC0 | jute sack rustle under her, file 2.1 to 2.55 s | Crunch, Scrape (weak, 0.05) |

Synthesized in `make/s1_mix.py` (our own code, treat as CC0): the ringback heard from Nani's keypad phone
(Indian cadence: 400 Hz modulated by 25 Hz, 0.4 s on, 0.2 off, 0.4 on), through a small earpiece (band 350 Hz to
3.4 kHz, light tanh distortion), AST on it: Telephone bell ringing 0.72, Telephone 0.68.

Fetched and rejected (all CC0): phone vibrate 369839 (91 % of its energy at 150 to 300 Hz: vanishes on a phone
speaker), 736581 (labels Stomach rumble, Fart), 173562, 83704, 182855, 154402 (weak or wrong labels); bucket 388014
(speech in it); bowl 842637 as the lapping bed (drip transients flagged as clicks under Mummy's line); tractor 164444
(labels Aircraft); wind 685594, 706661 (labels Pink noise, Ocean); village 451945 (insects, evening feel),
690626 (squawks), 752071 (dense myna chatter, too busy under a line); city 404900 (crows over everything);
clay and mud 403915, 207142, 516643, 445968, 802616, 575333, 451416, 596549, 655814 (labels Crunch, Chewing,
Tearing); fabric 617019 (speech in it), 19291, 344705 (weak); pigeon 795558, 319512 (good labels, not used, see
SOUND-S1.md); Mumbai 585731 at 101 s (a beep, AST Beep 0.13).

## S1 silent hook (2026-10-22), `make/s1_silent_mix.py`

Reuses from S1: 537738 (buzz, now its long 0.9 s pulse, file 2.93 s), 431627 (lapping, file 3.0 to 17.6 s), 845132
(drips, file 0.90, 5.64, 7.50 s), 488507 (splash), 585731 (city: file 108.0 s for shots 1 to 4, 86.0 s for the wide,
and its own horn at 57.15 s as the far pressure horn, AST Toot 0.51 on 56 to 58 s), 553079 (village, file 457.0 to
469.0 s), 865353 (neem breeze, all 10 s), 488011 (tractor), 628949 (two sparrow chirps, file 1.68 and 3.20 s), 498823
(call-dead click), 517849 (jute), 696021 (clay contact, file 5.895 to 6.46 s). New:

| File | Page | Author | Licence | Used for (segment) | AST on the segment |
|---|---|---|---|---|---|
| fs-850704_9616576.mp3 | https://freesound.org/people/IENBA/sounds/850704/ | IENBA ("Soft Fabric Rustle 2") | CC0 | her wet hand wiped on the dupatta, file 0.3 to 1.3 s, top cut 3.5 kHz | Rub 0.35 alone; with the drips under it the window reads "Zipper (clothing)", AudioSet's cloth-friction class |
| fs-810878_13973196.mp3 | https://freesound.org/people/Vrymaa/sounds/810878/ | Vrymaa ("Laundry - Handwash") | CC0 | scrubbing a diya under the water: file 19.7 s (close), 22.4 s (distant) | Rub 0.51, Sanding 0.37 |
| fs-795558_14886990.mp3 | https://freesound.org/people/Fsu2001/sounds/795558/ | Fsu2001 ("Pigeon cooing") | CC0 | pigeons on the railing, file 2.55 and 7.20 s | Pigeon 0.62, Coo 0.46 |
| fs-414515_2247456.mp3 | https://freesound.org/people/Kinoton/sounds/414515/ | Kinoton ("Big Firecracker") | CC0 | one far Diwali cracker, file 0.0 to 1.4 s, top cut 1.5 kHz, long open-air tail | Explosion 0.81, Burst 0.53 |
| fs-575333_9246516.mp3 | https://freesound.org/people/breadparticles/sounds/575333/ | breadparticles ("squishing gel between hands") | CC0 | the wet give under the clay press, file 11.60 to 12.30 s, top cut 3 kHz | Chewing 0.20, Squish 0.12 |

Fetched and rejected for the silent cut: 434225 distant fireworks (crackle bed, not one cracker), 469238 towel wipe
(speech), 481075 cotton rustle (no label), 870727 distant pot scrub (labels Toilet flush), 570759 leaves (labels
Sizzle, Frying), 783807 (silent preview); the scrub's own water layer (810878 at 26 s) made a click at 10.24 s.
