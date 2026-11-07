All 12 takes are trimmed and measured, and the listening page is ready at **`out/listen-v18.html`**. One take (n5) goes over your pitch limit, and none are technically broken. I haven't picked one or built the mix.

| id | mood | seconds (1.25x, trimmed) | median pitch | flags |
|---|---|---|---|---|
| n1 | deadpan | 1.26 | 118 Hz | none |
| n2 | deadpan | 1.26 | 117 Hz | none |
| n3 | deadpan | 1.27 | 118 Hz | none |
| n4 | plain | 1.10 | 155 Hz | none |
| n5 | politely | 1.16 | 170 Hz | right at the 170 limit, big upward swings (top pitches about 243 Hz) |
| n6 | politely | 1.15 | 155 Hz | none |
| e1 | plain | 5.29 | 153 Hz | very little silence before the first word |
| e2 | plain | 5.55 | 156 Hz | the first word starts 0.02 s into the recording; "Ghar" is still there |
| e3 | deadpan | 5.15 | 133 Hz | none |
| e4 | deadpan | 5.21 | 132 Hz | a very faint sound in the first 0.1 s, about 45 dB under the voice |
| e5 | politely | 5.25 | 157 Hz | none |
| e6 | politely | 5.07 | 157 Hz | none |

- **Pitch:** the deadpan takes sit near Papa's usual voice (117 to 133 Hz). The plain and polite takes are higher (153 to 170 Hz). For comparison, the current "follow" line in the mix measures 182 Hz the same way.
- **Words:** none are cut off, all 12 recordings end in silence, and there are no extra sounds before the words. A free speech-to-text model running on this Mac found every word in every take.
- **Things to listen for:** that same model heard "shug naam" in n1 and "shukh naam" in n6, so the "bh" in "shubh" may be soft there. It also heard "jaayega" instead of "jaiyega" in e1 and e4.
- **Ending length:** the new ending is about 5.1 to 5.6 s, against about 2.4 s for the old line. That will move the timing after it when you build the mix.

**Which I'd drop as broken:** none. The only one you might drop on the numbers is n5, for pitch. Even then it's borderline, so it's on the page for your ear.

**The page:** two sections, one per line. Each take has its id, mood and length, an "alone" player and an "in the scene" player. All the players are loudness-matched to Papa's level in the mix, so volume won't sway your pick. The page uses Roman text only and no em-dashes, and it links to mp3s in `out/v18/`.
- **Name takes in the scene:** Mummy from "...bhaisaab! Din mein... kabhi dekha nahi na.", then the same pause as the current mix. It measures 1.1 s here, where you quoted 1.16; the difference is probably just where the measurement starts.
- **Ending takes in the scene:** "Kya Papa...", a 2.5 s gap, then Papa. The current mix has about 2.25 s there.

The trimmed files are saved as `media/voice/v18/{name,end}/<id>-125.wav`. I also added the script that makes them (`media/voice/v18/prep_v18.py`) and a file with all the measurements (`media/voice/v18/measure.json`). Nothing else was changed and nothing was committed.

**Cost:** $0. There were no ElevenLabs calls and nothing new was recorded.