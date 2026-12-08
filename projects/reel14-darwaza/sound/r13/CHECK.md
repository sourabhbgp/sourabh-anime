# Darwaza r13 sound: check (SOUND-R13-BRIEF.md, 2026-12-08)

Sound only, on the r12 clock (161.967 s). No picture work. r12 untouched.

## Files

| File | What |
|---|---|
| `PERSPECTIVE.md` | every line: who, where, treatment |
| `NEW-TAKES.md` | the five new ElevenLabs takes, picks, pitch and length, the builder's notes |
| `voices_r13.py` | new takes spliced + perspective per line > `stems/voice-s1.wav` .. `voice-s10.wav`, `stems/voice-s4-phoneA.wav`, `voices-r13.json` |
| `mix_r13.py` | r12 scene + music stems, r13 voices, music dips under far lines, r12 glue/limiter/-14 loop > `reel-r13.wav`, `reel-r13.json`, `stems/{voice,scene,music}.wav` |
| `airport_r13.py` | airport insert kit > `airport/airport-bed.wav`, `airport/airport-line.wav`, `airport/airport.json` |
| `measure_r13.py`, `whisper-r13.json` | Whisper on every line (as r12) |
| `whisper_ab.py`, `whisper-ab.json` | r12 vs r13 on whole phrases, mono + phone with noise (3 seeds) |
| `cmp_takes.py`, `takes-cmp.json`, `phr_f0.py`, `f0_lines.py`, `r13lib.py` | take picking (length, phrases, pitch) |

Takes: `voice/scenes/r13-*.txt`, `voice/takes/r13-*`, `voice/beats/r13-*/`.
Rebuild (from `projects/reel14-darwaza`): `../../.venv-voice/bin/python sound/r13/voices_r13.py && ../../.venv-voice/bin/python sound/r13/mix_r13.py`

## What changed, per line

Unchanged from r12: the hook and its echo (approved), scene 2, every phone line (band-limited, no room), scene 5's
desk line, scene 10's door lines except "itna sa" and the sobs, and "Ghar jaiye". Outside the processed windows the r13
voice stems sum to r12's voice stem exactly (max difference 6e-11).

| Line | Change |
|---|---|
| s3 "flight chhoot jayegi" | walks away: -3 dB, top falls, porch room up |
| s3 "Beta, ek baar gale toh" | porch room |
| s3 "Pahunch ke phone karta hoon" | goes down the step: -3.5 dB, top falls, lane room up |
| s3 "Aaoge toh ghanti..." | her call into the lane: lane room |
| s3 "Bilkul nahi!" | at the cab: -2 to -3 dB, lane room |
| s3 "Jab tak daantogi nahi..." | **the cab leaving: far and receding**, -3 > -6.5 dB, 9 > 5 kHz, lane room, slight pan; music -5.5 dB under it |
| s4 "Mummy! Pahunch gaya!" | its own stem (`voice-s4-phoneA.wav`) for the airport restore |
| s5 "Haan haan..." | NEW TAKE, hall room |
| s7 "Beta...?" | the floor wide: -2 dB, more hall |
| s7 "ungli kyun hata li?" | closer and drier |
| s8 "Suno! / Mera Beta nahi dikha? / Tumhare saath..." | NEW TAKE; the middle phrase is off screen on the boys: -3.5 dB, 8 kHz, lane room, slight pan |
| s8 "Pagal Dadi!" | backing off: -1.5 > -4 dB, lane room |
| s9 "Mummy, two minute hain bas." | NEW TAKE (Beta 45, lower, weary), office room |
| s9 "Beta! School ki chhutti ho gayi?" | NEW TAKE (old woman's happy voice), hall room |
| s9 "...Mummy?" | office room |
| s10 "Aa gaya! Mera Beta aa gaya!" | NEW TAKE (lower), hall room |
| s10 "Woh toh itna sa hai" | the wide: -1 dB, porch room |
| s10 sobs | the wide: -1.5 dB, porch room |

Music dips under the lines that move away: 1.0 to 5.5 dB (`reel-r13.json`, `music_dips_db`). No other music change
(score v9 as r12).

## New takes (details in NEW-TAKES.md)

Mummy's pitch now ages one way: 30 = 238 Hz, 48 = 246-253, 55 = 193, 68 calm 164-225, 68 excited 235-285 (were
301-347). The hook (326 Hz, panting) is left as he approved it. Beta 45 "two minute" 242 > 173 Hz.
Four of five takes are within 10 % of the old length. **Beta 45 "two minute hain bas" is +17 % (1.79 > 2.09 s): now
94.49-96.58**, still before the cut to her.

