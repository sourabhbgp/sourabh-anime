# Thoda Waqt Scene 3: sound credits

All sounds are CC0 (public domain dedication) from Freesound, downloaded as the site's high-quality mp3 previews with a
generic User-Agent (2026-11-17). No credit is legally required; listed for the record. Each was checked with the AST
classifier (`../S1/ast_check.py`, `../S2/sfx/onsets.py`) and only stretches whose labels fit were used.

Music (`S3-FINAL-music.wav`, `mix_s3_music.py`, cue sheet `MUSIC.md`): "Simple Duet" Kevin MacLeod (incompetech.com),
licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/
(https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100074). The credit line goes in the caption.

Voices: ElevenLabs (our subscription), voices only: MUMMY (Kahani), BETA (Chinku), GIRL (Srishti J), and two new cast
keys FRIEND_A (Raju) and FRIEND_B (Bunty) (`brand/voice/cast.json`, `friend-cast/`, `takes/README.md`). The memory line
is GIRL's approved Scene 1 take (`../S1/voice/05-girl.wav`); his long breath, held breath and catch are his own approved
Scene 1 and 2 non-verbal takes (`../S1/breath/seg/ba4.wav`, `../S2/breath/in1.mp3`, `../S1/voice/cry.wav`). No ElevenLabs
sound effects or music.

| File | Source | Author ("title") | Licence | Used for (`mix_s3.py`) |
|---|---|---|---|---|
| sfx/src/fs-398860_7631926.mp3 | https://freesound.org/s/398860/ | ("Rural, Terrace, afternoon ambience, light wind, leaves rustle, birds with distant loudspeaker") | CC0 | 3A: the afternoon birds outside his window (file 5 s on, high-passed, the window side) |
| sfx/src/fs-536520_8268006.mp3 | https://freesound.org/s/536520/ | ("Pressure cooker whistle .m4a") | CC0 | 3A: one far cooker whistle from another house under the dissolve (1.6 to 2.55 s, band-limited) |
| sfx/src/fs-382643_4297074.mp3 | https://freesound.org/s/382643/ | ("Ceramic Plate Set Down.wav") | CC0 | 3A: the plate set on the desk (10.55 s, darkened) |
| ../S2 fs-175435 (Bangles.wav), fs-575517 (Barefeet on tile), fs-481075 (Cotton clothes rustling) | see `../S2/CREDITS.md` | | CC0 | her bangles and bare steps away (3A); cloth as his head goes back (3B); the blanket (3E) |
| sfx/src/fs-482687_6996854.mp3 | https://freesound.org/s/482687/ | ("Night time crickets, distant dogs and traffic ambience.WAV") | CC0 | 3B: the faintest far crickets (48 dB under speech) |
| sfx/src/fs-705299_1661766.mp3 | https://freesound.org/s/705299/ | felix.blume ("Dogs barking far with echo in a small village at night") | CC0 | 3B: one far dog under the dissolve (20.4 s) |
| sfx/src/fs-332713_2884593.mp3 | https://freesound.org/s/332713/ | ("Tap.flac") | CC0 | 3B: his thumb on the screen as the message stops |
| sfx/src/fs-791870_15708273.mp3 | https://freesound.org/s/791870/ | ("Phone drop on floor tiles") | CC0 | 3B: the phone onto the tiles (soft, darkened) |
| sfx/src/fs-404900_3288322.mp3 | https://freesound.org/s/404900/ | ("Exterior Residential Area Ambiance Bangalore India") | CC0 | 3C: the tea stall street (crows, vehicles, far voices; file 36 s on); 3D: a far street (84 s on, dark) |
| sfx/src/fs-627045_5843132.mp3 | https://freesound.org/s/627045/ | ("Boiling water and pouring tea.mp3") | CC0 | the stall's kettle on the boil, with a road behind (file 86, 98, 104 s on), 3C, 3D, 3F |
| sfx/src/fs-450702_612689.mp3 | https://freesound.org/s/450702/ | ("scooters pass by slow and medium speed.flac") | CC0 | 3C: one scooter passing in the wide (21 s, panned left to right) |
| sfx/src/fs-581138_4891278.mp3 | https://freesound.org/s/581138/ | ("sliding glass on wood.wav") | CC0 | 3C: the glass sliding along the plank |
| sfx/src/fs-497946_10783560.mp3 | https://freesound.org/s/497946/ | ("4) Glass clinking.WAV") | CC0 | 3C: the faint touch as his fingers close round the glass |
| ../S2 fs-508976 | https://freesound.org/s/508976/ | SoundEnsemble ("ATMO JAIPUR morning birds from balcony") | CC0 | 3D: morning birds (file 18 s on) |
| ../S2 fs-844678 | https://freesound.org/s/844678/ | roisin.gleeson ("RAINShower ... light shower that shortly dwindles..., bedroom window open") | CC0 | 3E: the rain starting and growing (file 15 s on: the shower's real beginning), the same room as Scene 2's drizzle |
| sfx/src/fs-689356_1661766.mp3 | https://freesound.org/s/689356/ | felix.blume ("City neighborhood ambiance with far traffic, road hum, birds at times at dusk") | CC0 | 3F: the dry dusk street, birds settling (file 64 s on) |
| sfx/src/fs-828204_9616576.mp3 | https://freesound.org/s/828204/ | ("Small Motorbike Passing By") | CC0 | 3F: one scooter passing on the road |

Rejected on the AST check: 613147 night room (speech throughout), 352865 kettle (reads as a
ratchet), 214901 Bangalore rain (reads as pink noise, waterfall) and 854581 rain on windows (very quiet, door and pop labels), 513273 rain starting
(vehicles and doors), 420440 plates (wood knocks), 404903 comforter (slams), 388454 bed (too quiet, speech), 469297
taps (beeps), 584126, 249567 crows (too many crows for under a line), 451944, 612272 (speech, music). Deleted.

Edits (all ours): trims, filters, fades, panning, slow random gain drift, the phone-speaker band and grit, one
synthesized small-bedroom reverb (Scene 2's), a short open-air slap at the stall, a long dark tail on the memory line,
a seeded very low room air layer.
