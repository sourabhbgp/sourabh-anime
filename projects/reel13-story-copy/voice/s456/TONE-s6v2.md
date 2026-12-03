# Scene 6 voice v2: moved, not crying (2026-12-02)

Sourabh on round 1 (`TONE.md`, `QA.md`): "the Scene 6 voice is too sad. Do not make the boy too sad. Definitely he is
emotional, but he's not that." Words unchanged. Voice LEADKID (Adik M), model `eleven_v4` Text to Dialogue, stability
0.0 (cast.json). No pick and no page: the independent audio QA checks next. I cannot listen: every judgement below is
from the numbers. Scene 4's approved set is untouched.

## Direction
- **Tone:** MOVED, not crying. A quiet, warm, grateful voice, said to the food. Mostly steady and fully voiced, low and
  soft, near his calm Scene 3/4 voice. At most a small catch (a breath, a tiny wobble) on "Thank you, Mummy" or before
  the last line. No sobbing, no strained high voice, no whisper. One tone across the three lines.
- **Targets:** median pitch about 195 to 215 Hz (his calm picks: `boy3-single-f` 210, `boy4-single-e` 196, `s4boy-e`
  200 to 205; round 1 sat at 250 to 337); the three lines within 1.5 st and about 2 LU; no 0.5 s window under 20%
  voiced inside the words; every word heard; each line fits its slot (3.0 / 2.7 / 4.4 s).
- **Tags:** no crying tags at all this round (`[tearfully]`, `[crying]`, `[voice breaking]`, `[sad]`, `[emotional]` put
  him at 250 to 337 Hz). Tried the tags that kept him calm and voiced in Scenes 3 and 4 (`[calmly]`, `[reassuringly]`,
  the "quietly ..." form of `s4boy-e`) plus `[gratefully]`. Never `[softly]`, `[low voice]`, `[holding back tears]`
  (they whispered him in Scene 3). The catch came from punctuation ("Thank you... Mummy.") or one `[sniffs]`.

| Request | How | Tag on every line | The catch |
|---|---|---|---|
| v2a | all three lines, one request | `[calmly]` | "Thank you... Mummy." |
| v2b | all three lines, one request | `[quietly touched]` | none (words only) |
| v2c | all three lines, one request | `[gratefully]` | `[sniffs]` before line 3 |
| v2d | one request per line (3) | `[reassuringly]` | none |

## Files
- Takes: `voice/s456/s6v2/takes/s6l1-v2a` to `v2d`, `s6l2-...`, `s6l3-...` (same letter = same request for a to c).
  Unsplit requests: `s6v2/full/`. Request scripts and logs: `s6v2/scripts/<take>.txt|.log`.
