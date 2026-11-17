# Thoda Waqt Scene 4: sound credits

All sounds are CC0 (public domain dedication) from Freesound, high-quality mp3 previews downloaded with a generic
User-Agent (2026-11-17). No credit is legally required; listed for the record. Each was checked with the AST classifier
(`../S1/ast_check.py`, 2 s windows) and only stretches whose labels fit were used. No ElevenLabs (no voices in Scene 4).

Music (`S4-FINAL-music.wav`, `mix_s4.py`): "Simple Duet" Kevin MacLeod (incompetech.com), licensed under Creative
Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/ (continued from Scene 3, see
`../S3/CREDITS.md`). The credit line goes in the caption.

| File | Source | Author ("title") | Licence | Used for (`mix_s4.py`) |
|---|---|---|---|---|
| sfx/src/fs-690626_15050538.mp3 | https://freesound.org/s/690626/ | Audiobaaz911 ("North India Countryside Birds chirping") | CC0 | 1. DAY birds through the window (file 44 s on: chirps, few squawks), thinning into dusk |
| ../S3/sfx/src/fs-404900_3288322.mp3 | https://freesound.org/s/404900/ | ("Exterior Residential Area Ambiance Bangalore India") | CC0 | 1. far city traffic by day (file 92 s on, low-passed 2.4 kHz) |
| sfx/src/fs-876449_14047045.mp3 | https://freesound.org/s/876449/ | ("Bells at a Hindu temple 3") | CC0 | 2. one far temple bell at 2.0 (its last strike, file 12.83 s, and the long ring) |
| ../S3/sfx/src/fs-482687_6996854.mp3 | https://freesound.org/s/482687/ | ("Night time crickets, distant dogs and traffic ambience") | CC0 | 3. crickets from 2.5 (file 16 s on, high-passed 1.5 kHz: no frogs; Scene 3's night in this room) |
| sfx/src/fs-460466_923357.mp3 | https://freesound.org/s/460466/ | ramblinglibrarian ("Koel-01-44k", an Asian koel) | CC0 | 4. one koel call on the bloom (file 2.10 to 2.90 s) |
| ../S3/sfx/src/fs-689356_1661766.mp3 | https://freesound.org/s/689356/ | felix.blume ("City neighborhood ambiance ... at dusk") | CC0 | Scene 3's dusk street continued under the in-dissolve (file 68 s); 5. the stall lead into Scene 5 (file 116 s on) |
| ../S3/sfx/src/fs-627045_5843132.mp3 | https://freesound.org/s/627045/ | ("Boiling water and pouring tea") | CC0 | Scene 3's kettle continued (file 108 s); 5. the kettle leading into Scene 5 (file 124 s on, "Boiling") |
| ../S3/sfx/src/fs-828204_9616576.mp3 | https://freesound.org/s/828204/ | ("Small Motorbike Passing By") | CC0 | Scene 3's 3F scooter tail, faded under the in-dissolve |

Downloaded and rejected: 466652 Indian temple bell (speech throughout), 271627 two temples' bells (continuous ringing,
too busy for "one far bell"), 451946 crickets (an owl every 10 s), 502907 crickets (not needed). Deleted.

## v2 (`mix_s4_v2.py`, `S4-v2-FINAL-music.wav`, 2026-11-17)

Same music and the same CC0 files as above (birds 690626, traffic 404900, crickets 482687, koel 460466, the stall
689356 + 627045, Scene 3's tail), plus:

| File | Source | Licence | Used for |
|---|---|---|---|
| ../S2/sfx/src/fs-844678_12896641.mp3 | https://freesound.org/s/844678/ roisin.gleeson ("RAINShower ... bedroom window open") | CC0 | the monsoon rain of this room (file 40 s on), off as the glass dries |
| (code) | `thunder()` in mix_s4_v2.py: filtered brown noise with a rumbling envelope | own | one far low thunder roll on the first rain night |
| (code) | `wind_rustle()`: band-passed noise + short bright grains | own | the dry wind and leaf rustle as the leaves fall |
| (code) | `swell()`: band-passed noise sweeping 300 Hz to 3 kHz + air | own | the time-lapse swell, stopping at the landing |

The temple bell of v1 is not used in v2.
