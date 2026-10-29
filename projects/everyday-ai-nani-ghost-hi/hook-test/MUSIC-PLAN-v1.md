# Reel 07 horror score plan v1 (S2 to S10), 2026-10-29

Sourabh: "work on the background music in many places, a horror score, e.g. at the end when the camera finds the bag."
Clock: `out/upto-s10-audio-v2a.wav` (139.98 s; hook v12b, S2 v3, S3/S4, S5 v8, the S5/S6 insert, S6/S7 v8, S8 v4,
S9/S10 v2). Scene starts (global): S2 19.89, S3 36.16, S5 45.46, insert 65.43, S6 68.93, S8 97.43, S9 113.54,
S10 127.81. Render: `hook-test/music_v1.py` -> `out/upto-s10-audio-v2.wav` (the v2a mix + this score; voices and SFX
untouched) and `out/music-compare.html` (before/after per cue).

## Rules used
- Music only at night, as dread under the scene; never a melody over a line; ducked 8 dB under every line (0.25 s
  in, 0.5 s out). The day scenes (S2 morning, S3, S10's morning) have no music: the false calm IS the contrast.
- It MUST stop dead (20 ms) before every hit and every silence that carries the scare: S5's music cut at 52.23 (the
  steps stop at the door), the call cut (84.44), the slams' dead stop (92.48), the complete silence after the diya
  (94.68 to 97.43), S9's snap (122.98), the final cut (139.98).
- Levels (short-term, in the final mix): beds 15 to 20 dB under the lines, up to about 10 dB under in long gaps;
  the builds rise into the hit and stop with it.
- No comic or synthesized whoosh, no riser, no stinger on every beat: one final low hit only (the bag).

## Sources (all Freesound CC0, licence read on each page; none used in an earlier reel: every id searched in all
projects, campaigns, docs and brand of both repos; picked with earshot rank)

| Id | Title, author | Used as | earshot |
|---|---|---|---|
| 333220 | "Horror Ambience", Robster881 (232 s) | the low dread bed (B), lowpass 2.5 kHz to keep its chirpy top out | z +3.9 "dark and tense music", top of 8 |
| 507741 | "Dark Strings Music 02", Magmi.Soundtracks (135 s) | the string builds (S), from its slow first 44 s (few onsets) | z +3.8, second |
| 861798 | "cinematic low drone + organic hits", Johnmode | the one final low hit on the bag (its hit at 3.75 s), lowpass 1.5 kHz | z +3.0 "cinematic hit with a long tail", top of 3 |
| (reel's own) | the hook's `bed_a_tension_amb` (S5's build) and `bed_b_tension_drones` (S8, S10 drone) | already in the approved scenes, kept | |

Rejected: 609149 (synth pad), 448216 (pad), 371194 ("braam"), 786902 (underwater), 367308 (riser), 256332 (read as a
beat), 636879 and 869757 (drum / sub drop).

## Cue table (global seconds)

| Cue | Start | End | Track | Level (short-term) | Why |
|---|---|---|---|---|---|
| M1 S5 Mummy's steps | 45.60 | 52.23 (cut dead) | B from 20 s, in over 1.5 s, rising | about -40 rising to -32 | under her steps the house is already wrong; dies with the hook bed when the steps stop at the door; the creak and her face play in silence |
| (none) | 52.23 | 65.43 | | | the creak, the reveal, her line, his relief: no music (the false scare releases) |
| M2 time passes + the silent call | 65.90 | 84.44 (cut dead) | B from 60 s | -44 in, -36 under the wind, -34 under the bell, ducked under "Hello...? Kaun?" (74.73) and the whisper (80.44), rising -30 into the breathing coming closer | the night thickens before her call; the call is silence on the line, the score holds the dread; dead when he cuts the call |
| (none) | 84.44 | 85.90 | | | the phone drop and the ONE soft knock in silence |
| M3 S7 the breath and the build | 85.90 | 92.48 (cut dead) | S from 2 s | -42 under the deep breath, rising to -26 into the pounding | the build before the slams; it dies with the slams' dead stop |
| (none) | 92.48 | 97.43 | | | the silence after the slams, the diya out, the complete silence |
| (S8 kept) | 97.43 | 113.54 | (its own drone, approved) | | no new music: the peeks already carry the drone and its drop |
| M4 S9 unpacking | 113.90 | 122.98 (cut dead) | B from 90 s | -42 creeping to -32, ducked under both calls (118.09, 120.19) | under the zip pulls and his calls, her silence; dies on the snap (the crack and the laugh are alone) |
| M5 S9 after the laugh | 123.60 | 126.01 (cut on the fall) | S from 70 s, lowpass 800 | -36 low, fading with the laugh | a low dark tail under the fading laugh; out on his collapse |
| (none) | 126.01 | 136.30 | | | black, then the ordinary morning: no music |
| M6 S10 the bag | 136.30 | 139.98 (hard cut) | S from 20 s (slow, rising) + B low under it; the final low hit (861798 at 3.75 s) at 139.20 | -40 rising to -24 into the hit; the hit about -14; its ring to the hard cut | the camera finds her bag: a slow dark swell into one low hit, then silence (end of the story) |

Optional (not in v1): a faint cue under S4's lit diya (about 41.9 to 45.4) if Sourabh wants the courtyard to feel wrong
earlier.

## Rendered v1 (2026-10-29)

`hook-test/music_v1.py` -> `out/upto-s10-audio-v2.wav` (139.98 s, -14.6 LUFS; AAC 192k -1.2 dBTP; final limiter at
-2 dBFS), `out/score-v1.wav` (the score alone), `out/music-compare.html` + `out/music-compare/cue1..7-{before,after}.mp3`.
The level column above was the plan; the first render sat 8 to 10 dB too high (the scenes carry their own master gain),
so every bed was lowered. Measured RMS, score alone vs the scene without it:
M1 under the steps -37.7 vs -34.2; M2 under the wind -44.6 vs -42.4, under the bell -38.7 vs -18.5, under "Hello...?
Kaun?" -47.1 vs -18.0 (ducked), under the breathing -32.0 vs -21.7; M3 under the deep breath -37.4 vs -24.3, under the
slams -26.9 vs -10.9; M4 -40.4 vs -24.8, under his call -46.4 vs -19.7; M5 -38.3 vs -13.3 (the laugh); M6 the swell
-21.7 vs -29.1 (the score leads the ending); the final low hit -11.5 dBFS (50 ms), as loud as the bell.
Digital silence in the score at every must-stop: 52.23, 84.44, 92.48, 94.68 to 97.43, 122.98, 126.01; the end is a
hard cut at 139.98. All CC0: no caption credit.
