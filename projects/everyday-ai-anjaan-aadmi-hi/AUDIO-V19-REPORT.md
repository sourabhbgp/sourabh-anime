I recorded 6 new in-scene takes per line, kept the best 3 of each, and built the listening page at **`out/listen-v19.html`**. I can't listen, so I chose by measurement and speech-to-text. One problem I couldn't fix with these takes: in every new take of the ending's first sentence, Papa is about 6 semitones lower than the old follow line, so his voice steps up at "Aaye hain toh".

**Line 1: "Aur... aapka shubh naam?"** I used tW.txt unchanged except Papa's line 5 (deadpan, slow) and cut his line out of each take. All numbers are at film pace (1.25x).

| | pitch | range | silence after first word | end | length |
|---|---|---|---|---|---|
| **old: rukenge** | 130 Hz | 6.9 st | none (the first word is held) | -1.4 st | 1.75 s |
| n6 | 119 Hz | 7.7 st | 0.23 s | -0.8 st | 1.66 s |
| n2 | 113 Hz | 8.9 st | 0.22 s | -1.2 st | 1.71 s |
| n3 | 114 Hz | 8.6 st | 0.23 s | -0.7 st | 1.73 s |

- **Dropped:** n1 had the widest range (9.4 st), the longest silence (0.28 s) and an end that rises instead of falling. n4 was the lowest (111 Hz) and also rose at the end. n5 was a near miss (9.2 st, end rises).
- **All six:** every word was there, nothing was cut off, and there were no extra sounds.
- **New takes vs the old line:** they are 1 to 3 semitones lower, and they put a real silence after "Aur..." where the old line just held the first word.
- **The "bh" in "shubh":** speech-to-text can't settle it. It writes "shub" for nearly every take, the v18 ones too, so that's just how it spells the word. The bigger model heard "shubh" only in n6, which is my first pick anyway. Please check the "bh" by ear.

**Line 2: the ending.** I recorded Beta's "[sighs] Kya Papa...", then Papa deadpan and fast, then Mummy's "Haan, bilkul" at the end to stop his line being cut off, as in l7-2. "Aaye hain toh... follow karke hi jaiyega" is the approved 08-follow, sample for sample unchanged. It comes after a 0.42 s gap, which is the typical pause in the old one-breath recordings. There's no click at the join, and the room sound in the gap is as quiet as 08-follow's own pause.

| | pitch | range | syllables/s | loudness |
|---|---|---|---|---|
| **old: 08-follow** | 182 Hz | 4.0 st | 5.83 | -17.3 LUFS |
| e3 | 134 Hz | 5.3 st | 5.98 | -17.3 LUFS |
| e5 | 129 Hz | 3.9 st | 5.51 | -17.2 LUFS |
| e6 | 130 Hz | 4.9 st | 5.47 | -16.9 LUFS |

- **Dropped:** e2, because the bigger speech-to-text model heard "sher" instead of "share". e1, because "kijiye" trails off 12 dB below his loudest word. e4 had the widest range and a lower pitch.
- **Words:** in all three joined endings, the bigger model hears every word, and hears "jaiyega" correctly.
- **The pitch step:** 182 Hz against about 130 Hz is the step mentioned at the top. The pace and loudness match well. If the step sounds wrong to you, I'd record more takes in a less deadpan mood; the v18 plain takes came out around 155 Hz.

**Page:** for each line, the old version comes first, then the 3 picks. Each has an "alone" player and an "in the scene" player, and Papa is at the same loudness in all of them.
- **Name line in the scene:** Mummy's line, then a 1.10 s pause as in the mix, then Papa.
- **Ending in the scene:** "Kya Papa...", then a 2.25 s gap as in the mix, then Papa.
- The page uses Roman text only and no em-dashes.

**Spent:** 2,082 characters out of the 3,500 budget (12 calls). That's about $0.50 at typical plan rates; I didn't check the account. Nothing was committed and no existing file was changed.

Everything new is in `media/voice/v19`:
- **Cut lines:** `name/<id>-125.wav` and `end/<id>-125.wav`
- **Joined endings:** `end/<id>-joined.wav`
- **Measurements:** `measure.json` and `joins.json`
- **Scripts:** `prep_v19.py` and `page_v19.py`

The page's audio files are in `out/v19/`.