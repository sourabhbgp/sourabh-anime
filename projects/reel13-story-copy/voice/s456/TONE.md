# Scenes 4 and 6 voices: direction and takes (2026-12-02)

Lines approved in `S456-DECISIONS.md` (words unchanged). Voices: BULLY = Bittu, BOY = LEADKID (Adik M). Model
`eleven_v4` Text to Dialogue, stability 0.0 (cast.json). Scene 5 has no words. No pick and no page: the
independent audio QA checks next. I cannot listen: every judgement below is from the numbers.

## Direction (what was learned before, applied here)
- Scene 2: Sourabh rejected a **polite bully**. Polite = every word at the same level. The fix was stress (loudness
  p95 - p30 of 16 dB or more) on one or two words.
- Scene 3: Sourabh rejected **a mother jumping from happy to very sad** and **a son too sad while hiding it**. The
  fix was one tag for all of one character's lines, ideally in one request, and pitch near his approved takes.
- Scene 3: on LEADKID, `[softly]`, `[low voice]`, `[holding back tears]` gave whispered words. `[calmly]` kept him voiced.

### S4 BULLY "Chal, dekhte hain aaj ka..." (ref 96.8 to 98.9, 2.1 s; shot S4-01 96.0 to 104.2)
- **Tone:** smug, teasing, sure he will laugh at the boy again. Not a question, not polite. A lazy start, a stress
  on **AAJ** (today, again), then he trails off on "ka..." and the smirk finishes the sentence.
- **Targets:** stress 16 dB or more (S2 rule); the end trails off (tail clearly quieter than the line); no rise into
  a real question; words heard.
- **Tags tried:** `[smugly]` + AAJ caps; `[teasing]` + closing `[chuckles]`; `[sarcastically]` with "Chal..." and
  a drawn "kaaa..."; `[smugly] [snickers]` before the words; `[mocking]` with "dekhte hain... AAJ ka...".

### S4 BOY "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." (ref 114.0 to 117.1, 3.1 s; shot ends 117.43)
- **Tone:** puzzled, quiet, a very small warm surprise as he tastes. Calm and fully voiced. Not bright, not sad.
- **Targets:** pitch within about 1.5 st of his Scene 3 picks (`boy3-single-f` 210 Hz, `boy4-single-e` 196 Hz),
  so roughly 180 to 225 Hz (his cast note: a cheerful read jumps to 235 to 360 Hz); voiced, no 0.5 s window under
  20% voiced inside the words; words heard; fits before the cut.
- **Tags tried:** `[puzzled]`, `[thoughtfully]` with "Lagta hai...", `[curiously]`, `[calmly]`, `[quietly puzzled]`
  with "Lagta hai,".

### S6 BOY, three lines, one tone (S6-01, ref starts 128.4 / 131.4 / 134.2; shot ends 138.57)
1. "Ab jala hua nahi lagta..." (ref 1.9 s, slot to 131.4 = 3.0 s)
2. "Thank you, Mummy." (ref 1.1 s, slot to 134.2 = 2.7 s)
3. "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho." (ref 3.9 s, slot to 138.57 = 4.4 s)
- **Tone:** nobody is listening now, so the voice he held steady in Scene 3 finally breaks a little. Low, said to
  the food, through tears. A crying voice, NOT a whisper. One steady tone across all three lines (no jump).
- **How:** all three lines in ONE request each time (same tag on every line), then split at "Thank" and "Aapko"
  (`scripts/split_cry.py`, the Scene 3 split method).
- **Targets:** the three lines within 1.5 st median pitch and 2 LU of each other; words voiced (no 0.5 s window
  under 20% voiced inside a word; sobs and sniffles outside the words are allowed); words heard; each fits its slot.
- **Tags tried:** `[tearfully]` x3; `[emotional]` x3 + `[sniffles]` before line 3; `[voice breaking]` x3;
  `[crying]` x3 with "Thank you... Mummy."; `[sad] [crying]` x3.

