# Scenes 4 and 6 voice takes: independent audio QA (2026-12-02)

**Verdict: PASS, with one big watch on Scene 6.** A consistent set exists:
- Scene 4: `s4bully-e`, `s4boy-e`. Joined at the reference times: `qa/s4-set.mp3`.
- Scene 6: `s6l1-a`, `s6l2-a`, `s6l3-c`. Joined at the reference times: `qa/s6-set.mp3`.
- Page: `voice/s456-takes.html`.

I cannot listen. Every verdict here is from measurement, so Sourabh's ear is the final check. I did not record these
takes. I judged them on the rubric in `S456-AUDIO-QA-BRIEF.md` with my own scripts (`voice/s456/qa/`), not the
recorder's numbers, using the Scene 3 QA method (`voice/s3/QA-v2.md`).

**The watch (read this first).** Every Scene 6 take sits HIGH: the set is at 303 to 309 Hz, 6 to 8 semitones above his
calm voice (Scene 3 picks 196 / 212 Hz, Scene 4 pick 205 Hz), inside the range his cast note calls cheerful (235 to
360). The reference does the opposite: its boy cries 3 to 5 st LOWER than his calm Scene 4 line (311 Hz calm, 233 to
263 Hz crying, 89 to 94% voiced), and our brief asked for "low". The crying classifier cannot settle it: AST scores
"Crying, sobbing" 0.00 on the reference's real crying lines too, so it cannot hear crying speech at all here. So the
numbers can prove one steady tone, no whisper and every word heard, but NOT that it sounds like crying rather than a
bright, strained voice. If it sounds bright or whiny to him, see "If Scene 6 is rejected" below.

## How I measured (scripts and raw numbers in `qa/`)
- `measure.py` -> `measures.jsonl`: pYIN pitch 75 to 500 Hz (median, p10 to p90 spread, first vs last third), voiced
  share, lowest 0.5 s voiced window, loudness (EBU R128), syllables per active second, stress (frame loudness p95 - p30,
  the Scene 2 rule), end pitch and tail level, MFCC timbre, AST AudioSet cues per 1 s window.
- `heard.py` -> `heard.jsonl`: Whisper large-v3-turbo AND large-v3, padded 0.4 s. A word both models miss is a fail;
  one model missing it is "check by ear". The joined files were also run through both models.
- `breath.py` -> `breath.jsonl` and `wordclass.py` -> `wordclass.txt`: every word's frames split into voiced, WHISPER
  (no energy under 400 Hz: a vowel on breath), CREAK (low, rough voice) and fricative (s, ch, th, ph), with the longest
  whisper run inside each word. As in Scene 3: 0.12 s or more of whisper inside a word = a whispered word.
- `perword.py` -> `perword.txt`: per word pitch, voicing, level and a voicing trace.
- `lift.py` -> `lift.txt`: bully stress and pitch lift against the approved Scene 2 pick `s2/bully-t2.mp3` and the
  rejected polite Scene 2 takes (`bully-1`, `bully-2`).
- `refcal.py` -> `refcal.txt`: the reference stems (`ref/s4.wav`, `ref/s6.wav`) measured the same way.
- `sets.py` -> `sets.txt`: AST on the reference crying, voiced level, every Scene 6 combination of passing takes.
- `timbre.py` -> `timbre.txt`: voice colour against the approved earlier takes of the same character.

**Where I differ from the recorder's numbers.**
- Their stress figure (p95 - p30) for `s4bully-a` and `d` comes mostly from the 1.3 s breathy lead-in before "Chal",
  and for `e` from the faded "ka": it is not a punched word. I still use the rule, but I read the word shape as well.
- Their whole-take view missed that **four of the five Scene 6 line 2 takes whisper "Thank"** (b, c, d, e: 0.13 to
  0.16 s whisper runs, 4 to 29% voiced). That is exactly what failed `boy4-single-a` in Scene 3. Only `s6l2-a` voices it.
- "Ab" is whispered in `s6l1-c` (0.16 s), `d` (0.21 s) and `e` (0.23 s), and "Aapko" in `s6l3-d` (0.19 s); the
  low-window figures in their table hint at this but do not name the word.

## Scene 4

### BULLY "Chal, dekhte hain aaj ka..." (reference 96.82 to 98.9; shot S4-01 96.0 to 104.2)
Reference calibration: the reference bully drops from 204 Hz (Scene 2) to 164 Hz here (-3.8 st), a lazier smug
register. Ours drops the same way: 282 Hz (bully-t2) to 195 to 226 Hz. So a lower voice here follows the reference.

