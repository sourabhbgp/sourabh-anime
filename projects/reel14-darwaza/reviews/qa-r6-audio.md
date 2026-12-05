# Reel 14 Darwaza: independent AUDIO QA, hook to scene 4 (r6)

Reviewer: independent QA agent (did not build this), 2026-12-05. Brief: `SOUND-QA-R6-BRIEF.md`. Report only, nothing fixed.
Checked: `video/r6/hook-s4-r6.mp4` (its AAC audio), `sound/r6/reel-r6.wav` + `reel-r6.json` + `mix_r6.py` + stems,
the scene mixes (`sound/hook|s2|s3|s4/mix_*_r6.py` and their stems), `sound/r6/CLOCK.md`, `sound/s4/CUES.md`,
`sound/score/NOTES.md` + `build_score_v3.py`, `voice/s2|s3|s4/`, `director/EMOTION-PACING.md` section 5,
`video/r6/CHECK.md`, and labelled frame strips of the MP4 around every cued action. `reviews/qa-r5b-audio.md` was read
only after this pass was finished (follow-up table at the end).

## Verdict: PASS (no blocker)

**0 major, 3 minor, 4 nits.** Every line is clear on phone and mono, loudness and true peak are on target, no clicks at
any edit, no loops or hum, every seen action has its sound on its frame, and the score follows the plan (swells on the
slam break, 05c and her relief face, resolved end). The minors are three level moves you can hear: the limiter takes
8 dB off the trolley thumps, the P3 note still lands as a step at the end of the shoes shot, and the time-jump swell is
pulled down 9 to 11 dB in 0.3 s in the quiet hall just before "Mummy, flight chhoot jayegi!".

## How it was checked

- MP4 audio vs `reel-r6.wav`: lag 0 samples, both 63.333 s (1900 frames at 30 fps).
- Loudness of the MP4 (EBU R128 after AAC); short-term max per 2 s window.
- Limiter work: pre-limiter sum of the three stems vs the final mix, peak per 10 ms (gain reduction), and which stem
  drives each peak.
- Clicks: 2 ms peaks of a 6 kHz high-pass vs a 0.5 s running median, per stem and on the mix; sample-step check at
  every flagged spot.
- Sync: onset of each cued sound in its scene's own fx/bell/voice stem (5 ms envelope) vs the scene json, and
  frame strips of the picture at the same frames.
- Intelligibility: Whisper large-v3-turbo (`mlx_whisper`, language hi) on the MP4's audio for every line: mono, left
  channel only, phone sim (300-3400 Hz), phone + noise at -30 dBFS and at -24 dBFS (my own noise seed), vs the clean stem.
- Voice age and perspective: F0 per line (YIN, 10 ms hop), energy over 4.5 kHz (close vs far), phone-band share.
- Score: 25 to 100 ms envelope of the as-heard music stem vs `score_v3.wav` (gives the applied duck curve), 1 s dip table,
  100 ms steps, music vs bed (300 Hz-4 kHz) from `reel-r6.json`.
- Beds: 0.5 s waveform search for repeats at lags over 1 s in every scene's beds stem; scene stem per 0.5 s for dead air.

## Issues

Times are reel seconds (frame = s x 30). Fixes go in NEW files (`mix_r7.py`, `mix_s3_r7.py`, `mix_s4_r7.py`,
`build_score_v4.py`), never edited in place.

### 1. MINOR: the limiter works too hard (8 dB on the trolley thumps, 4.5 to 5.5 dB on the loudest voice peaks)

- Measured (pre-limiter peak vs final, 10 ms): **pre-limiter peak +6.1 dBFS** against a -1.9 dBFS ceiling (rule: at most
  3 dB over). Gain reduction over 3 dB:
  - **22.50-22.66 (frames 675-680, S3-01a): 8.0 dB**, driven by the scene stem (+6.3 dBFS): the two wheel thumps over the
    threshold. For about 0.2 s the limiter also pulls the lane and the score down 8 dB (a small pump) and squashes the
    thump into a flat knock.
  - 1.57-1.81 (the hook THUD): 8.0 dB. Approved hook sound, listed for his ear only.
  - 9.16-11.44 ("Ghanti tod doge kya! Ungli hatao!"): 4.6 to 5.3 dB on her voice peaks (the loudest line in the reel,
    short-term max -10.5 LUFS at 11.3 s, 3.5 dB over the scene 3 lines).
  - 37.69-37.87 (his laugh "Bilkul nahi!"): 5.5 dB; 39.10-39.36 ("Jab tak"): 4.4 dB.
