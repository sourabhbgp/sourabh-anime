# Voice notes, 100K thank-you (2026-12-10)

**Pick: take i.** Whole scene to hear: `media/voice/pick-joined.wav` (15.6 s, no music). One wav per line in `media/voice/lines/`.

| File | Length | Median pitch | Loudness / peak |
|---|---|---|---|
| 01-sourabh-followers.wav | 3.52 s | 101 Hz | -20 LUFS / -3.0 dB |
| 02-mummy-drama.wav | 3.20 s | 250 Hz | -20 LUFS / -2.0 dB |
| 03-sourabh-thank-you.wav | 5.04 s | 125 Hz | -20 LUFS / -2.4 dB |
| 04-mummy-pyaaz-kaat.wav | 3.21 s | 219 Hz | -20 LUFS / -3.0 dB |

## Why take i
- Only take where Whisper hears "pyaaz" in both Mummy lines with no hint. In the others it hears "pyaas" (thirst): the z before
  a k goes soft. Fixed with a tiny beat after "pyaaz" (`...` in script-hi.txt). The words are the approved ones.
- "Two months" and "hundred K followers" are heard as exactly that.
- Sourabh line 1 is low and slow (about 100 Hz, his usual is 165 to 178), voiced, not whispered. Line 3 is higher and warmer, and
  take i has the smallest jump inside it.
- Mummy has the steadiest pitch of all takes, and both questions rise at the end.

## Done to the lines
Pauses after "pyaaz" trimmed (0.14 s and 0.12 s) so she stays quick. House pace: line 1 x0.92, line 3 x0.95. Each line at -20 LUFS.
Edges are silent. Rebuild: `voice/cut_pick.py`. Check: `voice/verify.py` (what Whisper heard: `voice/heard.txt`).

## Not settled
- Judged by measurement and Whisper only. Nobody has heard it: whether Mummy sounds fond, and line 1 heroic rather than cocky,
  needs an ear.
- Line 1 is about 9 semitones under Chinku's usual pitch; if it does not sound like Sourabh, redo it inside the scene without `[low voice]`.

## Takes
Nine made, all with the same voices. a, b, c had the old "log" line (deleted). Kept: i (pick), e and h (spares, "pyaaz" unclear).
Used about 990 ElevenLabs credits; 16,584 left.

## Line 1 redo, option b (2026-12-10)
`lines/01b-sourabh-followers.wav` and `pick-joined-b.wav` (same other three lines). Source: take b9, script `voice/take-script-b.txt`,
tags `[proudly] [calm]`, no low voice. Median 150 Hz (2.3 semitones under his usual ~171; same tool on the old line 1: 101 Hz, 9.1 under).
Nine tries in three sets: `[confidently]` came out on pitch but swinging and rushed, `[calm] [slowly]` 6 to 7 semitones under.
b8 (`[confidently] [calm]`, 147 Hz) is kept as a spare. Lines 1 to 4 and pick-joined.wav are untouched. script-hi.txt still has the old tags.

## Garbage version (2026-12-10): this is the current pick
`pick-joined-c.wav` = 01b, 02c, 03, 04c. 02c from take c3 (`[shouting playfully]`, 356 Hz, the most raised, swings like a tease);
04c from take c1 (`[amused] [deadpan]`, 216 Hz, the driest). Dry voices at -20 LUFS: the lane's distance and open air are for the mix.
The onion lines (02, 04) and pick-joined, pick-joined-b are superseded.

## Line 1, new words (2026-12-10): "Do mahine. Hundred K followers."
**`lines/01c-sourabh-followers.wav`, 2.97 s, from take d2.** It replaces 01b (01b is kept, untouched).

| Phrase | Start | End |
|---|---|---|
| Do mahine. | 0.03 s | 0.86 s |
| (pause) | 0.86 s | 1.43 s |
| Hundred K followers. | 1.43 s | 2.75 s |

Times are inside the file. In 01b the same phrases sit at 0.06 to 0.75 and 1.27 to 2.46, so the new line ends 0.29 s later.

Same voice (Chinku), model, stability, tags (`[proudly] [calm]`), tempo x0.92 and -20 LUFS as 01b. Script `voice/take-script-d.txt`,
cut `voice/cut_d.py`. Three takes of the whole scene. Why d2: Whisper hears the exact words and both edges are silent. d1 has the
same words and pitch but its first word starts with no silence before it (kept as a spare). d3 was heard as "mahi men" (deleted).

Pitch, same tool: median 123 Hz against 150 in 01b, 3.4 semitones lower. "Do mahine" is 141 Hz ("Two months" was 180);
"Hundred K followers" is 129 (was 120). All three takes came out at 122 to 131. Nobody has judged the feeling by ear yet.
script-hi.txt has the new words, with the tags unchanged. pick-joined-c.wav still has the old line.

### Pitch re-check of line 1 (VOICE3): keep `lines/01c-sourabh-followers.wav`
No new take, no pitch lift, no credits spent. The rule was: redo only if 01c is more than 1.5 semitones below BOTH 01b and 03. It is not below 03.

| Median pitch | 01b | 01c | 03 | 01c against 01b / 03 |
|---|---|---|---|---|
| check.py f0 (the numbers above) | 150 | 123 | 125 | -3.4 / -0.3 st |
| octave-checked (`voice/pitch.py`) | 164 | 155 | 138 | -1.0 / +2.0 st |

The 123 and 150 are shaky: check.py's f0 sometimes locks an octave too low on his creaky voice. A plain YIN tracker does the same (132, 127, 120).
What is lower: the opening words. "Do mahine" is about 127 Hz where "Two months" was about 166 (octave-checked). "Hundred K followers" is not lower (171 against 158).
If the opening sounds too deep by ear, redo 01c for that phrase; not done here. Phrase times are unchanged: Do mahine 0.03 to 0.86, pause to 1.43, Hundred K followers 1.43 to 2.75.
