# Darwaza v3b: pace notes (the Hook and every join)

Sourabh on v3 (2026-11-22): "As soon as the hook happened it was very fast. In just 1 second she falls, and the next
second she has moved to the past." Brief: `../../AUDIO-BRIEF-V3-PACE.md`.

Files: `mix_v3b.py` (a copy of `mix_v3.py` with a `PAD` table and the changes below), `darwaza-v3b-mix.wav` / `.mp3`,
`stems-v3b/`, `timing-v3b.json` (now with `pads`), `gates_v3b.py` and `gates-report-v3b.txt` (PASS),
`measure_joins.py` (the table below, from the stems: `timing-joins.json`, `timing-v3b-joins.json`), `listen.html`
(v3b with markers and the join table; v3 kept as a second player). v3 files are untouched.

**Length: 125.31 s (2:05.3), v3 120.31.** +6.3 s put into joins, 0.9 s taken back from dead air inside scenes, +0.4 s
longer box hold. No line, take, cut inside a take or voice tempo changed. The first 2.72 s are v3's (difference
46 dB down; the master gain moved 0.07 dB).

## The joins, measured

"Quiet" = no voice or story sound within 35 dB of her speech level (`measure_joins.py`). Rushed = marked R.

| Join | v3 | v3b |
|---|---|---|
| **Hook to S1** (present to past) | R. She lands 3.15; far bell 3.70; her young voice 4.60, only 1.45 s after the body and 0.5 s BEFORE the cut; dissolve 0.8 s (5.10 to 5.90); the ear ring cut short at 2.25 s | Glasses 3.00, body 3.15, then **3.3 s still on the floor**: world muffled, ear ring (5.1 s, lets go in the dissolve), BELL 2 far 4.35, one slow breath 5.45. **Dissolve 1.6 s** (6.45 to 8.05): the muffle lifts while the evening crickets go and the morning birds, lane and fan rise. Her young voice 7.65 (4.5 s after the body, 1.2 s into the dissolve, opening from soft memory to clear) |
| S1 to S2 | R. Palm on the door holds 2.6 s with the bansuri up (good), then his phone voice 0.10 s into a 0.8 s dissolve | Palm hold the same; **dissolve 1.3 s**, his voice **0.90 s** in; the crow moved off his first word |
| S2 to S3a | R (mild). The unopened box held 1.0 s, then the clock on the cut | Box held **1.4 s**; the bansuri runs straight through (no cut) |
| S3a to S3b | R. The shut door rings 0.9 s; the chime 0.12 s after the cut, his voice note 0.30 s | Door rings **1.2 s**; chime **0.30 s**, voice note **0.75 s** (quiet before it 0.38 to 0.86 s) |
| S3b to the floor | Designed hard cut (the turn): bell 1 again, its second tone cut by the Hook's thud. Not rushed by design | Unchanged |
| The floor to the call | R (mild). Scooter starts 0.35 s after the courier's line; first ring 2.2 s after that, mid-fade | First ring **2.8 s** after the scooter starts (+0.6 s of the floor alone) |
| The call to the days | Ring stops mid-ring, 2.0 s of the empty hall, then the morning lane and the bansuri's return. Not rushed | Unchanged |
| The days to the sweater | Cut on her "beta" (designed); next line 1.60 s later | Her palm down the sleeve 0.3 s longer: next line **1.90 s** after "beta" |

Music never cuts at a join: M1 runs from the taxi to the light dying in S3b; its two parts are re-timed (pitch kept,
x0.927 and x0.920, v3 x0.954) so its breath still falls on his "Achha" and its second part still enters just after
bell 4, its last note still dying with the light. The silence on the floor and in the call is v3's (designed).

## Time taken back (dead air only)

- S3-A1: the clock alone before bell 5, 3.1 to 2.8 s.
- E2, the days: the first two dissolve shots 2.5 to 2.2 s each (the dusk shot keeps 4.0 s).

## Also fixed

- The hall's room tone ran out at 105 s in v3 (an 8 dB drop of the room inside E3, under "Tumne kaha tha na");
  v3b adds a third stretch so it runs to the end.
- `mix_v3.py` sized its buffer for a 124 s reel; `mix_v3b.py` uses 130 s.

## For the video

Every cut moves with the audio: `timing-v3b.json` `cuts` (audio_start) and `pads`. The Hook floor frame (H-07) is now
3.15 to 6.45 s and S1-01 runs 6.45 to 10.55 (4.1 s, was 2.4) with a 1.6 s dissolve in; S2-01's dissolve is 1.3 s.

## Gates (`gates-report-v3b.txt`): PASS

-14.1 LUFS, true peak -2.8 dBTP (-1.5 after AAC), short-term max -10.4, no clicks, no dropouts, edges clean, mono and
phone margins for every line as v3, her speech spread within 4 LU, the bansuri over the room where it should be heard,
silent in the hook and on the floor and in the call.
