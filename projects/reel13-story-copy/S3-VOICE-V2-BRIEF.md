# Scene 3 voices v2 (worker brief): re-direct and re-record after Sourabh's notes

You are a worker agent (voice director). Never call the advisor; if stuck, write what blocked you and stop. No
em-dashes. ElevenLabs is for VOICES ONLY. Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`.
Read `projects/reel13-story-copy/S3-VOICE-BRIEF.md` (the lines, voices, tools) and `voice/s3/TONE.md` (round 1).
Voices stay: MAA = `MUMMY` (Kahani), BOY = `LEADKID` (Adik M). Words stay exactly as approved.

## What was wrong in round 1 (Sourabh, 2026-12-02)
"Mom first time is very happy, second time very sad, and the son is very sad." Wrong on both:
1. **Maa jumps** from a happy "Le beta, tera tiffin" to a very sad apology: an instant switch from happy to very sad
   sounds false. **She speaks all her lines in ONE steady tone, in the middle**: gentle, warm, a little tired and
   quiet; not cheerful, not crying. The apology is the same voice with a little more weight and small pauses, not a
   new emotion. "Thank you, beta" in that same tone, soft.
2. **The boy is too sad.** He is HIDING it: he wants Maa to believe everything is fine. So he is **less sad: calm,
   steady, gentle, reassuring**, voiced (never breathy or whispered), a light warmth on "Achha tha. Sach mein." as if
   it really was fine. Only the smallest catch, if any. Not happy-bright either: in the middle.
Write the direction first in `voice/s3/TONE-v2.md` (one tone per character, the measurable targets below).

## Measurable targets (so the QA can check without ears)
- MAA across lines 1, 2, 5: median pitch within about 1.5 semitones of each other; similar loudness (within ~2 LU);
  similar pace; no line far brighter (pitch spread jump) or far darker than the others. Line 1 must NOT be her
  brightest-happy read.
- BOY lines 3 and 4: fully voiced (voiced-frame ratio close to his Scene 1 approved take `voice/s1/son.mp3`), no
  whisper or breathy stretch, median pitch near his Scene 1 approved take (not dropped low and sad, not jumped high
  and cheerful), steady pace.
- Whisper hears every word.

## Do
1. Record 3 takes per line on the v2 direction (vary tags/punctuation, not the tone). Useful: one Text to Dialogue
   request with Maa's lines 1, 2 and 5 together (or all five lines as one scene) keeps her tone consistent; then
   split with `scripts/split_take.py`. Try both ways. Keep under 3% of credits; record the balance before and after.
2. Measure every take against the targets; write a table in `voice/s3/TONE-v2.md`.
3. Do NOT build a page and do NOT pick: an independent audio QA agent checks next. List the takes and files.
Then reply with one line: done, and the file list path.
