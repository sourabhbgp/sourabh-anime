# Part 2 sound v3 (2026-10-07): what changed and the numbers

Compare `out/p2-full-v3.mp4` with `out/p2-full-v2.mp4`. Same picture: the same nine renders, re-encoded exactly as v2
(`-fps_mode passthrough`). Both files are 171.000 s video and 171.000 s audio, 5130 frames.
Build: `zsh video-p2/join_full_v3.sh` (about 3 min). `ROOM=0` builds the same mix without the room trial for an A/B.
Phone-check copy: `out/p2-full-v3-phone.wav` (mono, 500 Hz to 8 kHz, +4 dB at 6 kHz). All numbers: `out/join-tmp-v3/measure.json`.
Non-destructive: no scene folder was written. v3 does NOT re-run the scenes' `music.py` (v2 does, which writes into the
scene folders). It reads the music-join stems the last v2 join left and stops if they no longer match the renders.
Not ear-checked by me: these are measurements. Sourabh's ears decide.

## What changed

1. **Dialogue, per line, before G1** (`build.py`):
   - Ride: each phrase more than 2 LU from its group's median (narrator 1 LU) is moved back to that edge, at most
     -4 / +3 dB, 25 ms ramps in the gaps. Groups: narrator (S1 + S9 together), S2 thought, S4 thought, S5 whisper,
     S5 ChatGPT, S7 talk, S9 talk. Laughs, the throat clear and the S4 flashback laugh are not ridden.
   - Light compression: 3:1, threshold 2 dB over the group's speech loudness, 1 ms attack, 60 ms release, 6 dB knee;
     loudness restored after it. Only stressed syllables and plosives (10 to 20 dB over the speech body) are touched.
   - Dialogue peak control on the voice stem alone (4x oversampled, 0.5 ms attack, 40 ms release), cap = bus ceiling
     + 2.5 dB in final scale, so the bus limiter no longer rides the whole mix on every plosive.
2. **Perspective** (draft table B.2, one synthesized IR per location):
   - S1 Mummy "Beta? Kya hua?" (a call, in her room): bedroom IR (RT60 0.40 s), wet 17 dB under dry.
   - S5 whisper (his room): bedroom IR, wet 20 dB under. S7 and S9 talk (the hall at her door): hall IR (RT60 0.70 s), wet 19 dB under.
   - Narrator, both inner voices, ChatGPT in his headphones: dry, centre (unchanged character).
   - **S6 "Beta? Kya hua?" through her shut door**: rebuilt from the source take. v2 had low-pass 1.2 kHz plus an
     `aecho` (metallic). v3: behind-door row (HP 250 Hz, LP 2 kHz), the LISTENER's room (the hall IR) 12 dB under,
     level 10 dB under the S7 talk. Momentary max -22.5 LUFS (v2 -15.0). Draft row says -12 to -18; I used -10 because
     the phone band strips most of what a 2 kHz low-pass leaves. `DOOR_DB=-12` (or lower) to push it further away.
3. **Bus limiter**: `aresample=192000, alimiter attack 1 ms, release 150 ms, asc, level 0`, ceiling -2.0 dBFS (v2: 2 ms /
   60 ms, -2.3). Its 1 ms lookahead delay is trimmed, so the audio sits sample-exact on the picture (v2 ran 2 ms late).
4. **Clangs** (foley stem only): hook clang -1 dB (it was 4.3 dB over the ceiling), S6 clang +2 dB, plus a 4 dB music
   suck-out in the 150 ms before the S6 clang. Momentary max: hook -8.7 LUFS (v2 -8.7), S6 -9.2 (v2 -9.9): now 0.5 LU apart (v2 1.2).
5. **S3 search foley** +6 dB (review: inaudible).
6. **Music** (same stems, same 5 ms joins, then four envelope fixes):
   - S8/S9 bed: 1.0 s equal-power fade out 142.77 to 143.77 (v2: -20 dB to silence in 0.3 s).
   - S9 re-entry: 1.2 s equal-power fade in 155.65 to 156.85 (v2: silence to -24 dB in 0.1 s).
   - S6: 4 dB suck-out 84.92 to 85.07, then the stop on the clang as before.
   - S4: bed -4 dB under the first thought phrase "Mummy ne..." 48.32 to 49.32 (0.3 s ramps); the piano swell there
     peaked at -8 dBFS and left the words only 6 dB over it on a phone.
   - Hard stops kept: the hook crash (5.15) and the S6 clang (85.07). The S6 clang is the same crash heard from his
     side, so I read it as part of "the hook crash". If Sourabh means S1 only, S6 becomes a crossfade.
7. **Room-sound trial** (`room.py`, all synthesized, `CREDITS.md`): her room = a drifting ceiling fan + far crickets
   (0 to the crash at 5.20, then true silence as designed); his room = night air + rarer crickets + two far vehicles
   (36.4, 72.3); the hall = darker, quieter air + one far vehicle (26.8, the silent almirah search). Equal-power
   crossfades at location changes (S2 in over 1.2 s, his room to hall 0.6 s, hall to his room 0.3 s on the S3/S4 cut,
   to the hall 0.8 s as he walks out in S6), off during the S4 daytime memory (as the clock), out over the last 1.5 s.
   No clock added (the scene foley already has the ticks). No loop anywhere: every layer is fresh seeded noise.

## Numbers, v2 -> v3

Re-run 2026-10-07 22:30 with S1 draft10, S2 v8c (still 7.47 s: no offsets moved), S4 v5c, S6 draft11, S7 v7 draft8, S9 v5:
same numbers. Note: `measure.json` also holds the OLD v2 mix's limiter stats as a baseline (10.3 dB at 50.48); that
row is now labelled "BASELINE" so it is not read as this build's.

