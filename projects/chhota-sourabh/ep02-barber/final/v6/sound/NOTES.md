# v6 sound (v6-sound, 2026-11-28)

Brief: `BRIEF.md` + ep02-v6's three changes (insert snip close, ending pff, fade to 0.25 s before the end). Final run
on the v6 `final/timing.json` (P = frame 302, 564 frames, 18.8 s) and `out/final-v6-nomusic.mp4`: both MP4s built,
564 frames, audio 18.800 s.

## Files
- `mix_v6.py`: builds `out/mix-clean-v6.wav` (foley only) and `out/mix-preview-v6.wav` (foley + song), then muxes
  `out/final-v6-nomusic-clean.mp4` and `out/preview-sarjo-v6.mp4` onto `out/final-v6-nomusic.mp4` when it exists.
  Writes `cues-v6.json` (every placed cue, song offsets, gains).
- `check_v6.py`: writes `CHECK.md` (cues by level, phone band, zero beat, loudness, song onset). Reads the MP4s if they
  exist, else the wavs.
- `src/kenney-cloth1..4.wav` (+ `kenney-License.txt`, CC0): cape rustle. Every other sound is a v5 CC0 Freesound file.
- v5 scripts untouched.

## Final command (from `ep02-barber/`, after the join writes `final/out/final-v6-nomusic.mp4` and the v6 `final/timing.json`)
```
../../../.venv-voice/bin/python final/v6/sound/mix_v6.py final/timing.json && ../../../.venv-voice/bin/python final/v6/sound/check_v6.py
```
(With no argument it takes `final/timing.json` once it has a `silence` key, else the stand-in.)

## Cues (final timing)
| Reel s | Picture | Sound |
|---|---|---|
| 0.20, 1.10, 2.60, 3.60, 4.90 | ear snips (4.90 = the barber's face insert, scissors big: close too) | blade slide ("shh", soft-clipped) into a bright dry click, rising 1.5 semitones and 1.5 dB; centred (phones are mono) |
| 0.43 / 1.37 | forehead / eyelid landing | dry tick (canvas tap, high-passed, 2.5 kHz lift) |
| 0.50 | nose twitch | sniff |
| 1.53 | barber's palm | soft low thump (tap pitched down + a dull plastic knock, 1-2 kHz body, no tail) |
| 1.97, 2.07 | hand under the cape, stops at the collar | cloth rustle |
| 2.83 | nose tuft lands | clearest tick (4 dB over the others) |
| 2.93 / 3.10 | nose close-up | breath in (soft nasal inhale) / breath out |
| 3.90 / 3.97 | blow / tuft hops | "pff" / tiny flutter |
| 4.30 | tuft lands back | tick |
| 5.33 | shoulders drop | small exhale, faded out before the zero beat |
| **5.50 to 6.37** | **give-up hold** | **digital zero** (every tail faded out 8 ms, zero from 12 ms before the beat) |
| 8.13, 8.93, 9.67 | 03W / 03c | soft snips, v5 level |
| 10.40, 12.53/13.07/13.60, 14.63, 14.80 | pickup, 3 strokes, set-down, bounce | v4/v5 sources at v4's gain (+14.24 dB) |
| 17.13 | barber cuts on | cold soft snip, just before the fade starts (song at its held level) |
| 17.67 / 17.73 / 18.07 | the ending repeats the gag: pff, tuft hops, lands back | opening sources: pff 4 dB softer, flutter and tuft-back tick 3 dB softer, over the fading note |

## Song (for Edits)
- **Starts at the pickup now; nothing before it.** Source bar line 64.53 enters at reel 9.737 s (P - 0.33 s) under a
  0.35 s equal-power fade-in, so the first word heard is **"aaja" ON the pickup cut (P, 10.067 s)**. Measured onset
  of "aaja" in this upload: 64.86 (vocal band jumps 16 dB at 64.85 to 64.89), so the offset uses 64.86, not 64.90;
  the mix's vocal onset reads at P - 15 ms.
- "paas hamaare" at 12.67 s (stroke 1 contact 12.53: the word 4 frames after the bristles land), "kaahe ghabraaye"
  at 13.64 (stroke 3, 13.60), the second "kaahe ghabraaye" at 16.03 (shot E, 16.07). Held "-ye" of "ghabraaye"
  starts at source 72.09 (measured) = reel **17.30**: equal-power fade over it from **17.30 to 18.55** (1.25 s,
  silence for the last 0.25 s); the ending's pff, flutter and tuft-back tick (17.67 to 18.07) sit over the fading note; the cold snip (17.13) comes just before it. The interlude hit
  (source 75.05 = reel 20.26) is never reached.
- Rides: 3 dB under the three strokes (one window) and under the knock, 120 ms linear ramps.
- **Volume:** in the preview the song runs 2.2 dB over the foley stem (song +4.1 dB on the source, foley +2.0 dB),
  so the song sits about 3 dB louder against the brush sounds than in v5 (there: song -1 dB vs foley). Strokes still
  stand 12 to 20 dB over the 250 ms before them in the phone band. **In Edits:** put the song on `final-v6-nomusic-clean.mp4` with
  its start at **9.74 s** (the bar before "aaja"), shortest fade-in, so "aaja" falls on the pickup cut (10.07 s); song
  volume about 100 %, original audio 100 %; let it run uncut through both "kaahe ghabraaye" and fade it out from
  **17.30 s to 18.55 s** (over the held note), song clip ending at 18.55.

## Checks (final MP4s, details in `CHECK.md`)
- Every cue present by level; every one stands at least 6 dB over the 250 ms before it in the 1-4 kHz band of the
  preview (all 31 pass: ticks 24 to 30 dB, tuft back 17, sniff 20, pff 50, flutter 26, breath in/out 11/13,
  thump 14, strokes 12 to 20, cold snip 12, ending pff 20, flutter 21, tuft-back 15).
- Ear snips vs v5 (60 to 150 ms window, the whole slide + click): v6 -20.3 dBFS RMS, v5 -24.4: **+4 dB**; the click
  alone +2 dB, the rest is the denser slide. Brighter (shelf +5 dB at 6 kHz). Peak driven 2.5 dB into the stem limiter.
- Give-up beat 5.50 to 6.37 s: wavs exact digital zero; the AAC MP4s about 1e-7 (-140 dBFS) in the first 4 ms (codec
  residue), exact zero after.
- Loudness (MP4s): clean -18.9 LUFS, true peak -1.8 dBTP; preview -15.3 LUFS, true peak -2.9 dBTP, max short-term -12.6;
  no clipped samples. Song pre-limiter peaks about 2 dB into the -3 dBFS limiter.

## Open points
1. Not heard by ear (a worker has no ears): checked by levels and loudness only. The snip loudness is the call to
   hear first; lower it with `SNIP_PEAK` (pre-limiter dBFS, now +0.5) in `mix_v6.py`.
2. "paas hamaare" lands 4 frames after stroke 1's contact (the word follows the bristles); "aaja" is set on the cut,
   which fixes the rest.
