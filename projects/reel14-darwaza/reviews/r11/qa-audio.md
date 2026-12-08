# Reel 14 Darwaza r11: independent SOUND QA (whole reel)

Reviewer: independent QA agent (did not build this), 2026-12-08. Brief: `QA-R11-SOUND-BRIEF.md`. Report only, nothing
fixed. Checked: `video/r11/darwaza-r11.mp4` (its AAC audio, 162.5 s), then `sound/r11/` (`reel-r11.wav`, stems,
`reel-r11.json`, `mix_r11.py`), `sound/score/NOTES.md` and `build_score_v8.py`, `script-roman.txt`, then
`video/r11/CHECK.md` and `reviews/qa-r6-audio.md` (read last). Evidence strips and spectrograms:
`reviews/r11/qa-audio-frames/`.

## Verdict: FAIL

**1 critical, 5 major, 5 minor, 3 nits.** The failure is the room sound, not the voices: scene 9 has a true digital
hole and her whole shot there has no room at all; scene 8 opens with 2.5 s of dead room; the scene 9 office bed is
near-dead and looped. The other majors are a cab honk on her first word in scene 3 and two bansuri attacks landing on
key Mummy lines. Loudness, true peak, phone filtering, mono, bell sync and every SFX on picture pass.

## Scripted results

| Check | Result |
|---|---|
| Streams | H.264 1080x1920 30 fps; AAC 48 kHz stereo; 162.500 s, audio = video |
| Loudness (MP4, after AAC) | **-13.9 LUFS**, true peak **-1.7 dBTP**, LRA 8.6 LU: PASS |
| Short-term max (3 s) | -11.0 LUFS at 10.1 s (her scold over the bell): PASS (under -10) |
| silencedetect -45 dB / 1 s | none. But 100 ms windows find a **digital hole at 97.18-97.24** (issue 1) and near-dead air at 105.2-105.6 (-75 dBFS), 112.4-112.8 (-61) |
| Mono fold-down | L/R correlation never below -0.01 (lane bed at 145-147 is decorrelated, no cancellation): PASS |
| Clicks | music stem 0; scene stem hits are the thuds, scene 5's far keyboard (designed) and bell strikes; voice hits are consonants. No splice click found: PASS |
| Limiter | pre-limiter peak +6.1 dBFS; 7.6 dB gain reduction on the hook thud (1.57) and its echo (69.40); 3.4 dB on the honk at 19.20 (issue 4) |
| Whisper small, per line, mono / phone 300-3400 Hz / phone + room noise -30 dBFS | every line present; weak reads listed in the say table |

## Issues

