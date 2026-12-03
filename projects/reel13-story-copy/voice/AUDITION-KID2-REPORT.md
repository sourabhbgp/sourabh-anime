# Voice audition report: reel 13 Scene 2, KID2

Page: `projects/reel13-story-copy/voice/audition-kid2.html` (takes in `voice/audition/kid2/`).

## Credits
- Before: 29,246 left (943 of 30,189 used this cycle). After: 28,758 left (1,431 used). Used: 488 (1.7% of what was left).
- 18 one-line requests: 8 voices screened on mood A, 4 shortlisted voices on mood B, Adik, Bittu, BOY and CHHOTA on
  mood A as same-line references.

## Method
Eleven v4, Text to Dialogue, stability 0.0, one request per take (`scripts/eleven_dialogue.py` with a one-voice cast
file). Mood A `[excited] [shouting]`, mood B `[mischievously] [laughing]` with laughs in the line. Free first step: the
library previews of 18 Hindi kid and playful voices were measured. Each take: median F0 and p10 to p90 spread (pYIN),
F1 to F3 (LPC), timbre distance (mean MFCC, same line), Whisper large-v3-turbo. Tools kept next to the takes:
`measure.py`, `heard.py`, `wordcheck.py`, `timbre.py`, `make_page.py`.
Reference kid (video 0:32.8 to 0:35.1): 509 Hz, flat. On KID2's line Adik shouts at 402 Hz, Bittu at 370 Hz.

## Shortlist
| Voice | A / B pitch | Timbre distance (Adik, Bittu, BOY, CHHOTA) | Note |
|---|---|---|---|
| **Riya** (`4RloeZf2FRvGiu4uoKOf`) **PICK** | 463 / 417 | 59, 47, 78, 59 | nearest the reference pitch, farthest from every cast voice; risk: adult-made, may read girlish or sweet |
| Pintu (`oT6YGCPblY04TqTskA2d`) | 420 / 275 | 48, 33, 59, 52 | boyish comic; timbre near Bittu, near-adult formants in Scene 1, laughing take sank to 275 Hz |
| Bhola (`d7G4zsIoYxHBAwkKbqs5`) | 474 / 440 | 43, 58, 43, 26 | clearly a child but sounds closest to CHHOTA (the lead at 4); soft persona |
| Kavya (`bA58y3FqVI6b6gTNh0oT`) | 477 / 463 | 48, 70, 36, 33 | in the BOY/CHHOTA cluster, likely reads 7 to 8; Whisper missed "sab" in B |

Screened out on mood A: Nishant M (309 Hz), Yatin (315), Prayan (300, near Adik, "jala" missed), Amit (a Pintu twin).
Adik to Bittu distance, which Sourabh accepted as two different kids, is 39: Riya's nearest cast voice is 47.
Whisper heard every word in every other take.

## Pick and why
**Riya**: the only candidate that is high enough to sound like the shrieking show-off in the reference, and clearly
apart from Adik (the victim), Bittu (the other mean kid) and the little-kid voices. Weak point: "adult-made, soft
clarity, heartwarming innocence" in the library; the meanness has to come from the read, and she may sound like a girl.
If she does, **Pintu** is the fallback (boyish and mean-comic, but closer to Bittu). Nothing was judged by ear; the
laughs in mood B are in the takes but their quality is unchecked. cast.json not touched: Sourabh picks by ear.
