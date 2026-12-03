# Scene 6 voice v2: independent audio QA (2026-12-02)

**Verdict: PASS.** QA set: `s6l1-v2a`, `s6l2-v2a`, `s6l3-v2a` (one request, `[calmly]` on every line, "Thank you...
Mummy." for the catch). Joined at the reference times: `qa/s6v2-set.mp3`. Page: `voice/s456-takes.html` (Scene 4
approved set first, then this set, then the other passing takes, round 1 at the bottom as "before (too sad)").

I cannot listen. Every verdict here is from measurement, so Sourabh's ear is the final check. I did not record these
takes. I judged them against `S6-VOICE-V2-BRIEF.md` (moved, not crying: quiet, warm, grateful, small catch at most,
about 195 to 215 Hz, fully voiced, no sob, no whisper, one steady tone) with the round-1 scripts (`qa/measure.py`,
`breath.py`, `heard.py`, `wordclass.py`, `perword.py`), not the recorder's numbers. Extra checks I wrote:
`qa/s6v2/detail.py` (10 ms frame classes over the flagged spots, voiced level, "Thank" pitch, voice colour) and
`qa/s6v2/aapko.py` (line 3 start). All outputs are in `qa/s6v2/`.

## The set
| Line | Take | Pitch Hz | Start of voice Hz | Voiced % | Longest whisper inside a word | Voiced level dB | LUFS | Words (turbo / large-v3) | Span s (slot / reference) | Rate syl/s |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 "Ab jala hua nahi lagta..." | s6l1-v2a | 222 | 225 | 76 | 0.10 ("lagta", the trail) | 31.6 | -21.6 | ok / ok | 1.75 (3.0 / 1.9) | 5.4 |
| 2 "Thank you, Mummy." | s6l2-v2a | 158 (whole), "Thank" 210 | 210 | 62 | 0.09 ("Th" onset) | 27.9 | -25.8 | ok / ok | 1.42 (2.7 / 1.1) | 3.3 |
| 3 "Aapko dikhta ... karti ho." | s6l3-v2a | 223 | 254 ("Aapko") | 78 | 0.06 | 29.9 | -22.6 | ok / ok | 3.75 (4.4 / 3.96) | 5.5 |
| **Range** | | **1.0 st** (by "Thank" for line 2) | | | | **3.7 dB** | 4.2 LU | | | |

- **Less sad, as asked:** 222 / 210 / 223 Hz, about 5 semitones under round 1 (303 to 309 Hz) and inside the calm
  band of his approved takes (`boy3-single-f` 210, `s4boy-e` 205). 0.5 st over the 215 top of the brief's band on lines
  1 and 3, well under his "cheerful" range (235 and up). AST hears speech, crying 0.00, no sob anywhere.
- **Same voice:** one request. Voice colour inside the set 24 to 31 (yardstick: his two approved Scene 3 takes are 27
  apart), and each line is 19 to 25 from his approved calm Scene 3 take `boy3-single-f`: the closest of all four sets.
- **Every word heard:** alone, both Whisper models hear every word of all three lines. In the joined file both hear all
  19 words.
- **No whisper inside a word.** The two spots the numbers flag are breaths between or after words, not words said on
  breath (10 ms frames in `qa/s6v2/detail.txt`):
  - Line 1, "lagta...": "lag" voiced (165 to 220 Hz), then "-ta" in creak (low rough voice, 0.14 s, 10 to 17 dB under
    the peak), then a 0.12 s out-breath 25 to 35 dB down. The vowel is voiced (creak is voice); the breath is the "..."
    trail. Both models hear "lagta".
  - Line 2: "Thank" voiced (241 to 206 Hz) after a 0.09 s "Th" breath; "you" voiced, falling to 150 Hz; then a soft
    0.12 s out-breath and 0.22 s of silence (the asked catch); then "Mummy" fully voiced, low and warm (147 to 169 Hz).
- **The catch is small:** one breath and a short pause inside line 2, one breathy trail on line 1. No sniff, no sob.
- **Lengths:** all three fit their slots with room. Placed on 128.42, 131.44, 134.18, speech ends 137.93 (cut 138.57).

### Watch (for his ear)
1. **"lagta..." ends rough and breathy.** By the numbers it is the trail, not a whispered word, but it is the most
   breath in the set. If it sounds sad or tired, it is the line to redo.
2. **The pause in "Thank you... Mummy."** (0.34 s from the end of "you" to "Mummy"). It is the catch the brief allowed;
   if it sounds like a stop, use alternate `s6l2-v2d` (no pause).
3. **"Mummy" is low** (about 150 Hz, 6 st under the line medians): a falling, voiced end, the same shape as his approved
   `s4boy-e` ("banaya hai" 143 Hz). Not a tone jump between lines.
