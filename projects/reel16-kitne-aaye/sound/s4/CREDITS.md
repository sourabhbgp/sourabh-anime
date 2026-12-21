# Reel 16 scene 4 "The second try": sound sources. Effects CC0, music public domain, no credit line needed in the caption
Freesound HQ previews; new licence pages read on 2026-12-21 (CC0 1.0). Times are scene seconds.

| File | Source | Author | Use |
|---|---|---|---|
| ../music/src/schubert-d959-andantino-pitman.flac | https://commons.wikimedia.org/wiki/File:Schubert_-_Piano_Sonata_No._20_in_A_major,_D959_-_II._Andantino_(Paul_Pitman).flac | Schubert; Paul Pitman, Musopen, public domain | file 49.87 to 60.4 s, unbroken, 5.80 to 16.34 |
| ../s3/src/fs-656629.mp3 | https://freesound.org/s/656629/ "Room tone, house, night." | Lublb | the room, running on from scene 3 |
| src/fs-854272.mp3 | https://freesound.org/s/854272/ "Birds dusk chorus" | ali.g | evening birds settling, file 10 s on, soft from 5.2, gone by 16.4 |
| ../s2v5/src/fs-634978.mp3 | https://freesound.org/s/634978/ "Couple of kids playing. Distant traffic. Birds (ST)" | tferrino | children far off, file 24 s on (not the part in scene 2), gone by 4.5 |
| ../s2v5/src/fs-505487.mp3 | https://freesound.org/s/505487/ "Knitting with Metal Needles" | HanulSkyGirl | 14 different needle clicks, none of them used in scene 2 |
| src/fs-154785.mp3 | https://freesound.org/s/154785/ "Sitting Down On Couch.wav" | jpkweli | the cushion, 4.90; springing back, 15.13 |
| ../s3/src/fs-481075.mp3, fs-850704.mp3 | as in ../s3/CREDITS.md | khenshom; IENBA | cloth, 5.20 and 11.47 |

Optional, polite credit: `Music: Schubert, Andantino D959, played by Paul Pitman (Musopen, public domain)`
Voices: ElevenLabs (our plan), voices only, eleven_v4, voices from `brand/voice/cast.json`; every take and its cost in `takes/log.jsonl`. The breaths and the yawn are voice takes. No sound effect comes from ElevenLabs.
Tried, not used: src/fs-849892.mp3 (a squeezed cushion, too faint). Rebuild: `build_s4.py`, checks `../s3/check345.py s4`.

Round 2 mix (`s4-r2.wav`): same sources; the piano no longer fades, it runs on into scene 5 (file 49.87 to 61.57 in this scene). Rebuild: `build_s4_r2.py`.

Round 3 mix (`s4-r3.wav`): same sources, one new voice line ("Result aaya, beta?"). Rebuild: `build_s4_r3.py`.
