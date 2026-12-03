# Reel 13 "Poora": sound credits

Every sound file used in the reel, its source and licence. Licences checked on each source page on 2026-12-01.
Files are Freesound HQ previews in `media/s1/src/freesound/` (named `fs-<id>_<user id>-hq.mp3`).

## Scene 1 (classroom, 0:00 to 0:28), built by `sound/s1/build_s1.py`

| File | Source | Author ("title") | Licence | Used for |
|---|---|---|---|---|
| fs-739413_6617261-hq.mp3 | https://freesound.org/s/739413/ | om.satalkar ("Packing a Traditional Indian Steel Tiffin Box") | CC0 | the two side clips (file 4.02 s, 10.36 s) and the steel lid lifting (file 5.90 s), shot 1 |
| fs-739264_5287430-hq.mp3 | https://freesound.org/s/739264/ | Sadiquecat ("WD-40 less than half Full - Finger rub slide 1") | CC0 | his fingertips pushing the burnt part across the steel, shot 6 (file 0.05 and 0.80 s, softened) |
| fs-810879_13973196-hq.mp3 | https://freesound.org/s/810879/ | Vrymaa ("Interior Rain") | CC0 | rain on the classroom windows (file 6 s on, one unlooped stretch) |
| fs-451152_612689-hq.mp3 | https://freesound.org/s/451152/ | kyles ("rain light on tin roof soft.flac") | CC0 | rain on the tin roof (file 3 s on) |
| fs-684933_1661766-hq.mp3 | https://freesound.org/s/684933/ | felix.blume ("Canteen atmosphere in primary school with some children hubbub while eating and woman voice") | CC0 | far classroom murmur (file 150 s on, a stretch without the woman's voice); the group's tiffins and spoons (file 200 s on) |
| fs-870614_18412227-hq.mp3 | https://freesound.org/s/870614/ | CHallSmith ("Children Laugh in Classroom") | CC0 | the class laughing with the bully (file 0 to 4.2 s) |
| fs-480708_2524442-hq.mp3 | https://freesound.org/s/480708/ | craigsmith ("R08-33-Pre-Teens Talking and Laughing.wav") | CC0 | classmates talking and laughing at one desk, far, words filtered out (file 8 s on) |
| fs-675111_2524442-hq.mp3 | https://freesound.org/s/675111/ | craigsmith ("S10-31 Small group of children laughing.wav") | CC0 | one bigger laugh at their desk (file 8.4 s) |
| (code) | `room_glue` in build_s1.py: seeded noise, 60 to 900 Hz, slow drift | own | faint room glue under the beds |
| (code) | `make_ir()` classroom impulse response, RT60 0.65 s | own | the shared classroom room on voices and foley |

## Music (PLACEHOLDER, Scene 1 only; the reel's score is chosen later)

| File | Source | Licence | Caption credit if it stays |
|---|---|---|---|
| media/s1/src/music/km-At Rest.mp3 | https://incompetech.com (Kevin MacLeod, "At Rest") | CC BY 4.0 | Music: "At Rest" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |

## Voices

ElevenLabs (Sourabh's Starter plan): `voice/s1/bully-1.mp3` (BULLY, take 1 of 2) and `voice/s1/son.mp3` (SON, take c).

## Scene 2 (classroom, day two, 0:28 to 0:54.5), built by `sound/s2/build_s2.py`

Licences checked on each Freesound page on 2026-12-02 (all CC0 1.0). New files are in `media/s2/src/freesound/`.
Scene 1's files above are reused: the tiffin (fs-739413: clips at file 4.02 and 10.36 s, lid lift 5.90 s, and now the
lid pressed shut at file 8.85 s), the window rain (fs-810879, file 35 to 45.6 s, continuing Scene 1 through the transition), the tin roof rain
(fs-451152, file 32 to 47 s, continuing), the canteen murmur (fs-684933, file 179 s on, continuing).

| File | Source | Author ("title") | Licence | Used for |
|---|---|---|---|---|
| fs-455673_612689-hq.mp3 | https://freesound.org/s/455673/ | kyles ("chair wood old push slide across concrete floor scrape.flac") | CC0 | KID2's bench pushed back as he stands, shot 3 (file 6.45 to 6.95 s) |
| fs-708220_15366717-hq.mp3 | https://freesound.org/s/708220/ | Bathulile231236 ("Chewing") | CC0 | his small dry chew of the burnt bite, shot 5 (file 2.0 to 3.7 s) |
| fs-188212_1480854-hq.mp3 | https://freesound.org/s/188212/ | SpliceSound ("Group of children laughing, jeering.wav") | CC0 | the class laughing at him, shot 4 (file 1.7 to 8.7 s, words filtered out) |
| fs-807751_4094595-hq.mp3 | https://freesound.org/s/807751/ | o_ultimo ("Classroom Kids laughing out loud") | CC0 | a second cluster of kids laughing on the left, shot 4 (whole file, 2.3 s) |
| fs-392304_5902878-hq.mp3 | https://freesound.org/s/392304/ | BonnyOrbit ("Rain recorded inside with open window.WAV") | CC0 | the window rain bed from 10.6 s (file 68 s on) and the close rain at the barred window, shot 6 (file 41 to 48.5 s) |
| (code) | `room_glue` in build_s2.py (seed 14) and the same `make_ir()` classroom as Scene 1 | own | faint room glue; shared classroom room |

