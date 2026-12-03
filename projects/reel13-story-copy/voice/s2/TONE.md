# Scene 2 voice tone: direction (2026-12-02)

Problem (Sourabh): "Bully sounds like he is talking with him very politely." Both lines were read as even,
well-mannered questions. They are 11 to 12 year old school boys enjoying someone's shame: rude street Hindi
("abey", "teri", "tu"); the "tum, never tu" rule is for family, not for bullies (Scene 1's accepted bully line
already says "tera", "teri mummy").

## What the numbers say about the old takes (`tone/before.jsonl`, `tone/measure2.py`)
| Clip | Median pitch | Spread p10-p90 | Loudness dynamics (p95-p30) | End of line |
|---|---|---|---|---|
| Reference bully (stem, 30.1-32.8) | 204 Hz | 7.3 st | **22.9 dB** | rises +4.5 then +6.8 st on "again?" (sneer up) |
| Our bully take 1 / 2 | 253 / 233 Hz | 11.2 / 12.3 st | **10.1 / 11.6 dB** | falls -6 st (take 1), flat (take 2) |
| Reference kid (32.8-35.1) | 502 Hz | 6.4 st | 16.3 dB | high, held, shouted |
| Our KID2 A / B | 458 / 408 Hz | 9.1 / 12.1 st | 14.3 / 19.2 dB | A is 3.9 s, B is 7.7 s (too long) |

So pitch movement is NOT what is missing; our takes already move more than the reference. What is missing is
**stress**: the reference bully punches one or two words much louder than the rest and swings up at the end. Ours say
every word at the same level, which is the polite sound. Targets for the new takes: bully dynamics 16 dB or more and a
rising or rise-fall end; KID2 pitch 480 Hz or more, dynamics 15 dB or more, length 3.8 s or less.

## Line 1: BULLY (Bittu), shot 2, 2.7 s
- **Intent:** humiliate him by mocking his mother's cooking again. He is not asking; he already knows and loves it.
- **Attitude word:** contempt (a sneer that turns into a snort of a laugh).
- **Option 1 (PICK):** "Abey, teri mummy ne phir koyla bhej diya?"
  Same meaning as the reference ("Did your mom pack you burnt food again?"), but "koyla" (coal) turns the question
  into an insult, and "teri mummy" picks up his Scene 1 jab, so it escalates instead of repeating.
  Stress: **PHIR** (again, drawn out) and **KOYLA** (bitten, louder). Scoff or snort BEFORE "Abey" or a laugh
  through "koyla bhej diya". End rises in mock disbelief. Pace: quick start, a tiny drag on "phiiir", 2.5 to 2.8 s.
- **Option 2:** "Kya re, aaj phir jala hua khaana? [scoffs]" Closer to the old words, but the scorn has to come
  from the scoff alone; recorded once as the comparison.
- Tags tried: `[sarcastically] [scoffs]`, `[mocking]` + CAPS stress + `[laughs]` at the end, `[laughing]` through
  the line with a "..." drag; option 2 with `[mocking]` and a closing `[scoffs]`.

## Line 2: KID2 (Riya), shot 3, 2.3 s (may run ~1.5 s into the high wide)
- **Intent:** show off to the whole class: he is calling everyone over to laugh at the boy.
- **Attitude word:** gleeful (loud, delighted, laughing at him).
- **Option 1 (PICK):** "Oye, sab dekho! Iska khaana phir jal gaya!"
  "jal gaya" ends on a hard stressed verb he can laugh through ("jala hua hai" reads like a report). "phir" ties
  it to yesterday. Stress: **SAB DEKHO** (called out, loud, rising), **JAL gaya** (gleeful peak). Laugh after or
  through the last word, never before the words. Pace: fast, 2.5 to 3.5 s.
- **Option 2:** "Arre dekho dekho! Iska tiffin poora kaala hai!" The doubled "dekho dekho" is the kid tugging the
  class's sleeve; "poora kaala" is the picture of the black food. Recorded once.
- Tags tried: `[mischievously] [shouting]` + CAPS + end `[laughs]`, `[laughing]` with a `[giggles]` between the
  two halves, `[teasing] [loudly]` with a stretched "Oyeee" and a closing `[cackles]`; option 2 with
  `[excited] [shouting]` + `[laughs]`.

## Note for later (not recorded)
A darker bully line would be "Mummy ko dikhta nahi kya?" (can't your mummy see?): it would hit hard when Maa's
cloudy eyes are revealed at home. It changes the reference's line and runs past 2.7 s, so it is only a suggestion.

## Result (recorded 2026-12-02, page `voice/s2-takes.html`)
Picks by the numbers (Sourabh picks by ear): **BULLY take 2** (`s2/bully-t2.mp3`, stress 17 dB vs 10 to 12 before,
laugh after the words) and **KID2 take 1** (`s2/kid2-t1.mp3`, 437 Hz, stress 17 dB, words 3.7 s). Rejected on length:
bully take 3 (words 4.3 s), KID2 take 2 (words 5.7 s, "jal" lost). Credits: 28,714 before, 28,478 after (236, 0.8%).