| Take | Verdict | Pitch Hz | Stress dB | Lift st | Voice colour vs t2 | Words | Reason |
|---|---|---|---|---|---|---|---|
| s4bully-e | **PASS (QA set)** | 215 | 21.4 | +9.0 | 29 (closest) | all, both | "Chal" voiced (66%), lazy high start (peak 361 Hz) then a drawn "aaaj" (0.9 s), then "ka..." fades 13 dB on breath (whisper run 0.10 s, under the word limit): the asked trail-off. No lead-in, no question rise (end +0.5 st). |
| s4bully-a | PASS (alternate) | 201 | 20.9 | +5.9 | 32 | all, both | "Chal" is said inside a 1.3 s breathy snicker (0% voiced, 0.32 s whisper run); AST reads that lead-in as a sigh (0.42), not laughter (0.00): may sound bored. "ka" unvoiced. Trim the lead-in to about 0.3 s if used. |
| s4bully-d | PASS (alternate) | 195 | 18.5 | +6.0 | 40 | all, both | same shape as a (the asked [snickers] lead-in, 0.33 s whisper run, AST sigh 0.47); the farthest voice colour from t2. |
| s4bully-b | FAIL | 226 | 14.2 | +5.4 | 32 | all, both | the flattest word levels of all (loudest word only 2.7 dB over the median word, under even the rejected polite Scene 2 takes: 3.7 and 6.1) and a slight lift at the end (+0.6 st): the polite sound |
| s4bully-c | FAIL | 207 | 13.3 | +10.2 | 40 | all, both | whispered "dekhte" (0.26 s whisper run, 44% voiced); stress at the polite level |

For calibration (`lift.txt`): approved `bully-t2` stress 15.5 dB, lift +7.3 st; rejected polite `bully-1` 9.8 dB / +5.5,
`bully-2` 11.3 dB / +8.2. Lift alone does not separate polite from approved; stress does.

**Watch on `s4bully-e`:** apart from the fade on "ka", its words sit at one level (the stress number comes from the
fade). The smug shape is in pitch and length: a lazy high "Chal", a drawn "aaaj". If it sounds polite, try `a` with
its lead-in trimmed.

### BOY "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." (reference 114.04 to 117.14; cut 117.43)
| Take | Verdict | Pitch Hz | vs boy3-single-f | Spread st | Voiced % | Longest whisper in a word | Words | Reason |
|---|---|---|---|---|---|---|---|---|
| s4boy-e | **PASS (QA set)** | 205 | -0.6 st | 10.6 | 81 | 0.06 s ("aaj") | all, both | on his Scene 3 voice (196 / 212 Hz), the narrowest spread, every word voiced (lowest: "kuch" 53%, a "ch"), falls to a plain statement on "banaya hai" (143 Hz): calm, puzzled, not bright. Voice colour 27 from boy3-single-f (yardstick boy3-f vs boy4-e: 27) |
| s4boy-a | FAIL | 267 | +4.0 st | 16.4 | 71 | | all, both | bright (cheerful range), "alag" unvoiced |
| s4boy-b | FAIL | 273 | +4.4 st | 14.3 | 78 | | all, both | bright, and 4.05 s: does not fit before the cut |
| s4boy-c | FAIL | 278 | +4.7 st | 15.1 | 74 | | all, both | bright, "alag" unvoiced |
| s4boy-d | FAIL | 272 | +4.3 st | 14.9 | 80 | | all, both | bright |

Fit: `s4boy-e` speaks for 3.69 s, longer than the reference's 3.1 s. Start it at 113.70 (0.34 s before the reference
start) and it ends at 117.39, before the cut at 117.43. Pace 5.4 syllables per second, natural for him.

## Scene 6: BOY, three lines, one tone

### The set
| Line | Take | Pitch Hz | Spread st | Voiced % | Voiced level dB | LUFS | Longest whisper in a word | Words (turbo / large-v3) | Span s (slot) |
|---|---|---|---|---|---|---|---|---|---|
| 1 "Ab jala hua nahi lagta..." | s6l1-a | 309 | 8.8 | 54 | -25.2 | -23.8 | 0.06 ("jala") | turbo "chala" / ok: check by ear | 1.90 (3.0) |
| 2 "Thank you, Mummy." | s6l2-a | 303 | 10.4 | 57 | -26.2 | -27.0 | 0.02 | turbo "jhaal" / ok: check by ear | 0.98 (2.7) |
| 3 "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho." | s6l3-c | 305 | 9.1 | 77 | -22.8 | -22.5 | 0.07 ("Aapko"); "phir" 0.09 is the "ph" | ok / ok | 4.12 (4.37) |
| **Range** | | **0.3 st** | | | **3.3 dB** | | | | |

