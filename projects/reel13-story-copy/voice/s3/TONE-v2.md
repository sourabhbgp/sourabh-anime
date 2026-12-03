# Scene 3 voice tone v2: one steady tone per character (2026-12-02)

Round 1 (`TONE.md`) was wrong by Sourabh's ear: "Mom first time is very happy, second time very sad, and the son is very
sad." Words unchanged. Voices unchanged: MAA = `MUMMY` (Kahani), BOY = `LEADKID` (Adik M). Model `eleven_v4`.

## MAA: one tone for lines 1, 2 and 5
- **The tone:** gentle, warm, a little tired, quiet. The voice of a mother at the end of a long day. Not cheerful,
  not crying. The same voice from "Le beta" to "Thank you, beta".
- **Line 1** "Le beta, tera tiffin.": plain and gentle, as she holds it out. Not a bright, happy hand-over.
- **Line 2** "Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi.": the SAME voice,
  a little more weight and small pauses ("..."), nothing new: no crying, no break, no whisper.
- **Line 5** "Thank you, beta.": same tone, soft, a little slower.
- **Tags:** one tag for all three lines, never changed between lines: `[gently]` or `[tenderly]`, or none.
  Never `[warmly]` alone on line 1 (it gave the bright read), never `[sad]`, `[emotional]`, `[hurt]`, `[softly]`
  or `[low voice]` (round 1: these swung her to "very sad" or whispered on short lines).
- **How:** her three lines recorded in ONE Text to Dialogue request (and the whole scene in one request), so the
  model keeps one voice across them; then split with `scripts/split_take.py`.

## BOY: hiding it, calm and reassuring
- **The tone:** calm, steady, gentle, reassuring. He wants Maa to believe everything is fine. Fully voiced, never
  breathy or whispered. A light warmth on "Achha tha. Sach mein." as if it really was fine. At most the smallest
  catch. Not sad, not bright: in the middle.
- **Line 3** "Koi baat nahi, Mummy. Achha tha. Sach mein.": steady pace, the three phrases even in level.
- **Line 4** "Thank you, Mummy.": same calm voice, simple.
- **Tags:** `[calmly]`, `[gently]`, `[reassuringly]`. Never `[sad]`, `[softly]`, `[low voice]`,
  `[holding back tears]`, `[gulps]`, `[swallows]` (round 1: 7 of 8 line 3 takes went breathy from "Achha tha").

## Measurable targets (checked without ears)
Measured with `tone-v2/measure.py`: pYIN pitch limited to 90 to 450 Hz (round 1's 900 Hz ceiling caught octave
errors on breath), voiced share of the active frames, EBU R128 loudness, pace as syllables per active second.
- **MAA lines 1, 2, 5:** median pitch within 1.5 semitones of each other; loudness within 2 LU; pace (syllables per
  second of speech) similar; line 1 NOT the brightest (not the highest median nor the widest p10-p90 spread).
- **BOY lines 3, 4:** voiced share close to `voice/s1/son.mp3` (his approved Scene 1 take), no 0% voiced
  0.5 s window inside a phrase (the whisper sign), median pitch within about 1.5 semitones of son.mp3 (lower = sad,
  higher = cheerful), steady pace.
- **Whisper** hears every word of every line.

## Takes (recorded 2026-12-02; no pick, the independent audio QA checks next)
I cannot listen: every judgement below is by the numbers.
- **Files:** every line take is in `voice/s3/v2/`, named `<line>-<source>.mp3` (line = maa1, maa2, boy3, boy4, maa5;
  source = `scene-a`/`scene-b` (all five lines in one Text to Dialogue request), `maa-a` to `maa-f` (Maa's lines 1, 2
  and 5 in one request), `single-a` to `single-g` (one boy line per request)). The unsplit multi-line takes are in
  `voice/s3/v2/full/`. The request scripts (exact tags and text) and logs are in `tone-v2/scripts/`.
- **Counts:** MAA 8 takes per line (2 scene + 6 trio). BOY line 3: 9 takes, line 4: 7 takes.
- **Splitting:** `scripts/split_take.py` cannot align these takes (romanized script vs Whisper's Devanagari: match 0.00
  on every line), so `tone-v2/split_v2.py` cuts at each line's first word (Whisper), in the middle of the pause
  before it, reusing split_take's Whisper and silence helpers. No tempo change (raw ElevenLabs speed).
- **Measures:** `tone-v2/measure.py` -> `measures.jsonl`; Whisper words `spans.jsonl`, `wordcheck.jsonl`,
  `heard.txt` (Devanagari, open as a file). Whisper on 1 to 2 s clips varies between runs (boy4-single-b gave three
  readings); the QA should treat short-clip word misses as "check by ear", not proof.
- **Credits:** 27,918 left before, 27,151 after: 767 used (2.5% of 30,189), 20 requests.

### MAA sets (one request each, lines 1 / 2 / 5)

