The Scene 1 light mix is built: `audio-s1-light/mix-S1-L1.wav`, 48 kHz stereo, **22.89 s** long. All four lines play whole and come through clearly. b2 cuts into her second "bai" as the brief asks.

## Events (seconds; the full list is in `timing-L1.json`)
| t | event |
|---|---|
| 0.00 | Crane: street outside (birds, far traffic) |
| 0.18 | b1 starts, softened as if through the glass |
| 1.20–1.80 | Glass sweep: street dulls, his voice opens into the room as the dive lands. Street gone by 3.3 |
| 2.46 | b1 ends; fan only |
| 3.96 / 4.56 / 5.23 / 5.96 | Her 4 pats (gaps 0.60 / 0.67 / 0.73) |
| 4.21 | m1 starts ("Be..") |
| 6.70 | Her second "bai" starts |
| 6.80 | **b2 starts** ("Ab"). Her voice fades under him and is gone by 6.95 |
| 9.82 / 9.95 / 10.54 | "Kuch" / "samajh" / "raha!" |
| 10.76 | b2 ends |
| 10.81 / 10.84 / 10.90 | Flinch: her intake of breath (0.3 s), sheet rustle, tiny bed creak |
| 12.01 | b4 starts |
| 12.68 / 12.84 | "ye button" / button click |
| 14.50 | b4 ends |
| 18.05 / 18.19 | Door: soft handle latch, then the C17 creak (until about 18.65) |
| 18.79 | He is gone; music starts (heard from about 19.4, full at 21.79) |
| 19.64 / 20.74 | Her two lone pats |
| 22.09–22.89 | End fade (for this standalone listen only) |

All b2 word times are in the json. Word times are accurate to about ±0.02 s.

## Loudness
- **Overall:** -14.8 LUFS integrated, true peak -2.4 dBTP (-2.3 after AAC). Loudest short-term -13.4 LUFS; loudness range 20.3 LU, because the quiet ending is much softer than the argument.
- **Argument (0 to 14.5 s):** -14.6 LUFS.
- **Her alone at the end:** about -36 LUFS, with the music about 20 dB under his speech level.
- **Limiter:** about 3 dB of reduction on the "Ab" where b2 lands on her "bai". That is the same voice level C17 used, and C17 hit 3.8 dB.

## Checks
- **Whisper (dry voice, mix, mono, phone):** b1, b2 and b4 come back word for word. Her line comes back as "ba ba … bAi", the same result C17 got for this take.
- **Cut-in:** I rendered her voice alone to check it. Her second "bai" starts at 6.70, he comes in at 6.80, and she is silent from 6.95.
- **No silence holes:** the quietest moment before the end fade is -49 dBFS at 13.5 s, which is the fan.
- **Clicks:** I found one real click, a small level jump in the street at the end of the glass sweep (1.8 s), and fixed it. The other sharp spots the scan finds are the fan's faint rattle, consonants and the foley hits themselves.
- **Mono:** loses 0.06 dB.
- **Phone simulation:** every line stays at least 26 dB above everything else. The mixer wrote both check renders, `check-mono-S1-L1.wav` and `check-phone-S1-L1.wav`.

## What I chose and why
- **Crane:** C17 has no dive (its glass sweep happens before frame 0), so I brought back the glass treatment for b1 from the older crane version (`audio-s1-s3/cues-A.json`) and set it to the director's dive at 1.2 to 1.8.
- **Street:** the C17 street plus the far road, then fully gone after the glass, as the brief says. C17 kept a faint wash.
- **Her cut-off:** done with a 0.15 s level fade inside the mix. The voice files are untouched and keep their C17 levels and EQ.
- **Pats:** the two pat sounds alternate, with different levels and slight pitch changes, so no two in a row match. The two lone pats are duller and slower (fx-pat-3 and fx-pat-1, lowered in pitch and with the highs cut).
- **Breath:** the first 0.3 s of `mummy-breath-2-inhale-K1`. It is the only real sharp intake among her breath takes.
- **Flinch sounds:** `fx-reach-rustle` cut to 0.3 s, plus `s2-s3/fx2-rail-creak` very low. No sting, no whoosh.
- **Door:** the director's locked note says latch and C17 uses the creak, so I used both, very soft. The door stays open for the empty-doorway shot. If you want only one, it's one line to drop in the builder.
- **Music:** same file and calibration as C17, from the start of the track, which opens softly. It fades in over 3 s, faster at the start so the fade is actually heard.
- **Timings:** the director's beats, shifted to the real take lengths. The scene runs about 1.1 s shorter than the board's 24 s.

## Files (all new, in `audio-s1-light/`)
- `build_cues_L1.py` loads the C17 cues and writes `cues-L1.json`.
- `mix_s1test.py` is an unchanged copy of the C17 mixer, because it writes next to its own folder.
- `timing_L1.py` writes `timing-L1.json`.
- The mixer also wrote `qa-S1-L1.json`, `events-S1-L1.json` and the `stems-S1-L1/` folder.

No existing file was changed and nothing was committed. I couldn't delete my scratch files in `/tmp` (the harness blocked it); they are outside the repo. Nothing else is left undone.