- Split with `scripts/split_cry.py` (round 1's method, cut in the pause before "Thank" and "Aapko").
- Measures (round 1 scripts): `scripts/measure.py` -> `s6v2/measures.jsonl`; Whisper turbo AND large-v3 (padded 0.4 s):
  `scripts/words.py` -> `s6v2/words.jsonl`; where the low windows sit and pitch by thirds: `s6v2/scripts/lowwin.py` ->
  `s6v2/lowwin.jsonl`; every line combination: `s6v2/sets.jsonl`.
- **Credits:** 26,596 left before, 26,343 after: **253 used (0.8% of 30,189)**, 6 requests (632 characters sent).

Columns as round 1: pitch = pYIN median (90 to 450 Hz); thirds = median pitch of the first, middle and last third of
the voiced frames; voiced = share of active frames; low win = the lowest voiced share of any 0.5 s window and where it
sits; dyn = loudness p95 - p30 (dB); span = first to last active sound (s); rate = syllables per active second.

## Every take
| Take | Pitch Hz | Thirds Hz | Spread st | Voiced % | Low win (at s) | Dyn dB | Span s (slot) | LUFS | Rate | Words (turbo / large-v3) | By the numbers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s6l1-v2a | 223 | 212 / 253 / 206 | 7.1 | 78 | 0 (1.5) | 9.9 | 1.70 (3.0) | -21.6 | 5.6 | ok / ok | near target; "lagta..." ends breathy (check if the word or only the trail) |
| s6l1-v2b | **194** | 194 / 206 / 180 | 4.5 | 59 | 25 | 9.4 | 1.88 (3.0) | -27.4 | 6.1 | miss "jala", "lagta" / miss both | **word fail: both models miss "jala" and "lagta"** (heard "chala", "ragta"); else the calmest, on target pitch, voiced |
| s6l1-v2c | 240 | 236 / 247 / 233 | 2.3 | 47 | 18 (0.0, 1.5) | 11.5 | 1.90 (3.0) | -23.0 | 5.0 | ok / ok | breathy start and end; flattest line 1 |
| s6l1-v2d | 284 | 220 / 315 / 284 | 7.8 | 69 | 0 (1.5) | 7.9 | 1.67 (3.0) | -20.7 | 5.6 | ok / ok | high (cheerful range); "lagta..." breathy |
| s6l2-v2a | 159 | 212 / 154 / 149 | 6.7 | 65 | 29 | 8.8 | 1.39 (2.7) | -25.8 | 3.5 | ok / ok | "Thank" 212 Hz, then "Mummy" falls low (the asked "..." pause); clean |
| s6l2-v2b | 173 | 200 / 165 / 161 | 5.7 | 62 | **67** | 5.1 | 0.88 (2.7) | -24.7 | 4.5 | ok / ok | "Thank" 200 Hz, on his Scene 3 line 4 shape; clean |
| s6l2-v2c | 231 | 244 / 210 / 207 | 5.9 | 51 | 0 (2.0) | 8.8 | 2.32 (2.7) | -26.9 | 2.8 | ok / ok | the low window is after the words (a breath: the small catch, or trim it) |
| s6l2-v2d | 176 | 270 / 154 / 170 | 11.7 | **84** | **71** | 7.9 | 1.02 (2.7) | -22.7 | 3.9 | ok / ok | most voiced, but "Thank" 270 Hz (bright start) |
| s6l3-v2a | 222 | 224 / 273 / 174 | 10.7 | **81** | **71** | 11.4 | 3.75 (4.4) | -22.6 | 6.7 | ok / ok | voiced throughout, near target; falls to a low end (-6.1 st) |
| s6l3-v2b | **212** | 222 / 258 / 181 | 6.9 | 69 | 41 | 12.3 | 3.65 (4.4) | -25.3 | 7.4 | ok / ok | on target, voiced, narrowest spread; the quickest (7.4 syl/s) |
| s6l3-v2c | 244 | 241 / 308 / 227 | 7.8 | 77 | 0 (0.0, the sniff) | 12.9 | **4.51 (4.4)** | -22.3 | 6.2 | ok / ok | the asked `[sniffs]` lead-in; 0.1 s over its slot with it (trim the sniff to fit); a noise after the words (Whisper heard "jhaal jhaal") |
| s6l3-v2d | 291 | 299 / 342 / 196 | 14.5 | 82 | 62 | 10.9 | 4.07 (4.4) | -22.2 | 6.2 | ok / ok | high (cheerful range), widest spread |

## One tone across the three lines (`sets.jsonl`)
Line 2's whole-take median is pulled down by the long falling "Mummy" (Scene 3 QA found the same), so the second
pitch range compares line 2 by its "Thank you" (first third) against lines 1 and 3.

| Set | Pitch Hz 1/2/3 | Range st (medians) | Range st ("Thank" for line 2) | LUFS 1/2/3 | LU range | Flags |
|---|---|---|---|---|---|---|
| v2a [calmly] | 223 / 159 / 222 | 5.9 | **0.9** | -21.6 / -25.8 / -22.6 | 4.2 | none; about 0.5 st over the target band on lines 1 and 3; "lagta..." breathy at the end |
| v2b [quietly touched] | **194 / 173 / 212** | 3.5 | **1.5** | -27.4 / -24.7 / -25.3 | **2.7** | line 1 words fail ("jala", "lagta"); lines 2 and 3 clean and on target |
| v2c [gratefully] | 240 / 231 / 244 | **0.9** | **0.3** | -23.0 / -26.9 / -22.3 | 4.6 | steadiest, but 2 st over target; line 1 47% voiced; line 3 0.1 s over its slot with the sniff |
| v2d [reassuringly], one per line | 284 / 176 / 291 | 8.7 | 1.3 | -20.7 / -22.7 / -22.2 | **2.0** | lines 1 and 3 high (cheerful range): the "bright" risk, not "moved" |

No mixed set beats these: no cross-request combination is within 1.5 st (by "Thank") and 3 LU with no flagged take
other than the same-request sets above.

## What the numbers say
- **The pitch came down.** v2a and v2b sit at 194 to 223 Hz, the calm Scene 3/4 band, against 250 to 337 Hz in round 1.
  v2c is in between (231 to 244). v2d (one line per request, `[reassuringly]`) went back up to 284 to 291 on lines 1
  and 3: the multi-line requests held him lower here.
- **Closest to the brief by the numbers: v2a** (`[calmly]`, "Thank you... Mummy."): no flagged take, every word heard,
  one tone by "Thank", line 3 voiced throughout. Watch: the trail of "lagta..." is breathy at 1.5 s; the QA's
  word-class check must say whether that is the word or only the trail after it.
- **v2b** has the right pitch and the quietest, steadiest read, and its lines 2 and 3 are clean, but line 1 fails words
  (both models miss "jala" and "lagta"). A mixed set v2a line 1 + v2b lines 2 and 3 is 223 / 200 ("Thank") / 212 Hz
  (0.9 st by "Thank", 3.7 LU raw; the mix levels it), but crosses requests: listen for a voice change.
- **v2c** is the steadiest across lines and has the only real catch (the out-breath after "Mummy" and the `[sniffs]`
  before line 3), but it sits about 2 st over the target band and line 1 is half breath.
- Line 2 takes are all quieter than lines 1 and 3 (as in round 1); the mix levels lines.
- **If the QA rejects all four:** the next try is `[calmly]` again in one request (it is the only tag that held pitch,
  voice and words together), with a fresh seed, or `[quietly touched]` again for a clean line 1.
