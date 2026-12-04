# Reel 14 Darwaza: hook sound, cue sheet

Built by `mix_hook.py` (run from this folder with `.venv-voice/bin/python`; `VOICE=A` or `VOICE=B` for the voiced
mixes). Plan: `../../director/PLAN-hook.md`. No music. ElevenLabs only for the voices (the voice agent's takes); every
sound below is Freesound CC0 (public domain dedication, no credit required, listed for the record), downloaded
2026-12-04 as the site's HQ mp3 previews, kept in `src/`.

## Files

| File | What | Length | Loudness |
|---|---|---|---|
| `hook-bed.wav` | the bed on the PLAN's timing (8.6 s + 1 s dissolve), no voices, clear spaces at the plan's line times | 9.60 s | -21.0 LUFS (bed alone), TP -3.2 |
| `hook-tail.wav` | 3.0 s after the bed: the young bell ringing on, the dusk lane fading to -24 dB, for the scene 2 join | 3.00 s | |
| `hook-mix-A.wav` | full hook with voices, version A (`voice/picks.json`: Kahani as old Mummy, take s01-c; ringleader s01-f) | 11.05 s | -14.3 LUFS, TP -1.9 |
| `hook-mix-B.wav` | the same with version B (`picks-B.json`: Dulari Didi as old Mummy, take s01-dulari) | 11.05 s | -13.8 LUFS, TP -1.9 |
| `stems/` | bell, beds, fx (plan timing); `stems/A/`, `stems/B/`: bell, beds, fx, voice, tail (voiced timing) | | |

**Timing note (voiced mixes):** the picked ringleader take needs 2.4 s for "Aa rahi hai! Bhaag, bhaag!" after its
laugh; the plan gives H6 1.5 s and stops the bell at 6.40. The plan wants the whole line before the stop, so in the
voiced mixes H6 holds the line (4.90 to 7.85) and every later cue moves by **+1.45 s**: stop 7.85, hook end 10.05,
dissolve 10.05 to 11.05. H1 to H5 are unchanged. The picture follows this audio (or the take is cut, his call).
Both voice versions are the voice agent's picks, not yet approved by Sourabh; the bed does not change between them.

## Cues (plan timing; in the voiced mixes add 1.45 s to every time from "STOP" down)

| Time (s) | Shot | Sound | Source (Freesound id, author, title) | Use and treatment |
|---|---|---|---|---|
| 0.00 to 4.00 | H1 to H4 | **the doorbell**, inside: one long held press of an old AC mains bell (hammer at 100 Hz = 50 Hz mains), box above the door, mid-ring on frame 0 | 440870, v23, "Doorbell ringing - Close [d15].wav" | one unbroken stretch of one press (file 2.75 to 9.15 s); top cut 9 kHz, hall reverb (RT60 0.7) at -8 dB, panned up-left; -7 dB vs speech, -9 under her lines; dipped 4 dB in the 150 ms before the thud |
| 0.00 to 4.00 | H1 to H4 | the hall: room tone | 635732, kyles, "room tone quiet apartment kitchen night ... distant city traffic" | file 86.5 s on, unlooped; hum notched (130 Hz HP, 200/300 Hz notches); -31 dB vs speech, slow random drift |
| 0.00 to 4.90 | H1 to H5 | the dusk lane heard through the walls | 689356, felix.blume, "City neighborhood ambiance with far traffic, road hum, birds at times at dusk" | files 21.5 s (L) and 1.0 s (R) on, 120 Hz to 1.1 kHz, -35 dB (the same file positions run on outside) |
| 0.15 / 2.05 | H1 / H3 | (Mummy: "Aa rahi hoon..." / "...aa rahi hoon!") | voice agent | space kept; in the mixes the take is split at its pause: half one at 0.15, half two (+1.5 dB, louder per plan) at 2.05 |
| 1.32 | H2 | plastic chair creak as she pushes on the armrest | 276473, unkleceeg, "Chair creaking back and forth 01.wav" | file 0.70 s, 0.5 s, up 1 semitone, HP 350 Hz (the bright plastic part) |
| 1.72 | H2 | the phone's soft drop onto the seat | 723792, Froey_, "Phone falling onto hard carpet" | file 0.05 s, top rolled off at 4.5 kHz |
| 2.10 / 2.70 | H3 | two hurried steps in worn rubber slippers on tile (sole contact) | 260120, SpliceSound, "01-20 Footsteps, Tile, Slippers, Slow Pace.wav" | file 2.66 s and 3.99 s (second +0.6 semitone) |
| 2.20 / 2.79 | H3 | the slipper slapping her heel after each step | 452865, jrsevers3, "FlipFlop.WAV" | file 2.18 s (-0.5 semitone) and 2.68 s |
| 2.93 | H3b | the slipper toe catching the curled coir runner | 260114, SpliceSound, "01-26 Footsteps, Rug, Slippers, Scuffs.wav" | file 11.25 s, 0.4 s scuff |
| 3.24 | H4 | sharp intake of breath as she pitches forward | 471875, wintuh, "65-GaspSeñora.wav" | whole file, down 1 semitone for her age, HP 140 Hz |
| 4.000 | H5 | **THE THUD**: forehead on the tile, body landing | 181177, jmdh, "Body falling to floor" (head knock file 1.90 s; body file 1.00 s, LP 900 Hz) + 336490, Faulkin, "FloorBang_02.wav" (the 1 to 3 kHz body) | layered, tails cut (family audience), 30 % saturated copy for phones; its 50 % point lands at 4.002 (measured); the loudest sound of the hook |
| 4.00 to 4.90 | H5 | the bell muffled and far (her stunned ears), the room dulled | same bell, same press | the running ring through LP 1.6 + 2.0 kHz and a far smeared reverb (RT60 1.6), 12 dB under the inside ring; room tone LP 400 Hz, -4 dB; lane through walls -6 dB |
| 4.90 | H6 | **the snap**: hard cut back to sharp, outside at the door | | 20 ms crossfade on the cut |
| 4.90 to 6.40 | H6 | the bell through the shut door, from the porch | same bell, same press | HP 220 Hz, LP 3 kHz, porch reverb (RT60 0.35); -6 dB vs speech, -8 under the ringleader |
| 4.90 on | H6 to H8 | the dusk lane, open (one file position all through) | 689356 (as above) | 200 Hz (4th order, road rumble cut) to 8 kHz, -24 dB vs speech; -4 under the line, -3 in the silence after the bell, up again for the pull-back, -5 by the end of the dissolve |
| 4.90 to 6.70 | H6 | the boys laughing (a group, outdoors) | 480702, craigsmith, "R08-21-Children Laughing.wav" | file 1.3 s on, -9 dB, -19 under the line, off by 0.6 s after the stop |
| 4.93 | H6 | one near boy's laugh burst on the snap | 371342, Iamgiorgio, "D2_kidslaughing.mp3" | file 1.20 s, 0.45 s, done before the line |
| 5.25 to 6.30 | H6 | (ringleader: "Aa rahi hai! Bhaag, bhaag!") | voice agent | space kept; in the mixes the take starts 4.95 with 0.3 s of its own laugh, words 5.37 to 7.75 |
| **6.40 STOP** | H7 | **the bell STOPS DEAD** | same press: its real release, damped | full ring to 6.395, the gong damped to -60 dB in 0.12 s (measured: 20 dB down by 6.45) |
| 6.405 | H7 | the small finger lifting off the old switch (a dry click) | 348225, tbrook, "Switch Light 05.wav" | LP 6 kHz, -22 dB |
| 6.52 to 8.5 | H7, H8 | three pairs of chappals slapping away, the smallest last | 273100, sturmankin, "paving_03c_slippers_run.wav" | file 1.0, 6.0, 11.0 s, starts +0, +0.10, +0.42 s; each fades 40 dB over 2.2 s and darkens (going away) |
| 7.45, 8.35 | H8 | a moth ticking the porch lamp | 131340, nahmandub, "Flying moth 2.wav" | file 1.85 s and 2.05 s, HP 900 Hz, small and fainter as the camera pulls back |
| 7.20 to 9.4 | H8 | a far scooter passing on the main road, left to right | 828204, "Small Motorbike Passing By" | file 0.2 s on, 150 Hz to 2.8 kHz, peak -23 dB, gone in the dissolve |
| 8.20 | H8 | one far crow | 249567, Calcuttan, "Crows of Calcutta" | file 9.30 s, one caw, 300 Hz to 5 kHz, panned left |
| 9.05 to 9.60 (+ tail) | dissolve | **the young bell** starts ringing: the same bell, its real press attack, across the lane through the door | 440870 (the same file) | file 2.20 s on (the press's start), through-door chain, -13 dB; runs on in `hook-tail.wav` |

Bell continuity: the hook's ring is one recorded press, never looped. In the voiced mixes the press is 1.45 s too
short, so it has ONE splice at 2.95 s (equal power, 80 ms, phase matched, inside the steady ring, level smooth within
the ring's own 2 to 3 dB flutter; 1.12 s of the press heard twice, not a periodic loop).

## Checks (2026-12-04)

- Timing: thud 50 % point 4.002 s; bell full to 6.395, 20 dB down by 6.45; voiced: words end 7.75, bell dead 7.85.
- Phone sim (mono, 300 to 3400 Hz), loudest 10 ms over the 300 ms before: creak +7.5, phone +6.0, steps +6.3/+7.5,
  slaps +5.8, runner catch +9.3, gasp +7.1, thud +7.7, snap +22.7, run +7.0, moth +4.9, crow +12.8, scooter +11.3.
- Voices over the bed on the phone band: Mummy +18 to +19 dB, ringleader +17 dB.
- Loudness: mixes -14.3 (A) / -13.8 (B) LUFS integrated, true peak -1.9 dBFS, loudest 3 s about -13 LUFS;
  pre-limiter peak +0.6 (A) / -0.9 (B) dBFS (limiter -1.9 dBFS, 4x oversampled, latency compensated).
- AST (`MIT/ast-finetuned-audioset`): bell "Telephone bell ringing / Bell / Jingle bell"; thud window "Bang"; H6
  "Laughter, Snicker, Giggle"; H8 "Caw, Crow". The dusk lane recording reads "Eruption/Explosion" at low confidence
  in many windows: that is its far road wash (no bursts in the stretch used: level spread 2 dB); the same file was the
  dusk street in reel 13 and Thoda Waqt.
- Not done: a real-phone listen and Sourabh's ear.

## Rejected (downloaded, checked, deleted)

Bells: 675867 (11 Hz trill, telephone-like), 509144 (school bell: very bright, long gong ring-out), 189782 (60 Hz US
mains buzz), 678345 and 882928 (under 4 s of ring), 2539, 393333 (chimes), 407637 (buzzer). Chair: 656038, 851642,
586142, 732163, 644398, 395082, 654189, 186407. Phone: 853731, 637747. Steps: 470634, 499062. Gasp: 535243, 784717.
Thud: 363186, 31125. Laughter: 416703, 86991, 365632, 642516, 807751. Switch: 440499, 788643. Run: 316923.
Scooter: 450702. Crow: 136259. Moth: 693457, 429899, 352057 (a house fly). Insect: 790559. Lane: 404900 (Bengaluru,
crows in every window: too busy under lines).

## Sound QA, fresh ears (2026-12-04), on `hook-final.wav` (voiced timing, reel clock)

Rebuilt with `voice/scripts/hook_final.py` (mix_hook.py edited, every edit marked "QA"). The mix before this pass is
kept as `hook-final-preqa.wav` for A/B. Every line time, thud (4.00, 50 % point 4.003), snap, stop (7.51) and length
(10.71) unchanged. **Moved: `gasp` 3.24 to 3.66. New key: `breath` 4.36.** `hook-final.json` updated (+ `words`).

| Found | Fix |
|---|---|
| The thud was 96 % energy under 120 Hz: on a phone band (300 to 3400 Hz) it played 17 dB under her shout, not felt | sub (<150 Hz) -5 dB, a saturated 150 Hz to 3 kHz body added, the hit soft-clipped on its own stem at the same peak: phone band +15 dB (now level with her loudest word), 60 to 120 Hz +3 dB |
| The gasp (3.24) played under "rahi hoon!": she cannot inhale while shouting, and it smeared the words | voiced mixes only: its sharp 0.13 s onset at 3.66 as "hoon!" decays; 0.20 s near silence before the thud kept |
| H5 (4.0 to 4.9) had nothing from her after the fall | her own pant from the take (reel 0.70 to 1.12), 1.5 semitones down (slower, winded), close and nearly dry (in her head, not muffled like the bell), 4.36 to 4.80, -13 dB vs speech, ends before the snap. In `voice-mummy`, not `voice-boy` |
| The runner catch (2.93, the cause of the fall) was 17 to 30 dB under "aa" on a phone | +5 dB: its drag now shows in the word's gaps (up to -4 dB vs the rest) |
| Chair creak and phone drop sat under "Aa rahi hoon..." (words are 1.14 to 1.88) | creak +5 dB, phone +3 dB (still under the words) |
| The lane after the bell was a dark road wash only (nothing above 3 kHz, level steady within 2 dB): no life | birds settling: fs-562250 (file 96.3 s + reel time), high-passed at 2 kHz (chirps only), -33 dB vs speech, in from stop + 0.7 s to full at stop + 1.7 s (the stop lands as silence first), -12 dB by the tail end; never under a line |

New source: **562250**, Siddeffects, "Alibaug Village Evening 2021-02-21 18.08.39.wav", Freesound, CC0 (downloaded
2026-12-04, HQ mp3 preview, `src/`). AST on the high-passed layer: "Bird vocalization / Chirp, tweet / Environmental
noise" in every 1 s window used. Breath slice AST: "Gasp".

Spotting, written reasons for no sound: the gate (H8, ajar) gets none: the boys already passed it and the plan keeps
the stop's silence free of specifics. Saree rustle (H2, H4) and the fall's air: none, sad mode (no whooshes) and under
her voice. Porch lamp: the moth only (no hum, the no-loop rule). Leaves on the lane: no wind in the frames.

Checks after: -13.9 LUFS integrated, true peak -1.9 dBFS, loudest 3 s RMS -11.9 dBFS, pre-limiter peak -0.5 dBFS
(1.4 dB over the ceiling). Mono: L/R correlation 0.98, fold-down -0.1 dB. Phone band, each sound vs the rest at its
moment: thud +22.5, gasp +4.6, breath +4 to +7, switch +15, run +10, giggle +6, young bell +5, crow +1, moth -2 (small
by design). The thud is now about 5 dB louder than her loudest word full band (100 ms RMS): his ear decides if it is
too heavy. Not done: a real-phone listen.

---

# Hook v2 (PLAN-hook-v2.md, 2026-12-04)

Built by `mix_hook_v2.py` (run from this folder with `../../../../.venv-voice/bin/python`). v1 files are untouched.
Spec: `../../director/PLAN-hook-v2.md` (Heard column, builder and sound notes) and `../../SOUND-HOOK-V2-BRIEF.md`.
No music. Voices: the approved takes at their v1 times (the script asserts them against `hook-final.json`).
Checks: `tools/check_v2.py`, `tools/stem_vs_rest.py`.

| File | What |
|---|---|
| `hook-v2.wav` | the full hook, 12.20 s (11.20 to the dissolve + the 1 s dissolve), -13.6 LUFS, TP -1.9 dBFS |
| `hook-v2-tail.wav` | 3.0 s more: the young bell ringing on (held, same period), for the scene 2 join |
| `hook-v2.json` | every cue the builder reads: lines, words, sounds, every ding and dong, bell perspectives |
| `stems/v2/` | bell, beds, fx, voice, voice-mummy, voice-boy (float, master gain applied, pre-limiter) |

## The doorbell

A real classic two-tone "ding-dong" chime: **709948**, Squidems, "Doorbell", Freesound CC0. Ding about 968 Hz, dong
about 752 Hz (a major third down), 0.50 s apart; AST on the recording "Doorbell 0.95, Ding-dong 0.16"; on the bell
stem 0 to 1.24 s "Doorbell 0.72, Ding-dong 0.30". The recording's press and release clicks are cut off. The switch is
held, so the chime repeats: one "ding-dong" every **1.24 s** (an electric chime repeats identically; each strike
+-0.6 dB). Dings 0.00, 1.24, 2.48, 3.72, 4.96, 6.20, 7.44; dongs 0.50, 1.74, 2.98, 4.22, 5.46, 6.70.

Why 1.24 s: searched 1.15 to 2.0 s against the cues. It is the period where the first ding is on frame 0, a dong
falls inside H5 (4.22, so the bell "keeps ringing" muffled over her stillness), a fresh ding lands right on the snap
outside (4.96), nothing strikes on the thud (nearest 0.28 s before it, and the bell dips 5 dB for the 150 ms before
it) or on the phone drop, and the last ding (7.44) is struck just after "bhaag!" ends (7.41) and is **cut 70 ms in by
the lift at 7.51**: "ding-dong, ding-dong, di-" and the dong never comes. The cut: 25 ms power-off fade on the chime,
the porch and hall tail let ring only 60 ms (measured 16 dB down by 7.53, 26 dB by 7.54, gone by 7.56).

Perspectives: inside the hall (box above the door, hall reverb, 0 to 4.00; first ding-dong 3 dB up to 1.15 s so
frame 0 is the bell), muffled and far in her ears (4.00 to 4.90, top gone, smeared, 12 dB under), through the shut
door at the porch (4.90 to 7.51). Under her words -3 dB, under the boy's words -3 dB.
Young bell (scene 2, years earlier): the SAME chime and period, inside the hall, first ding 11.40 (inside the
dissolve), 6 dB softer at first (no startle after the silence), full by 12.20; then 12.64, 13.88, 15.12 (tail). Scene 2
continues the pattern (next ding 16.36 if it is still held).

## Cues (reel clock)

| Time (s) | Shot | Sound | Source | Treatment |
|---|---|---|---|---|
| 0.00 to 7.51 | H1 to H7 | the held ding-dong (above) | 709948 | as above |
| 0.00 to 4.90 | H1 to H5 | hall room tone; the dusk lane through the walls | 635732; 689356 | as v1 (room -31 vs speech; lane 120 Hz to 1.1 kHz, -35) |
| 0.15 / 2.05 | H1 / H3 | (Mummy, approved take, v1 times) | voice | unchanged |
| 1.55 | H2 | plastic chair creak | 276473 | as v1, +5 dB (it sits under her words) |
| 1.93 | H2 | the phone landing on the seat | 723792 | +4 dB vs v1; the bell dips 3 dB around it |
| 2.30 / 2.335 | H3b | the LAND: rubber sole on tile, then the slipper slapping her heel | 260120; 452865 | one footfall, sole on frame 69 |
| 2.70 | H3c | the CATCH: dry rubber scuff on the coir runner + the corner rumpling over her toe | 260114; **154630** (crcavol, "Dragging_On_Carpet", CC0) | scuff as v1; 0.32 s of carpet drag shaped as one bunching move, 250 Hz to 5 kHz, -10 |
| 3.445 / 3.47 | H4 F3 | palms, then knees on the tile: small dull knocks, not a thud | **787456** (nottooloud_1, "hand_on_table", CC0); **369889** (SpliceSound, "Hand elbow impact on tile", CC0, the soft hit at 6.70 s) | knee LP 1.8 kHz, peak on 3.47; palms 6 dB under it |
| 3.66 | H4 F3 | her gasp | 471875 | as v1 QA, +2 dB; the bell dips 4 dB under it |
| 4.000 | H4 > H5 | THE THUD | 181177 + 336490 | as v1 QA; 50 % point 4.0029 (measured) |
| 4.00 to 4.90 | H5 | bell muffled and far; room dulled; lane through walls -6 | | as v1 |
| 4.36 | H5 | her winded breath | her own take | as v1 QA |
| 4.55 to 4.90 | H5 | **the boys' giggle through the shut door, heard from her floor** (J-cut), rising to the snap | 480702 (same recording position that continues at 4.90) | LP 900 + 1200 Hz, far reverb, -17 rising to -9 |
| 4.90 | H6 | the snap: laughter and bell open, a fresh ding at 4.96 | | 20 ms crossfades |
| 4.90 to 7.6 | H6, H7 | group laughter outdoors; one near boy's burst on the snap | 480702; 371342 | -9, -19 under his words, -15 on the drawn laugh bob 6.20 to 6.40, off 0.6 s after the stop |
| 4.95 | H6 | (the ringer, approved take, v1 time; words 5.27 to 7.41) | voice | unchanged |
| 4.90 to 9.20 | H6 to H8 | the dusk lane, open | 689356 | as v1; -3 in the 0.6 s after the stop, +1 for the H8 wide; **cut dead at 9.20** |
| 7.51 | H7 | bell STOPS DEAD; the round button clicks back | 348225 | |
| 7.62 to 9.20 | H7, H8 | a far scooter, left to right | 828204 | cut dead at 9.20 |
| 8.21 to 9.20 | H7, H8 | birds settling (chirps only) | 562250 | in 0.7 s after the stop; cut dead at 9.20 |
| 8.067 to 9.20 | H8 | chappals: three runners out of step, toward picture right, receding (darker and quieter); the smallest a step behind, lighter (+2 semitones), fading least, so heard last | 273100 (file 1.0, 6.0, 11.0 s) | starts +0, +0.07, +0.21 s; cut dead at 9.20. Not on H7. |
| **9.20** | H8 > H9 | **hard cut into silence**: lane, birds, scooter, chappals cut dead (2-frame fade) | | mix drops from -33.5 to -45.6 dB (beds) |
| 9.20 to 12.20 | H9 | hall room tone only, lower and darker (later dusk), unlooped (same file position running on) | 635732 | -34 vs speech, LP 6 kHz |
| 9.70 | H9a > H9b | her hand sliding forward on the tile, very soft | **371032** (theshuggie, "Hand sliding on table", CC0) | 700 Hz to 7 kHz, -32 vs speech |
| 10.30 | H9 | one far crow, through the walls | 249567 | LP 2.2 kHz, -21 |
| 11.20 to 12.20 (+tail) | dissolve | the young bell (above); a faint afternoon outside through the walls fading in | 709948; 562250 (file 40 s on) | chirps 1.5 to 6 kHz at -36, scene 2 builds on it |

New sources (all Freesound CC0, HQ mp3 previews, downloaded 2026-12-04, in `src/`): 709948, 154630, 369889, 787456,
371032. Dropped from v1: the old trill bell (440870, judged as feedback/tinnitus), the moth (no lamp shot in v2), the
second step pair (v2 has one landing), the H8 crow (one crow only, in H9).

Written reasons for silence: H1 to H3 her saree (under her voice, no wind); H4 F4 arms giving way (the thud follows
in 0.2 s); H6c the boys twisting to run (under the ringer's words); H7c the arm swinging away (sad mode: no whoosh);
H9c fingers lifting off the tile (nothing to hear; the shot is the ma); the gate (nobody touches it).

Rejected (downloaded, checked, not kept): bells 479991 (its second tone rises: "dong-ding"), 524316 (the same chime
family, a harsher strike), 610096 (1.5 s between tones, too slow), 640766 (AST "Ding/Clang", not a doorbell),
786690 (one pitch repeated), 438206, 417858, 263078, 507050 (other noises in the take), 841813 (tubular bells),
571674, 361564, 442280 (one strike). Foley 452585, 97170, 71210, 119825, 393021 (labels or envelopes did not fit).

## Checks (2026-12-04, `tools/check_v2.py`, `tools/stem_vs_rest.py`)

- Loudness: -13.6 LUFS integrated, true peak -1.9 dBFS, loudest 3 s -12.1 LUFS short-term. Pre-limiter peak +1.1 dBFS
  at 0.226 s: her approved effort grunt (the voice stem alone, identical to v1); everything else under -0.4.
- Mono: L/R correlation 0.97, fold-down -0.06 dB.
- Timing: first ding onset on frame 0 (bell -20 dB in the first 5 ms, full at 5 ms); thud 50 % point 4.0029; stop:
  -22 dB at 7.51, -38 at 7.53, -48 at 7.54; H8 > H9: beds -35.8 before the cut, -45.6 after, fx -67 after.
- Phone sim (mono, 300 to 3400 Hz), each sound's loudest 15 ms vs everything else at that moment: phone +11.7, catch
  +8.6, gasp +4.1, slap +0.7 (over her pants), creak -4.5 and knee -7.5 (both under her loudest words, by design:
  she shouts as she falls); vs the 300 ms before: thud +16.8, snap +15.8, run +19.8, crow +16.4, hand +10.6, young
  bell +27. Voices over the bell in the phone band: "Aa rahi hoon..." +8.0, "aa rahi hoon!" +14.1, the ringer +10.7.
- AST: bell stem "Doorbell / Ding-dong" in H1 and H6 windows; H9 window "Crow, Caw"; the tail "Doorbell, Ding-dong";
  hand slide "Scrape, Rub". Windows under 1 s are not reliable for AST (the raw chime's own 0.6 s reads "Bell, Doorbell").
- Not done: a real-phone listen and Sourabh's ear. Watch on his listen: the knee knock is mostly masked by her shout
  (raise in `mix_hook_v2.py`, the `knee` hit, if he wants it heard); whether 1.24 s between ding-dongs feels right.
