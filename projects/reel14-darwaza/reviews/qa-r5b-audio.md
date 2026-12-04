# Reel 14 Darwaza: independent AUDIO QA, hook + scene 2 + time jump + scene 3 (r5b)

Reviewer: independent QA agent (did not build this), 2026-12-05. Brief: `SOUND-QA-R5-BRIEF.md`. Report only, nothing fixed.
Checked: `video/r5/hook-s2-s3-r5b.mp4` (its AAC audio), `sound/r4/hook-s2-s3-r4.wav` + `.json` + `mix_r4.py`, stems
`sound/r4/stems/`, scene mixes `sound/hook/mix_hook_r4.py`, `sound/s2/mix_s2_r4.py`, `sound/s3/mix_s3_r4.py`,
`sound/score/NOTES.md` + `score_v2.json`, `voice/s2/`, `voice/s3/`, `director/EMOTION-PACING.md` section 5,
`video/r5/CHECK.md` and frame strips of the MP4 around every cued action.

## Verdict: FAIL

**3 major, 5 minor, 4 nits.** The one that blocks: Beta's cab line "Jab tak daantogi nahi, ungli nahi hataunga!"
is not intelligible (the cab and lane sit 3 dB OVER his voice; Whisper loses "daantogi" and "ungli" on the full mix,
mono and phone). The scene 3 beds are much too hot in general, and they bury the score on her arms-open beat.

Everything technical passes: loudness, true peak, mono, clicks, loops, hum, the joins, the score splices, and the
hit timing on the bell, switch, bolt, slam and cab.

## How it was checked

- MP4 audio vs the r4 mix: identical clock (lag 0), AAC residual -31 dB, 49.333 s both. The video uses r4's audio unchanged.
- Per line: speech vs music vs scene stem (RMS and the 300-3400 Hz phone band), loudness per line (EBU R128).
- Intelligibility: Whisper large-v3-turbo (`mlx_whisper`, language hi) on the clean voice stem vs the MP4 as mono,
  phone sim (mono, 300-3400 Hz band-pass) and phone sim + room noise (-30 dBFS); text similarity to the clean result.
- Music: 100 ms envelope of the as-heard music stem, the applied duck curve (music stem minus `score_v2.wav`), 1 s and
  0.25 s dip tables vs a 10 s running median, music vs the scene bed in 300 Hz-4 kHz per 0.5 s.
- Clicks: 1 ms high-pass (5 kHz) peaks vs the local 100 ms median, per stem, plus a 10 ms scan of the mix.
- Loops: spectral-pattern self-correlation of each beds stem over lags 0.8-15 s. Hum: narrow tonal peaks in the scene stem.
- Picture: frame strips (frame number + time) around every action: `s2steps`, `s2bell`, `s2jump`, `shoes`, `b1b3`,
  `thumps`, `mid`, `cab`, `end`.

## Issues

Times are reel seconds (30 fps, frame = s x 30). Fixes go in NEW files (`mix_s3_r5.py`, `mix_r5.py`,
`build_score_v3.py`), never edited in place.

### 1. MAJOR: Beta's cab line is not intelligible (39.75-42.37, frames 1192-1271)

- Measured: voice -23.6 dB RMS (-18.4 LUFS, his other lines -15.6); scene stem -20.7 dB, i.e. **2.9 dB louder than the
  voice**; phone-band voice vs (music + scene) **+1.1 dB**; music only 8.9 dB under. His laugh + "Bilkul nahi!"
  (38.11-39.45) is also thin: scene only 2.0 dB under, phone SNR +4.5.
- Whisper: clean stem "jaba taka DAMTogI nahIM, uMgalI nahIM haTAUMgA". Mix mono "jaba tara jilAMToM hI nahIM, iMgI
  nahIM haTAoM" (0.77), phone 0.75, phone + noise 0.78. "daantogi" and "ungli" (the callback to scene 2's "Ungli
  hatao!", the switch) are lost.