Times are reel seconds (frame = s x 30). Fixes go into new files (`mix_r12.py`, `build_score_v9.py`, scene mixes as
`_r12`), never in place.

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 97.10-99.95 (f 2913-2999) | **critical** | dropout / dead room | **Scene 9, her shot (she answers, "Beta! School ki chhutti ho gayi?").** The scene stem is digital zero (-240 dB) for the whole shot, 97.17-99.85, and there is no music by design, so her line plays in a vacuum. Between his "two minute hain bas" (ends 96.93) and her line (97.37) the full mix falls to **-240 dBFS for 60 ms (97.18-97.24) and under -80 dBFS for about 0.25 s**: a true dropout on the place cut. At 99.85 the office bed snaps back on from zero to -50 in one 10 ms step. Strip: `qa-audio-frames/s9.png` | In `mix_r12.py` lay her evening home bed (the scene 7/8 room, same file and level as scene 8's room, 25 to 35 dB under her speech) under 97.10-99.95. Equal-power crossfade 0.4 s centred on each place cut (office > home at 97.17, home > office at 99.87), so the floor never drops below about -50 dBFS. Re-run a 10 ms scan: no window under -70 dBFS anywhere in the reel |
| 2 | 82.60-85.15 (f 2478-2554) | major | dead room | **Scene 8 opens with no room.** After the S7 > S8 warm dip, the scene stem is digital zero for 2.55 s under her with the school shoes and the shoes-by-the-door shot; only the memory theme plays (the mix is not silent, but the place is gone). The room returns at 85.15 with a 12 dB step. Strip: `qa-audio-frames/s8open.png` | Start scene 8's room bed at 82.40 (end of the warm dip) at the same level it has at 85.3 (about -44 dB stem band), fading in over the dip's last 0.2 s; remove the 85.15 step |
| 3 | 94.6-113.3 | major | dead room, loop | **Scene 9 office bed is near-dead and looped.** It sits at -50 to -60 dB (300 Hz-4 kHz), 35 to 45 dB under his lines (rule 25 to 35), with holes to -75/-99 dB at 103.8-104.0, 105.3-105.4, 108.9-109.1 and 110.0-110.1. With no score in scene 9 (planned) the gaps between lines are -55 to -75 dBFS: on a phone it reads as dead air, not "the line goes dead". The bed also repeats: waveform correlation 0.84 at a 5.96 s lag (100.0 vs 105.96). | Rebuild the office bed from an unlooped recording (soft air, far muffled office, no tonal hum), 28 to 32 dB under his speech, continuous, no holes. Keep the dead-line feeling by thinning it 3 to 4 dB after "Rakhti hoon..." (110.7) and through his hold, never to zero. Check: 0.8 s segment search finds no repeat over 0.5 correlation |
| 4 | 19.08-19.30 (f 572-579) | major | SFX on a word | **The cab honk lands on her first word**, "Beta, ek baar gale toh..." starts 19.03. The honk's harmonic stack sits within 8 dB of her voice and drives 3.4 dB of limiting at 19.20, pulling her word down. Whisper hears "Beta" as "Deta"/"Dekha" with the honk, "Bita" on the voice stem alone. Rule: never a specific on a word. Strips: `qa-audio-frames/honk.png`, `honkspec.png` | Move the honk into the gap after her line: 21.55 (her line ends 21.38, "Pahunch ke phone karta hoon" starts 23.03), on the same 01a shot with the cab at the gate. If it must stay on the cut, play it before the line (end it by 18.98) or drop it 12 dB and low-pass at 2 kHz under the word. Pass: no limiting over 1 dB at 19.0-19.6 |
| 5 | 58.13-62.63 (f 1744-1879) | major | music over a key line | **"Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon."** In the phone band the score is only **5.6 dB under her voice (median)**; a bansuri phrase attacks at 58.80 (+15 dB in 0.1 s) right on "haan haan", peaks -21 dB at 59.0 against her -16, and again at 62.0. The music stem equals `score_v8` minus 2.7 dB with no duck applied under this line (the duck exists only in the score contour, and here it does not dip). Whisper loses "Haan haan" in every pass (partly the soft laugh in the take); the rest reads. | In `build_score_v9.py` pull the contour 6 dB under 58.0-62.8 (ramps 0.3 s, starting 0.2 s before the line), or bridge the rest with the held note and move P's attack to 62.7 after "...hoon". Target: music 15 dB or more under her voice in 300 Hz-4 kHz, median |
| 6 | 153.6-153.9 (f 4608-4617) | major | music over a key line | **"Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi."** (the reel's last line). A bansuri note attacks at 153.80 (-46 > -25 dB in 0.2 s) on "raah dekh" and sits **level with her voice** in the phone band for 100 ms (median under the line 12.4 dB; rule 20 under key lines). It reads as the music stepping on her. | Hold the swell until her "...hogi" ends (154.59): bridge 153.5-154.6 with the held note at the level before it, let the phrase attack at 154.6 into the last picture. Or a 6 dB dip 153.5-154.6 |
| 7 | 38.5-41.5, 156-161 | minor | music level | Music in gaps reaches **-14.7 dB RMS at 39.5** (her 05c face), about speech level (speech RMS -14.4), and -15.9 to -17.9 over the last picture. Median music in gaps is -23.9 (9.5 dB under speech, good). Planned peaks, but "never louder than the emotion": reel eight sat 10 to 13 dB under speech in gaps. | His ear on the phone. If it feels big, cap both peaks at about 6 dB under speech level (-20 RMS) in `build_score_v9.py` |
| 8 | 66.8-67.6 | minor | music exit | The score leaves before the hook echo in 0.8 s (-20 > -66 dB). Planned silence for scene 6, but a 46 dB drop in 0.8 s reads as the music cutting out just before the bell (rule: 2.5 to 3 s ramps). | Start the fade at 65.3 (inside her "next evening" hold) to reach -40 at 67.6 |
| 9 | 0.80-1.11, 68.63-68.94 | minor | footsteps | One slipper footfall (0.80) and the toe catch on the runner (0.91-1.11) in the hook, and the same in the scene 6 echo. The brief and the scene 8/10 mixes say "no footsteps (his rule)"; the hook was approved by him with this sound (2026-12-04). Scene 2's hurry and scene 10 have no steps (pass). | His call. If the rule holds here: drop the 0.80 and 68.63 slap, keep the catch scuff (it is the cause of the fall, not a step) |
| 10 | 0.2, 117.9, 97.37 vs 7.73 | minor | voice age | Mummy reads as one woman (same voice; F0 ranges overlap in every scene). But old Mummy's excited lines sit far above young Mummy: hook "aa rahi hoon" 327 Hz median, "Aa gaya!" 348, "Beta! School ki chhutti" about 400, against 235 Hz for her at 30 ("Ghanti tod doge kya!"). On those lines 68 can sound younger than 30. Her calm 68 lines (198 to 224 Hz) are right. | His ear only. If it bothers him: re-take the three excited 68 lines a little lower and breathier (voice step), not a mix change |
| 11 | 95.23 | minor | voice age | Beta at 45, "Mummy, two minute hain bas", median 267 Hz: higher than Beta at 25 (193 to 262) and at 45 in scene 10 (205 to 211). The script asks "at 45: lower, slower, no bounce". | His ear. Re-take lower and less bright if he hears it |
| 12 | 126.77-145.30 | nit | bell | The faint ring is a 1.24 s chime train that repeats sample-identical (correlation 0.95 to 0.99), which is how a held electric chime behaves; at 32 dB under her line it does not read as a loop. Risk the other way: its band level (-46.5 dBFS) is only about 10 dB over the lane bed, so on a phone speaker it may vanish. | On the phone pass: if he cannot hear the ring under "aap kaun" at all, lift it 3 dB (still under -29 relative) |
| 13 | 86.7, 58.1 | nit | diction | "Mera Beta nahi dikha?" reads "Mina bete na dikha" and "Haan haan" reads "aakh aakh" **even on the voice stem alone**: the takes, not the mix. | Nothing in the mix. Note for the next voice pass |
| 14 | 1.57, 69.40 | nit | limiter | 7.6 dB limiting on both thuds (pre-limiter +6.1 dBFS, rule ceiling + 3). Approved hook sound, carried from r6. | None unless he hears the thud flatten |

## Say-hear table (every line; Whisper small, per-line clips: mono / phone / phone + noise)

| Time | Words (script) | Who, where | Heard | Verdict |
|---|---|---|---|---|
| 0.20 | Aa rahi hoon! | old Mummy, hall | "aa rahi hoon" 3/3 | clear |
| 7.73 | Ghanti tod doge kya! Ungli hatao! | Mummy 30 at the door, over the bell | 3/3 ("ghanti" weak in 2) | clear |
| 17.13 | Mummy, flight chhoot jayegi! | Beta 25 | 3/3 | clear |
| 19.03 | Beta, ek baar gale toh... | Mummy 48 | "Deta/Bita, ek baar gale toh" | **issue 4** (honk on "Beta") |
| 23.03 | Pahunch ke phone karta hoon. | Beta | 3/3 | clear |
| 29.88 | Aaoge toh ghanti aaram se bajana! | Mummy | 3/3 | clear |
| 32.61-36.96 | (laugh) Bilkul nahi! Jab tak daantogi nahi, ungli nahi hataunga! | Beta, cab | 3/3 | clear |
| 42.10 | Mummy! Pahunch gaya! | his phone voice on her shot | 3/3 | clear, reads as phone |
| 44.27 | Aur haan, khaana bhi kha liya! | his phone voice on her shot | 3/3 | clear, reads as phone |
| 50.77 | Beta, is saal toh aaoge na? | her phone voice on his shot | 3/3 | clear, reads as phone |
| 53.77 | Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon. | Beta, desk | 3/3 | clear |
| 58.13 | (laughs) Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon. | Mummy 55, her shot | rest 3/3 on a tight clip; "Haan haan" 0/3 | **issue 5** |
| 68.03 | Aa rahi hoon! (echo) | old Mummy | 3/3 | clear |
| 71.10 | Aa rahi hai! Bhaag, bhaag! | lane boy (scene stem) | 3/3 (noise pass weak) | clear |
| 75.92 | Beta...? | old Mummy, floor | 3/3 | clear |
| 77.46 | Abhi toh daanta bhi nahi... ungli kyun hata li? | old Mummy | 3/3 | clear |
| 86.03-89.87 | Suno! Mera Beta nahi dikha? Tumhare saath hi padhta hai. | old Mummy, gate | "Suno" and "Tumhare saath..." 3/3; "Mera Beta nahi dikha" weak even dry | nit 13 |
| 90.30 | (laughs) Pagal Dadi! | lane boy | "Pagal Dadi" 2/3 | clear |
| 95.23 | Mummy, two minute hain bas. | Beta 45, corridor | 3/3 | clear (minor 11) |
| 97.37 | Beta! School ki chhutti ho gayi? | old Mummy, her room (full range, right) | 3/3 | clear, but no room under it (**issue 1**) |
| 100.33 | Seedha ghar aana... aur ghanti aaram se bajana! | her phone voice on his shot | full line 1/3, rest 3/3; level even, Whisper variance | clear |
| 105.60 | ...Mummy? | Beta | 3/3 | clear |
| 106.83 | Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai. | her phone voice | 3/3 | clear |
| 117.90 | Aa gaya! Mera Beta aa gaya! | old Mummy inside, bell loud | 3/3 | clear (bell within 2 dB on peaks, designed) |
| 124.10 | (laughs) Daantogi nahi? | Beta at the door, bell on | 3/3 | clear |
| 127.23 | Ji... aap kaun? | old Mummy, faint bell | 3/3 | clear, near silence as planned |
| 130.57 | Mummy... pehchaana nahi? Sourabh... tumhara Beta. | Beta | 3/3 ("Sourabh" heard as "Sorab") | clear |
| 135.67 | (laughs) Mera Beta? Woh toh itna sa hai. | old Mummy | 3/3 | clear |
| 140.33 | Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya. | old Mummy | 3/3 | clear |
| 147.37 | (sobs) | Beta at her feet | sobs | as planned, low |
| 150.67 | Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi. | old Mummy | 3/3 | clear (**issue 6**: music attack on "raah dekh") |

Per-line loudness (voice stem, LUFS per line): median -11.9, p10 to p90 spread 4.1 LU. Loudest: hook and echo -9.6,
scold -9.9, "Tumhare saath hi padhta hai" -9.9. Softest by design: lane boys -15, "Daantogi nahi?" -14.1, sobs -20.1.
Levels between characters and scenes: PASS.

Phone voices (octave bands, relative to 1 kHz): all five phone lines lose the 63 Hz octave (-39 to -46 dB), 4 kHz
(-20 to -28) and 8 kHz (-45 to -49); her in-room lines keep 8 kHz at -13 to -18. They sound like phones, and each sits
on the right side of the cut (phone voice only when the picture is on the other person): PASS.

## SFX table

| Cue | Sound at | Picture | Offset |
|---|---|---|---|
| Hook bell | 0.00 | frame 0, her head up | on |
| Hook footfall + toe catch | 0.80, 0.91-1.11 | her foot lands, toe on the runner | on (minor 9) |
| Hook THUD | 1.56 | forehead meets the floor (1.56) | on |
| S2 bell ding | 6.03 | scene 2 frame 0 | on |
| S2 bell dies | 10.53-10.57 | finger lifts off the switch at 10.53 | on (0 to 1 frame) |
| S2 jump catch | 11.73 | cut into her arms | on |
| S3 trolley | 17.04 | trolley enters 17.05 | on |
| S3 honk | 19.08 | 01a cut at 19.0, cab at the gate | on picture, but on her word (issue 4) |
| S3 SLAM | 27.40 | cut to her face 27.35 | +1.5 frames |
| S5 far keyboard | 50.8-57.4 | office at night | far, quiet, fine |
| S6 THUD (echo) | 69.40 | her face on the floor 69.40 | on |
| S10 bell starts | 114.63 | finger presses 114.6-114.7 | on |
| S10 bell loud > faint | 126.77 | cut to her face 126.75 | on (as briefed) |
| S10 bell stops | 145.23-145.30 | hand slides off at 145.27 | on (stops within 1 frame, 10 ms) |
| Score in on the sob | 147.4 rising | first sob 147.37 | on (from -60, slow) |

## Score

- One track (bansuri, raga Bhairav alap), no loops found, no clicks, no splice audible in the stem: splices sit in rests.
- Music is off where planned: hook (0-5.8), scene 6 echo to scene 7 floor (67.6-77.4), scene 9 and scene 10 to the
  sob (95.2-147.4). In these stretches the room has to carry the reel (that is why issues 1 to 3 matter).
- Rises land on their beats: shoes (16), slam (26.3-28), 05c (38.3-41), scene 8 memory theme (82.7), the sob (147.8 >
  151), last picture (155-161). The 1 s dip table vs a 10 s median shows only the planned exits and entries over 6 dB.
- Music vs the bed in 300 Hz-4 kHz: above the bed wherever it should be heard (scene 3 0 to 10 dB, scene 4 and 5 over
  15 dB); under the bell in scene 2 by plan (r6 issue 7 accepted).
- Under speech: full-band medians 13 to 19 dB (builder's numbers hold), but in the phone band some lines are only 9 to
  12 dB under (s4 "Pahunch gaya" 9.3, s3 lines 11.4 to 11.6) and two are not under at all on attacks (issues 5, 6).

## What is genuinely good (keep it)

- Loudness and peaks on target after AAC; no window over -11 LUFS short-term; mono-safe.
- Every hit is on its frame, and both bell stops are exact on the finger and the hand.
- The scene 10 bell design works: loud while he holds it, faint and far from her face on, gone on the hand slide.
- Phone voices are consistent and always on the listener's side of the cut; A8's two lines read 3/3 through the phone.
- Dialogue levels are even across ten scenes and four ages; Mummy is clearly one voice.
- No splice clicks, no pumping in the music (no duck automation moves at all), no looped hum anywhere except the quiet
  scene 9 office bed.
