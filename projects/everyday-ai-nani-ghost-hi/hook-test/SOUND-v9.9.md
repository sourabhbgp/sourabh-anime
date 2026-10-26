# Hook sound v9.9: the thunder gets its time (2026-10-27)

Output: `out/hook-test-v9.9.mp4` (13.13 s; v9.8 was 10.93 s). Full build `mux_hook.sh` (the picture re-rendered with
the new strike times). Builds on `SOUND-v9.7.md` (one file per crack, the climb, no thunder without a flash) and v9.8
(no peek thunder).

## Sourabh's note on v9.8

"Still I feel like thunder is a little fast, we are not giving enough time to thunder, in the starting 4 sec."
In v9.8 the strikes came 0.9, 0.8 and 0.7 s apart. Strike 1 was ducked 20 dB 0.07 s after its flash, r2 sank after
0.45 s, and strike 2 was ducked 0.07 s after its flash, so no roll was heard.

## What changed

- **Spacing (`cues.py`):** strikes at 1.00, 2.50, 3.90 and 5.30 s (1.5, 1.4 and 1.4 s apart). Each source file's roll
  falls about 18 to 20 dB below its crack in 1.4 to 1.9 s, so most of every roll is heard before the next flash.
- **No early ducks (`mix_hook.py`):** s1, r2 and s2 play their natural roll. The only fade is 0.15 s under the next
  crack, which masks it. s3 (thunder4, the longest roll) holds full to `leave` (0.8 s), then fades to -40 dB by
  `j1` (0.6 s more): a 1.4 s roll, gone before the fingers.
- **Strike 3's dark hold is 0.3 s longer** (`leave` = s3 + CLOSE + 0.45, was + 0.15) to give that roll its time.
  `leave_end` and `j1` follow (j1 4.50 -> 6.70).
- **Picture (`render_hook.py`):** VERSION v9.9. The room push keeps v9.8's speed (6% per 4.5 s), so the longer dark
  holds still move; it is now 9% by j1 instead of 6%.
- Unchanged: gains, the quiet first second, every crack on its flash's first frame, one file per crack.

## Cue table (local s)

| t | Picture | Sound | Gain (+5 AMB_LIFT) | Roll heard |
|---|---|---|---|---|
| 0.00 to 1.00 | dark empty room, push | room tone + rain | -22 / -10 | |
| 1.00 | strike 1 (FAR) | thunder1 | -13 | 1.5 s, uncut to 2.38, fade under r2 |
| 2.50 | r2 flash (E1, brighter) | thunder5 | -11.5 | 1.4 s, uncut to 3.78 |
| 3.90 | strike 2 (MID) | thunder3 | -9 | 1.4 s, uncut to 5.18 |
| 5.30 | strike 3 (CLOSE) | thunder4 | -10.5 | full to 6.10, -40 dB by 6.70 |
| 6.10 / 6.40 / 6.70 | leave / leave_end / j1 (the grab starts) | rain fades out with the roll | | |
| 8.17 | | "Beta..." | -5 | |
| 9.73 | the rush's last frame | hit_rush | 0 | |

## Measured (`measure_hook.py out/hook-test-v9.9.mp4`; phone band 250 Hz to 8 kHz)

| Check | v9.7 | v9.9 | Rule |
|---|---|---|---|
| hit over "Beta" | +8.3 | **+8.3** | at least 8 |
| hit over the loudest thunder | +7.4 | **+7.5** | at least 6 |
| first second (200 ms max) | -37.5 | **-37.5** | quiet |
| crack peaks s1 / r2 / s2 / s3 (200 ms) | -19.6 / -15.1 / -14.5 / -13.7 | **-19.4 / -15.1 / -14.5 / -13.8** | climbing |
| level just before each next crack (100 ms min) | -37 / -36 / -34 | **-35 / -32 / -35** | the roll has rumbled down |
| integrated / LRA / true peak | -15.6 / 8.7 / -1.3 | **-16.5 / 9.4 / -1.3** | |

- Flash frames (luma over 40): frames 30, 75, 117, 159 = 1.00, 2.50, 3.90, 5.30 s, peak luma 46 / 47 / 50 / 59.
  The light climbs with the sound.
- `freezedetect=d=1.0` on 0 to 7 s: no freeze.
- Integrated is 0.9 LU quieter than v9.7: there is more quiet roll and dark room, and the plain master gain is already
  at its cap (+2.2 dB, set by the hit's headroom). Raising it would push the hit into the limiter.

## To judge by ear

- The hook is 2.2 s longer: 2.2 s more of thunder before the grab. If the start now feels slow, close the gaps to
  1.3 s (s3 at 4.9) before cutting any roll.