- Cause: `mix_s3_r6.py` line 216 levels the thump slices by RMS (`lvl(th[0], -5)`, `lvl(th[1], -8)`): a 0.3 s slice with
  one sharp transient comes out with a peak far over speech. No glue stage before the bus limiter in `mix_r6.py`.
- Fix: in `mix_s3_r7.py` thump1 `-5 > -11`, thump2 `-8 > -14` (6 dB down; they are short hits and still read). In
  `mix_r7.py` add the glue compressor from `sound-mix` before the limiter (about 2:1, attack 10 ms, release 100 ms,
  threshold so it takes at most 2 to 3 dB on the scold and the laugh). Pass mark: pre-limiter peak at most +1.1 dBFS
  (ceiling + 3) outside the approved hook thud; no 10 ms window with over 3 dB of limiting after 6.7 s.

### 2. MINOR: rise 1 still arrives as a step: P3 jumps 12 to 15 dB in 0.1 s at 17.90-18.00 (frames 537-540)

- Measured (music stem, 25 ms): -31/-27 dB at 17.85-17.90, **-19 at 17.925, -16 at 17.95**. The same jump is in
  `score_v3.wav`, so it is the bridge-to-phrase handover, not the duck (no line there, duck 0 dB).
- Cause: `build_score_v3.py` line 164 sets `P3_IN = shoes + 2.17` = 17.50, but P3's attack really lands about 0.42 s
  later (17.92). The -5 > 0 dB swell (17.50-18.30) is already near 0 when the note starts, so the arrival is not softened.
- Fix (`build_score_v4.py`): set `P3_IN` from the measured attack (onset of track 13.0 after the seg 1 shift, about
  17.90) and make the swell -8 > 0 dB over 1.2 s from there; or raise the held-ga bridge under it to -3 dB so the step
  from bridge to note is at most 5 dB. Pass mark: no 0.5 s move over 5 dB in 17.4-18.6.

### 3. MINOR: the time-jump swell is pulled down 9 to 11 dB in about 0.3 s at 19.85-20.10 (frames 596-603), in a quiet hall

- Measured (music stem, 50 ms): -21/-23 dB at 19.70-19.85, **-28 at 20.00, -32 at 20.10**; the score itself falls only
  about 3 dB there, the rest is the 7 dB duck for "Mummy, flight chhoot jayegi!" (20.43). The scene stem is at -39 dB
  in 19.5-20.0 (b1, the empty hall) and the sneaker only comes at 20.333, so nothing masks the move: it reads as the
  music being yanked down at the end of rise 2. 100 ms duck slope 6 dB (steepest in the reel).
- Cause: `mix_r6.py`: the LA duck window starts at `LA - 0.2`, then the 0.4 s look-ahead and the 0.15 s Hann smooth
  pull it to about 19.8; the score contour (`timejump + 0.87 > + 2.07`, 0 > -6) runs at the same time.
- Fix (`mix_r7.py`): no look-ahead for LA (as done for L3), and ramp its 7 dB over 20.20-20.55 so it lands under the
  sneaker (20.333) and the first syllable (20.433); in `build_score_v4.py` spread the contour fall over 2.5 s
  (timejump - 0.2 > timejump + 2.3, qsin). Pass mark: no 0.3 s fall over 5 dB before 20.33; music still 15+ dB under LA.

### 4. Nit: the tease still loses its swell just before "Aaoge" (33.4-33.9)

- Measured: music -15 dB at 33.4, -26 at 33.7, -29 at 33.8; her first word 33.983. About 7 dB of that is P6's own decay
  (in `score_v3.wav`), about 3 dB is the duck starting 0.2 s early (the speech mask is widened by `np.convolve(on, 15)`
  and the 0.15 s Hann smooth, even with look-ahead off). The line itself passes: music 17.2 dB under, Whisper 1.0.
- Fix: bridge P6's decay with a held ma (3 dB under, as the other bridges) to 34.0, and exclude L3 from the mask
  widening so the duck starts ON 33.983.

### 5. Nit: the phone voice fizzes on "daanto mat!" only (57.69-58.35)

- Measured (voice stem, over 5 kHz): "Khaana bhi kha liya," -90 to -100 dB (clean phone band), **"daanto mat!" -36 to -40
  dB**, from 57.69. The phone voice changes colour inside one line.
