# Push hook: sound sources. All CC0, no credit line needed
| File | Page | Maker | Used for (hook second) |
|---|---|---|---|
| src/fs-820061.mp3, src/fs-820062.mp3 | https://freesound.org/s/820061/ , /820062/ "Round baking tray old 1, 2" | lukemeney | the thali, 2.28 (one strike of a round steel tray, its own ring let out slower) |
| ../s6/src/fs-496187.mp3 | https://freesound.org/s/496187/ "Light Body thud (on clothing)" | JonasTisell | her landing, 2.12 |
| ../s6/src/fs-394355.mp3 | https://freesound.org/s/394355/ "bola de tenis caindo.wav" | Negraovictor | two ball bounces, 2.60 and 2.84 |
| ../s6/src/fs-579680.mp3 | https://freesound.org/s/579680/ "Tennisball_rollt" | see page | the ball rolls off, 2.88 |
| ../s3/src/fs-481075.mp3 | https://freesound.org/s/481075/ "Foley - Cotton clothes rustling" | khenshom | sleeve pulls 0.06 and 0.58, cloth of the landing |
| ../s3/src/fs-850704.mp3 | https://freesound.org/s/850704/ "Soft Fabric Rustle 2" | IENBA | her hand torn off the sleeve, 1.30 |
r6 adds (licence pages read 2026-12-21, CC0): src/fs-871017.mp3 https://freesound.org/s/871017/ "dragging chair on concrete floor, wide room 05", funkysandwich: the chair leg, 1.23. src/fs-789041.mp3 https://freesound.org/s/789041/ "Various_Fabric_Cloth_Foley", Mediasaur, with fs-496187: the shove, 1.43. src/fs-641386.mp3 https://freesound.org/s/641386/ "Foot Skid on Wood 01", WhiteFire43, and src/fs-197404.mp3 https://freesound.org/s/197404/ "Footsteps, Tile, Male Barefoot, Scuffs", SpliceSound: her feet, 1.54. Times in the table are r5's; r6's are in `cues-r6.json`.

r7 (`cues-r7.json`) adds src/fs-677152.mp3 https://freesound.org/s/677152/ "Chair Creak.wav", Specttrix, CC0 (page read 2026-12-21): the chair, 1.46. fs-789041: the cloth of the push, 1.72. fs-197404: two stumbling steps, 1.95 and 2.10. Out again: fs-871017, fs-641386 and the body hit in the push.

Voices and both breaths: ElevenLabs (`takes/`, his breath `../s5/takes/beta-saans-3.mp3`). Room and crickets: scene 5's. The other files in `src/` were heard and not used.
Rebuild: `bash ../s6/run.sh build_push.py <new tag>`; `build_push.py` is r7, `build_push_r6.py` and `build_push_r5.py` the older ones; check: `check_push.py`, `loudest.py`.