## Files
- Line takes: `voice/s456/takes/`: `s4bully-a` to `e`, `s4boy-a` to `e`, `s6l1-a` to `e`, `s6l2-a` to `e`,
  `s6l3-a` to `e` (same letter = same request for the Scene 6 lines). Unsplit requests: `voice/s456/full/`.
- Request scripts (exact tags and text) and logs: `voice/s456/scripts/<take>.txt|.log`.
- Measures: `scripts/measure.py` -> `measures.jsonl`; Whisper words (turbo AND large-v3, padded 0.4 s):
  `scripts/words.py` -> `words.jsonl`, `heard.txt` (Devanagari: open as a file); Scene 6 sets:
  `scripts/sets.py` -> `sets.jsonl`; reference word times: `ref/refwords.jsonl` (clips `ref/s4.wav`, `ref/s6.wav`).
- **Credits:** 27,151 left before, 26,596 after: **555 used (1.8% of 30,189)**, 16 requests (1,393 characters
  sent; Text to Dialogue billed about 40% of the characters).

Columns: pitch = pYIN median (90 to 450 Hz); spread = p10 to p90 in st; voiced = share of active frames; low win =
the lowest voiced share of any 0.5 s window (0 = whisper, creak or a nonverbal breath); dyn = stress (loudness
p95 - p30, dB); end = last 0.4 s pitch vs the median (st); tail = last 0.4 s loudness vs the line's peak (dB);
span = first to last active sound (s, includes lead-in sounds); rate = syllables per active second.

## S4 BULLY takes (reference: his Scene 2 pick `s2/bully-t2.mp3` 288 Hz, dyn 13.7; cast range 239 to 256 Hz)

| Take | Tags | Pitch Hz | Spread | Voiced % | Low win | Dyn dB | End st | Tail dB | Span s | LUFS | Words | By the numbers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s4bully-a | [smugly], AAJ | 201 | 9.0 | 39 | 0 | **18.8** | -2.4 | -18.8 | 3.35 | -22.5 | all, both | stress met; about 1.3 s unvoiced before "Chal" (a snicker or breath lead-in; trim or keep by ear) |
| s4bully-b | [teasing] + [chuckles] | 223 | 8.0 | 67 | 34 | 12.7 | +0.8 | -20.7 | 3.01 | -20.1 | all, both | stress low (polite risk); slight lift at the end |
| s4bully-c | [sarcastically], "kaaa..." | 208 | 11.4 | 68 | 35 | 12.7 | -0.7 | -13.9 | 3.10 | -19.7 | all, both | stress low (polite risk) |
| s4bully-d | [smugly] [snickers], AAJ | 195 | 7.7 | 38 | 0 | **18.0** | -1.8 | -18.3 | 3.59 | -22.7 | all, both | stress met; about 1.4 s snicker lead-in before "Chal" (asked for) |
| s4bully-e | [mocking], "... AAJ ka..." | 215 | 9.5 | 64 | 8 | **18.9** | +0.4 | -21.8 | 3.02 | -18.6 | all, both | stress met, no lead-in; "ka..." trails off breathy (8% voiced window at 2.5 s) |

All five trail off (tail 14 to 22 dB under the peak) and none rises into a question (end within -2.4 to +0.8 st).
All sit lower than his Scene 2 pick (195 to 223 Hz vs 288): a lazier, smug register rather than a taunt shouted to
the class. Lengths 3.0 to 3.6 s fit easily in the 8.2 s shot.

## S4 BOY takes (target about 180 to 225 Hz, near his Scene 3 picks 196 / 210 Hz)

| Take | Tags | Pitch Hz | vs boy3-single-f st | Spread | Voiced % | Low win | Dyn dB | Span s | LUFS | Rate | Words | By the numbers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s4boy-a | [puzzled] | 264 | +3.9 | 16.4 | 72 | 31 | 8.9 | 3.48 | -22.6 | 6.1 | all, both | bright: in his cheerful range |
| s4boy-b | [thoughtfully], "Lagta hai..." | 272 | +4.4 | 14.6 | 78 | 0 | 9.7 | 4.03 | -22.3 | 5.6 | all, both | bright; 0% window at 4.0 s (after the words); too long for the cut (4.03 s) |
| s4boy-c | [curiously] | 278 | +4.8 | 15.1 | 75 | 36 | 8.2 | 3.63 | -22.2 | 5.9 | all, both | bright |
| s4boy-d | [calmly] | 276 | +4.7 | 15.0 | 76 | 31 | 9.4 | 3.75 | -23.1 | 5.7 | all, both | bright |
| s4boy-e | [quietly puzzled], "Lagta hai," | **200** | -0.8 | 10.6 | **84** | **62** | 9.3 | 3.67 | -23.6 | 6.1 | all, both | **meets every target** |

