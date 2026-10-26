# Hook sound v9.7: the thunder from 0 to 4.5 s (2026-10-27)

Output: `out/hook-test-v9.7.mp4` (10.93 s, the v9.7 picture with the r2 flash). Build: `mux_hook.sh --mux-only`.

## Why v9.5 sounded better than v9.6 (measured, phone band 250 Hz to 8 kHz, 100 ms RMS)

| | v9.5 | v9.6 |
|---|---|---|
| 0.0 to 0.95 s | room and rain only, about -38 dBFS: a quiet empty room | the hardest crack in the set (thunder4) on frame 0 at -12, rolling at -20 to -26 into strike 1 |
| between cracks | each strike falls to -32 to -36 before the next: dips of about 20 dB | thunder never below about -25 from 0 to 3.9 s, except two short dips (1.8 s, 3.1 s) |
| crack peaks | climb: -19, -13, -11 | flat: -10 (frame 0), -19, -13, -13, -11; the opening crack as loud as the close strike |
| file use | each crack a different recording | thunder4 heard twice (frame 0, strike 3), thunder2 twice (roar 2, peek) |
| hit over the loudest thunder | +7.2 dB | +6.2 dB |

1. **No silence to start from.** In v9.5 the first crack comes out of a quiet room. In v9.6 the loudest crack is on frame 0, so there is nothing to jump from, and strike 1 (meant as the false scare) sounds smaller than what came before it.
2. **A wall of thunder.** Strike 1 kept rolling (-21 to -24) into roar 2, and the opening roar ran into strike 1. For 4 s the strikes merged into one loud stretch: the "brick of sound" the ambience skill warns about. v9.5's gaps are what made each strike an event.
3. **No climb.** v9.6's peaks are all about the same level, so nothing builds toward her.
4. **Repeats.** The same crack twice in 3.4 s is heard as a sample, not as weather.
5. **Smaller hit margin**, from more loud thunder at the same master push.
6. Sourabh's later note: thunder without a flash does not match the picture. A roar over the dark room and a roar between flashes both had no light to show her.

## What v9.7 does

- **0 to 1 s: the quiet empty room again** (opening roar removed, per Sourabh's light rule).
- **Strike 1 back to v9.5's sound:** thunder1 on its flash, faded out 0.07 s after the flash. Then 0.6 s of near quiet (-36).
- **r2 (1.90 s), the second and stronger roar, with its own flash** (the coordinator's picture, E1, brighter than strike 1). It uses a **new recording, `thunder5.wav`**: an unused event from the same public-domain storm (source 6.24 s, first rise at 20 ms like the other cracks, its body building to the loudest at about 0.12 s, on the flash pulses at frames 2 to 4; `make_thunder5.py`). It is a low, heavy crack with a roll (low band as loud as the phone band), unlike the sharper cracks around it. It holds for 0.45 s, then sinks about 20 dB, so strike 2 cracks out of a dip (-35).
- **Every thunder is a different event** of the source: thunder1, 5, 3, 4 on the strikes, thunder2 on the peek. Nothing repeats.
- **A climb in sound and light:** crack peaks -19.6, -15.1, -14.5, -13.7. The flash lumas follow (45.8, 47.4, 50.5, 58.6).
- **All strikes 1 dB lower (r2 1.5 dB lower) than v9.6's gains.** The master's plain gain is at its cap (+2.2 dB), so lowering the thunder widens the hit's margin directly.
- No new synthesized sound, nothing that moves in pitch, no music. No downloads: only the existing public-domain source.

## Cue table (local s; gains on the file, plus AMB_LIFT +5)

| t | Picture | Sound | Gain | Envelope |
|---|---|---|---|---|
| 0.00 | dark empty room, slow push | room tone + rain | -22 / -10 | steady; rain fades out from `leave` to `j1` |
| 1.00 | strike 1 flash (FAR, 7 frames) | thunder1 | -13 | full to 0.18 s after the crack, -20 dB by 0.30 s, cut at 1.93 |
| 1.90 | r2 flash (9 frames, brighter) | thunder5 (new) | -11.5 | full to 0.45 s, -20 dB by 0.68 s (2.58), cut at 2.73 |
| 2.70 | strike 2 flash (MID) | thunder3 | -9 | full to 0.25 s, -20 dB by 0.37 s, cut at 3.43 |
| 3.40 | strike 3 flash (CLOSE) | thunder4 | -10.5 | full to `leave` 3.90, -40 dB by `j1` 4.50 |
| 4.50 to 5.67 | grab, peek | room tone only | | |
| 5.67 | peek lightning | thunder2 (soft) | -16 | ends before "Beta" |
| 5.97 | | "Beta..." | -5 | unchanged |
| 7.53 | the rush's last frame | hit_rush | 0 | unchanged |

## Measured (`measure_hook.py out/hook-test-v9.7.mp4`)

| Check | v9.5 | v9.6 | v9.7 | Rule |
|---|---|---|---|---|
| hit over "Beta" (phone, 200 ms) | +8.7 | +8.3 | **+8.3** | at least 8 |
| hit over the loudest thunder | +7.2 | +6.2 | **+7.4** | at least 6 |
| first second (phone, 200 ms max) | -37.8 | about -12 | **-37.5** | |
| dip before each crack (phone, 100 ms min) | -36 / -36 | -26 / -34 / -35 | **-37 / -36 / -34** | |
| crack peaks (phone, 200 ms) | -18.9 / -13.8 / -13.3 | flat | **-19.6 / -15.1 / -14.5 / -13.7** | |
| integrated / LRA / true peak | -15.0 / 9.1 / -1.3 | -15.3 / 8.6 / -1.3 | **-15.6 / 8.7 / -1.3** | |

The hit is -6.3 dBFS, "Beta" -14.6, the gap before the hit -45.0 dBFS, the peek thunder -21.6, the laughs -10.9 / -17.9 / -24.5. LRA is 8.7, not v9.5's 9.1. The longer file holds one more loud-ish strike, and the 3 s windows LRA uses smooth over the dips. The dips themselves are as deep as v9.5's.

## To judge by ear (Sourabh)

- Whether r2 reads as "stronger" than strike 1: it is 4.5 dB louder and much heavier in the low end (a phone plays it as fuller, a speaker as bigger).
- Whether four flashes in 2.4 s (1.0 to 3.4) now feels like too many. If so, cut strike 2, not r2.
