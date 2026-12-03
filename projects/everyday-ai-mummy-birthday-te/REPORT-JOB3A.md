# Report, job 3A: Telugu dub audio v2 (Sourabh's notes on PREVIEW-te-v1b)

**Result:** `audio/dub-te-v2.wav` (and `.mp3`): the whole reel, 140.765 s (same as posted), -13.9 LUFS, -1.5 dBTP
(posted -14.1 LUFS, -1.5 dBTP). v1 is untouched. Listen: http://127.0.0.1:8770/review.html (the v2 player is on top,
then one dry player per line, the other takes of 02, 09, 10 and 11 so you can overrule a pick by ear, and the three
Ask Maps voices). `audio/dub-te-v2.json` (every beat's file, speaker, roman text and posted start and end; S2 phrase
times for the caption cards) is ready for job 3B. Nothing committed.

## Credits
Counter before 5,098, after 6,643: **1,545 for this job** (cap 4,500, stop line 3,500). About 4,300 characters sent.
The counter lags by a few minutes, so the true figure may be a little higher; it is well under the stop line.
Note: the plan allows only 3 requests at once. Five parallel takes failed with 429 and were re-sent one at a time.

## Note 1: her S5 line (09) is longer, and it fits
- New line: "Nanna! Payasama, carrot halwana? Em cheyamantav... nee kosam?" ("Ivvala..." is gone.)
- 5.04 s, placed at 68.19 to 73.23. It ends where the Hindi line ended, so his shout still cuts in 0.05 s after her.
  That needed one edit: her breath before "Em cheyamantav" was shortened from 0.70 s to 0.45 s (30 ms crossfade inside
  the breath), plus a 3 % slow-down instead of the usual 5 %. **The picture does not need to hold.**
- **Hook H2 keeps "Payasama, carrot halwana?"** The longer wording needs about 4.3 s and the hook has 1.86 s before
  the shout. H1 "Nanna!" and H2 come from the same new S5 take, so the hook and S5 sound like the same moment.

## Note 2: Ask Maps in Telugu
- 05 (her, to the phone): "Birla Mandir ki vellali. Daarilo sweet shop cheppu... nadichi ela vellali?"
- 06 (Ask Maps): "Nadichi velithe sumaaru twenty-one minutes. Mee daarilo Lakdikapul vastundi, akkada sweet shops unnayi."
  "Twenty-one minutes" is said in English, as Telugu speakers say it (and as your note quoted it).
- **New voice: Janaki (Respectful Customer Care Agent, a Telugu library voice).** I tested Riya Rao, Janaki and
  Madhavi on the same line. Janaki was the clearest: Whisper heard "21 minutes" exactly, while Riya Rao's came out as
  "twin minutes". Her pitch is about 286 Hz, 3 semitones above Mummy (246 Hz), so the phone and the mother do not
  sound alike. She is calm, with the smallest pitch swing of the three. `cast.json` is not changed: this voice is
  used only in this dub.
- 06 is 7.20 s, 0.67 s over the Hindi slot. It runs into the free room and ends at 46.48, 0.83 s before S3.
  Job 3B: the map labels and the "21 min walk" card can stay where they are. The caption cards should use the phrase
  times in the json: 39.28 to 42.09, 42.52 to 44.60, 44.90 to 46.48.

