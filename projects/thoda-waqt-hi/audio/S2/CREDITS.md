# Thoda Waqt Scene 2: sound credits

All sounds are CC0 (public domain dedication) from Freesound, downloaded as the site's high-quality mp3 previews with a
generic User-Agent (2026-11-16). No credit is legally required; listed for the record. Each was checked with the AST
classifier (`../S1/ast_check.py`, `sfx/onsets.py`) and only the stretches whose labels fit were used.

Voices: ElevenLabs (our subscription), cast keys MUMMY (Kahani, her line and her one breath) and BETA (Chinku, his
breath and swallow, `breath/`), voices only. His two muffled catches are Scene 1's approved cry take
(`../S1/voice/cry.wav`, the same two catches), darker. No ElevenLabs sound effects or music.

| File (`sfx/src/`) | Source | Author ("title") | Licence | Used for (`mix_s2.py`, `foley.py`) |
|---|---|---|---|---|
| fs-844678_12896641.mp3 | https://freesound.org/s/844678/ | roisin.gleeson ("RAINShower ... light shower that shortly dwindles to running water through gutters, bedroom window open") | CC0 | the thin drizzle through the window, picture left (file 148 s on, the dwindled part), one unlooped stretch |
| fs-637774_612689.mp3 | https://freesound.org/s/637774/ | kyles ("rain after drips roof and birds") | CC0 | the drips from eaves and roof, faint far birds in it (file 2 s on), one unlooped stretch |
| fs-508976_3662372.mp3 | https://freesound.org/s/508976/ | SoundEnsemble ("ATMO JAIPUR morning birds from balcony") | CC0 | one far crow right after the cut (file 63 s, 1 s, band-limited) |
| fs-197404_1480854.mp3 | https://freesound.org/s/197404/ | SpliceSound ("Footsteps, Tile, Male Barefoot, Scuffs") | CC0 | her four bare steps outside the shut door (heard through the door) |
| fs-575517_9771749.mp3 | https://freesound.org/s/575517/ | snapssound ("Barefeet on tile") | CC0 | her four bare steps into the room |
| fs-175435_3263046.mp3 | https://freesound.org/s/175435/ | breglad15 ("Bangles.wav") | CC0 | her bangles moving as she walks; the one bangle as her hand lifts |
| fs-646777_11830391.mp3 | https://freesound.org/s/646777/ | pbimal ("churaa-01") | CC0 | the one bangle click as she pushes the door fully open |
| fs-144824_2580450.mp3 | https://freesound.org/s/144824/ | Zabuhailo ("doorLatch.wav") | CC0 | the latch |
| fs-125310_296888.mp3 | https://freesound.org/s/125310/ | alienistcog ("wooden-door-creak-slow") | CC0 | the hinge, door to half and door fully open (two stretches of one slow creak, file 28.5 to 30.05 s) |
| fs-783802_12896641.mp3 | https://freesound.org/s/783802/ | roisin.gleeson ("FOL_Bed_Creak_Wooden-Bed-Frame_Cloth_MONO") | CC0 | the wooden bed creaking as she sits |
| fs-481075_6652872.mp3 | https://freesound.org/s/481075/ | khenshom ("Foley - Cotton clothes rustling") | CC0 | cloth: his turn, her sari as she sits, him folding into her |

Rejected on the AST check: 384971 and 180948 gutter drips (read as a clock ticking), 553251 door squeak (a long
siren-like squeal), 614628, 459138 and 530579 steps (speech in the take or snaps), 452296 drips (speech at 35 s),
753558 far traffic (speech throughout). Unused downloads were deleted.

Edits (all ours): trims, filters, fades, panning, slow random gain drift, one synthesized small-bedroom reverb on every
sound in the room, a seeded very low room air layer.

## Music

Scene 1's track, carried over: "Snehithane (Reprised Version)" by Varun Sunil (`../S1/music-cands/11-ref-harrykehl-PRIVATE.wav`).
**NOT licensed to us** (the open item in `../S1/FINAL.md`). Version A uses only Scene 1's ring-out; version B also
re-uses the track's opening under Scene 2. Whatever replaces it in Scene 1 replaces it here.

## Music proposal M1 to M3 (`mix_s2_music.py`, brief AUDIO-BRIEF-S2-MUSIC.md)

Licensed tracks from Scene 1's researched list (`../S1/music-cands/`, licences read on each track's page, see
`CANDIDATES.md` there), cut and mixed under our voices. Only the one Sourabh picks goes in the caption (last line).

| Version | Track (file, part used) | Licence | Credit line |
|---|---|---|---|
| M1 (pick) | "Trio for Piano, Cello, and Clarinet", Kevin MacLeod (`03-trio-piano-cello.mp3`, 33.0 to 55.4 s) | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100033 | Music: "Trio for Piano, Cello, and Clarinet" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| M2 | "Bittersweet", Kevin MacLeod (`08-bittersweet.mp3`, 84.0 to 106.4 s) | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1700004 | Music: "Bittersweet" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| M3 | "Helena's Lament", Shane Ivers (`05-helenas-lament.mp3`, 32.95 to 55.4 s) | CC BY 4.0, https://www.silvermansound.com/free-music/helenas-lament | Music: "Helena's Lament" by Shane Ivers - https://www.silvermansound.com (CC BY 4.0) |

The 0 to 5 s ring-out in M1 to M3 is still Scene 1's unlicensed track (as version A); it changes with Scene 1's music.
If Scene 1 moves to a licensed track, the credit line covers both scenes when it is the same track.