- Cause (`mix_s3_r4.py`): the line is set at -2.5 dB, then falls another -5 dB from `cab_roll` to `L4_end` and crossfades
  into a 2.8 kHz low-pass (lines 86-89 of the code block: `y4 ... db(-2.5)`, `np.interp(... [0, -5])`, `lp(y4, 2800)`);
  at the same time the cab idle rides UP to +3 dB at `cab_roll + 0.8` (idle envelope `[... -1, 1, 3, -4 ...]`) on a base
  of `SPEECH - 10`, and the lane runs at `SPEECH - 7`.
- Fix (in `mix_s3_r5.py`): line gain -2.5 > 0 dB; cap the distance fall at -2 dB (not -5); low-pass blend 2800 > 4500 Hz;
  idle envelope from `cab_door` to `L4_end` at -6 / -6 / -4 / -10 (instead of -1 / +1 / +3 / -4) so the engine sits at
  least 12 dB under speech under the line; lane ride -4 dB more under L4. Keep the pan to the left (that alone sells
  the distance). Pass mark: phone-band voice at least +10 dB over music + scene, Whisper phone-sim similarity 0.95+.

### 2. MAJOR: scene 3 beds far too hot; they mask the lines and bury the score on her arms-open beat

- Measured scene stem under her lines: "gale" 8.0 dB under speech, "Pahunch" 6.2, the tease 5.5, his laugh 2.0, the cab
  line -2.9 (rule: street air 22-25 dB under speech while people talk; seen events 10-15 under). Broadband: 250 Hz-4 kHz
  -26 to -29 dB and over 4 kHz -29 to -32 dB (the sparrow lane).
- Music vs bed in 300 Hz-4 kHz with no line on: 23.0-24.4 -7 to -9 dB (01a), **26.9-28.4 -4 to -5 dB (S3-02f, her arms
  open, the silent 2 s hold)**, 29.5-30.5 -1 to -4 dB. The score is not heard on the beat it exists for (the reel eight
  "music entered 10 s late" failure).
- Cause: lane `bl/br ... db(SPEECH - 7)` and idle `db(SPEECH - 10)` in `mix_s3_r4.py`.
- Fix: lane base `SPEECH - 7` > `SPEECH - 15`, idle `SPEECH - 10` > `SPEECH - 13` (keep the `ride` shape, add +3 dB in the
  wides/gaps over 2.5 s qsin); in `mix_r5.py`, check music at least +3 dB over the scene stem (300 Hz-4 kHz) through
  26.9-28.4 and 30.0-32.8, and the scene stem at least 12 dB under speech under every S3 line.

### 3. MAJOR: the music sits on top of "Mummy, flight chhoot jayegi!" and drops 10 dB inside it (21.13-22.89)

- Measured: music only **9.0 dB under** his line (rule 15-18); the 100 ms music envelope falls -10.8 dB in 0.5 s at
  21.6-22.1, in the middle of the line (a heard drop). The duck itself is early and fine (fully -5 by 20.8); the move is
  the contour `[21.0, 0] > [22.9, -6]` plus P3's held ma ending under the line.
- Fix: `build_score_v3.py` contour `(19.9, 0) > (21.1, -6)` qsin (finishes under the b1 > b2 change at 21.03, which the
  new sneaker sound in issue 6 covers), and in `mix_r5.py` a 7 dB duck for this line (`DEPTH` per line, not global).
  Pass mark: music 15 dB or more under the line, no 100 ms envelope move over 6 dB in 21.13-22.89.

### 4. Minor: the tease (the key line) has the music only 12.6 dB under, and an 8.7 dB drop just before "Aaoge" (34.7-35.2)

- Rule: 15-18 under, 20 under key lines; Whisper hears the tease 100 % (phone SNR +7.3), so this is feel, not words. The
  duck (0.4 s look-ahead, 5 dB) cuts the face-break swell (rise 3) 0.1-0.6 s before her first word.
- Fix (`mix_r5.py`): for L3 (35.33) start the duck ON the first syllable (no look-ahead), 8 dB over 0.5 s, so the swell
  carries to the word and the line sits 15+ dB over the music within its first half second.

### 5. Minor: rise 1 is a 10 dB step at 18.2-18.7, not a rise across the shoes (16.4-19.2)

- Measured: music flat at -28/-29 dB from 16.0 to 18.1 (the held-ga bridge), then +10.1 dB in 0.5 s as P3 enters, at the
  end of the shoes shot. Not a gain move (the applied gain is flat there): it is the bridge-to-phrase handover in
  `score_v2.wav`.
