# Darwaza r13: new ElevenLabs takes (SOUND-R13-BRIEF.md section 2)

Voices only. Cast `voice/casts/base.json` (MUMMY Kahani, BETA Chinku), `eleven_v4`, stability 0.0, `language_code hi`,
recorder `voice/scripts/take.py`, split and Whisper `voice/scripts/split.py`. Scripts: `voice/scenes/r13-*.txt`
(words unchanged). Takes: `voice/takes/r13-*`, beats: `voice/beats/r13-*/`. Three takes each, picked by measure
(Whisper, pitch, length): `sound/r13/takes-cmp.json`, `cmp_takes.py`, `phr_f0.py`.
Old-Mummy lines (68) get the approved chain first (`voice/scripts/age_voice.py`, OLD-MUMMY-RECIPE.md, defaults:
-1.5 st, x0.93, tremor, breath) on top of the recipe's `[old voice]` cue; then `voices_r13.py` does one Rubber Band R3
pass (formants kept) for the extra pitch step and the length fit, and level-matches to the old line.

## Mummy: one woman aging (QA r11 row 10)

Median pitch (Hz) of her lines, r12 > r13:

| Age | Line | r12 | r13 |
|---|---|---|---|
| 30 | Ghanti tod doge kya! (scold) | 238 | 238 |
| 48 | Beta, ek baar gale toh / Aaoge toh... | 246 / 253 | same |
| 55 | Haan haan, tum kaam karo | 202 | **193** (new take) |
| 68 | aa rahi hoon (hook, approved) | 326 | 326 (not touched: his approved hook, panting) |
| 68 | Suno! Mera Beta nahi dikha? Tumhare saath... | 253 (Suno 329) | **246** (Suno about 285) |
| 68 | Beta! School ki chhutti ho gayi? | 301 | **235** |
| 68 | Aa gaya! Mera Beta aa gaya! | 347 | **280** |
| 68 | calm lines (aap kaun, ghanti mat, ghar jaiye...) | 164 to 225 | same |

So the excited 68 lines now sit 0 to 3 semitones over her energetic 30 (they were 4 to 6 over), and every calm 68
line sits under her 30 and 48. The hook stays the one high old line; it is his approved take and she is panting there.

## The takes

| Line (r12 s) | Why | Pick (of 3) | Old speech | New speech | Length | Pitch |
|---|---|---|---|---|---|---|
| Mummy 55 "(laughs softly) Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon." (57.60) | diction (QA #13): Whisper read "aakh aakh"; the laugh now comes BEFORE "Haan, haan" | `r13-s05-b` (inner pauses tightened 0.32 > 0.22 and 0.52 > 0.40 s, x1.027) | 57.60-62.13 | 57.57-62.30 | 4.53 > 4.73 s (+4 %) | 202 > 193 |
| Mummy 68 "Suno! Mera Beta... nahi dikha? Tumhare saath hi padhta hai." (85.40) | diction of "Mera Beta nahi dikha" (QA #13, read "Mina bete na dikha"), the call lower | `r13-s08-a`, aged + 1 st; three parts on the old onsets (85.40, 86.10, 87.78); the "..." pause inside part 2 cut to 0.08 s and part 2 x1.06 | 85.40-89.36 | 85.40-89.27 | 3.96 > 3.87 s (-2 %) | 253 > 246 |
| Beta 45 "Mummy, two minute hain bas." (94.68) | his age (QA #11): 242 Hz, higher than at 25; script: lower, a little weary, casual, fast | round 2 `r13-s09b2-b` (`[tired]` cue), x1.06. Round 1's `[tired] [low voice]` gave 112-120 Hz and a growl: rejected | 94.68-96.47 | **94.49-96.58** | **1.79 > 2.09 s (+17 %)** | 242 > 173 |
| Mummy 68 "Beta! School ki chhutti ho gayi?" (96.82, her shot only) | an old woman's happy voice (QA #10: 301 Hz) | `r13-s09m-b` first sentence, aged + 1.5 st, x1.012. Her phone half "Seedha ghar aana..." stays r12 (219 Hz, phone) | 96.82-99.33 | 96.82-99.35 | 2.51 > 2.53 s (+1 %) | 301 > 235 |
| Mummy 68 "Aa gaya! Mera Beta aa gaya!" (117.36) | the highest Mummy line (QA #10: 347 Hz) | `r13-s10-a`, aged + 1.5 st, inner pause 0.25 > 0.15 s, x1.045 | 117.36-119.75 | 117.31-119.94 | 2.39 > 2.63 s (+10 %) | 347 > 280 |

## For the builder (lengths)

All but one are within 10 %. Lip flap follows the new speech times above (`sound/r13/voices-r13.json`, `new_takes`):
- **Beta 45 "two minute hain bas" is 2.09 s (was 1.79), starting 0.19 s EARLIER (94.49) and ending 0.11 s later
  (96.58)**, still on his walking shot S9-01 and before the cut to her (96.64). Redo his flap on 94.49-96.58.
- "Aa gaya!" ends at 119.94 (was 119.75): she finishes the line as the door shot begins (119.9).
- "Haan haan" ends at 62.30 (was 62.13), still on her shot (the phone-in-lap shot starts about 62.6).
- Scene 8: "Suno!" 85.40-86.00, "Mera Beta nahi dikha?" 86.10-87.66 (off screen, on the boys), "Tumhare saath..." 87.78-89.27.