| Set | Tags, punctuation | Stab | Pitch Hz 1/2/5 | Pitch range st | LUFS 1/2/5 | LU range | Rate syl/s 1/2/5 | Spread st 1/2/5 | Lowest voiced window 1/2/5 | Words | Meets targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| scene-a | [gently] / boy [calmly]; line 2 with '...' and 'na?' | 0.0 | 182/219/179 | 3.5 | -29.9/-26.8/-29.3 | 3.1 | 5.1/5.8/4.2 | 4.3/6.8/4.5 | 71/31/53 | see last col | no: pitch range 3.5 st; loudness 3.1 LU; line 2 jal heard as chal |
| scene-b | [calmly] both; line 2 commas, 'na.' | 0.0 | 192/199/153 | 4.6 | -25.6/-27.2/-27.4 | 1.8 | 5.3/5.6/4.6 | 7.2/7.8/7.4 | 68/46/58 | ok | no: pitch range 4.6 st |
| maa-a | no tag; '...' and 'na?' | 0.0 | 196/217/186 | 2.7 | -28.3/-28.1/-28.4 | 0.3 | 5.2/5.6/4.8 | 10.9/7.8/10.1 | 59/0/56 | ok | no: pitch range 2.7 st; line 1 brightest (widest spread); line 2 breathy window |
| maa-b | [gently]; '...' and 'na?' | 0.5 | 181/215/173 | 3.8 | -30.4/-28.1/-28.2 | 2.3 | 5.3/5.7/4.7 | 4.7/7.0/3.3 | 71/47/59 | see last col | no: pitch range 3.8 st; loudness 2.3 LU; line 1 garbled (Whisper: Libida thira difim); line 5 beta heard as Bitta |
| maa-c | [calmly]; commas, 'na.' | 0.0 | 185/195/199 | 1.3 | -28.6/-28.5/-28.8 | 0.3 | 4.5/5.8/4.1 | 7.9/8.1/3.0 | 54/62/0 | see last col | no: line 5 breathy window; line 1 beta heard as beka |
| maa-d | [gently]; commas, 'na.' | 0.5 | 181/200/197 | 1.7 | -30.4/-28.5/-31.0 | 2.5 | 5.5/5.8/4.5 | 3.7/8.4/3.3 | 53/52/0 | see last col | no: pitch range 1.7 st; loudness 2.5 LU; line 5 breathy window; line 1 garbled (Libita theratifin); line 2 dikhta heard as bikhta; line 5 thank, beta unclear (jhank you viba) |
| maa-e | no tag; commas, 'na.' | 0.0 | 197/215/162 | 4.9 | -29.6/-28.4/-28.5 | 1.2 | 5.3/5.7/4.7 | 11.0/10.0/6.8 | 76/62/62 | ok | no: pitch range 4.9 st; line 1 brightest (widest spread) |
| maa-f | no tag; commas, 'na.' | 0.5 | 199/208/181 | 2.4 | -28.1/-28.7/-29.3 | 1.2 | 5.1/5.4/4.4 | 11.6/10.2/8.4 | 73/56/47 | ok | no: pitch range 2.4 st; line 1 brightest (widest spread) |

### BOY takes (target: pitch within 1.5 st of son.mp3 = 177 to 210 Hz, fully voiced, no whispered 0.5 s window)

Reference `voice/s1/son.mp3`: pitch 193 Hz, voiced 41% of active frames, lowest window 0% (it has a breathy stretch itself), -23.9 LUFS.