- Fix (`build_score_v3.py`): contour across the shoes `(16.4, -6) > (18.2, -3)`, and a -5 > 0 dB qsin on P3's first
  0.8 s (18.2-19.0) so the arrival is a swell (no 0.5 s move over 5 dB).

### 6. Minor: two seen actions have no sound: the sneaker and the jump's catch

- **Sneaker** (S2S3-b2, frame 631-632, 21.03): his foot pushes into the white sneaker; nothing is heard (his line starts
  21.13). Fix: one soft rubber-sole slip and heel tap on tile, real CC0 (AST-checked), -14 dB vs speech, hall IR -16,
  ending by 21.12 (before the word). Also masks the issue-3 contour move.
- **Jump catch** (S2-02d, frame 421, 14.03): he lands in her arms with a school bag; only the giggle (13.45) and her
  chuckle (14.18) are heard. Fix: a soft cloth + backpack rustle with a light body catch on frame 421, -16 dB vs speech,
  the hall's bright IR -18; nothing on the giggle.
- (Checked and fine: the take-off is a hard cut into mid-air, so no take-off sound; the school shoes shot 16.4-19.2 is a
  still with no action, room only is right.)

### 7. Minor: the score's first note "in the bloom" is not heard

- Planned (section 5 and NOTES): first note in the bloom (6.57). Measured: music -64.7 dB (6-7 s) and -51.6 (7-8), 30 dB
  under the scene in 300 Hz-4 kHz at 6.5-8.0, under the bright bell from 7.43; first audible about 9.0 s under her line
  (17.6 dB under), clearly above the bed only from 12.5 s when the bell dies.