- **One tone:** 309 / 303 / 305 Hz, the steadiest combination there is (the best same-request set, `a`, has line 3
  jump up 1.8 st to 336 Hz). Lines 1 and 2 come from one request (`[tearfully]`); line 3 is from request `c`
  (`[voice breaking]`). Voice colour distance inside the set (worst 45) is within the range of lines from the SAME
  request (40 to 60), so it should not sound like a different take.
- **Breaking, not whispered:** no word in the set has a whisper run over 0.07 s (the limit is 0.12). The break is creak:
  "Mummy" in line 2 is 47% creak and 20% voiced, a cracked low end, not breath. "jala" in line 1 is the weakest word
  (30% voiced, 30% breathy, but in short bits).
- **Every word heard:** in the joined file `qa/s6-set.mp3` both Whisper models hear all 19 words, "jala" and "Thank"
  included. Alone, turbo heard line 1's "jala" as "chala" and line 2's "Thank" as "jhaal": check those two words by ear.
- **Loudness:** line 3 is about 3 dB louder in voiced level than lines 1 and 2 (raw takes). The mix levels lines; it is
  not a tone jump in pitch.
- **Lengths:** line 1 1.90 s (reference 1.9), line 2 0.98 s (1.1), line 3 4.12 s (3.96; slot 4.37 to the cut, 0.27 s
  spare when its first word sits on 134.18).

### Every take
| Take | Verdict | Reason |
|---|---|---|
| s6l1-a | **PASS (QA set)** | 309 Hz, "jala" breathy in short bits (longest 0.06 s); turbo heard "chala" alone, both heard "jala" in the joined file |
| s6l1-b | PASS alone | the cleanest line 1 (every word 61% voiced or more, both models clean), but 266 Hz: 2.3 st under the only voiced line 2, so no steady set with it |
| s6l1-c | FAIL | whispered "Ab" (0.16 s, 14% voiced) |
| s6l1-d | FAIL | whispered "Ab" (0.21 s); sobs before and after push it to 3.88 s (slot 3.0) |
| s6l1-e | FAIL | both models hear "chala" for "jala" (changes the meaning); whispered "Ab" (0.23 s) |
| s6l2-a | **PASS (QA set)** | the only line 2 that voices "Thank" (70%); "Mummy" creaks (the break), no whisper; turbo heard "jhaal" alone |
| s6l2-b | FAIL | whispered "Thank" (0.16 s, 27% voiced); turbo garbled the whole line |
| s6l2-c | FAIL | whispered "Thank" (0.14 s, 29% voiced) |
| s6l2-d | FAIL | whispered "Thank" (0.13 s, 15%) and "Mummy" (0.19 s); quietest line 2 |
| s6l2-e | FAIL | whispered "Thank" (0.13 s, 4% voiced) |
| s6l3-c | **PASS (QA set)** | 305 Hz, every word 67% voiced or more, both models clean, fits its slot |
| s6l3-a | PASS (alternate) | same request as lines 1 and 2, fully voiced, but 336 Hz: line 3 jumps 1.8 st above them. Use only if `c` sounds like a different voice |
| s6l3-b | FAIL | "Aapko" whispered at the limit (0.12 s, 44% whisper) |
| s6l3-d | FAIL | whispered "Aapko" (0.19 s); 4.93 s, over its slot |
| s6l3-e | FAIL | whispered "aap" (0.11 s, 44%) and creaky "Aapko"; 5.07 s, over its slot |

### If Scene 6 is rejected (it sounds bright, whiny, or not crying)
Re-record only the three lines, in ONE request, same tag on each line. Aim at the reference's shape: lower than his
calm voice or at it, not above (target about 180 to 230 Hz, against his 196 to 212 Hz calm), voiced like the reference
(about 90%). Try `[sad]` alone and `[quietly] [crying]` (the recorder's next idea), plus `[choked up]`; never
`[softly]`, `[low voice]` or `[holding back tears]` (they whispered him in Scene 3). Check "Thank" first: four of five
takes this round whispered it. Then rerun `qa/measure.py`, `qa/wordclass.py` and `qa/sets.py`.

## What the joined files are
- `qa/s4-set.mp3` (21.6 s, origin 96.0): bully on 96.82, boy on 113.70. The long gap is the reference's lid-lift and
  sulk shots (S4-02, S4-03). Raw levels, no tempo or pitch change.
- `qa/s6-set.mp3` (12.3 s, origin 126.5): lines on 128.42, 131.44 and 134.18, ending 138.30 before the cut at 138.57.
- Built by `qa/join.sh`. Whisper (both models) hears all 16 Scene 4 words and all 19 Scene 6 words.