**Loudness** (final MP4, after AAC): I -14.1 -> **-14.0 LUFS**; true peak -1.7 -> **-1.8 dBTP**; LRA 11.0 -> 12.0 LU
(part 1: 9.6). The LRA rise is the gentler limiter keeping loud moments it used to shave; the room changes it by 0.1.
X (make-up to -14) 1.5 -> 1.0 dB: voice+foley now sit 0.5 dB higher against the music than in v2.

**Bus limiter** (pre-limiter mix vs output, aligned):

| | v2 | v3 |
|---|---|---|
| Pre-limiter peak | +7.98 dBFS (10.3 dB over the -2.3 ceiling) | **+1.01 dBFS (3.0 dB over -2.0)** |
| 10 ms windows with GR > 1 / > 3 / > 6 dB | 694 / 266 / 25 | **256 / 3 / 0** |
| 50 ms windows with GR > 3 / > 6 dB | 111 / 14 | **2 / 0** |
| Worst GR | 10.3 dB (50.45, S4 thought) | **3.2 dB** (85.06, the S6 clang) |

Dialogue peak control on the voice stem: 0 dB on most lines; the most is 2.2 dB (49.81, S4 thought), then 1.7 (11.15,
narrator), 1.4 (162.0, narrator). Voice control plus bus limiter together: worst about 5 dB (49.81: 2.2 + 2.9), most lines 0 to 3 dB (v2: up to 10 to 12 dB from the bus alone).

**Dialogue spread per group** (spoken phrases, LUFS max minus min / standard deviation):

| Group | v2 | v3 |
|---|---|---|
| Narrator (S1 + S9) | 2.9 / 1.01 | 2.2 / 0.77 |
| S2 thought | 1.8 / 0.75 | 1.2 / 0.52 |
| S4 thought | 8.8 / 3.35 | **2.0 / 0.74** |
| S5 whisper | 7.1 / 2.13 | **2.5 / 0.87** |
| S5 ChatGPT | 3.4 / 1.49 | 0.6 / 0.26 |
| S7 talk | 7.5 / 1.90 | **4.0 / 1.03** |
| S9 talk | 4.2 / 1.45 | 3.1 / 1.05 |
| All spoken lines (sd) | 1.99 | **1.11** |

Review lines: "Mummy ne..." (48.52) -9.5 vs its neighbours -11.0 / -11.9 -> -10.3 vs -11.7 / -11.6; S7 "Thank you" first
word (123.20) -18.9 -> -13.1 (+3 dB ride, now level with "Happy birthday... Mummy" at -13.7); S7 109.33 -18.2 -> -15.5;
"Abhi / nahi" (96.47 / 97.32) -11.0 / -11.9 -> -12.0 / -12.4. Full per-line table: `measure.json` "lines".

**Music joins** (music stem, 1 s each side; v3 = v2 at every join, nothing needed changing there):
S1/S2 silence -> -48 (S2 fades in) | S2/S3 -34.7 -> -29.4 | S3/S4 -28.7 -> -32.7 | S4/S5 -23.8 -> -24.5 | S5/S6 -20.1 ->
-20.2 | S6/S7 silence both sides | S7/S8 -20.8 -> -19.1 | S8/S9 -18.0 -> -15.4. Largest 50 ms step within 0.25 s of a
join: 2.9 dB, except S7/S8 6.6 dB (a piano note onset at -19 dB, as in v2). Hard in/outs now only: the hook crash
5.0, the S6 clang 84.9, and three soft entries from silence (S2 13.3, S7 91.75, S7 130.45, all starting under -55 dB).

**Room trial** (final scale before X; close speech median -13.0 LUFS):

| Location | Integrated | Under close speech | Loudest 3 s (under speech) | Quietest 3 s |
|---|---|---|---|---|
| Her room (fan + crickets) | -40.0 | 27.0 LU | -39.8 (26.9) | -40.1 |
| His room (air + crickets + 2 vehicles) | -42.9 | 29.9 LU | -38.5 (25.5, a vehicle) | -45.8 |
| Hall (air + 1 vehicle) | -44.7 | 31.7 LU | -39.8 (26.8, the vehicle) | -47.2 |

Hum check (Welch spectrum, 40 s, largest narrow peak over its third-octave median): fan 1.4 dB, his air 1.0, hall air
1.0. A hum would stand 10 dB or more out; none does. If any layer still reads as a machine to Sourabh, `ROOM=0`.

**Phone check** (mono fold, HP 500 Hz, LP 8 kHz, +4 dB at 6 kHz; voice vs everything else in the same window):
median 19.3 -> **20.5 dB**. Every spoken line is at least 9 dB over the rest. The weakest: 48.52 "Mummy ne..." 6.0 ->
**9.1** (the music dip), 62.67 whisper 12.6 -> 12.2, 105.19 S7 11.2 -> 13.3, S1 Mummy call 12.1 -> 12.6. Under 10 dB only:
the S4 flashback laugh (-1.4, it sits inside the memory music on purpose, no words) and the narrator's laugh (9.2).
S6 door line: 26.5 dB over the rest (music has stopped), phone-band level -28 LUFS: quiet and muffled, but nothing covers it.
Mono fold: music L/R correlation +0.02 (a wide recording; no phase cancellation; it folds 3 dB down against the
centred voice, which helps speech on a phone); whole mix mono vs stereo -0.4 dB.

## Open for Sourabh

1. The room trial (keep, change, or `ROOM=0`).
2. The S6 door line distance (`DOOR_DB`, now -10).
3. S6 clang hard stop: counts as "the hook crash"?
