# Reel 14 Darwaza, scene 4 "Far away" sound cues (r6, `mix_s4_r6.py`)

Every source is Freesound **CC0** (public domain dedication, no credit required; listed for the record), HQ mp3
previews in `src/` (and the hook's / scene 3's `src/`). ElevenLabs: the voice only. AST = `hook/tools/ast_check.py`.

| t (s) | Shot | Sound | Source (CC0) | Level vs speech | AST |
|---|---|---|---|---|---|
| 0.0-4.3 | 1 doorstep dusk | the dusk lane, birds settling; in under the S3 > S4 dissolve, out under 1 > 1b | 562250 Siddeffects "Alibaug Village Evening" (hook src) | -24 | (hook: village evening) |
| 0.0-5.2 | 1, 1b | the jet: rises to its loudest about 3 s, pans left to right, cruise in 1b 2 dB lower and darker (LP 1.8 kHz), DEAD on the cut at 5.2 | 348595 kingsrow "PlaneFlyoverDistant" (file 26.0 s on) | -13 at its peak | Vehicle, Aircraft, Propeller (file 40-60 s); the peak window also reads Motorboat (low rumble) |
| 5.2 | 2 airport | the snow GUST on the hard cut, decays under 2 s, -12 dB before his line | 738085 phuonglamb "WindGust" | +4 peak (a short hit) | Whoosh, swoosh |
| 5.2-8.66 | 2 | snow hush (low-passed 3 kHz, so it reads as hush, not rain) | 455929 florianreichelt "Fresh and light snowfall" | -27 | Rain on surface 0.18 (raw); filtered to a soft hush |
| 5.2-8.66 | 2 | the airport front far off: cars, far doors, NO voices (file 30-34 s: Field recording, Car; announcements are at 110-190 s, not used) | 843280 joeffl "Airport, Exterior, Orlando International" | -25, -3 under his line | Field recording, Vehicle, Car |
| 7.95 | 2 | one far car after his grin | 843280 (file 41.0 s) | -22 | Car, Accelerating |
| 5.2 / 5.27 | 2 | his trolley's last roll and stop | 423707 Aurelon "Rolling suitcase 1" (s3 src) | -16 / -12 | (s3) |
| 8.66-16.7 | 3 her room | the ceiling fan | 803447 Valerie-Vivegnis "Ceiling fan in silent room" | -31 | White noise, Rustle |
| 8.66-16.7 | 3 | sparrows through the window (HP 300, LP 5.5 kHz), -4 under the phone voice | 223659 Trautwein "sparrows spring street" (s3 src) | -29 | (s3) |
| 9.30 | 3 | her silent exhale (her own breath from the hook voice, 1 semitone up, LP 2.4 kHz) | voice (ElevenLabs cast Mummy) | -24 | |
| 6.20 / 9.86 | 2 / 3 | his line: part A direct (dry, outdoor IR -22); part B phone (320-3300 Hz, light saturation, -1.5 dB) | voice/s4/04-beta-pahunch-gaya.wav | 0 / -1.5 | |

New in r6 for scene 2 / scene 3 (all CC0): `s2/src/556319` JamGrif "BackpackJumpRustle" + `s2/src/334219`
WasabiWielder "Clothes Rustling 1" + hook 787456 (low) = the jump's catch; scene 3's sneaker = hook 260114 (rubber
scuff) + 260120 (sole). AST on the two short foley files was weak (Typing / Walk, footsteps): they are used tiny, under
-16, on a seen catch.
Rejected on AST: 381853 (Sigh), 117136 (Explosion), both deleted.