- Cause: `mix_s4_r6.py` line 106 applies `tanh` saturation AFTER the 320-3300 Hz band-pass, normalised to the part's
  peak: the louder "daanto mat!" clips harder and makes harmonics above the band.
- Fix (`mix_s4_r7.py`): a 4th-order low-pass at 3.6 kHz after the `tanh` (or saturate before the band-pass).

### 6. Nit: the trolley transients sit 70 to 120 ms after their placed time

- Measured onsets: S3 thumps 22.49 / 22.61 (planned 22.383 / 22.543, about +3 and +2 frames); S4 trolley stop 51.985
  (planned 51.867, frame 1559.6 vs 1556). The honk body lands at 22.35, 2 frames after the cut it sits ON (22.267).
- Picture: the trolley does not move in S3-01a (frames 668-682) or S4 shot 2 (1554-1560), so no sync error can be seen.
  The slices (`sc[5.82:6.12]`, `sc[5.24:5.40]`) start before their transients. Fix only if the trolley gets motion:
  onset-align the slices with `onset()` as the gust is.

### 7. Nit: the two weakest key words under room noise ("flight", "ungli")

- Whisper on the MP4 (after AAC): phone and mono 0.96 to 1.0 for every line except the approved hook take. With phone +
  noise at -30 dBFS: "Mummy, flight chhoot jayegi!" **0.87** ("chhoot" heard as "jhoot"), the cab line **0.94** ("ungli"
  heard as "ungeer"; the builder's own run also 0.94). At -24 dBFS noise "flight" and "ungli" drop out. Phone-band
  SNR: cab line 10.6 dB, "flight" 11.5 dB (the two lowest).
- Fix only if the real-phone pass with a fan on loses them: +1.5 dB on L4b from "ungli" (40.08) or the cab idle -2 dB
  under it; LA +1 dB.

## For his ear (not counted)

- Hook "aa rahi hoon!" (approved take): Whisper 0.75 mono / phone, 0.67 with noise (drops "hoon"). Unchanged.
- The hook THUD takes 8 dB of limiting (issue 1); it is the approved sound.
- Voice ages (F0 median, Hz): old Mummy hook 327 (panting), S3 Mummy 246 / 254; young Mummy S2 239; chhota giggle
  about 400 (a child); Beta 213 to 218 calm, 258 rushing / shouting (cast Chinku about 170 calm; shouting lifts every
  voice to 200+). S3 Mummy still sits at the young S2 Mummy's pitch (as r5b noted); only the drawing shows the years.
- The S4 gust is a wind "whoosh" on a hard cut (AST: Whoosh, swoosh). It has a cause on screen (snow, wind), so it is
  not a comic transition sound; it is the reel's loudest short hit after the thumps.

## What passes (with numbers)

| Check | Result |
|---|---|
| Loudness (MP4 after AAC) | **-14.1 LUFS**, true peak **-1.7 dBTP**, LRA 6.4 LU; loudest 3 s window -10.5 LUFS (11.3 s, the scold) |
| Length and clock | MP4 video 63.333 s / 1900 frames, audio 63.333 s, lag 0 vs `reel-r6.wav`; offsets 6.733 / 18.333 / 46.6 / 63.333 as `CHECK.md` |
| Intelligibility (Whisper, MP4) | mono and left-only 1.0 on every line but the hook; phone 0.96-1.0; phone + noise -30: S2 1.0, L1 1.0, LB 1.0, tease 1.0, "Bilkul nahi" 1.0, "Mummy! Pahunch gaya!" 1.0, phone line 1.0; LA 0.87 and cab line 0.94 (issue 7) |
| Mono | mono fold-down loses 0.03-0.21 dB per scene; L/R correlation 0.91 (S3) to 0.99 |
| Perspective | S2 Mummy close and bright inside; Beta part A in the hall IR; Mummy at the open door on the outdoor IR; cab line close and full band on 04f (energy over 4.5 kHz -17.5 dB) then darker and panned left from the wide 04c (-22 dB), as the cab leaves left on screen (frames 1150-1200); S4 "Mummy! Pahunch gaya!" direct full band; "Khaana bhi kha liya, daanto mat!" true phone band (0.4 % under 250 Hz, 0.5 % over 3.6 kHz) |
| Lines vs beds | scene stem 13.3-28 dB under every line (12+ rule); music 14.9-21.3 dB under lines (median 17.4), 8.6 dB under speech in gaps |
| Hits on picture | S2 steps 7.28-8.06 as she crosses; latch 8.353 (her hand on the handle, frame 250); door open = the outside bed opens up on the cut (262); bell dings exact (+5 ms) and dies on the switch; jump catch 13.323 on the cut into her arms (frame 400); sneaker 20.333 exact on b2 (frame 610); trolley rolling 21.263 on b3; honk on the 01a cut (issue 6); SLAM 31.478 on the hard cut (frame 944, -5 ms); cab pulls away with the idle rising 38.9-39.9 as the car leaves left; S4 gust 51.805 on the hard cut (frame 1554) with the jet dead on it; far car 54.55; her exhale 55.905 on her room shot |
| Silent on purpose | his fingers on her slipper (27.53, frame 826) sit under "Pahunch ke phone karta hoon": no sound on a word is right |
| Backgrounds | no dead air (scene stem never under -44 dB before the fade); no loops (worst 0.5 s waveform match at lags over 1 s: 0.49 in S3, 0.67 in the S4 jet, a tonal drone, not a repeat); no hum (the S4 fan is an unlooped 8.5 s of a 30.7 s recording with drift); birds: dusk lane in S4 shot 1, sparrows through her window in shot 3, the S3 lane top 6 dB darker on the 05c hold (over 4 kHz -37 > -44 dB) |
| Score map | first note in the bloom, emerging under the bell (accepted #7), warm under S2; rise 2 carries the time jump (-18.7 dB at 18-19 s, scene 23 dB under); rise 3 on her face break after the slam (-17.2 at 32-33); swell on 05c (-16.9 at 43-44, upper Sa about 44.6); P9 on the plane, upper Sa in the flight shot (-18.6); swell on her relief face after "daanto mat" (-17.8 at 61-62); no percussion, no comic sound anywhere |
| Dips | 1 s windows worst 4.3 dB (36-37, ducked under the tease, planned); no window over 6 dB; music over the bed (300 Hz-4 kHz) +4.5 on her arms open, +9.6 empty step, +17 to +24 in scene 4 |
| Clicks at edits | none in the music stem (splices 12.58-12.86, 31.25-32.03, 57.93-58.37 and every bridge clean); none at the joins 6.733, 18.333, 46.6; the only HF spikes are the slap (0.8), thud (1.57), thumps (22.50, 22.62), the trolley stop (51.985, a natural transient, not a sample jump) and voice consonants |
| End tail | the score fades to -57 dB on Sa over the 1.0 s dissolve to black, the room fades with it, last 10 ms at -54 dBFS: no cut-off |

## Follow-up on `qa-r5b-audio.md` (every item checked in r6)

| r5b item | r6 status |
|---|---|
| 1 MAJOR cab line unintelligible | **Fixed.** Scene 14.8 dB under (was -2.9 over), phone-band SNR +10.6 (pass mark 10), Whisper phone 1.0; with noise 0.94 (issue 7) |
| 2 MAJOR scene 3 beds too hot | **Fixed.** Scene stem 15.1-19.7 dB under every S3 line; music over the bed +4.5 dB on her arms open (pass mark 3), +9.6 to the slam |
| 3 MAJOR music on top of "flight chhoot jayegi" | **Fixed.** Music 18.2 dB under; largest 100 ms move inside the line 6.0 dB (the score's own phrase end, masked by the voice). New: the drop now sits just before the line (issue 3) |
| 4 tease duck before "Aaoge" | **Partly.** Level fixed (17.2 dB under); the swell still collapses 0.2-0.5 s before the word (issue 4, nit) |
| 5 rise 1 a 10 dB step | **Not fixed.** Still a 12-15 dB step at 17.90-18.00; the swell is placed 0.4 s before the note (issue 2) |
| 6 sneaker and jump catch silent | **Fixed.** Sneaker 20.333 exact on b2; catch 13.323 on the cut into her arms |
| 7 first note under the bell | Accepted in NOTES (score emerges as the bell dies); measured as described |
| 8 cab close-up played far | **Fixed.** Close and full band on 04f/04g, distance from the wide 04c |
| 9 breath catch on 05c | **Fixed.** Voice stem silent (-58.5 dBFS max) through 41.2-46.6 |
| 10 thumps on a still shot | **Fixed** (now on S3-01a, 22.50 / 22.61); new: they drive the limiter 8 dB (issue 1) |
| 11 end tail unresolved | **Fixed.** Scene 4 ends on Sa, room and music fade together to black |
| 12 chirpy lane on the 05c hold | **Fixed.** Lane over 4 kHz 6.6 dB darker on the hold |