- Fix: a decision, not a level. Recommended: accept it and write it in NOTES ("the score emerges as the bell dies,
  12.43"): it lands on the silence and on the jump, which is stronger than a note under the bell. Lifting it would not beat
  the bell without fighting her line.

### 8. Minor: the cab-window close-up plays his voice as far (38.37-39.69, S3-04f/04g)

- The camera is at the cab window (close-up, frames 1151-1183) but the line already has the far treatment (LP 6 kHz,
  -2.5 dB) and the idle is up. Fix (with issue 1): close and full-band on 04f/04g; the distance (LP blend, -2 dB, pan
  left) starts at the wide 04c (39.69, frame 1191).

### 9. Nit: the breath catch at 45.633 has no picture any more

- r5 removed both catch frames (`CHECK.md`: "Gone: ... both catch frames"); the breath (`T_CATCH`, `mix_r4.py`) now sits
  on the 05c face hold at -50 dB (inaudible). Sad mode: nothing on an emotional face hold. Fix: drop it in `mix_r5.py`.

### 10. Nit: the trolley thumps play on a still shot (23.28, 23.44)

- On S2S3-b3 the trolley stands still beside his foot (frames 696-708); S3-01a (23.63) shows it at the threshold. Reads
  as a 0.3 s pre-lap, acceptable. If moved: 23.70 / 23.84 on 01a, and honk2 to 24.05 (still before her line at 24.48).

### 11. Nit: the end tail (48.3-49.33, black)

- The room bed goes to digital silence at about 48.4 while the music fades to -54 dB by 49.2, mid-phrase on Ni / komal
  re' (unresolved). Fine as a joined preview (scene 4 continues the score). If this cut is shown alone: fade the room
  with the music to 49.2 and land the fade on the held Pa (bridge as the others).

### 12. Nit: chirpy lane top under the peak face hold (44.1-47.6, 05c-cu)

- Over 4 kHz the lane is -30 dB on the sad hold (sparrows). Music sits 4-13 dB over the bed there, so it reads; the
  darker-bed rule says thin it. Fix: lane over 4 kHz -5 dB from 42.4 (05b) on a 2.5 s ramp.

## For his ear (not counted as issues)

- **Hook "aa rahi hoon!"** (approved hook): the bell sits only 3.2 dB under her line (0.20-1.06); Whisper drops "hoon"
  on mono and phone (clean 'Ara hI hu~', mono 'ArahIM'). No change unless he hears it.
- **Voice ages** (mix voice stem, F0 p10/p50/p90 Hz): old Mummy (hook) 209/322/393 (panting, approved recipe); young
  Mummy S2 188/245/356; chhota giggle 240/403/565 (a child, right); Beta 181/258/314 ("flight", rushing), 153/211/273
  ("Pahunch"), 119/202/252 (cab); S3 Mummy 180/245/281 and 185/251/364. The fixed cast voices; nothing to fix in the
  mix. One note: S3 Mummy (a grown son, grey streak) measures the same pitch as young S2 Mummy, so only the drawing
  says the 15+ years. A -0.5 to -1 semitone on her S3 lines would be a voice change, his call.

## What passes (with numbers)

| Check | Result |
|---|---|
| Loudness (MP4 after AAC) | **-14.1 LUFS**, true peak **-1.8 dBTP**, LRA 10.5 LU, loudest 3 s window -11.75 LUFS (39.2 s, the cab) |
| Mono fold-down | voice stem L/R correlation 0.98, music 1.00; mix loses at most 2.2 dB in mono (wide beds, 42-43 s); no line worse in mono than stereo except issue 1 and the "chhoot" > "jUTa" in mono (0.89 vs 0.95 phone) |
| Intelligibility (Whisper, phone + noise) | S2 "Ghanti tod doge kya? Ungli hatao!" 0.98; "Mummy, flight chhoot jayegi!" 0.93; "Beta, ek baar gale toh" 1.0; "Pahunch ke phone karta hoon" 0.95; tease 1.0; "Bilkul nahi" 0.96. FAIL only issue 1 |
| Clicks at edits | none: no 1 ms HF spike in the music stem (splices 13.28-13.56, 32.3-33.1, all seven bridges), none at the joins 7.433 and 19.033; the only spikes are the thud (1.57), the trolley thumps (23.40, 23.52) and voice plosives ("Beta" t 24.74, "Pahunch" p 28.49) |
| Joins | 7.433: the bright bell on S2's frame 0 by design (-30 > -16 dB on the cut); 19.033: bed level unchanged (-44 +-1 dB) |
| Loops | none: beds stems show no repeated pattern (top self-correlations are the fade-in start and the steady cab idle, one unlooped file position); the hook bell's single approved splice stays |
| Hum | none: tonal peaks are the bell's partials (749, 967 Hz) under S2, the horn (1.2-2.0 kHz) and the idle's firing (69 Hz), all seen sources |
| Dead air | the hook's floor face 2-6 s is quiet by design (-32 to -46 dB, room tone about 31 dB under speech: inside the 25-35 rule); no digital silence before 48.4 |
| Score, map | no music 0-6.4 (hook); warm and low under S2 (17.6 dB under her line); rise 2 carries the time jump alone (19-20 s, -21.4 dB, scene 23 dB under it); rise 3 on her face break (33-35 s, 03c-cu from 33.5); swell on the switch and 05c (43-48 s, upper Sa about 45.9 on 05c-cu); no percussion, no comic sound |
| Dips | 1 s windows worst 3.7 dB (26-27, planned low); 0.25 s holes worst 6.7 dB at 39.5 (a phrase breath under his line), 6.6 at 15.0, none over 7 |
| Pumping | duck moves are 5 dB over 0.4 s and come back over 1.5 s (fine); the only heard mid-line drop is issue 3; the swings on the 05c hold are the alap's own note attacks (applied gain flat after 43.9) |
| Hits on picture | S2 steps 7.98-8.76 as she crosses (she enters frame about 8.0); bolt 9.05 on her hand (frame 267-272); door open on the cut 9.43 (283); bell dies + button click 12.437 on the finger lift (frame 373, exact); giggle on the jump cut 13.45 (403); her chuckle 14.18 on the catch; trolley rolling on b3 21.96; honks in gaps (22.98, 23.88); her feet touch 28.9 (867); wheels away 29.59 off screen; SLAM 32.833 on frame 985 (the dissolve to her face starts on it); cab pulls away 39.89 with the car moving left in 04c |
| Perspective | S2 Mummy close and bright inside; giggle and chuckle move inside; Beta part A inside the hall; Mummy at the open door (outdoor IR); Beta bent at her feet close; the cab line is the exception (issues 1, 8). No phone-voice line in this cut |
