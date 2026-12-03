# Scene 6 voice v3: Scene 1's tone (2026-12-02)

Sourabh on v2 (`[calmly]`, `QA-s6v2.md`): "still it looks too normal now. Can you use the same tone we used in Scene 1?"
Target: the boy's approved Scene 1 take `voice/s1/son.mp3` (= `voice/son-sad/c.mp3`, take c, "sad, low voice, holding
back tears"). Words unchanged. I cannot listen: every judgement below is from the numbers; his ear decides.

## How take c was made (`voice/son-sad/c.txt`, `son-sad/cast.json`)
- Voice Adik M (LEADKID), model `eleven_v4`, Text to Dialogue, stability 0.0 (same as `brand/voice/cast.json` now).
- Mood `plain` (no leading mood tag), inline tags only:
  line 1 `[sad] [low voice] Mummy ne banaya hai.` / line 2 `[holding back tears] Sach mein achha hai.`, one request.
- Its fingerprint (measured here): pitch 204 Hz on the modal voice (192 on line 1, 221 on line 2), narrow
  (p25 to p75 3.5 st), **20% of the voiced frames in creak** (low rough voice under 130 Hz, all in line 1),
  **only 41% voiced** (a breathy, held-back voice), 5.0 syllables/s, -23.9 LUFS. Both Whisper models hear every word.

