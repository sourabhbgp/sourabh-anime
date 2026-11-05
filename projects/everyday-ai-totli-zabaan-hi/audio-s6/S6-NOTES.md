# Reel 8, Scene 6 audio: the tape (2026-11-05)

**Measured only. Nobody has heard this.** Listening page: `render/s6-audio/listen.html`.
Deliverables (rebuilt 2026-11-05 for update (5) below; `join-check-F2-S6.wav` is still from update (4)): `audio-s6/scene6-mix.wav` (A, the pick, 24.000 s, 48 kHz 24 bit), `audio-s6/scene6-timing.json`,
alternate `scene6-mix-B.wav` (+ `scene6-timing-B.json`), `join-check-F2-S6.wav` (F2's last 6 s straight into A), `check-phone-A/B.wav`, `check-mono-A/B.wav`, `stems-A/`, `stems-B/`, `qa-A.json`, `qa-B.json`.
Build: `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s6/build_s6.py A` (or `B`). No Scene 1 to 5 file was written; F2's room stem and final mix are only read.

## Update 2026-11-05 (5): take M1 for young Mummy ("Bye nahi Amma, baitho bol raha hai")

**Still measured only, nobody has heard it.** Owner note: there should be no pause between "nahi" and "Amma", and none after "baitho". "Baitho bol raha hai" is one run. M2 has a 0.12 s pause after "Baitho", so the scene now uses **M1** (`media/voice/s6/takes/M1`). Only that changed.
- **Joins, measured on the M1 cut (5 ms RMS, 1 ms hop, dB vs the line peak):** "nahi" into "Amma" (cut 0.85-1.25 s): lowest **-13.3 dB**, 0 ms below -30 dB, so there is no gap. "Baitho" into "bol" (cut 2.87 s, scene 12.17): lowest **-16.8 dB**, 0 ms below -20 dB, so there is no gap. Neither join has a gap over 20 ms, so **I made no cut and no crossfade**, and no new take (0 credits).
- **Not a pause:** at cut 2.68 to 2.72 s there are 39 ms below -40 dB. That is the closure of the "ठ" inside "baiTho", not a pause after the word. I checked by splitting the take for Whisper: a split at 2.685 gives "...बेट" + "पहो बोल रहा है", and a split at 2.88 gives "...बैठो" + "बोल रहा है". I left the closure in. Cutting it would smear the consonant.
- **Whisper (raw Devanagari):** "बाई नहीं अम्मा, बैठो बोल रहा है" on the M1 cut, the voice stem span in mix A and the full mix A span. The word is **बोल = "bol"**. The "bola" in earlier ITRANS printouts (heard.py) was only the transliteration adding the inherent "a"; it was not "बोला".
- **Placement:** cut `M1 0.00-3.80`. The line still starts at **9.30** and now ends at **13.10** (M2: 13.16). Nani, cloth 13.80, "Lo, baith gayi" 14.30 and "Kahin nahi ja rahi" 17.10 are unchanged (same start, end and gain in the timing json).
- **Level:** A **-15.2 LUFS**, **-2.5 dBTP** (wav and after AAC). B -15.1 LUFS, -2.5 dBTP. The Mummy 1 line is -13.7 (B -13.5). G stays +0.9. The 0.1 LU drop comes from the shorter, different take; no gain was changed.
- **Rebuilt:** `scene6-mix.wav`, `scene6-mix-B.wav`, `scene6-timing.json` (+ `-B`: `mummy1_take` now M1, with both joins and the Whisper result), plus the stems, qa and phone/mono checks that the build writes. Listening page Mummy 1 rows: M1 PICK, M1 +1 st (B), M2 alt. `join-check-F2-S6.wav` was **not** rebuilt and still has the M2 line (the page says so). `build_s6.py`: `CUTS["mummy1"]` order M1, M2, `mummy1_take` block, docstring.
- **Ear check:** does "baitho bol raha hai" run as one phrase in M1?

## Update 2026-11-05 (4): "Bye nahi Amma" with no comma, new takes

**Still measured only, nobody has heard it.** Owner note: "Bye nahi Amma" has no comma. It is one phrase, with no pause and no break in intonation between "nahi" and "Amma". Trimming A1 (74 ms gap) did not fix that, so I made new takes. Nothing else changed: toddler babble-3 +2 st, levels, and every other line are as before.
- **Takes** (`media/voice/s6/takes/M1..M4`, requests in `req/mummy1-nocomma-deva.txt` and `req/mummy1-nocomma-roman.txt`): same MUMMY voice, same path as A1 (`scripts/eleven_dialogue.py`, Text to Dialogue, eleven_v4, stability 0.0), same tags: `[cheerfully] … [chuckles] …`, plus the "अच्छा।" narrator guard line (cut off). Text has no comma at all. M1 and M4 use Devanagari `बाय नहीं अम्मा। [chuckles] बैठो बोल रहा है।`. M2 and M3 use romanized `Bye nahi Amma. [chuckles] Baitho bol raha hai.` The boy's line was left out to save credits.
- **Join measures, "nahi" into "Amma"** (`junction_score.py`, `junction_ac.py`, new). Dip is the lowest 10 ms level vs the line peak. Unvoiced is the longest pyin unvoiced run. Restart is the largest pitch rise after the fall.

| Take | Dip | Under -20 dB | Unvoiced | Restart | Pitch | Line median |
|---|---|---|---|---|---|---|
| **M2 (pick)** | -12.5 dB | 0 ms | 6 ms (periodicity never < 0.5) | 0.0 st | 364 to 190 Hz, one smooth glide | 224 Hz, span 8.9 st |
| M1 (alt) | -11.5 dB | 0 ms | 14 ms (periodicity >= 0.52) | 0.3 st | 330 to 190 Hz, a 3 st step at the flicker | 236 Hz, span 13.1 st (closest to A1's 238 / 12.8) |
| M3 | -12.4 dB | 0 ms | 4 ms (15 ms periodicity < 0.5) | 0.1 st | 300 to 225 Hz jump across 30 ms of creak | 219 Hz |
| M4 | -13.2 dB | 0 ms | 12 ms | 1.9 st | 362 to 203 Hz | 224 Hz |

  No take has a silent gap, so nothing needed closing and there is **no splice** (A1's `SPLICE` stays in the build but is not used).
  - **M2** joins most smoothly: the "i" of "nahi" glides straight into "Amma". The sentence break after "Amma" is short (0.12 s of silence, then the chuckle). Weak spot: a 0.12 s pause after "Baitho" (Whisper writes "baiTho,"). Its pitch range is narrower than A1's.
  - **M1** is the liveliest and the closest to A1's lightness, with no pause after "Baitho". At the join there is one 14 ms voicing flicker and a small pitch step down (no restart). It is the alternate.
- **Placement:** cut `M2 0.00-3.86`. The line starts at **9.30** and now ends at **13.16** (A1 ended at 13.42). The cloth stays at 13.80, and "Lo, baith gayi" and every later line stay where they were.
- **Whisper:** take M2 "bAI nahIM amA, baiTho, bola rahA hai". The mix A span, B span and phone check all hear "bAI nahIM amA/ammA, baiTho, bola rahA hai". There is no comma after "nahIM" in any of them, and the comma after "Amma" is the sentence break. In the mix, pyin loses the 200-240 Hz part of the join because the camcorder band starts at 320 Hz. That is a measuring artefact: the raw take high-passed at 320 Hz shows the same thing, and the level never dips.
- **Level:** A **-15.1 LUFS**, **-2.5 dBTP** in the wav and after AAC 256k. B -15.0 LUFS, -2.5 dBTP. The Mummy 1 line is -13.8 (B -13.7). G is unchanged at +0.9.
- **Rebuilt:** `scene6-mix.wav`, `scene6-mix-B.wav`, `scene6-timing.json` (+ `-B`, new `mummy1_take` entry, `mummy1_splice` gone), stems, qa, checks and join-check. Listening page Mummy 1 rows: M2 PICK, M2 +1 st (B), M1 alt (`clips/mummy1-M2*`, `clips/mummy1-M1-*`). The A1..A3 clips stay on disk but are no longer linked.
- **Credits:** 4 requests, 70 + 73 + 73 + 70 = **286 characters** (cap 300). I could not read the live balance.
- **Ear check:** does "Bye nahi Amma" now sound like one phrase? Is M2 light and laughing enough, or is M1 better?

## Update 2026-11-05 (3): owner notes, babble-3 made cuter, "Bye nahi, Amma" in one breath

**Still measured only, nobody has heard it.** Only these two things changed. Scenes 1 to 5 were not touched.
- **"Bye nahi, Amma":** in take A1 the gap after "nahi" was 150 ms of silence (cut 1.322 to 1.472 s, floor -71 dBFS). I took 75 ms out of the middle of that silence with a 10 ms equal-power crossfade (`SPLICE` in `build_s6.py`). The gap is now **74 ms**. The crossfade sits fully in the silence and the step there is no bigger than in the original (-63 dB). The tape hiss, birds and room bed carry on underneath, so the room tone does not break. The line still starts at 9.30. Everything from "Amma" on moves 75 ms earlier, so the line now ends at 13.42 instead of 13.50. The 0.37 s gap after Nani stays as it was. The pause before the cloth (13.80) and "Lo, baith gayi" (14.30) is now 0.08 s longer, and every later line is where it was. Whisper on the mix: "bAi nahIM, ammA, baiTho bola rahA hai".
- **Toddler = babble-3** (two clipped starts, then his own uncut run "ba-ba-ba-bai"), placed at 3.00 to 4.96 with the same tries 3.00 / 3.36 / 3.90. No syllable was recut: the whole file goes through `baby_cute.cute()` (new) and then the tape chain as before:
  - **+2 st (the pick)**, rubberband R3, **formants not preserved**, so he sounds like a smaller child. Median f0 goes from 279 to 321 Hz in the mix (p10 to p90: 291 to 344).
  - **Softer attacks.** A transient softener ramps in the sharp onsets (the first b' and the "bai"): the 10 to 90 % rise goes from 16 to 19 ms up to about 35 ms. Steady parts are untouched.
  - **Less harsh band, baby only.** Before the tape chain: 3.2 kHz -5 dB, high shelf 5 kHz -3 dB, and 420 Hz +1.5 dB so the b keeps some voicing above the 320 Hz high pass. Through the speaker band, the 2.5 to 4.5 kHz share is about 7 dB lower than babble-3 raw (-42.5 vs -35.6 dB).
  - **Alternate: +3 st** (median 338 Hz), on the listening page only.
  - AST: cry 0.00 for the pick and the alternate. Whisper on the clip heard "bA bA ..." (+3 st, tape). On the toddler span of the mix it heard no word ("aura" in A, noise in B), and **not "papa"**.
  - Pats moved into babble-3's own gaps, at 3.20 (before his second start) and 3.74 (before the run). Their level is unchanged.
- **Level:** A is **-15.1 LUFS** (loudnorm -15.28, before -15.24), **-2.5 dBTP** in the wav and after AAC 256k. B is -15.0 LUFS, -2.5 dBTP. Lines: toddler -14.1, Nani -13.6, Mummy -13.8 / -14.7 / -14.2. G is unchanged at +0.9.
- **Listening page:** the toddler rows are now babble-3 +2 st (PICK) and +3 st (alt), tape and dry (`clips/toddler-babble-3-up2|up3-*.wav`). The old babble-1/2 clips are still on disk but are no longer linked. `join-check`, `check-phone/mono`, stems and qa were rebuilt by the build.

## Update 2026-11-05 (2): toddler is baby sounds now, scene 2 dB lower

**Still measured only, nobody has heard it.**
- **Toddler:** no words, no "Mumma". He tries for a word and can't get it: **b'.. ba.. bai.. bai!** at t 3.00 / 3.38 / 3.98 / 4.58 (line 3.00 to 4.97). The gaps are 0.3, 0.4 and 0.2 s: he stops, tries again, then two quick tries. It sets up the mother's "Be.. be.. bai.. bai.." later.
  Source: **a real small child**, freesound 395198 "Baby babble.mp3" by bvaudio, **CC0** (`media/sfx/s6/SOURCES.md`). It was the best of 7 CC0 Freesound files and 1 public domain Commons file: one child, lots of clean "ba" syllables, no crying (AST cry 0.07 at most), no adult voice, and almost no room sound. I only cut, spaced and levelled his syllables (`media/sfx/s6/make_babble.py`, cut list in `toddler-babble.json`). The one change: the last "bai" is a repeat of the third, 1.5 st higher and +0.5 dB, so the retry sounds more insistent. No ElevenLabs, **0 credits**.
  The "bai" syllable (source 29.925 s) glides from a to i: F1 falls from 716 to 501 Hz and the 2.2 to 4 kHz band rises 12 dB; on its own Whisper heard it as "bAvI". Median pitch is 278 Hz (p10 to p90: 257 to 303), a real toddler's level and lower than the old ElevenLabs boy (490).
  Whisper on the whole mix hears **no word** in the toddler span. Split into windows it gives "pApa" (A) or "taka ... paraviTa" (B). In Hindi a baby's unvoiced "b" can sound like "p", and the camcorder band (from 320 Hz up) removes the low voicing cue, so a listener could hear "papa". **Ear check needed.**
  Alternates on the listening page: babble-2 (the last try is a brighter 375 Hz "baa-vaa"), babble-3 (two clipped starts, then his own uncut run "ba-ba-ba-bai", which sounds more like babble).
  Pats on the charpai now come at 3.85 and 4.45, in the gaps just before each "bai". Every other line stays where it was (Nani's laugh starts 5.76, so the gap after the toddler is 0.8 s instead of 0.66).
- **Level:** final gain is +0.9 dB (it was +3.6). A is **-15.0 LUFS** integrated, **-2.5 dBTP** in the wav and after AAC 256k (B: -14.9 LUFS, -2.5 dBTP). For the join, the room bed starts 2.7 dB up and eases back by 2.4 s. F2 ends at -48.0 dB RMS and S6 starts at -48.2, so there's no step (`join-check-F2-S6.wav` was rebuilt).
- **B** is now only young Mummy +1 st. The toddler is the same in A and B.
- The old ElevenLabs toddler takes stay in `media/voice/s6/takes`, and their old clips stay in `render/s6-audio/clips`. The page no longer links them.
- Scan helpers (new, in `audio-s6/`): `baby_scan.py`, `baby_ast.py`, `baby_phr.py`, `baby_syl.py`, `baby_sylfeat.py`, `baby_sylwhisper.py`, `baby_tapetest.py`. `qa_layers.py` now uses the +0.9 gain.

## Credits

**Could not read the live balance.** The harness blocked my small credit check (it had to read the API key file), and no repo script prints the balance.
The last counter in the notes is 11,412 used (`media/voice/s4/NOTES.md`); the plan limit in `media/voice/hook/NOTES.md` was about 31,468, so roughly 20,000 were left then. I went ahead on that and kept the spend small. Please check the dashboard.
Spent: 6 requests, **609 characters** (3 × 145 family takes, 3 × 58 Nani takes), so about 609 credits. Well under the 6,000 cap.

## Voices (`media/voice/s6/`; requests in `req/`, every take kept in `takes/A1..A3`, `takes/N1..N3`, `takes/M1..M4` (update 4))

Script words are unchanged. In Devanagari: मम्मा... बै! बै! / अरे, बाय बाय? कहाँ चले? / बाय नहीं, अम्मा। बैठो बोल रहा है। / लो, बैठ गई। कहीं नहीं जा रही।
- **A takes** (Text to Dialogue, eleven_v4 from cast.json, stability 0.0): `[BOY]` `[excited] … [giggles]`, `[MUMMY]` `[cheerfully] बाय नहीं, अम्मा। [chuckles] बैठो…`, `[MUMMY]` `[warmly] लो, बैठ गई…`, plus a narrator guard line (cut off).
- **N takes** (NANI alone, as cast.json says): N1 and N2 at stability 1.0, N3 at 0.5. `[laughs] अरे, बाय बाय? [playfully] कहाँ चले?` + guard line.
- 3 takes per line, no more. Nani was kept out of the A takes so she got only 3.

| Line | Pick | Why (measures) | Alternates |
|---|---|---|---|
| Toddler (old, replaced; see the update above) | **A1** 0.00-2.10 | Whisper heard "mamA bAI bAI" in the take, mix and phone check. Median 490 Hz (p10-90 372-604), F3 about 4.1 kHz: already a small child's range. AST child speech 0.17 (A2 0.06, A3 0.10) | A2 (506 Hz, widest swing 13.9 st, but heard "muNa"), A3 (406 Hz) |
| Nani | **N2** 0.00-3.49 | Stability 1.0. Her laugh: 4 bursts flowing into "Arre", at speech level (+2 dB). All words heard | N1 (1.0, 3 bursts, a gap before Arre), N3 (0.5, its laugh is a flat 216 Hz hum) |
| Mummy 1 (old, replaced by M2 in update 4) | **A1** 2.88-7.08 | 239 Hz median (her usual ~215, so lighter and brighter). "baiTho" heard clearly in all three | A2 235 Hz, A3 233 Hz (best chuckle score, 0.08; every chuckle score is weak) |
| Mummy 2 | **A2** 7.45-8.67 + 8.89-9.97 | 207 Hz, the lightest of the three (A1 197, A3 185). Only take where Whisper heard "gaI" exactly (A1 "gae", A3 "garI") | A1, A3 |

The toddler's `[giggles]` tail (2.1 to 2.8 s in every A take) is **left out**. AST labels it "Throat clearing" (0.18 to 0.33) in all three, not Giggle. It is still in the takes if he wants it.
Pitch raise (old): the toddler had none in A. B is now young Mummy +1 st only (it used to raise the toddler +2 st too) (250 and 224 Hz), made with rubberband R3 (pitch and formants together). Whisper heard every word in B too.

## Timeline (t = 0 at film 112.90)

| t (s) | Event |
|---|---|
| 0.00 | Room bed runs on from Scene 5 (RMS -47.6 at the end of F2, -48.1 at the start of S6) |
| 0.55 | Flip screen opens (hinge detents, snap) |
| 1.70 / 1.80 | Play click / tape motor engages and keeps running |
| 1.95-2.75 | The tape comes up: hiss and birds, inside the camcorder speaker |
| 3.00-4.96 | Toddler, baby sounds (babble-3, +2 st): b'.. b'.. ba-ba-ba-bai (tries at 3.00 / 3.36 / 3.90; pats at 3.20 and 3.74, in the gaps before his second start and before the run) |
| 5.76-8.93 | Nani, laugh first |
| 9.30-13.10 | Mummy: "Bye nahi Amma. Baitho bol raha hai." (take M1 since update 5, no comma, one phrase, no pause after "Baitho") |
| 13.80 | She sits (cloth, inside the tape) |
| 14.30-15.52 | "Lo, baith gayi." |
| 15.52-17.10 | Fist on her finger, held. Wounded's first note at 15.80 |
| 17.10-18.18 | "Kahin nahi ja rahi." |
| 18.2-24.0 | His face, no words. From 18.55 the tape drops to tiny and far (-9 dB by 20.3, -24 dB at the end). Music rises 18.3 to 20.2 and fades smoothly 21.4 to 24.0 (at 24.0 it is -59 dB on the stem) |

## Sound

- **Tape chain:** the lines are levelled AFTER the chain (3 passes), then wow (0.65 Hz, about 0.18 %) and flutter (7 Hz, 0.04 %), then light compression (3:1, about 3 dB, like a camcorder's level control), then the speaker (band 320 Hz to 5 kHz, +3 dB box at 850 Hz, +2 dB at 2.8 kHz for the phone, -3 dB at 180 Hz, gentle tanh), then his bedroom IR (RT60 0.4, wet -17 dB). Birds sit 22 LU under the lines, hiss 31 LU under.
- **Room:** Scene 5's own room stem (`stems-S4S5v9/room.wav`, F2, film 106.1 to 112.9). The first piece is reversed so it runs on from 112.90 without a repeat. After that, 5 more pieces, resampled 0.988 to 1.013, with 1.4 s crossfades and a ±0.8 dB slow wobble: no loop. Level -45.3 LUFS, against -44.9 for the stem's last 2 s.
- **Music:** `music/v4/tracks/km-wounded.mp3` from track 25.6 s (a soft phrase start after the track's own rest), entering at t 15.25. Nothing before 15.6. Credit as in F2: "Wounded" Kevin MacLeod (incompetech.com), CC BY 4.0.
- **Foley:** CC0 sources listed in `media/sfx/s6/SOURCES.md`.

## Measures (A; B within 0.2 dB). Numbers from update (2); update (3) values are in its section above

| | |
|---|---|
| Final chain | +0.9 dB (was +3.6), 4x oversampled alimiter 0.75, attack 1 ms, release 150 ms (as final_film.py); pre-limiter mix peak -2.6 dBFS before the gain, -1.6 after it (about 1 dB over the ceiling, on a few peaks) |
| True peak | **-2.5 dBTP** wav, **-2.5** after AAC 256k (pre-limiter peak -1.6 dBFS after the gain, on the last "bai" at 4.78: about 1 dB of limiting on a few peaks) |
| Integrated / max short-term / LRA | **-15.0 LUFS** / -13.2 / 12.3 (before: -12.9 / -11.4 / 10.8) |
| Lines (final) | toddler -13.9, Nani -13.6, Mummy -13.8, -14.7, -14.1 LUFS. Median -13.9 (all about 2.7 dB lower than before, same spread) |
| Music under the voice | finger hold 11.8 dB, under "Kahin nahi ja rahi" 17.6 dB, the face (max short-term) 10.6 dB. Pre-final, the face is A-12.4; F2's dim room was A-8.9. I kept it about 3.5 dB lower so the 10 dB rule holds |
| Layers (momentary/integrated, final level) | flip -46.0, play -48.8, motor -53.2, room -49.1, tape ambience while playing -34.9, in the face -45.6, at the end -51.3 |
| Whisper, full mix and phone check | all adult words heard: "are bAI bAI kahAM chale / bAI nahIM ammA baiTho bola rahA hai / lo baiTha gaI kahIM nahIM jA rahI". No word in the toddler span (he has none) |
| Mono correlation | 0.93 |

## Only an ear can judge

- (Update 4: does "Bye nahi Amma" run as one phrase in M2? Is M1 the better delivery?)
- (Update 3: the toddler is now babble-3 +2 st, alt +3 st. Ear check: is it cute, a real 2 year old trying, never crying, the b not heard as "papa"? Does "Bye nahi, Amma" now run in one breath?)
- Whether the new toddler (babble-1, a real child) sounds like a small boy trying for a word, and whether it could be heard as "papa". babble-2 and babble-3 are the alternates. Same question for whether young Mummy sounds about 15 years younger with no sadness.
- Whether Nani's laugh and Mummy's chuckle read as real laughs. AST did not recognise any of them as laughter (gasp or throat clearing at about 0.1 to 0.3).
- Whether the tape chain is too boxy or too clean.
- Whether the pats come through. They sit about 20 dB under the "bai".
- Whether the flip, play and motor read as a camcorder. AST says Cash register / Creak on the flip, and Vehicle 0.18 on 1.6 to 3.0 s.
- The music entering on the finger hold.
- The end fade. In the film the music could run on into Scene 7 instead.
- Not done: the board's toddler giggle and hum, the charpai creak, the far pressure cooker, the camcorder switch-off. Each would need a new sound or a new voice line.
