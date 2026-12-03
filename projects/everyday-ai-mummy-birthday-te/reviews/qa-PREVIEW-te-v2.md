# QA: media/view/PREVIEW-te-v2.mp4 (Job 3B, 2026-12-03)

Run by the builder (Job 3B) with the reel-qa checklist, not by an independent agent. The baseline is the posted
Hindi master `projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4`: anything the posted reel already has
counts as design.

## 1. Verdict: PASS (0 critical, 0 major, 4 minor)

## 2. Issues

| # | time | severity | category | what | fix |
|---|---|---|---|---|---|
| 1 | 39.8 to 45.8 (S2) | minor | sync | Ask Maps' Telugu answer runs about 0.65 s later than the Hindi under the same cuts (beat 06 is 0.67 s over its slot). So the late words on its three cards are typed early: "21 minutes." up to 0.8 s before they are said, "vastundi," 0.7 s, "sweet shops unnayi." 0.5 to 0.9 s. It reads like an assistant reply that streams before the voice ends. | Only if he minds: shorten the two pauses inside beat 06 (0.41 s and 0.32 s) in the audio, then rerun `build_te.py` and re-render S2. |
| 2 | 41.0, 43.3, 45.7 (S2) | minor | text time | Each answer card is complete for only about 0.4 to 0.5 s before its cut. The Hindi had the same (0.17 to 0.3 s); the words come in one by one from the card's start, so each card is still on screen 1.3 to 2 s. | none needed |
| 3 | 33.5 to 38.7 (S2 sticker) | minor | text | Line 2 "Ask Maps > maatlaadi adagandi" at the original 58 px leaves about 20 px air each side inside the sticker, tighter than the Hindi. It does not overflow. | If wanted: 54 px in `text_te.py` (one style line), re-render S2. |
| 4 | 78.43 | minor | sync | His shout (line 10) runs 0.13 s past the cut to the silent kitchen (her shot, no mouth). It is heard off screen. | none (an audio slot matter) |

## 3. Say-see (posted times)

| time | line (roman) | on screen | verdict |
|---|---|---|---|
| 0.00 to 2.52 | Mummy: Nanna! Payasama, carrot halwana? | her at the stove, lip flap | MATCH (27/27 mouth changes seen in the render) |
| 2.51 to 5.54 | Beta: Abba, entamma! Podduti nunchi burra tintunnav! | her hurt face, mouth closed | MATCH (he is off screen, as in Hindi) |
| 13.90 to 18.33 | Narrator | calendar "Amma", the wide | MATCH |
| 20.73 to 23.26 | Mummy: Nanna! Choodu... ela unnanu? | twirl, lip flap | MATCH (22/22) |
| 24.13 to 25.82 | Beta: Haa haa... baagunnav le. | him on the sofa, lip flap | MATCH (15/15) |
| 28.49 to 30.56 | Mummy: Nanna, gudiki teesuke... | the ask, lip flap | MATCH (18/19) |
| 33.07 to 38.54 | Mummy to Ask Maps (3 phrases) | card 1, shoulder card, her talking (flap), then the quote | MATCH (cards on her words; flap 11/11) |
| 39.28 to 46.48 | Ask Maps answer | full screen, card 2 (Lakdikapul pin on its word), card 3 (Sweet shops chip) | MATCH, text early (issue 1) |
| 47.31 to 52.34 | Mummy: Idigo Nanna, gudi prasadam... | the give, lip flap | MATCH (25/26, 15/15) |
| 52.91 to 54.77 | Beta: Amma, tarvata! Akkada pettey. | his wave, lip flap; "pettey" on the box insert | MATCH (10/10) |
| 68.19 to 73.23 | Mummy: Nanna! Payasama, carrot halwana? Em cheyamantav... nee kosam? | kitchen call (flap), game insert | MATCH (21/21, 12/12) |
| 73.28 to 78.55 | Beta: Abba, entamma! ... game lo unna ippudu! | his angry shots, lip flap | MATCH (26/26, 13/13) |
| 84.36 to 88.81 | Mummy: Annam pettaanu, kanna... time unnappudu... tinu. | at his door, lip flap | MATCH (28/28) |
| 104.04 to 107.16 | Neha (voice note) | phone card "Neha / voice note" | MATCH |
| 108.25 / 110.34 / 112.78 | echoes e1, e2, e3 | grey flashes: twirl, give, his shout, lip flap as in the posted reel | MATCH (11/11, by eye on the give flash, 16/16) |
| 120.10 to 126.43 | Narrator | clock, door | MATCH |
| 128.96 to 138.88 | Narrator CTA | cards fade in 0.3 s before each phrase | MATCH |

Mouth method: each speaker's mouth reads only that speaker's Telugu beats, so no mouth moves on anyone else's voice
and every mouth is closed in its speaker's pauses. `video-te/lipcheck.py` compares the rendered mouth region frame
by frame with the states (`qa/lipcheck.txt`). The give flash scored 12/21 on the dim grey picture, so it was checked
by eye (`qa/s7give.png`: the mouth visibly changes shape).

## 4. Scripted results

- ffprobe: H.264 1080x1920 30 fps, AAC 48 kHz stereo. **4223 frames, 140.766 s, same as the posted reel.**
- Picture against the posted master, per frame (PSNR Y): hook 65, S1 45, S3 45, S5 46, S6 54 (copied), S7 49 dB mean
  (only the mouths differ). S2 and S4/S8 are lower where the text changed; their text-free regions are 47 and 48 dB, so
  the picture timing is exact. **Every scene join frame matches the posted frame at the same index** (46 to 58 dB).
- Audio: the MP4's track against `audio/dub-te-v2.wav`: lag 0, residual -57.4 dB under a -17.6 dB signal (AAC noise
  only, same as the posted reel against its mix).
- ebur128: -13.9 LUFS, -1.5 dBTP (posted -14.1, -1.5).
- blackdetect, freezedetect: none. silencedetect: 5.55 to 7.35 only, the hook's designed pause (posted 4.99 to 7.35).
- flicker_scan: 0 flash frames. dropout_scan: 0 suspect frames (posted: 0 and 0).
- Text: Latin only, no em or en dashes, no Hindi words left on screen except where kept on purpose (below).
- Safe zones: every changed text sits in the same box, place and size as the Hindi it replaced (the posted reel's zones).
- Not done here: the QuickTime play-through (Sourabh's step by the brief).

## 5. What is good (keep)

The picture and the cuts are the posted reel's to the frame. The Telugu mouths open on syllables and close in pauses,
only on the speaker's face. The map now says Lakdikapul, Sweet shops and 21 min walk; the pin, label and chips appear on
their Telugu words.