4. **"Aapko" lifts:** "Aap" 220 Hz, "-ko" rises smoothly to about 330 Hz for 0.15 s, then "dikhta" is back at 208 Hz.
   A real lift (no octave error), like line 1's "Ab" (258 to 285 Hz). One syllable; should read as warm emphasis.
5. **Line 2 is about 3 dB quieter** (voiced level 27.9 vs 31.6 and 29.9 dB; 4.2 LU raw). Gain only: raise line 2 about
   3 dB in the mix. Pitch and voice colour do not jump.

## Every take
| Take | Verdict | Reason |
|---|---|---|
| s6l1-v2a | **PASS (QA set)** | 222 Hz, every word voiced ("lagta" 44%: creak then the trail), both models clean |
| s6l1-v2b | FAIL | both models hear "chala" for "jala" (changes the meaning) and "rakhta/ragta" for "lagta"; "Ab" whispered (0.15 s, 35% voiced) |
| s6l1-v2c | FAIL | "Ab" whispered (0.27 s, 35% voiced); "jala" 21 to 34% voiced; 239 Hz |
| s6l1-v2d | FAIL | bright: 283 Hz, "hua" and "nahi" peak 335 Hz (his cheerful range); "lagta" 20% voiced |
| s6l2-v2a | **PASS (QA set)** | "Thank" voiced at 210 Hz, a breath and short pause after "you", "Mummy" fully voiced low |
| s6l2-v2d | PASS (alternate) | the most voiced line 2 (77%), no pause, but "Thank" starts bright (270 to 290 Hz) and AST hears a sigh (0.72); different request |
| s6l2-v2b | FAIL | whispered "Thank" (22% voiced, 55% whisper, 0.12 s run): round 1's failure again |
| s6l2-v2c | FAIL | squeaky high "Thank" (pYIN peaks near 460 to 500 Hz: the strained voice the brief rules out); 16.5 st spread; a 2.36 s span with a breath after |
| s6l3-v2a | **PASS (QA set)** | 223 Hz, 78% voiced, every word voiced except the "ph" of "phir" (46%, no whisper run), both models clean |
| s6l3-v2b | PASS (alternate) | 217 Hz, on target, but "Aapko" weak (29% voiced, 30% creak) and "phir" breathy (36% voiced, 0.11 s run, near the limit); different request |
| s6l3-v2c | FAIL | 244 Hz (2 st over the band); 4.56 s span with the `[sniffs]`, over its slot (4.37) |
| s6l3-v2d | FAIL | bright: 288 Hz, peaks 355 to 389 Hz; 14.8 st spread |

**Sets.** Only `v2a` has three passing lines from one request. Cross-request options are worse: `v2a` line 1 + `v2d`
line 2 starts "Thank" about 3 st above line 1 (269 vs 225 Hz) and crosses requests; any set with `v2b` line 3 adds its weak "Aapko". So the
pick is the single-request `v2a`, no mixing.

## Where I differ from the recorder (`TONE-s6v2.md`)
- They flagged "lagta..." as "check if the word or only the trail". Frame classes settle it: the vowel is creak (voice),
  the 0.12 s breath comes after it, 25 dB down.
- Line 1 `v2b` also whispers "Ab" (0.15 s), not only the Whisper misses they found.
- Line 2 `v2b`, which their table calls clean, whispers "Thank" (22% voiced). Line 2 `v2c` squeaks on "Thank".
- Their line 3 `v2b` reads clean; its "Aapko" is only 29% voiced (rough), so I keep it as an alternate only.

## If Sourabh rejects it
Re-record the three lines in ONE request again with `[calmly]` (the only tag that held pitch, voice and words together
in both rounds), a fresh seed, and drop the "..." in "Thank you... Mummy." if the pause was the problem, or the "..."
after "lagta" if the breathy end was. Do not use `[gratefully]` or `[reassuringly]` (bright or breathy here) or any
crying tag. Then rerun `qa/measure.py`, `qa/breath.py`, `qa/heard.py`, `qa/wordclass.py` and `qa/s6v2/detail.py`.

## Files
- Joined set: `qa/s6v2-set.mp3` (12.3 s, origin 126.5, -23.0 LUFS raw), built by `qa/s6v2/join.sh`.
- Numbers: `qa/s6v2/measures.jsonl` (with `s4boy-e` for reference), `breath.jsonl`, `heard.jsonl`, `heard-set.jsonl`,
  `wordclass.txt`, `perword.txt`, `detail.txt`, `aapko.txt`.
- Page: `voice/s456-takes.html`, built by `qa/s6v2/make_page.py`.