Only `s4boy-e` sits on his Scene 3 pitch; a to d are about 4 to 5 st higher, the cheerful range his cast note warns
about (a "surprise" read pushes him up). Fit: the reference line runs 114.04 to 117.14 and the cut is at 117.43.
Spans of 3.5 to 3.75 s need the line to start by about 113.7 to 113.9 (0.2 to 0.4 s before the reference start);
`s4boy-b` (4.03 s) does not fit.

## S6 BOY takes (one request = one set, letters match)

| Take | Tags | Pitch Hz | Spread | Voiced % | Low win (at s) | Dyn dB | Span s (slot) | LUFS | Rate | Words (turbo / large-v3) | By the numbers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s6l1-a | [tearfully] | 301 | 4.1 | 45 | 12 (1.5) | 13.7 | 1.85 (3.0) | -23.8 | 5.3 | "jala" heard "chala" / ok | breathy "lagta" at the end; turbo word miss |
| s6l1-b | [emotional] | 265 | 4.4 | **79** | **53** | 13.9 | 1.60 (3.0) | -20.2 | 6.0 | ok / ok | voiced throughout; loudest line 1 |
| s6l1-c | [voice breaking] | 295 | 3.9 | 50 | 0 (2.0) | 12.5 | 2.05 (3.0) | -23.7 | 5.3 | ok / ok | "lagta..." ends whispered/breathy |
| s6l1-d | [crying] | 323 | 3.3 | 44 | 0 (0.0-1.0, 2.5-3.8) | 19.4 | 3.84 (3.0) | -23.0 | 3.2 | ok / ok | about 1.2 s sob lead-in and 1.1 s sob tail around voiced words (~1.5 s); over the slot unless trimmed |
| s6l1-e | [sad] [crying] | 286 | 8.5 | 46 | 0 (2.5-3.8) | 16.0 | 3.82 (3.0) | -26.9 | 3.6 | "chala" / "chala" | **word fail: both models hear "chala" for "jala"** (changes the meaning) |
| s6l2-a | [tearfully] | 297 | 3.5 | 45 | 43 | 11.1 | 0.97 (2.7) | -27.0 | 4.1 | "jhaal you mumi" / ok | "Thank" unclear to turbo: check by ear |
| s6l2-b | [emotional] | 265 | 6.0 | 44 | 0 (1.5, after the words) | 13.0 | 1.62 (2.7) | -25.5 | 3.5 | garbled / ok | turbo garbled ("jhaal jhaal jhaal"): check by ear; out-breath after "Mummy" |
| s6l2-c | [voice breaking] | 282 | 5.8 | 51 | 35 | 12.2 | 0.90 (2.7) | -25.4 | 4.4 | ok / ok | clean |
| s6l2-d | [crying], "Thank you... Mummy." | 278 | 7.0 | 52 | 11 (0.0) | 10.6 | 1.67 (2.7) | -29.3 | 2.7 | ok / ok | sob before "Thank"; quietest line 2 |
| s6l2-e | [sad] [crying] | 250 | 6.4 | 47 | 52 | 11.1 | 0.98 (2.7) | -27.0 | 4.0 | ok / ok | clean |
| s6l3-a | [tearfully] | 337 | 9.6 | **81** | 48 | 13.3 | 3.76 (4.4) | -21.9 | 7.0 | ok / ok | voiced; highest pitch of all (+2.2 st over its line 1) |
| s6l3-b | [emotional] + [sniffles] | 289 | 7.9 | 79 | 17 (0.0, the sniffle) | 12.9 | 3.95 (4.4) | -22.1 | 6.6 | ok / ok | voiced; the low window is the asked-for sniffle before "Aapko" |
| s6l3-c | [voice breaking] | 307 | 9.0 | 79 | 38 | 12.4 | 4.08 (4.4) | -22.5 | 6.5 | ok / ok | voiced throughout |
| s6l3-d | [crying] | 300 | 10.3 | 67 | 0 (0.5) | 13.9 | 4.92 (4.4) | -21.9 | 5.6 | ok / ok | sob lead-in before "Aapko"; over the slot |
| s6l3-e | [sad] [crying] | 304 | 7.1 | 55 | 0 (0.5-1.5) | 14.0 | 5.04 (4.4) | -23.9 | 5.5 | ok / ok | about 1.5 s sob lead-in; over the slot |

