# Scene 3 voice takes v2: independent audio QA (2026-12-02)

**Verdict: PASS.** A consistent set exists: `maa1-maa-c`, `maa2-maa-c`, `boy3-single-f`, `boy4-single-e`, `maa5-maa-a`
(all in `voice/s3/v2/`). Joined at the reference times: `voice/s3/qa-v2/qa-set.mp3`. Page: `voice/s3-takes.html`.

I cannot listen. Every verdict here is from measurement, so Sourabh's ear is still the final check. I did not record these
takes and judged them only on the rubric in `S3-AUDIO-QA-BRIEF.md`, with my own scripts (`voice/s3/qa-v2/`), not the
recorder's numbers.

## How I measured (scripts and raw numbers in `qa-v2/`)
- `measure.py` -> `measures.jsonl`: pYIN pitch 75 to 500 Hz (median, p10 to p90 spread in semitones, first third vs
  last third), voiced share of active frames, loudness (EBU R128), syllables per active second, spectral centroid,
  MFCC timbre, AST AudioSet scores (MIT/ast-finetuned-audioset, already on the Mac) per 1 s window.
- `heard.py` -> `heard.jsonl`, `heard.txt`: Whisper large-v3-turbo AND large-v3 on every take, padded 0.4 s each side.
  A word counts as heard when either model hears it; a word both models miss is a fail; one model missing it is
  "check by ear".
- `breath.py` -> `breath.jsonl`: splits every unvoiced stretch into WHISPER (no energy under 400 Hz, flat spectrum: a
  vowel on breath), CREAK (strong energy under 400 Hz: low, rough voice pYIN cannot track) or consonant (s, ch, th).
  Natural "h" breath is under 0.08 s; 0.12 s or more inside a word is a whispered word.
- `perword.py` -> `perword.txt`: voiced share and pitch per word (Whisper word times).
- `sets.py`: every combination of Maa's passing takes, pitch range, loudness range, line 1 brightness checks, and a
  request-to-request timbre distance (same words, different requests).

**Where I differ from the recorder's numbers.** Their "lowest voiced window 0%" (whisper sign) also fires on creak. On
`boy3-single-a` and `boy3-single-f` the "breathy" stretch on "tha" has 58 to 92% of its energy under 400 Hz, like a
voiced vowel, while real whisper and "s" sounds have under 2%. So those stretches are creak (a low, tired ending), not
whisper. The AST classifier found no crying, laughter or whisper in any v2 take (all at or near 0.00); its "Sigh" score
is noisy here (the approved `voice/s1/son.mp3` scores 0.83), so I report it but do not judge on it.

## Maa: the QA set is one steady tone

| Line | Take | Pitch Hz | Spread st | Loudness LUFS | Pace syl/s | Voiced % | Longest whisper / creak s | Words (both models) |
|---|---|---|---|---|---|---|---|---|
| 1 "Le beta, tera tiffin." | maa1-maa-c | 186 | 7.9 | -28.6 | 4.2 | 63 | 0.02 / 0.06 | v3 all; turbo heard "beta" as "beka": check by ear |
| 2 "Maaf karna beta..." | maa2-maa-c | 196 | 8.1 | -28.5 | 5.8 | 81 | 0.08 / 0.05 | all, both |
| 5 "Thank you, beta." | maa5-maa-a | 187 | 10.4 | -28.4 | 4.4 | 72 | 0.02 / 0.03 | all, both |
| **Range** | | **0.9 st** | | **0.2 LU** | | | | |
| Round 1 (rejected) | maa1-t1 / maa2-t2 / maa5-t2 | 193 / 234 / 233 (3.3 st) | | -26.9 / -27.9 / -30.5 (3.6 LU) | 4.9 / 4.8 / 2.0 | 83 / 75 / 32 | | |

- **Line 1 is not the bright one:** lowest median pitch of the three, narrower spread than line 5, not louder, timbre
  not the brightest (centroid 1207 Hz, between line 2's 1156 and line 5's 1334). Its "Le" starts at 218 Hz; the bright takes (`maa-a`, `maa-e`, `maa-f`)
  start "Le" at 245 to 265 Hz, the same lift as round 1's "very happy" line 1 (239 Hz, and the loudest).
