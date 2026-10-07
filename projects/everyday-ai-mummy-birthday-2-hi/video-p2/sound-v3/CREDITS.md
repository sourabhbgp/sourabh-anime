# Sound v3: sources

Nothing new was downloaded. Every new sound in v3 is synthesized by our own code, so it is ours (no licence needed;
treat as CC0).

| Sound | Where | Made by |
|---|---|---|
| Ceiling fan that drifts (her room, S1 until the crash) | `room.py` `fan()` | seeded pink noise, band 220 Hz to 2.6 kHz, blade swish wandering 2.6 to 3.3 Hz, level drift |
| Night air (his room, the hall) | `room.py` `air()` | seeded pink noise, low-passed (900 / 650 Hz), slow level drift |
| Far crickets through a window (her room, his room) | `room.py` `crickets()` | seeded sine chirps 4.1 to 4.9 kHz, random groups and gaps |
| Far vehicles passing (3 one-shots) | `room.py` `vehicle()` | seeded pink noise swell, 60 Hz to 1.1 kHz, panned across |
| Room impulse responses (bedroom RT60 0.40 s, hall 0.70 s) | `build.py` `make_ir()` | the draft's numpy recipe (`docs/research/sound-skill-draft.md` B.3) |

Everything else (voices, foley, music) comes unchanged from the scene stems; their credits stay in each scene's
`sfx/CREDITS.md` and the reel's music credit.
