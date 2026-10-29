# Sound review: full-v4-less (2026-10-30)

Reviewer: independent sound pass, rubric = reel-sound, sound-mix, sound-ambience, sound-sfx-comedy. Recommend only;
nothing edited. Decided by Sourabh and not re-argued: the music picks and spots (Nu Flute morning + CTA, Unseen Horrors
from the diya and under S9, Gathering Darkness on the peeks, no music after he wakes), the longer flute fade and the
removal of all ambience after he wakes (both in progress).

## How it was measured

- `out/full-audio-v4-less.wav` (= the MP4's audio; 48-sample limiter latency removed) against the no-music base
  `out/full-audio-v4.wav`; each music cue rebuilt as its own stem from `hook-test/v11/audio_music_v4.py`'s cue table
  (base x 0.7 dB + stems predicts the file within the limiter's residual).
- Momentary (400 ms) and short-term (3 s) loudness every 0.1 s (K-weighted), 10 to 100 ms RMS/peak envelopes at every
  cut and music edge, speech-band (300 Hz to 3.4 kHz) voice vs music margins, phone band (400 Hz to 8 kHz) vs full
  range, low-frequency share, mono fold-down, a click scan (8 kHz high-pass transients against their 20 ms
  surround), and the AST classifier over 1 s windows (0.5 s hop) for what is audible at each moment.
- Whole reel: MP4 -14.9 LUFS integrated, true peak -1.5 dBTP, LRA 14.8 LU. Mono fold-down loses at most 2.5 dB (the
  wide S4 crickets and the peeks music), no phase problem. Click scan: only real onsets (consonants, knocks, the
  handle, the clink); the S4 to S5 tick from QA B#1 is gone (45.17 to 45.25 rises 8 dB at -39 dBFS, smooth).

Scene clock (v4, 30 fps): hook 0 to 19.93, S2 to 36.17, S3 to 40.17, S4 to 45.17, S5 to 65.13, beat to 68.63, S6/S7 to
97.13, S8 to 113.23, S9 to 127.50, S10 to 139.67, CTA to 153.97.

## Suggestions, ranked by how much a viewer would notice

### 1. The flute pumps: it jumps up in every small pause (S2 and the CTA)
- **Where:** M1 Nu Flute 20 to 36 (S2), M5b Nu Flute 140 to 153 (CTA).
- **Measured:** the duck gain (`edb` key: 0.25 s max filter, 0.5 s smoothing) moves up to 5.8 dB per 0.1 s; 37 such
  steps over 1.5 dB in M1 and 33 in M5b. The flute comes back 6 to 9 dB inside gaps under 1 s: the 0.6 s hold after
  "teen baje?" (23.3 to 24.3, music -25 LUFS M, then back to -33 for the ringback), inside Mummy's line (32.0),
  the 0.1 s before "Aa raha hoon" (33.5 to 34.0, music -22.5 M), and between the narrator's and Nani's phrases
  (141.9 to 142.9, 144.3 to 145.3).
- **Why it hurts:** a melody that swells and sinks with every word sounds like a machine riding the fader; it is the
  most audible thing in the first minute, when viewers decide to stay. Skill rule: come back slowly, and rises only in
  pauses of 2 s or more (cap 4 to 6 dB in short gaps).
- **Change:** for M1 and M5b key the duck on a held envelope: maximum filter 1.5 s (not 0.25 s), attack about 0.3 s,
  release 1.5 to 2 s. Result: the flute stays down through a sentence and its short pauses, and rises (at most 6 dB)
  only in gaps of 2 s or more (e.g. the hold after the operator, 28.3 to 29.3; the long S3 tail). M6 already behaves
  (4 small steps): leave it.
- **Confidence:** high.

### 2. Mummy's far call in S2 is under-ducked (the reel's one "Sourabh")
- **Where:** 29.4 to 33.7, "Sourabh, utho! Kab se phone kar rahi hoon. Jhalar lagani hai!" (off screen, mixed 9 dB down).
- **Measured:** because the ducker keys on loud lines only (QA A#4 fix: threshold -16), her far line gets just 3 to 6 dB
  of duck. Speech-band margin over the flute: 6 to 16 dB, worst 5.9 dB at 30.4; Beta's close lines get 20 to 27 dB.
- **Why it hurts:** a filtered, far voice with a flute 6 dB under it is the line a phone listener loses; it holds the
  name (heard once per reel) and the "jhalar" set-up for S3. Skill: 15 to 18 dB under speech.
- **Change:** draw a fixed -9 dB duck for M1 from 29.2 to 35.6 (ramp 0.3 s in, 1.5 s out after "Aa raha hoon"), so
  the flute sits about 15 dB under her in the speech band. Folds into #1 if the duck is keyed on the voice stem
  rather than the full mix.
- **Confidence:** high.

### 3. After he wakes: the breath and the lines are the loudest things in the reel
- **Where:** S10 wake breath 127.9 to 128.4; S10 Beta "Haan, aata hoon Mummy" about 131 to 133; S10 Mummy off screen
  "Beta, idhar aana!" about 128.5 to 130.9. Same family: S5 "caught, breathes out" 59.3 to 61.0.
- **Measured:** wake breath RMS -15, peak -4.4 dBFS, M -13.7 (AST: gasp/snort): the loudest breath in the reel, at
  dialogue level. S5 breath-out M -14.9. S10 Beta M -7.4 / S -10.2, tied with the hit (M -7.5) and the snap (-8.2);
  S10 is the loudest dialogue stretch (S -10.2 to -11.2, vs S2 -12 and S5 -15). S10 Mummy (off screen) M -9.6 is 2.5
  dB louder than her far call in S2 (-12.1) and 1 dB louder than her CLOSE line in S5 (-10.7).
- **Why it hurts:** Sourabh asked for no heavy breathing, and the calm morning should drop after the horror, not jump
  up. Once the S10 ambience is removed the breath is the first naked sound after the black, so it will read even
  louder. The owner's own check (QA B3: the slams and the hit stay the loudest) was only verified over 45 to 115 s.
- **Change:** wake breath -8 dB and trimmed to the inhale (0.4 s at most), or swapped for a soft nose inhale; S5
  breath-out -6 dB. S10 Beta -3 dB; S10 Mummy -3 dB (keep her far chain and slight pan, as S2). Recheck that every
  S10 voice keeps its room tail once the ambience layer goes (no line ending in dead digital air).
- **Confidence:** medium-high (levels measured; the exact amounts are taste).

### 4. The bag drone (the ending's payoff) is silent on a phone
- **Where:** S10 136.6 to 139.6, the low drone swell on the bag under the bed.
- **Measured:** 89% of its energy is under 150 Hz (centroid 134 Hz); full range -28 dBFS RMS but phone band -43 dBFS.
  AST hears it as an owl hoot at best (138.5).
- **Why it hurts:** with the ambience gone it is the only sound under the reel's last image; on a phone speaker the
  reveal plays in silence. Skill rule: low sounds get a parallel saturated copy so a phone plays the harmonics.
- **Change:** add a parallel copy of the drone, high-passed at 180 Hz and soft-saturated (tanh drive about 6 dB),
  blended about 25% (or a quiet 2nd/3rd-harmonic layer, 250 to 500 Hz), so the phone band reaches about -32 dBFS while
  the full-range level rises at most 1 to 2 dB. Check on headphones that it does not boom. If Sourabh wants it felt
  rather than heard, keep it as is: his call.
- **Confidence:** high on the measurement, medium on the wish.

### 5. S3 to S4: the crickets slam in and stay as a bright, flat brick
- **Where:** 40.17 (cut, under a 0.8 s warm dissolve) to 43.3.
- **Measured:** RMS steps from -40 to -30 dBFS in one 50 ms block at 40.20 (no fade, while the picture dissolves until
  40.97). Then M -20.0 LUFS flat to 0.3 dB for 2.5 s (41.0 to 43.0); the 3 to 6 kHz band is 8 to 19 dB above every
  other band. -20 LUFS M is as loud as Mummy's far line, with nobody talking.
- **Why it hurts:** a steady 4 kHz chirp is the band a phone speaker plays loudest, so the quiet village reads shrill;
  the hard step undercuts the soft dissolve. Skill: different places crossfade 0.3 to 1.2 s; beds ebb and flow.
- **Change:** fade the S4 bed in over the dissolve (equal power, 39.9 to 40.9, a small pre-lap), S3 bed out over the
  same span; crickets -4 dB and a 3 dB bell cut at 4.5 kHz (Q about 1); a slow 2 dB drift so it is not a brick. Keep the
  wick catch and the dog where they are.
- **Confidence:** medium.

### 6. S9: the first "Nani...?" sits close to Unseen Horrors
- **Where:** 118.6 to 119.3 (first call), 119.9 to 120.4 (second); the zip pulls 115 to 117.5.
- **Measured:** speech-band margin over the music: 7.7 dB (118.6), 11.0 (119.1), 15.2 (120.1). The zips are only 5 dB
  over the music in that band.
- **Why it hurts:** the two calls are the scene's only words (skill: key lines 15 to 20 dB clear); the zip is the
  visible action (unpacking).
- **Change:** a per-line duck on M6 to -10 to -12 dB under both calls (attack 0.2 s before each, release 1.5 s), and a
  2 dB, 2 to 6 kHz dip on M6 for 115 to 118 so the zip's bite reads. Track, spot and the hard stop at 122.50 unchanged.
- **Confidence:** medium.

### 7. The phone bell is louder than the hit
- **Where:** hook bell 10.5 to 13.5; S6 bell 69.5 to 73.0.
- **Measured:** hook bell M -6.3 / S -9.5: the loudest moment and the loudest 3 s window of the reel. S6 bell M -8.4 /
  S -11.4, 2.3 dB over his own "Hello" (-10.7). The hit is M -7.5.
- **Why it hurts:** a sustained 1 to 3 kHz ring is the harshest thing on a phone speaker; skill: short hits may be loud,
  sustained sounds stay lower. Owner rule: the hit stays the loudest moment.
- **Change:** S6 bell -2.5 dB (to about M -11, under his voice). The hook is approved: only offer a -1.5 dB trim of the
  hook bell to Sourabh as an option, do not change it on your own.
- **Confidence:** medium.

### 8. Checks for the two changes in progress
- **Longer flute fade:** make the 6 s fade START earlier (about 35.7 to 41.73), do not extend the end. Ending later
  overlaps Unseen Horrors entering at 43.40 at the diya, and the earlier fade also helps the S3 phone-buzz plant
  (Nani calling, 37.1 to 38.9), which today sits only 4 to 7 dB above the flute in the speech band. The flute must be
  gone by 43.3 at the latest.
- **Ambience out after he wakes:** after the S9 collapse thud (126.2 to 126.4, peak -3 dBFS) the next thing is now
  the cut at 127.50 straight onto the bed at -24 dBFS RMS; with the bed removed, confirm no digital-zero edge or click at
  the layer cuts, and remeasure the reel (expect about -15.1 LUFS); a global +0.5 to +0.8 dB before the limiter keeps it
  near -14.5 with true peak at or under -1.5 dBTP after AAC.
- **Confidence:** high (process checks).

## What works: do not touch

- The hook as a whole (approved v11.9): its 8.5 to 10.2 near silence before the eye, the bell out of silence, no music.
- The S5 creak out of 1.7 s of near silence (the false scare) and the M2 hard cut on the last step at 51.94.
- M2's entry from the diya: inaudible until about 45.6, which makes it a seamless bridge rather than a cue.
- S7 knocking with no music, the stop dead, and the designed digital silence 94.99 to 97.13 before S8.
- The peeks: Gathering Darkness rising, the bangle clink cutting through it (2.5 to 9 kHz clink peak -8.6 dBFS vs music
  -59), and the hard cut at 108.06 covered by the door at 108.15.
- The hit (111.2 to 112.6): frame-exact, the loudest short hit, 31% low end with an 830 Hz centroid, so it still reads
  on a phone.
- M6's stop at 122.50, 0.48 s of near silence before the snap (the proven hook rule), and the laugh after it.
- M6's duck (smooth, 4 small steps) and Nani's CTA line clear of the flute (18 to 57 dB in the speech band).
- The CTA end: the laugh fades over 0.5 s to -82 dBFS at 153.95, no click.
- Loudness and peaks inside target; mono-safe; no clicks.

## Applied (Sourabh: "ok" to 1, 2, 3, 5, 6, 7; 4 left as is: the ending stays without background sound/music)
1 flute dip held through pauses < 2 s, ~1.5 s release (M1); 2 extra -9 dB under Mummy's far line (29.2-35.6);
3 S10 wake breath -8, Mummy/Beta -3 (mix_s910_v3); 5 S4 rebuilt from its stem at sample 1927824: rise from 30% over
0.8 s, -4 dB to the wick moment, -3 dB at 4.5 kHz; 6 Unseen Horrors -11 dB under the stammered call; 7 S6 bell -2.5 dB.
Also: no flute under the CTA (M5b out). Global +1.1 dB before the -2 dBFS limiter: -14.7 LUFS, AAC -1.4 dBTP.