## What was recorded (same tags, same settings)
| Request | Lines | Tags |
|---|---|---|
| v3a | all three, one request | L1 `[sad] [low voice]`, L2 `[holding back tears]`, L3 `[sad] [low voice]` (take c's pattern) |
| v3b-1/2/3 | one line each | `[sad] [low voice]` (take c line 1) |
| v3c-1/2/3 | one line each | `[holding back tears]` (take c line 2) |
| v3d-1/2/3 | one line each | `[sad] [low voice] [holding back tears]` |
| v3e-1, v3f-1, v3g-1 | line 1 only (retakes: "jala" heard as "chala") | e `[sad] [low voice]` "jalaa"; f d's tags "jalaa"; g `[sad] [low voice]` "Ab... jala" |
| v3h-1, v3i-1 | line 1 only | the line in Devanagari script: h `[sad] [low voice]`, i d's tags |

Takes: `s6v3/takes/s6l<line>-v3<x>.mp3` (v3a split with `scripts/split_cry.py`). Unsplit: `s6v3/full/`. Scripts and
logs: `s6v3/scripts/`. **Credits: 26,343 left before, 25,911 after: 432 used (1.4% of 30,189), 15 requests.**

## Measured against son.mp3 (`s6v3/scripts/measure_v3.py` -> `s6v3/measures.jsonl`)
Pitch = pYIN median of the modal voice (130 Hz and up), d = semitones from son.mp3 (204); thirds = line pitch by
thirds; IQR = p25 to p75 (st); creak = voiced frames under 130 Hz; voiced = voiced share of active frames; timbre =
MFCC 1-12 distance to son.mp3 (yardstick: son.mp3's own two halves are 48.8 apart, so differences under ~50 are
mostly the words); score = |d|/1.5 + |dIQR|/1.5 + |dcreak|/15 + |dvoiced|/15 + |drate|/1.5 + |dLUFS|/3 +
timbre/48.8 (lower = closer to son.mp3). Words = Whisper turbo / large-v3 (`s6v3/words.jsonl`). turbo hallucinates
on the 1 s line 2 clips ("jhaal jhaal"); large-v3 hears all of line 2 on every take.

| Take | Pitch Hz | d st | Thirds Hz | IQR st | Creak % | Voiced % | Rate syl/s | LUFS | Span s (slot) | Timbre | Score | Words turbo / v3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **son.mp3** | **204** | 0 | 207 / 192 / 222 | 3.5 | 20 | 41 | 5.0 | -23.9 | 3.02 | 0 | 0 | ok / ok |
| s6l1-v3a | (creak) | | | | 100 | 10 | 5.3 | -26.6 | 2.03 (3.0) | 37.4 | out | chala / chala; all creak |
| s6l1-v3b | 180 | -2.2 | 179 / 179 / 181 | 0.2 | 27 | 26 | 5.4 | -26.3 | 2.09 | 40.8 | 7.04 | chala / chala |
| s6l1-v3c | 281 | +5.5 | 330 / 274 / 271 | 1.5 | 0 | 66 | 5.5 | -24.3 | 1.89 | 41.3 | 9.31 | ok / ok; high |
| s6l1-v3d | 218 | +1.1 | 228 / 210 / 215 | 1.3 | 0 | 56 | 5.3 | -24.5 | 1.95 | 20.3 | 5.35 | chala / chala |
| s6l1-v3e | (creak) | | | | 100 | 9 | 5.3 | -27.6 | 1.94 | 51.9 | out | chara / chara; all creak |
| s6l1-v3f | 217 | +1.1 | 264 / 207 / 214 | 1.9 | 0 | 48 | 5.6 | -23.0 | 1.77 | 22.7 | 4.77 | chala / chala |
| s6l1-v3g | 189 | -1.3 | 199 / 176 / 196 | 1.8 | 14 | 30 | 4.9 | -26.3 | 2.37 | 26.3 | **4.54** | chala / chala |
| **s6l1-v3h** | 181 | -2.1 | 177 / 161 / 187 | 2.1 | 0 | 23 | 5.0 | -25.4 | 1.95 | 38.8 | 6.16 | chala / **jala** |
| s6l1-v3i | 220 | +1.3 | 233 / 212 / 218 | 1.8 | 0 | 32 | 4.6 | -26.2 | 2.24 | 17.3 | 5.32 | chala / chala |
| s6l2-v3a | 265 | +4.5 | 304 / 243 / 278 | 3.9 | 0 | 48 | 3.6 | -25.2 | 1.09 (2.7) | 45.3 | 7.36 | (hallucinated) / ok; high |
| **s6l2-v3b** | 171 | -3.1 | **190** / 161 / 172 | 2.1 | 0 | **40** | 3.3 | -24.4 | 1.19 | 50.7 | 6.74 | (hallucinated) / ok |
| s6l2-v3c | 284 | +5.7 | 291 / 286 / 274 | 1.4 | 0 | 52 | 3.3 | -26.8 | 1.22 | 43.1 | 10.25 | ok / ok; high |
| s6l2-v3d | 233 | +2.3 | 249 / 227 / 223 | 1.5 | 0 | 38 | 3.7 | -24.9 | 1.65 | 57.9 | 6.79 | (hallucinated) / ok |
| **s6l3-v3a** | 205 | **+0.1** | 172 / 219 / 215 | 3.9 | 0 | **35** | 5.6 | -24.2 | 3.96 (4.4) | 34.9 | **3.28** | ok / ok |
| s6l3-v3b | 219 | +1.2 | 213 / 200 / 227 | 2.6 | 0 | 40 | 5.0 | -26.9 | 4.49 (over 0.1) | 35.8 | 4.53 | ok / ok |
| s6l3-v3c | 287 | +5.9 | 259 / 330 / 265 | 5.3 | 0 | 52 | 5.4 | -23.4 | 4.40 | 41.1 | 8.48 | ok / ok; high |
| s6l3-v3d | 260 | +4.2 | 244 / 300 / 253 | 4.7 | 0 | 49 | 5.0 | -23.7 | 5.02 (over 0.6) | 28.3 | 6.11 | ok / ok |
| v2a l1 / l2 / l3 ("too normal") | 223 / 159 / 222 | +1.5 / -4.3 / +1.5 | | 4.1 / 5.1 / 7.6 | 0 | **78 / 65 / 81** | | | | 36 / 22 / 25 | 7.1 / 9.0 / 9.1 | |
| v1 a / a / c ("too sad") | 301 / 297 / 307 | **+6.5 to +7.1** | | | 0 | 45 / 45 / 79 | | | | 36 / 49 / 42 | 7.9 / 10.1 / 12.0 | |

## What the numbers say
- **Why v2 sounded "normal":** it was on son's pitch but 65 to 81% voiced: a full, clear voice. Take c is 41% voiced:
  half the voice is breath. **Why v1 sounded "too sad":** it was 41% voiced like take c, but 6.5 to 7 semitones
  higher (a strained, crying pitch). v3 with take c's tags lands on both: son's pitch AND son's breathiness.
- `[holding back tears]` alone (v3c) jumps him up to 281 to 287 Hz (round 1's crying pitch). Take c had it only on
  its second line, after a `[sad] [low voice]` line. `[sad] [low voice]` alone can fall fully into creak (v3a l1, v3e).
- **"jala" is the one problem.** In the low, breathy read the "j" comes out unvoiced: both Whisper models hear
  "chala" on 7 of 9 line 1 takes, and on every take near son's pitch except v3h (Devanagari script), which large-v3
  hears as "jala" alone and in the joined set (turbo still hears "chala"). Control: both models hear son.mp3 cleanly.
  This is the first thing to check by ear.

## Pick (closest set, `s6v3/scripts/sets.py` -> `s6v3/sets.jsonl`)
**s6l1-v3h + s6l2-v3b + s6l3-v3a**: 181 / 190 ("Thank") / 205 Hz against son.mp3's 192 / 221 (2.2 st across the
lines, son's own two lines are 2.5 st apart), 23 / 40 / 35% voiced (son 41), -25.4 / -24.4 / -24.2 LUFS (1.2 LU).
Every line fits its slot. Joined at the reference starts: `qa/s6v3-set.mp3` (`s6v3/scripts/join.py`); large-v3
hears all 19 words in it ("jala" included).
- **Watch 1:** "jala" in line 1 (above). If he hears "chala", the alternate line 1 is v3g (189 Hz, the closest to son
  on the numbers, 14% creak like take c, but "chala" on both models) or a re-record with the word stressed.
- **Watch 2:** the three lines are three requests. Line 2 "Thank you, Mummy" is far from the others in voice colour
  (61 to 67 vs the 48.8 yardstick; English words in 1 s raise it), so listen for a voice change at "Thank you".
- **Watch 3:** line 1 v3h is the breathiest (23% voiced): if it sounds whispered, use v3g.
- Alternate sets on the page: v3g + v3b + v3a (`s6v3/set-alt-g.mp3`, 189 / 190 / 205 Hz, 1.4 st, "chala"), and
  v3d + v3b + v3a (`s6v3/set-alt-d.mp3`, 218 / 190 / 205, 0.3 LU, "chala").