## Loudness, mono

- -14.1 LUFS integrated, -1.9 dBTP (WAV); after AAC 256k: -14.1 LUFS, -1.8 dBTP. LRA 9.2 LU.
- No 10 ms window under -70 dBFS (no holes).
- Mono fold-down: no loss (mono vs stereo 0.0 dB), L/R correlation never below 0.15.

## Whisper (large-v3-turbo)

Whole phrases, r12 vs r13 (`whisper-ab.json`; mono, then phone band + noise at -30 dBFS, 3 seeds):

| Phrase | r12 | r13 |
|---|---|---|
| "Mera Beta nahi dikha?" (the old take read "Mina bete" on the clean stem) | 4/4 | 3/4 ("nahi" heard "mein" once) |
| "Beta! School ki chhutti ho gayi?" | 0/4 ("chhutpi", "shuti") | **4/4** |
| "Aa gaya! Mera Beta aa gaya!" | 1/4 ("Beeta" in noise) | 3/4 |
| "Haan haan, tum kaam karo..." | 4/4 "haan haan" | 4/4 |
| "Jab tak daantogi nahi, ungli nahi hataunga!" (far) | 4/4 | 2/4 whole; the last word goes to "hatao" in 2 of 3 noise runs. Mono: whole |
| "Mummy, two minute hain bas." (Beta 45) | 4/4 | mono whole; the noise runs blur "Mummy" or "bas" (2 of 3 keep "two minute") |
| "Pagal Dadi!" | 3/4 | 4/4 |
| "Beta, ek baar gale toh" | 4/4 | 4/4 |
| "Beta...?" / "itna sa" | same as r12 (both weak in noise in both versions: the takes) | same |

Per line (`whisper-r13.json`, as r12's measure): 27 of 34 lines read the same or better. Lower in phone + noise: the
far cab line (1.00 > 0.85), "two minute" (1.00 > 0.57), "itna sa" (0.91 > 0.48), "Beta...?" (0.50 > 0.00), s3 L1 (a
Whisper loop on the noise pass; its mono and phone passes are 1.00 and the whole-phrase test is 4/4). The scene 8
per-line rows are not usable: the short lines sit back to back and the windows take in their neighbours (the
whole-phrase test above is the one to read).

## Open, for his ear

1. The cab line at its far end ("...hataunga") is on the edge on a phone in noise: if he wants it clearer, take
   `s3 L4b` to -5.5 dB and 6 kHz at the end (`voices_r13.py`, `P`).
2. Beta 45's weary take is the least robust in noise; take `r13-s09b2-a` or the old take pitched down are the fallbacks.
3. The hook "aa rahi hoon" is still the one high old-Mummy line (approved hook, panting).
4. Nothing has been heard by a person yet: he approves the complete audio.

## Airport insert (for the r13 builder)

`airport/airport-bed.wav` (7.0 s, stereo) + `airport/airport-line.wav`, file t = 0.5 on the cut into the airport:
the gust on the cut, snow hush, the airport front far off (no voices), his trolley's last roll, one far car at
cut + 2.75 s, his DIRECT "Mummy! Pahunch gaya!" at cut + 1.0 s (dry + open-air snow room -22, the approved r8/r10
treatment, the airport front 3 dB under it). Bed level matched to the r10 airport (-26.5 dB over the shot), line at
r12's line A level. Cut the bed where the shot ends (4 to 6 s after the cut, 20 ms fade). Then drop
`stems/voice-s4-phoneA.wav`, keep "Aur haan, khaana bhi kha liya!" as phone on her shot, and keep the score running
under the insert (never a drop). Steps in `airport/airport.json`.
