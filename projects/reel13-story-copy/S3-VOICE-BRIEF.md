# Scene 3 voices (worker brief): direct, record, takes page

You are a worker agent (voice director). Never call the advisor; if stuck, write what blocked you and stop. No
em-dashes. ElevenLabs is for VOICES ONLY. Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`.

## The lines (approved by Sourabh 2026-12-02, do not change the words)
Scene 3 = the reference 54.4 to 96.0 s: at home in the dark kitchen Maa gives him tomorrow's tiffin and admits she
cannot see. Full table and times: `projects/reel13-story-copy/S3-PLAN.md`; reference frames `scene3.html`.
| # | Who | Line | Reference line and time |
|---|---|---|---|
| 1 | MAA | "Le beta, tera tiffin." | 61.3 "Here's your lunch, son." |
| 2 | MAA | "Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi." | 63.2 to 72.6 (four phrases with long pauses) |
| 3 | BOY | "Koi baat nahi, Mummy. Achha tha. Sach mein." | 78.3 to 81.7 |
| 4 | BOY | "Thank you, Mummy." | 84.5 |
| 5 | MAA | "Thank you, beta." | 88.4 |

## Voices (do not recast)
- MAA = the Thoda Waqt mother's voice: check which cast.json key Thoda Waqt used for her (`projects/thoda-waqt-hi/`,
  most likely `MUMMY`, Kahani) and use that one; say which in the report.
- BOY = `LEADKID` (Adik M). Sourabh's rule: low, flat, sad, holding back tears; a cheerful read sounds happy and is
  wrong (cast.json note). Line 3 is him LYING kindly: soft, a small forced brightness on "Achha tha", a catch before
  "Sach mein". Never bright.
- Maa: tender, ashamed, tired; the apology is hers, she never presses him (memory: mother never adds guilt). Line 1
  warm and plain (she does not know he was shamed). Line 2 breaks: pauses, a swallow before "Meri aankhein", the
  last phrase almost a whisper but still face to face (no whisper tags for emotional face-to-face lines: use
  [softly], [sad], [emotional], [hurt], pauses with "..."). Line 5: moved, a held breath.

## Read first
`projects/reel13-story-copy/voice/s2/TONE.md` (how Scene 2's tone was directed and measured: stress, pitch swing,
loudness dynamics vs the reference), `scripts/eleven_dialogue.py` (tags), `brand/voice/README.md`, the reference voice
stem `projects/reel13-story-copy/ref/stems/htdemucs/audio44/vocals.wav` 61 to 90 s (measure pace, pauses, pitch).

## Do
1. `voice/s3/TONE.md`: per line the intent, attitude, stress, pauses, tags. Then record: 3 takes per line on your
   direction (different tag/punctuation tries). Keep under 3% of credits; record the balance before and after.
2. Check every take: Whisper (words heard), length vs the reference phrase timing, pitch median and spread, loudness
   dynamics; flag takes that sound happy, flat or rushed by the numbers. You cannot listen: say so.
3. `projects/reel13-story-copy/voice/s3-takes.html` like `voice/s2-takes.html`: per line the direction in one
   sentence, a player per take with numbers and one plain sentence, your pick marked. Takes in `voice/s3/`.
   Open nothing in a browser. Do not write to cast.json.
Then reply with one line: the page path and your picks.