- **Line 2 does not cry:** 196 Hz (round 1's "very sad" line 2 sat at 234 Hz, with "Meri" and "ab" at 286 to 293);
  here "Meri" is 225 Hz. 81% voiced, no whisper or creak run over 0.08 s, AST crying 0.00, sigh 0.18 (round 1: 0.88).
- Lines 1 and 2 come from the same request (`maa-c`, `[calmly]`), so they share one voice. Line 5 is from `maa-a`
  (untagged); of the passing line 5 takes it is the nearest in timbre to the `maa-c` lines (distance 25 / 22, within the
  same-request range of 21 to 45).
- **Watch:** line 5 has the widest pitch spread of the set (its "Thank" starts at 255 Hz). If it sounds lighter than
  lines 1 and 2, swap in `maa5-scene-a` (181 Hz, flattest, a little slower and softer: 3.9 syl/s, -29.3 LUFS).
- **Line 2 pauses are short** (0.34, 0.35, 0.21 s between its four phrases) and the take is 5.5 s against the
  reference's 9.4 s. No re-record: in the edit, cut in the middle of its three pauses and set the phrases on the
  reference starts 63.2, 64.6, 68.6, 70.5 s. That gives the weight and pauses of the reference. `qa-set.mp3` does this.

## Boy: calm and voiced, against his approved Scene 1 take

| | Take | Pitch Hz | vs son.mp3 | Spread st | Voiced % | Longest whisper / creak s | Loudness | Words |
|---|---|---|---|---|---|---|---|---|
| Line 3 | boy3-single-f | 212 | +1.7 st | 11.4 | 67 | 0.08 / 0.07 | -24.4 | all, both |
| Line 4 | boy4-single-e | 196 | +0.4 st | 10.3 | 71 | 0.10 (breath after the word) / 0 | -23.2 | all, both |
| Scene 1 | son.mp3 | 192 | | 19.1 | 42 | 0.11 / 0.10 | -23.9 | |

- **boy3-single-f** is the most voiced line 3 of all 17 boy3 takes (round 1 + v2), and the only one where every word,
  "Sach mein" included, keeps voice ("mein" voiced at 130 to 160 Hz). Its weak spot is the end of "tha": about
  0.1 s of creak, not whisper. Pitch is 1.7 st above son.mp3 by my tracker (the recorder's tracker: +1.5), the light
  warmth the direction asked for, with a narrower spread than son.mp3 (11.4 vs 19.1 st), so calmer, not bright.
- **boy4-single-e** "Thank you, Mummy": "Thank" 286 Hz, "you" 249, "Mummy" 165, which matches line 3 ("achha" 247,
  "Mummy" 162). It has a quiet in-breath before "Thank" (0.02 to 0.26 s, -25 dB) and a quiet out-breath after "Mummy"
  (from 1.26 s, -21 dB): both outside the words. If the out-breath reads as a sigh, cut the take at 1.26 s.
- Loudness: the boy sits about 4 to 5 LU above Maa in the raw takes; the mix levels them. Not a tone issue.

## Verdict per take

### Line 1 MAA "Le beta, tera tiffin."
| Take | Verdict | Reason |
|---|---|---|
| maa1-maa-c | **PASS (QA set)** | 186 Hz, even; turbo heard "beka" for "beta", large-v3 heard "beta": check by ear |
| maa1-scene-a | PASS | 184 Hz, flattest (5.0 st), clean words. Alternate if "beta" in maa-c sounds wrong (other request than line 2) |
| maa1-maa-d | PASS | 181 Hz; turbo heard "Le beta" as one word, large-v3 clean: check by ear |
| maa1-scene-b | PASS alone | 191 Hz, but the loudest line 1 (-25.6 LUFS): no passing set with it (3 LU over every line 2) |
| maa1-maa-a | FAIL | bright: "Le" lifted to 245 Hz, spread 10.8 st, steep fall (round 1's happy shape); both models heard "beeta" |
| maa1-maa-e | FAIL | bright: "Le" 265 Hz, spread 11.0 st; "beeta" |
| maa1-maa-f | FAIL | bright: "Le" 258 Hz, spread 11.5 st; "beeta" |
| maa1-maa-b | FAIL | words: turbo garbled the whole line ("Libida thira difim"), large-v3 heard "tiffim" |

### Line 2 MAA "Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi."
| Take | Verdict | Reason |
|---|---|---|
| maa2-maa-c | **PASS (QA set)** | 196 Hz, "Meri" 225, 81% voiced, no crying cue, clean words |
| maa2-scene-b | PASS | 199 Hz, "Meri" 211 (no lift), clean words; one 0.16 s creak on "tha na" |
| maa2-maa-d | PASS | 200 Hz; turbo heard "bikhta" for "dikhta" (large-v3 clean): check by ear; creaky "gaya tha" |
| maa2-scene-a | FAIL | words: both models heard "jal" as "chal" (changes the meaning); 218 Hz with "Meri" at 286 (the round 1 lift) |
| maa2-maa-a | FAIL | 217 Hz, "Meri" 272: 2.5 st above every passing line 1, the round 1 jump |
| maa2-maa-b | FAIL | 216 Hz, "Meri" 294; turbo heard "chal" |
| maa2-maa-e | FAIL | 215 Hz: 2 to 2.5 st above every passing line 1, no consistent set possible |
| maa2-maa-f | FAIL | 208 Hz: no passing line 1 within both 1.5 st and 2 LU; turbo heard "chal" and "bita" |

### Line 3 BOY "Koi baat nahi, Mummy. Achha tha. Sach mein."
| Take | Verdict | Reason |
|---|---|---|
| boy3-single-f | **PASS (QA set)** | every word voiced, "mein" voiced; 0.1 s creak at the end of "tha" |
| boy3-single-a | PASS | 192 Hz (son.mp3's level); but "tha" and "mein" end in creak (0.15 s on "mein"): may read a bit tired |
| boy3-scene-a | FAIL | bright: "tha" 305 Hz and "sach" 322 Hz (+3 to 4 st over single-f), creak on "mein" |
| boy3-scene-b | FAIL | breathy: whisper runs on "achha tha" and "sach mein", "sach" 8% voiced |
| boy3-single-b | FAIL | bright (267 Hz) and "sach mein" unvoiced |
| boy3-single-c | FAIL | low (165 Hz, sad side) and "achha tha" unvoiced for 0.59 s |
| boy3-single-d | FAIL | low (166 Hz) and "achha tha... sach mein" unvoiced |
| boy3-single-e | FAIL | whispered "Koi" (0.13 s) and "sach mein" unvoiced for 0.54 s |
| boy3-single-g | FAIL | bright: 286 Hz, the "!" read |

### Line 4 BOY "Thank you, Mummy."
| Take | Verdict | Reason |
|---|---|---|
| boy4-single-e | **PASS (QA set)** | matches line 3's pitch; words 1.0 s (closest to the reference 1.4 s); quiet breaths before and after |
| boy4-scene-a | PASS | fully voiced, "Thank you" 244/237 Hz, the closest pitch to line 3; quick (0.8 s of words) |
| boy4-scene-b | PASS | fully voiced; turbo heard "tak-yu", large-v3 clean: check by ear; quick (0.8 s) |
| boy4-single-c | PASS | voiced; an out-breath after "Mummy" (from 1.07 s): cut there |
| boy4-single-b | PASS | voiced, but brighter ("Thank" 303 Hz, +2 st over line 3) and loudest; turbo garbled it, large-v3 clean |
| boy4-single-a | FAIL | whispered "Thank" (0.13 s, 21% voiced) |
| boy4-single-d | FAIL | bright: "Thank" 327, "you" 291, "Mummy" 184 Hz (about +4 st over line 3) |

The whole-take median the recorder used for line 4 (160 to 175 Hz = "sad side") is pulled down by the long "Mummy";
word by word, `scene-a`, `scene-b` and `single-c` say "Thank you" at his line 3 level.

### Line 5 MAA "Thank you, beta."
| Take | Verdict | Reason |
|---|---|---|
| maa5-maa-a | **PASS (QA set)** | 187 Hz, "beta" 78% voiced, no creak, clean words |
| maa5-scene-a | PASS | 181 Hz, flattest, a little slower and softer; 0.15 s creak after "beta"; turbo heard "thaik", large-v3 clean |
| maa5-maa-f | PASS | 181 Hz; 0.13 s creak on "beta" |
| maa5-maa-e | PASS | clean words; but the farthest timbre from the line 1/2 takes and "beta" 33% voiced (creak): listen for a voice change |
| maa5-scene-b | FAIL | 153 Hz ("beta" 136): 3 st under every line 1, drops to a sad low |
| maa5-maa-c | FAIL | creaky "you, beta" (0.6 s of creak, 24% voiced): tired, not soft |
| maa5-maa-d | FAIL | words: both models heard "beta" as "Biba" ("jhank you"); creaky |
| maa5-maa-b | FAIL | words: both models heard "beta" as "Bitta" |

## Lengths against the reference (`S3-PLAN.md`)
Speech spans: line 1 1.73 s (reference 1.75), line 2 5.45 s (reference 9.4 with long pauses: open them in the edit,
see above), line 3 3.06 s (3.8), line 4 1.0 s of words (1.4), line 5 0.9 s (1.45). Every take fits its shot. Pace is
natural for each voice (Maa 4.2 to 5.8, boy 5.2 syllables per second of speech). Line 2 is the quickest-spoken
of the set (5.8); the opened pauses in the edit give it its weight.

## What the joined file is
`qa-v2/qa-set.mp3` (29.3 s, `qa-v2/join.sh`): each line's first word on its reference start (61.3, 63.2, 78.3, 84.5,
88.4 s, minus 60.8), line 2's four phrases on 63.2 / 64.6 / 68.6 / 70.5. Raw levels, no tempo or pitch change. Whisper
hears all 34 words in it.
