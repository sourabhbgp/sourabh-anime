# Reel 16 scene 5 "The bat comes down": sound sources. All CC0, no credit line needed in the caption
Freesound HQ previews; new licence pages read on 2026-12-21 (CC0 1.0). Times are scene seconds. No music in this scene.

| File | Source | Author | Use |
|---|---|---|---|
| ../s3/src/fs-656629.mp3 | https://freesound.org/s/656629/ "Room tone, house, night." | Lublb | the room, running on from scene 4 |
| ../s3/src/fs-451946.mp3 | https://freesound.org/s/451946/ (crickets, India) | kyles | thin crickets, file 1 s on (not the part in scene 3), the owl cut out |
| src/fs-569388.mp3 | https://freesound.org/s/569388/ "doing the dishes.wav" | MarleneAyni | far vessels, once, 0.53 |
| ../s1/src/fs-368654.mp3 | https://freesound.org/s/368654/ "Metal object sliding on wood surface" | dynamique | the bat off the almirah, 6.03 (file 28.92 s, not the part in scene 1) |
| src/fs-735435.mp3 | https://freesound.org/s/735435/ "Wooden_Stick_Put Down" | maatre | the light tick 6.65; the toe on the tile 8.05 |
| ../s2r3b/src/fs-828204.mp3 | https://freesound.org/s/828204/ "Small Motorbike Passing By" | IENBA | a far two-wheeler, 6.84 to 8.57 (another part than in scene 2, two semitones lower) |
| ../s3/src/fs-481075.mp3 | https://freesound.org/s/481075/ | khenshom | her palms on the grip, 12.36 |
| src/fs-734598.mp3 | https://freesound.org/s/734598/ "Leather - Creak, soft" | Vrymaa | the grip's small creak, 13.74 |

Voices: ElevenLabs (our plan), voices only, eleven_v4, voices from `brand/voice/cast.json`; every take and its cost in `takes/log.jsonl`. The breaths and the yawn are voice takes. No sound effect comes from ElevenLabs.
Rebuild: `build_s5.py`, checks `../s3/check345.py s5`.

## Round 2 mix (`s5-r2.wav`, 2026-12-21): what changed
| File | Source | Author | Use |
|---|---|---|---|
| src/fs-590171.mp3 | https://freesound.org/s/590171/ "Creaking in Room 8.wav" (CC0 1.0, page read 2026-12-21) | Greg_Surr | his chair as he gets up, 7.51 (file 0 to 0.50 s) |
| ../music/src/schubert-d959-andantino-pitman.flac | as in ../s4/CREDITS.md, public domain | Schubert; Paul Pitman | runs on from scene 4: file 61.57 to 63.54, then 78.41 on |

Vessels now 0.64 to 4.20 (file 4.25 s on); her sleeves 6.84 from fs-481075; the two-wheeler (fs-828204) is out. Rebuild: `build_s5_r2.py`, checks `../s3/check_r2.py s5`, piano level `../s3/curve_r2.py`.

## Round 3 mix (`s5-r3.wav`, 2026-12-21, plan round 4)
Out: the chair (fs-590171), the bat off the almirah (fs-368654), tick and toe (fs-735435), the grip creak (fs-734598). Left: room, crickets, vessels, her sleeves 7.80, her palms 14.45, the Schubert. Rebuild: `build_s5_r3.py`, checks `../s3/check_r3.py s5`.
