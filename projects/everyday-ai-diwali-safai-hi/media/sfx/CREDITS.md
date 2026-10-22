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

## v5 sound-only cut, "Agli Diwali" (2026-10-22), `make/radio_v5.py`

The whole reel as a radio play (`v5/radio-A.wav`, `v5/radio-B.wav`, timeline `v5/timeline.json`). All Freesound files
below are CC0 (found with the site's CC0 filter; previews fetched with a generic User-Agent). AST = top labels on the
exact segment used. Reused from S1: 553079 (village morning, file 457 s on), 498823 (call click, also the S4 finger tap),
517849 (jute, the bag drag and under the knot), 628949 (one sparrow, file 1.62 s), 414515 (cracker: the S2 cracker
outside the flat, the cracker in Beta's earpiece, and low-passed 350 Hz as the far S2 thud), 795558 (the S7 dove, file
2.35 s, AST Pigeon 0.62 on the source).

| File | Page | Author | Used for (segment) | AST on the segment |
|---|---|---|---|---|
| fs-175435_3263046.mp3 | https://freesound.org/s/175435/ | breglad15 ("Bangles.wav") | Nani's bangles, file 3.90 s (S1) and 16.30 s (S2) | Jingle bell 0.22, Tambourine 0.07 (no bangle class) |
| fs-428337_8617763.mp3 | https://freesound.org/s/428337/ | zembacraftworks ("Canvas Dropcloth Snap 1") | S1 knot yanked; the guest mattress flop in the flat | Slam 0.10, Thunk 0.03 (weak) |
| fs-786690_16816366.mp3 | https://freesound.org/s/786690/ | srorie2 ("Doorbell from Inside of the House") | the flat's doorbell on the S1 cut, file 0.10 to 1.20 s | Doorbell 0.63, Ding-dong 0.26 |
| fs-728135_6523125.mp3 | https://freesound.org/s/728135/ | deep_ ("Dhol playing in street, Holi folk song") | THEIR song: the flat TV song (S1, file 3 s on), the speaker (S2, 20 s), Beta's party speaker (S4, 28 s) | Music 0.81 to 0.91, Drum 0.32 to 0.57 |
| fs-625344_3921263.mp3 | https://freesound.org/s/625344/ | british33 ("KIDS PLAYING") | the cousins' kids in the flat (0.5 s, 8 s); far children in Nani's S2 night (12 s, low-passed 1.5 kHz) | Children playing 0.35, Child speech 0.21 |
| fs-438376_2524442.mp3 | https://freesound.org/s/438376/ | craigsmith ("Happy Indoor Party Crowd") | guests' chatter in the flat (S1, S2) | Speech 0.53, Chatter 0.21 |
| fs-794589_17054918.mp3 | https://freesound.org/s/794589/ | shambhumehta ("Instrumental song") | the neighbour's radio bhajan, far, radio band 350 Hz to 2.6 kHz, file 1 to 16 s | Music 0.84, Mantra 0.64, Chant 0.33 |
| fs-181571_1857065.mp3 | https://freesound.org/s/181571/ | kingsrow ("MatchStrike03.wav") | Mummy's match, lost in the S2 noise | Crack 0.11 (no match class in AudioSet) |
| fs-464099_8644110.mp3 | https://freesound.org/s/464099/ | shelbyshark ("StrikeMatchLightCandle") | Nani's match strike and wick catching (S2, S6), file 1.80 to 4.20 s | weak (Breaking 0.06); no match class |
| fs-636540_13523213.mp3 | https://freesound.org/s/636540/ | Leonardmedia.nl ("Shutter sound android Phone camera") | the selfie shutters (S2 flat, S4 earpiece) | Single-lens reflex camera 0.10 |
| fs-130412_2373374.mp3 | https://freesound.org/s/130412/ | Abinash87 ("Night cricket ambience") | S2 night cricket, file 20 s on, high-passed 1.5 kHz | Cricket 0.50, Insect 0.45 |
| fs-842183_13307919.mp3 | https://freesound.org/s/842183/ | AardsReal ("Page Turn Free") | the calendar leaf tick, the same file every year (S3, S4, S5, S7) | Crunch 0.24, Scrape 0.08 |
| fs-271627_4939125.mp3 | https://freesound.org/s/271627/ | LoopUdu ("2HinduTemplesBells2") | far temple bell (S3), file 0.60 s and 3.00 s | Bell 0.28 to 0.30, Church bell 0.07 to 0.17 |
| fs-772079_2397507.mp3 | https://freesound.org/s/772079/ | itinerantmonk108 ("Stirring Gravey") | the ladle stirring the kheer, file 1 to 8 s | Stir 0.57 |
| fs-848446_14590970.mp3 | https://freesound.org/s/848446/ | 3D_Blanco ("Metal pot and Spoon Long") | ladle on brass, one bowl, file 9.90 s | Cowbell 0.37, Chink 0.07, Clang 0.04 |
| fs-467099_1661766.mp3 | https://freesound.org/s/467099/ | felix.blume ("Cricket singing during the night, close") | the cricket (S3 file 30 s, S4 file 95 s), high-passed 2 kHz | Cricket 0.85 to 0.95 |
| fs-566506_753542.mp3 | https://freesound.org/s/566506/ | chhavi ("SFX platform & train PA + wheels") | Mama's railway platform, file 2 s on | Speech 0.39, Train 0.30 |
| fs-684835_4627405.mp3 | https://freesound.org/s/684835/ | egovind ("Indian Railway announcement") | the platform announcement under it | Speech 0.96, Narration 0.46 |
| fs-539923_8192401.mp3 | https://freesound.org/s/539923/ | sama66 ("Train horn") | train horn in the swell | Train horn 0.23, Train 0.31 |
| fs-455272_6914866.mp3 | https://freesound.org/s/455272/ | BigHoly ("Combing wet hair, hair brush") | two comb strokes (S4), file 7.45 and 8.50 s, low-passed 6 kHz | Scrape 0.23 (comb windows elsewhere read Snort or Gasp: rejected) |
| fs-835520_14222808.mp3 | https://freesound.org/s/835520/ | Kanny100 ("Fireworks_Diwali_NK") | crackers in Beta's earpiece, file 104 s on | Fireworks 0.17, Thump 0.13, Firecracker 0.07 |
| fs-627214_3784464.mp3 | https://freesound.org/s/627214/ | golovlev.sound ("walla, boys, laughing") | a friend's shout and laughter in Beta's earpiece, file 0.4 to 1.7 s | Snicker 0.31, Chuckle 0.20, Laughter 0.09 |
| fs-451445_612689.mp3 | https://freesound.org/s/451445/ | kyles ("Ganpati street festival crowd, distant music") | Papa's party in her earpiece, file 3 s on | Speech 0.59, Music 0.43, Crowd 0.09 |
| fs-864398_15375955.mp3 | https://freesound.org/s/864398/ | Valerie-Vivegnis ("26.07.18- Wind Rustling Tree Leaves on the street") | the neem breeze, S5 and S6, file 26 s on | Rustle 0.08, Rustling leaves 0.05, Wind 0.05 (the file's first 20 s read Mechanical fan: not used) |
| fs-35476_111012.mp3 | https://freesound.org/s/35476/ | marvman ("tanpura2.wav") | the S6 tanpura: the note two octaves down (131 Hz) plus the same Sa one octave down and as recorded, quieter, so a phone plays it | source Sitar 0.58; the built note Cello 0.20, Double bass 0.21, Bowed string 0.13 |

Synthesized in `make/radio_v5.py` (our own code, treat as CC0): the three network tones (SIT 913.8, 1370.6, 1776.7 Hz;
274, 274, 380 ms) through the earpiece band; three DTMF key tones (9, 4, 7); two 425 Hz call-end beeps; the phone's
faint hum (S4, 1.7 s); the flame flutter (S6, pink noise 70 to 700 Hz with slow random level); the phone lines' leak
noise. Fetched and rejected: 378627 comb (Sneeze, Gasp), 459593 comb (Snort, Door), 627015 comb (Stomach rumble),
826338 candle blown out (Heartbeat), 680476 and 506000 flame (Stomach rumble, Heartbeat), 517683 dove (Owl), 460466 koel
(Whistling), 466652 temple bell (Speech, Clip-clop), 390202 and 148849 bells (Tuning fork, Bicycle bell), 416606 and
619263 tanpura (Guitar; Singing bowl), 712284 fireworks (Door, Slam), 750897 procession, 338317 aarti, 414140 Gaya
station, 576456 party, 459679 blanket, 481862 drag, 237391, 423811, 434145, 570788 matches (weaker), 749880 page.

Music, version B only: "Sad Trio" by Kevin MacLeod (incompetech.com), file 100 s on, levelled with two slow compressors.
Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). If B is chosen the caption's
last line carries this credit. (Sad Trio was reel four part 1's sad cue.)

## v5 sound-only cut, version C (2026-10-22), `make/radio_v6.py`

Everything as version B (`radio_v5.py`, sources above) except the music and a 7 s S7 (`v5/radio-C.wav`, timeline
`v5/timeline.json`; the A and B timeline is now `v5/timeline-AB.json`). Sad Trio is NOT in C. The S7 dove is 6 dB
louder in C so it reads over the piano.

Music: "Home Was You" by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
(https://www.scottbuckley.com.au/library/home-was-you/, file `media/music/candidates/home-was-you.mp3`). Sections used,
per `MUSIC-PLAN.md`: file 0.30 to 30.3 s (M1, S2 to S4; includes the low layer that enters at about 19.5 s, high-passed
90 Hz), file 225.80 to 231.7 s (M2, its ending piano, S6), file 0.30 to 8.0 s (M3, the same opening notes, S7). Avoided:
the accordion and percussion middle (about 64 to 200 s). This credit line goes last in the caption.

C after the storyboard re-splits R1 to R6 (2026-10-22): the S3 bowl is now a steel spoon on a steel bowl:
fs-507104_7554526.mp3, https://freesound.org/s/507104/, SieuAmThanh ("To Thep 2", a steel bowl hit), CC0, file 0.20 to
0.95 s, AST Chink 0.15, Dishes pots and pans 0.07. Rejected: 507103 (shorter, weaker), 584291 (porcelain, Breaking),
506270 (Bicycle bell), 875434 (Knock). The ladle on brass (848446) is no longer used in C.

## Radio D on the section L clock (2026-10-22), `make/radio_v7.py`

Same sources as C, plus:
- Music bed (Sourabh's pick): "Bansuri sample E bass" (raga Bhairav alap) by Prithoo, Wikimedia Commons,
  https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg , public domain (no credit required; we may name it).
  Played once from file 0 to 81.8 s (no loop), its opening (0 to 8.1 s) again over the village. The S6 tanpura (35476) is
  retuned 4 semitones up to E.
- fs-656546_9616576.mp3, https://freesound.org/s/656546/, IENBA ("Page Turn"), CC0: the flipping calendar, one of its
  four page turns per page (file 0.16, 1.66, 2.96, 4.09 s), pitch within 1 semitone, AST Scrape 0.14, Crunch 0.07 (no
  page class). Settle tap: 842183 (the old tick), softer. Rejected: 450803 (Crumpling, Tearing), 320148 (Footsteps).
- fs-865353_15375955.mp3 (already credited, S1): the faint cold breeze in the empty courtyard (EC).
- Synthesized: the faint flutter of the four low diyas in the 2024 hold.

## Radio E on the section M clock (2026-10-22), `make/radio_v8.py`

Same as D, plus the tension layer (all CC0, Freesound, fetched with a generic User-Agent):
- fs-153262_1859932.mp3, https://freesound.org/s/153262/, sankalp ("Tanpura 10"), CC0: file 20 s on, retuned from C# up 3
  semitones to E (E3, Pa B3), from the 2026 call to the flame. AST Sitar 0.67 to 0.76, Carnatic music 0.29 to 0.40.
- fs-148850_1558892.mp3, https://freesound.org/s/148850/, iluppai ("Tanpura in E"), CC0: file 2 s on, the low E2 body from
  90.73, 30 cents up to concert pitch. AST Sitar 0.78 to 0.80.
- Synthesized: the soft low pulse (55 and 110 Hz lub-dub, 58 bpm) in the last 8 s before the flame.
- Rejected: 264407 and 264442 harmonium drones (AST Mains hum 0.36 to 0.59: would read as a machine), 194435, 506312.
- The S6 tanpura from 35476 is no longer used; the old festival, breeze and flick sources as in D.

## Radio F (2026-10-22), `make/radio_v9.py`

Same sources as E (louder, swappable bed). No flash-forward: the morning courtyard from frame 0. The bag is a cheap zip
travel bag: fs-212180_140737.mp3, https://freesound.org/s/212180/, OwlStorm ("Bag Zipper"), CC0: a short tug while she
packs (file 1.72 s) and the zip pulled shut at 15.90 (file 5.32 s); AST Zipper (clothing) 0.77 to 0.94. The packing cloth
is 850704 (already credited). The drag under the charpai stays 517849 on packed earth. Rejected: 412551 (shorter, noisier).

## Radio G, section N ending (2026-10-22), `make/radio_v10.py`

Same as F up to the flame. At the flame the bansuri resolves on its own long Sa (the alap file 89.45 to 92.45 s, crossfaded
0.4 s, its decay faded over 1.4 s; public domain); the tanpura layer and pulse release over 0.4 s. New uses of credited
CC0 files: 414515 (one very soft far cracker 99.60), 438376 and 728135 (the flat through a wall, low-passed 800 Hz),
835520 at 120 s and 60 s (far crackers outside the doorway; far fireworks over the city), 864398 (the night breeze on the
bag). The aerial festival, the empty courtyard and the theme return are gone.

## Radio H, section O ending (2026-10-22), `make/radio_v11.py`

Same as G to 100.53. Then no music. New (CC0, Freesound):
- fs-830193_843915.mp3, https://freesound.org/s/830193/, Filmscore ("Wall Clock Ticking"): one continuous take from file
  0.0 s (no loop, about one tick a second; ticks at 101.59 and every 1.0 s after, in timeline.json), through the door
  (low-passed 1.5 kHz), close, receding, low under the narrator slot. AST Tick-tock 0.68, Tick 0.60, Clock 0.09.
- fs-843000_1339853.mp3, https://freesound.org/s/843000/, Paddywack0 ("Winchester Wind ambience"): a little wind, file
  13 s on, low-passed 3 kHz, very low. AST Wind 0.27 (its first 10 s read Vehicle: not used).
- 865353 (credited): the wind under the narrator slot. Rejected: 797574 (Rub, Filing), 453159 (two ticks a second),
  832492 (irregular), 181251 (Vehicle).

## Radio I (2026-10-22), `make/radio_v12.py`

As H, with the sad narrator beat (`media/voice/beats/10-narrator-sad.wav`, ElevenLabs voice) at 112.13. No new sound sources.