Downloaded and rejected (not in the mix): fs-173940, fs-832998 (scrapes), fs-581231, fs-235905, fs-852394 (chews),
fs-416703 (has a baby cry), fs-451447 (street, horns), fs-428605 (rain on a metal ledge: AST reads "Engine"),
fs-637784, fs-399824, fs-475473 (reads "Tick-tock"), fs-824738 (rain stretches read "Tick", "Vehicle").

The music in Scene 2 is the same placeholder as Scene 1 ("At Rest", Kevin MacLeod, CC BY 4.0), continuing through the
transition from file 28.70 s (Scene 2 itself from 29.70 s).

## Day-two transition (between the scenes, 0:28.0 to 0:29.0), built by `sound/s2/build_s2.py`

1.0 s over the empty classroom (`s1anim/day2_transition.py`). Scene 1's beds (window rain, tin roof rain, murmur, room
glue) run on sample for sample, so Scene 2's beds now read 1.0 s later in each file (window rain file 35 s on, roof
32 s on, murmur 179 s on). Licence checked on the Freesound page on 2026-12-02.

| File | Source | Author ("title") | Licence | Used for |
|---|---|---|---|---|
| fs-580573_4762007-hq.mp3 (in `media/s2/src/freesound/`) | https://freesound.org/s/580573/ | Kriaa ("School bell.wav", described "Old style Indian school bell") | CC0 | the far school bell, three strokes at transition 0.10, 0.35 and 0.83 s (file 2.0 to 3.25 s), tail faded out by Scene 2 0.55 s |

Looked at and not used: fs-547703 "ghantee-10" and fs-274316 "Ghanta" (temple and puja bells, wrong place),
fs-200318 "Hand Bell" (Western dinner bell), fs-882928 (electric bell).

Voices (ElevenLabs): `voice/s2/bully-t2.mp3` (BULLY, take 2) and `voice/s2/kid2-t1.mp3` (KID2, take 1).

## Scene 3 (home kitchen before dawn, 0:55.5 to 1:37.1 in the joined preview), built by `sound/s3/build_s3.py`

Licences read on each Freesound page on 2026-12-02 (all CC0 1.0). Files in `media/s3/src/freesound/`. Scene 1's
tiffin (fs-739413, file 5.90 to 6.20 s, muffled) is reused for the steel box settling inside the cloth.

| File | Source | Author ("title") | Licence | Used for |
|---|---|---|---|---|
| fs-557376_6652872-hq.mp3 | https://freesound.org/s/557376/ | khenshom ("Rain sounds from a first floor window in city building at night") | CC0 | the rain outside, file 60.0 s on: one layer through the wall and shut window (dark), one through the open door (brighter, from the door opening and again in S3-07) |
| fs-450798_612689-hq.mp3 | https://freesound.org/s/450798/ | kyles ("gas stove burner light, burn, and switch off close.wav") | CC0 | the gas flame on high (file 3.0 to 32.3 s, then 39.0 s on; the ignition and a voice in the file are left out) |
| fs-538705_10740496-hq.mp3 | https://freesound.org/s/538705/ | JoshvanHansen ("Oil cooking on pan FOODCook.wav") | CC0 | the pan frying on the high flame (file 3.0 s on; file 15.2 to 20.2 s in S3-07) |
| fs-814857_17582677-hq.mp3 | https://freesound.org/s/814857/ | MorenaLuz ("Old.Wooden.Door.Open.and.Close") | CC0 | the old wooden door's hinge squeak (file 3.6 to 5.3 s): as he appears (S3-01b) and, closer, as he leaves (S3-07) |
| fs-481075_6652872-hq.mp3 | https://freesound.org/s/481075/ | khenshom ("Foley - Cotton clothes rustling - Fabric movement sound.wav") | CC0 | the gamchha bundle rustling as she holds it out (file 1.75 to 3.05 s) |
| fs-712585_365075-hq.mp3 | https://freesound.org/s/712585/ | dalexgray ("tying_cloth_blindfold") | CC0 | his hands closing on the knot (file 0.0 to 1.15 s; the cloth snap after it left out) |
| fs-646777_11830391-hq.mp3 | https://freesound.org/s/646777/ | pbimal ("churaa-01.flac") | CC0 | her glass bangles touching once as she reaches for his cheek |
| (code) | `room_glue` in build_s3.py (seed 15) and `make_ir()` kitchen room (RT60 0.4 s) | own | faint room glue; the shared kitchen room on voices and foley |