### One tone across the three lines (same request; `sets.jsonl`)

| Set | Pitch Hz 1/2/3 | Pitch range st | LUFS 1/2/3 | LU range | Flags |
|---|---|---|---|---|---|
| a [tearfully] | 301 / 297 / 337 | 2.2 | -23.8 / -27.0 / -21.9 | 5.1 | line 3 jumps up; breathy end of line 1 |
| b [emotional] | 265 / 265 / 289 | **1.5** | -20.2 / -25.5 / -22.1 | 5.3 | pitch steady; line 1 loud; line 2 unclear to turbo |
| c [voice breaking] | 295 / 282 / 307 | **1.5** | -23.7 / -25.4 / -22.5 | **2.9** | pitch steady, closest loudness; "lagta..." ends breathy |
| d [crying] | 323 / 278 / 300 | 2.6 | -23.0 / -29.3 / -21.9 | 7.4 | line 1 high, line 2 low: a jump; sobs push lines 1 and 3 past their slots |
| e [sad] [crying] | 286 / 250 / 304 | 3.4 | -26.9 / -27.0 / -23.9 | 3.1 | line 2 drops; "jala" heard as "chala"; line 3 past its slot |

No set meets every target. No cross-request mix meets them either (pitch 1.5 st, 2 LU, no flagged take).
Loudness: line 2 is a 1 s line, and its integrated LUFS sits 2 to 6 LU under lines 1 and 3 in every set,
including the cleanest takes. The mix levels lines, so that is not a tone problem in itself. The QA should listen
for a real drop in voice, not trust the LU range alone.

## What the numbers say
- **The Scene 6 crying read is HIGH, not low.** Every Scene 6 take sits at 250 to 337 Hz, 3 to 8 st above his
  calm Scene 3 voice (210 Hz), inside the range his cast note calls "cheerful" (235 to 360). Crying raises pitch,
  so this may be right for a breaking voice, but none of the 15 takes is "low" by pitch, and none is quieter than
  Scene 3 (-20 to -29 LUFS vs -24). The QA must tell by ear (and its crying/whisper classifier) whether they read
  as crying or as bright. If they read bright, the next try is a lower-energy tag (`[sad]` alone, or
  `[quietly] [crying]`), since `[softly]` and `[low voice]` whispered him in Scene 3.
- **Steadiest Scene 6 sets by the numbers: b and c** (1.5 st across the lines). b is the most voiced line 1.
  c has the closest loudness but a breathy "lagta...". `[crying]` (d, e) brings real sobs before and after the
  words, which push lines 1 and 3 past their slots and make line 2 jump; e also loses "jala" ("chala").
- **S4 boy:** only `s4boy-e` ([quietly puzzled]) is on his calm pitch; a surprise or "puzzled" tag alone pushed
  him 4 to 5 st up.
- **S4 bully:** a, d and e meet the stress target. a and d start with a breathy snicker (about 1.3 s, trimmable);
  e has the stress with no lead-in. b and c have 12.7 dB stress, the polite-sounding level Sourabh rejected in Scene 2.
- Whisper short-clip readings vary between runs (Scene 3 lesson): a turbo-only miss means "check by ear", a miss by
  both models is a fail (`s6l1-e`).