## Note 3: emotion, Mummy and Beta
Before recording I wrote one direction per line (what she feels, what she hides): `voice/v2/DIRECTIONS.md`.
The takes were Text to Dialogue, eleven_v4, Telugu, stability 0.0 (the Hindi reel's setting), with audio tags inside
the line ([calling loudly, bright but tired], [exhales], [softly, holding back tears], [gulps], [voice breaking]).
- **S5: 4 takes** (two tag sets, two takes each). **S1: 5 takes** (three full takes and two extra takes of 02).
  **S3: 3 takes. S2: 2 takes. Narrator: 2 takes** (plus two name tests).
- I could not listen. Each take was picked by proxy: Whisper heard the words (natural), plus my own pitch and energy
  tracker (`voice/v2/prosody.py`). It measures pitch, pitch range, whether the end rises or falls, how much of the
  line is voiced (a whispered line has little), and the longest pause (catches and breaths). Picks:

| id | line (roman) | take | why |
|---|---|---|---|
| 02 | Nanna! Choodu... ela unnanu? | S1 D | the most excited (327 Hz), the question lifts (+5 st), every word heard. Take A had a soft laugh but ran 0.4 s into his line |
| 03 | Haa haa... baagunnav le. | S1 B | flat and quick; the closest transcript. Whisper never hears the breathy "haa haa" in any take: check by ear |
| 04 | Nanna, gudiki teesuke... | S1 C | softer and lower than 02 (216 Hz): the first dent. Fits the Hindi slot |
| 05 | Birla Mandir ki vellali... | S2 A | clearest ("vellali" heard right) |
| 07 | Idigo Nanna, gudi prasadam. Neeku ishtamaina kaju katli kuda techaanu. | S3 B | bright and proud; "neeku ishtamaina" (your favourite) heard. It fills more of the slot than v1 did (v1 left 1.76 s of silence) |
| 08 | Amma, tarvata! Akkada pettey. | S3 B | "tarvata" heard right. It ends 0.96 s in, before the 54.01 cut. "Akkada" (there) is back |
| 09 | (above) | S5 C | bright on top, worn under it: lower than A and B (296 vs 333 Hz), the question falls at the end, a breath before "em cheyamantav" |
| 10 | Abba, entamma! ... game lo unna ippudu! | S5 C | the loudest take, every phrase heard. Loud, careless and fast, with no growl. It is 0.19 s longer than the Hindi slot and runs into the 6 s silence after it |
| 11 | Annam pettaanu, kanna... time unnappudu... tinu. | S5 B | soft, slow and falling (-3.9 st), fully voiced (not a whisper), with catches of up to 0.72 s, and the words still heard. Take A breaks more but stutters ("unnappappappudu"): it may sound fake, so it is on the page as an alternate |

- Her "food is kept" line is **11** in our numbering (your note called it 10). It is 4.45 s against a 3.88 s Hindi
  slot. It starts on time and ends at 88.81, 0.43 s before S6. That room is where the picture already holds.
- Levels: every line is matched to its Hindi line. 09 and 11 got +1 dB more, because over the music they sat 1.6 to
  1.7 dB under the Hindi. They are now within 0.9 dB of it.
- The narrator stays calm and plain. Line 14 is the v1 take (no name in it), and Neha's 12 is the v1 take (no note on it).

## Narrator fixes
- **"Sourabh"**: the Telugu spellings సౌరభ్ and సౌ-రభ్ and the roman "Sourabh" all came out as "Saavarab". The roman
  **"Saurabh"** came out as "Sorab", which Whisper wrote as సోరబ in Telugu and सोरब in Hindi. That is used in 01 and 15.
  The CTA card can still show "Sourabh". Only the text sent to the voice uses "Saurabh".
- **"part two"**: written as "పార్ట్-టూ" (with the hyphen) it is heard as "Part 2" by English Whisper, and as "పాట్ టూ" in Telugu.

## Note 4: echoes
- The echoes are new cuts from the new takes. e1 "ela unnanu?" comes from 02. **e2 is now "kaju katli kuda
  techaanu"** (I brought kaju katli too), the same words as the Hindi echo. e3 "podduti nunchi burra tintunnav" comes from 10.
- Raised over the Hindi echo level: +4 dB (e1, e2), +3 dB (e3). The memory sound is a little lighter (lowpass 3.0 to
  3.6 kHz, echo 0.35/0.2 to 0.28/0.15). Over the bed they now sit at 15.4, 14.5 and 15.8 dB. The Hindi echoes sat at
  13.8, 11.0 and 15.4 dB, and v1 at 10.8 dB for e1. Whisper can now read e2 with the effect on; in v1 it heard "Mika...".

## Check (`check_dub_v2.py`, `audio/check-v2.json`, `voice/v2/heard.txt`)
- No Hindi anywhere: outside the Telugu windows, the dub minus the voice-free bed is -240 dB.
- Every line starts and ends inside its scene. No line starts or ends with a cut word (edges as in v1).
- Every line over the bed is within 0.9 dB of the Hindi line, and the echoes are louder than the Hindi echoes (above).
- Music ducking is the posted `music-full.wav`, unchanged. Lines that run past their Hindi window (06, 10, 11) sit in
  undipped music for that extra 0.2 to 0.7 s.

## Still tight, or for your ear
1. **03 "haa haa"**: Whisper hears "maavanaale" in every take, so the "haa haa" is breathy. Listen once.
2. **11 pick**: B (used) against A (more broken, with a stutter). Both are on the page.
3. **H3 hook shout** is 3.03 s (Hindi 2.50, v1 2.79). It ends at 5.54, 0.67 s before the fall, while the camera is on her.
4. **H2 into H3**: they overlap by 0.01 s. In the Hindi they overlapped by 0.08 s.
5. A Telugu speaker should still hear the new lines once, especially 05, 06, 07 and 09 (new wording).

## Files
- `build_dub_v2.py` builds v2 (a copy of `build_dub.py`; v1 is untouched). `check_dub_v2.py` checks it.
  `build_review_v2.py` writes the review page section.
- `voice/v2/`: `DIRECTIONS.md`, the scene scripts, `takes/` (all 16 takes, picks above), `test/` (Ask Maps voices
  and name tests), `beats/`, `mp3/`, `alts/`, `hook-*.wav`, `voice-full-te-v2.wav`, `prosody.py`, `lines.py`.
- `audio/`: `dub-te-v2.wav` + `.mp3`, `dub-te-v2.json`, `check-v2.json`, `hook-te-v2.wav`, `b-te-v2.wav`.