| Take | Tags, punctuation | Stab | Pitch Hz | vs son st | Voiced % | Lowest window % | Voiced per word | LUFS | Span s | Words | Meets targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| boy3-scene-a | [calmly] in scene-a | 0.0 | 218 | +2.1 | 60 | 9 | 38% 88% 100% 100% 41% 40% 0% 0% | -24.0 | 3.32 | ok | no: pitch high (cheerful side); whispered/breathy stretch |
| boy3-scene-b | [calmly] in scene-b | 0.0 | 203 | +0.9 | 49 | 0 | 62% 46% 92% 100% 52% 0% 0% 0% | -23.4 | 3.36 | ok | no: whispered/breathy stretch |
| boy3-single-a | [calmly] | 0.0 | 178 | -1.4 | 74 | 39 | 62% 88% 92% 100% 60% 10% 60% 82% | -23.7 | 3.34 | ok | YES |
| boy3-single-b | [reassuringly], 'Mummy...' | 0.5 | 216 | +1.9 | 48 | 0 | 60% 67% 92% 86% 0% 0% 0% 0% | -22.8 | 3.68 | ok | no: pitch high (cheerful side); whispered/breathy stretch |
| boy3-single-c | [calmly] | 0.5 | 166 | -2.6 | 60 | 0 | 53% 82% 95% 100% 0% 0% 21% 75% | -24.8 | 3.28 | ok | no: pitch low (sad side); whispered/breathy stretch |
| boy3-single-d | [gently], 'Achha tha, sach mein.' | 0.0 | 166 | -2.6 | 44 | 0 | 43% 96% 85% 100% 0% 0% 0% 0% | -24.8 | 3.44 | ok | no: pitch low (sad side); whispered/breathy stretch |
| boy3-single-e | [confidently] | 0.0 | 208 | +1.3 | 33 | 0 | 60% 9% 95% 56% 0% 0% 0% 0% | -21.2 | 2.98 | ok | no: whispered/breathy stretch |
| boy3-single-f | [calmly], 'Koi baat nahi Mummy, achha tha, sach mein.' | 0.0 | 210 | +1.5 | 67 | 15 | 50% 83% 95% 100% 68% 0% 25% 54% | -24.4 | 3.2 | ok | no: whispered/breathy stretch |
| boy3-single-g | [reassuringly], '!' | 0.0 | 235 | +3.4 | 46 | 0 | 35% 61% 92% 55% 0% 0% 0% 0% | -21.9 | 3.24 | ok | no: pitch high (cheerful side); whispered/breathy stretch |
| boy4-scene-a | [calmly] in scene-a | 0.0 | 159 | -3.4 | 86 | 90 | 66% 100% 100% | -23.5 | 1.1 | ok | no: pitch low (sad side) |
| boy4-scene-b | [calmly] in scene-b | 0.0 | 175 | -1.7 | 85 | 86 | 62% 57% 100% | -24.0 | 0.72 | ok | no: pitch low (sad side) |
| boy4-single-a | [gently] | 0.0 | 161 | -3.1 | 74 | 60 | 30% 100% 100% | -22.2 | 1.12 | ok | no: pitch low (sad side) |
| boy4-single-b | no tag | 0.5 | 204 | +1.0 | 85 | 79 | 60% 100% 100% | -21.8 | 0.92 | see last col | no: unstable: three Whisper runs gave three readings |
| boy4-single-c | [calmly] | 0.0 | 169 | -2.3 | 80 | 44 | 59% 100% | -22.3 | 1.0 | ok | no: pitch low (sad side) |
| boy4-single-d | no tag | 0.0 | 225 | +2.7 | 90 | 92 | 82% 86% 100% | -21.6 | 0.88 | ok | no: pitch high (cheerful side) |
| boy4-single-e | [reassuringly] | 0.0 | 196 | +0.3 | 73 | 56 | 47% 100% 100% | -23.2 | 1.14 | ok | YES |

### MAA cross-set combinations that meet every target (measured, not a pick)

- maa1-scene-a.mp3 + maa2-maa-c.mp3 + maa5-maa-a.mp3: 182/195/186 Hz (1.2 st), -29.9/-28.5/-28.4 LUFS
- maa1-scene-a.mp3 + maa2-maa-c.mp3 + maa5-maa-f.mp3: 182/195/181 Hz (1.3 st), -29.9/-28.5/-29.3 LUFS
- maa1-scene-a.mp3 + maa2-maa-c.mp3 + maa5-scene-a.mp3: 182/195/179 Hz (1.5 st), -29.9/-28.5/-29.3 LUFS

(These 3 are the only combinations that pass. Takes with a garbled Whisper reading or a breathy window were left out.)

## What the numbers say
- **Maa's line 2 is the jump risk.** With "..." before "Meri aankhein" and "na?", every take lifts on "Meri aankhein"
  (about 250 Hz against her 180 to 200) and line 2 sits 2.7 to 3.8 st above lines 1 and 5. Commas and "na." bring
  line 2 down to 195 to 208 Hz. Only `maa-c` ([calmly], commas) keeps all three lines within 1.3 st and 0.3 LU; its
  "Thank you, beta" goes breathy on "Thank you" (lowest window 0%), and Whisper heard "beka" for "beta" in its line 1.
- **No Maa set passes every target in one request.** Three cross-set mixes do (listed above), all with line 2 from
  `maa-c`. Mixing requests can change her timbre between lines: the QA should listen for that.
- **Line 1 is no longer the bright one** in the tagged sets (181 to 192 Hz, narrow spread). The untagged sets
  (`maa-a`, `maa-e`, `maa-f`) give line 1 the widest pitch spread (11 st), the brightest-read risk.
- **The boy still drifts to a whisper on "Achha tha. Sach mein."** in 8 of 9 line 3 takes, whatever the tag (including
  [calmly], [confidently], [reassuringly], "!"). `boy3-single-a` ([calmly], stability 0.0) is the only one voiced
  throughout ("tha" 10% voiced is its weak word); `boy3-single-f` is close (one word at 0%). Stability 0.5 made it lower
  (166 Hz, sad side), not more voiced.
- **Line 4 tends low** (159 to 175 Hz on [calmly]/[gently]). `boy4-single-e` ([reassuringly], 196 Hz, voiced) is the one
  on target; `boy4-single-b` is on pitch but Whisper's word reading was unstable.
- `voice/s1/son.mp3` itself is only 41% voiced with a 0% window (his approved take was "sad, low voice"), so
  "voiced like son.mp3" would allow a whisper; the stricter target used here is "no 0.5 s window under 20% voiced".