Downloaded and rejected (deleted, not in the mix): fs-260448 and fs-342637 (burners: ignition pops, "Vehicle"),
fs-575514 and fs-709951 (sizzles: "Boiling", "Cowbell/Glass"), fs-275471 (door: AST "Music/Violin/Meow"), fs-402464
(door creak: AST "Domestic animals" in the mix), fs-342901 (rain behind a closed window: traffic, "Engine"), fs-516528
(rain in a single-storey building: "Tick-tock", "Clip-clop"), fs-175435 (bangles: "Jingle bell"), fs-644385 (stove
being lit: too quiet).

Music in Scene 3: the same placeholder ("At Rest", Kevin MacLeod, CC BY 4.0), running on from Scene 2 (file 56.20 s
to 97.80 s). Voices (ElevenLabs, approved QA set): `voice/s3/v2/maa1-maa-c.mp3`, `maa2-maa-c.mp3`, `maa5-maa-a.mp3`
(MAA), `boy3-single-f.mp3`, `boy4-single-e.mp3` (BOY).

## Scenes 4 to 6 (second half, reel 1:20.0 to 2:08.5), built by `sound/half2/build_half2.py`

Licences read on each Freesound page on 2026-12-02 (all CC0 1.0). New files are in `media/half2/src/freesound/`.
Reused from earlier scenes: the tiffin (fs-739413: lid seal 5.90 to 6.08 s, lid lift 5.90 to 6.45 s, the same lid as
Scenes 1 and 2), the chew (fs-708220, file 2.0 to 3.1 s, Scenes 4 and 6), the cotton rustle (fs-481075, file 1.75 to
2.75 s, the bully sitting back), the canteen murmur (fs-684933, file 207 s on in Scene 4 and 255 s on in Scene 6, far
class chatter), the gas burner (fs-450798, file 1.0 s on: valve, ignition, flame in Scene 5), the frying pan
(fs-538705, file 6.0 to 15.3 s, a soft sizzle in Scene 5). Scene 3's kitchen beds run on 0.6 s past 1:20.0 and fade
out in the white dissolve.

| File | Source | Author ("title") | Licence | Used for |
|---|---|---|---|---|
| fs-455671_612689-hq.mp3 | https://freesound.org/s/455671/ | kyles ("ceiling fan high speed smooth.flac") | CC0 | the classroom ceiling fan, Scenes 4 and 6 (file 4.0 s on and 27.0 s on) |
| fs-383160_4298084-hq.mp3 | https://freesound.org/s/383160/ | BeeProductive ("House sparrow.wav") | CC0 | sparrows outside the barred window, Scenes 4 and 6 (file 2.0 s on and 32.0 s on) |
| fs-249567_2474372-hq.mp3 | https://freesound.org/s/249567/ | Calcuttan ("Crows of Calcutta") | CC0 | one far crow outside the window in the white dissolve into Scene 4 (file 0.55 to 1.75 s) |
| fs-432062_7455632-hq.mp3 | https://freesound.org/s/432062/ | naturenotesuk ("Ticking wind-up clock") | CC0 | Maa's wind-up clock, Scene 5 (file 20.0 s on) |
| fs-740092_14631530-hq.mp3 | https://freesound.org/s/740092/ | FOSSarts ("turning on gas stove 2") | CC0 | the knob's click (file 0.42 to 0.75 s) |
| fs-640672_2397507-hq.mp3 | https://freesound.org/s/640672/ | itinerantmonk108 ("clicking kitchen tongs.wav") | CC0 | the chimta pinching the paratha's edge (file 1.33 to 1.56 s) |
| fs-660703_11519060-hq.mp3 | https://freesound.org/s/660703/ | bruno.auzet ("turning buckwheat pancakes.wav") | CC0 | the paratha landing on the tawa after the flip (file 2.36 to 2.70 s) |
| (code) | `glue_of()` in build_half2.py (seeds 16, 17) and `make_ir()` classroom (RT60 0.65 s) and kitchen (0.4 s) | own | faint room glue; the shared rooms |

Downloaded and not used (not in the project): fs-470591 (old ceiling fan: AST "Engine", "Heavy engine"), fs-706495
(sparrow flock, too dense), fs-136259 (single crow), fs-131943 and fs-535268 (clocks: the first quieter, the second
irregular), fs-687012 and fs-751151 (stove ignitions: AST "Vehicle", "Engine"), fs-660562 (tongs: AST "Speech", "Gasp").

Music: the same placeholder ("At Rest", Kevin MacLeod, CC BY 4.0), running on from the first half (file 80.70 s to
129.20 s). Voices (ElevenLabs, approved 2026-12-02): `voice/s456/takes/s4bully-e.mp3` (BULLY), `s4boy-e.mp3`,
`voice/s456/s6v3/takes/s6l1-v3h.mp3`, `s6l2-v3b.mp3`, `s6l3-v3a.mp3` (BOY, LEADKID).
