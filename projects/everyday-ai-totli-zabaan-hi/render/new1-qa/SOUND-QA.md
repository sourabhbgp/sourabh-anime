# Sound QA: film-NEW1.mp4 (149.67 s)

Independent sound QA, 2026-11-09. Measured on `build/new1/film-NEW1.wav` (the master) and on the audio decoded from
`render/film-NEW1.mp4` (lag 0 samples against the master). Music and voice were measured separately from the scene stems
(`stems-S1-L5`, `stems-S4-L2` x 5.1 dB, which is the scene's 3.6 dB makeup plus the assembler's 1.5 dB, `s1-tail.npz`, and the S4 continuation
recovered as film minus `s5-clean.wav`; S6 `stems-B`; S7-8 `stems-n-v4-N-v4-2`). Not heard in real time: everything below is
measured or seen on frames. Scripts and data: `render/new1-qa/sound/` (a1 to a8, json, strips).

## 1. Verdict: PASS (1 major, 9 minor, 0 critical)

No clicks, no dropouts, no digital silence, no doubled or restarted music, every line intelligible, every new effect on its
frame. The one major is a taste and intent miss: "In This Moment" in Scene 1 is so low from 12.8 to 22.5 s that it sits under
the fan bed and will not be heard on a phone. The music enters for the viewer at about 23 s, not at her hurt hold.

## 2. Issues

| # | Film time | Severity | What | Exact fix |
|---|---|---|---|---|
| 1 | 12.82 to 22.5 | major | "In This Moment" is 0 to 10 dB UNDER the room bed for 10 s (music -48 to -55 dBFS RMS, fan/room -44 to -46; 300 Hz to 4 kHz band the same, -2 to -10 dB). It will very likely not be heard enter at her hurt hold (not heard here: based on the stem levels and the 300 Hz to 4 kHz band ratio; a phone-sim pass should confirm). It becomes audible only at about 22.5 to 23.5 s, which is 1.2 to 2 s after the latch (21.26) and after he is gone (22.0). The intended shape "soft at the hurt hold, dipped under Kuch chahiye toh, rising as he leaves" is there on paper (dip under b4 is about 5 dB) but all of it is below hearing until 23 s. | In `audio-s1-light/cues-L5.json` music env: lift 12.82 to 21.26 by about +8 dB (music about -40 to -42 dBFS RMS in the hold, 2 to 4 dB over the room, still about 25 dB under her speech level); keep a 5 to 6 dB dip under b4 (15.22 to 17.71, ends about 30 dB under his voice); start the rise at the latch 21.26 (not about 22.5), full by the first lone pat 23.3. Rebuild S1 (L6), delete `build/new1/cache/s1-tail.npz` (it is fitted on the S1 mix), rerun `assemble_new1.py`. Ear check on a phone. |
| 2 | 66.8 to 68.2 | minor | S4 to S5 join: Wounded continues at the same track position and gain (effective gain flat at -2.9 dB through 66.6 to 67.2: no restart, no step, no ride lift). The "+5 dB" the assembler flagged is the track's own next phrase: in 0.4 s windows the music goes -25.9 (66.6) to -22.2 (67.6), +3.7 dB, while the raised-cosine fade is still near 0 dB. 3 s short-term is flat (-23.6, -24.0, -24.6). Peak stays below the S4 end wide (-21.0 at 65.4). It reads as a soft swell over the black and the hallway rise, on the latch (67.07), door (67.14) and step 1 (67.56). In the 500 Hz to 4 kHz band those still sit 7 to 13 dB over the music, so they read on a phone. FINAL5 had the music about 12 dB lower here. | In `assemble_new1.py`, fade the continuation with an equal-power cosine over 1.5 s starting at the join (`cont *= eq_out(tc / 1.5)`, S5_FADE 1.5) instead of a raised cosine over 3.0 s: -1.8 dB at 67.4, -3.5 dB at the phrase peak 67.6, -6 dB at 67.8, so the swell lands at or under the pre-join level and steps 1 and 2 are clear. Or cap the ride at unity (`rg4 = np.minimum(rg4, 1.0)`). Ear check. |
| 3 | 66.74 | minor | The far key (S5 cue h1, FINAL5 86.242) starts 58 ms before the S5 piece begins (66.8) and the rest is under the 0.3 s fade-in: the key is lost (S5 piece -45 dBFS in 66.80 to 66.92; FINAL5's total in that window was -31, mostly its Wounded tail, so the key's own loss is not a single number: its onset falls before the 66.8 cut and the rest is under the 0.3 s fade-in). Latch and door swing remain. | Start the S5 sound 0.1 s earlier (from FINAL5 86.20, overlapping the S4 room fade) or move the key to 66.85 film. Optional: latch and door already tell the door. |
| 4 | 27.6 to 28.8 | minor | S1 to S4 join: In This Moment continues with no restart and no doubling (S4 music is digital zero until 50.5). It rises +3 to +4 dB in 0.4 s windows (-29 at 27.0, -26.1 at 28.8) over the fade to black: the track's own chord (raw track +9 dB there; applied gain is falling, -5.1 to -7.8 dB). 3 s short-term +0.5 dB only. Peak -26 vs top view -29. A soft swell on black, it can read as the phrase landing on the time cut. | Optional: start the raised-cosine fade at 27.6 instead of 28.0 (`keep` in `s1_tail()`), giving about -2 dB at 28.8. Ear check first; keep if it sounds like a cadence. |
| 5 | 34.30 (f 1029) | minor | S4 "tick" (fingertips knock the glass) lands 4 to 5 frames before the glass visibly starts to tip (f 1033/1034). Her hand rests on the glass, unchanged, from the cut at f 1014. Clank is exact (f 1038, glass lands). | Move the tick to 34.43 to 34.47 film (S4 t 6.03 to 6.07, cue `tick` in `build_cues_S4L2.py`). |
| 6 | 50.55 (f 1516) | minor | S4 "tablet from the steel bowl" tick plays while the picture dissolves into the tablet already at her lips; no bowl or pick-up is seen (outgoing shot is her POV of her feet and the door). A steel tick with no visible cause. | Drop the steel tick from `tablet`; keep the sleeve `lift`. |
| 7 | 21.44 to 21.86 | minor | S1 door creak "as he pulls it wider": the door does not move in the picture (f 637 to 650 hold his hand on the handle, then he dissolves out). Latch on the handle hand is fine. | Optional: lower the creak 4 to 6 dB, or shorten it to the first 0.2 s so it reads as the door easing, not swinging. |
| 8 | 55.2 to 63.3 | minor | Under "Be...ta" the voice is 12.1 to 18.9 dB over the music by LUFS (median voiced frame 13.7 dB on the word), under the house 15 to 18 dB (20 on key lines). Some note attacks under "..ta" (62.2 to 62.4) reach 7.5 dB under the voice. The swell itself starts correctly after the last voiced run (63.24): -30 until 63.2, then -28 to -22.8 by 64.4. | Optional: -3 dB on the S4 music 55.2 to 63.3 (S4 t 26.8 to 34.9) with the swell knot unchanged. |
| 9 | 138.4 to 147.3 | minor | Narrator over music: sentence 1 +13.1 dB, sentence 2 +14.1 dB (passes the brief's 12 dB). Soft word endings dip to 7 to 10 dB over the music at 139.6, 140.3, 142.3, 143.8, 144.9, 147.1 (music steady at -29 to -31). Approved before; noted for margin. | Optional: -2 dB on the music under the narrator (scene78n v4 music bus 38.9 to 47.81). |
| 10 | whole film | minor | Speech level across scenes: S1 and S4 lines -13.5 to -15.8 LUFS (Mummy's stutter -18.2 by design), S6 to S8 lines and narrator -12.2 to -13.6: about 1.5 LU hotter after 78 s (skill: within 1 LU). Short-term max -9.9 LUFS at 136.5 to 137.3 (Scene 8, approved FINAL5 part), right at the -10 guide. | Optional: -1 dB on the S5+ piece, or leave (the S6 tape lines are the loudest by design). |

## 3. Music, beat by beat

0.4 s window levels unless marked; music measured alone.

| Beat | Film | Music (LUFS) | Mix | Verdict |
|---|---|---|---|---|
| Argument, no music | 0 to 12.8 | digital zero (peak -240 dBFS) | -16.7 | yes |
| Hurt hold, In This Moment enters | 12.82 to 15.2 | -48.9 (in from 13.3) | -42.5 | in, but under the room bed: issue 1 |
| Under "Kuch chahiye toh..." | 15.22 to 17.71 | -50.6 (voice 36 dB over) | -14.8 | dipped about 5 dB, inaudible |
| After b4 | 17.71 to 21.26 | -43.5 | -39.8 | still at room level |
| Latch to gone | 21.26 to 23.3 | -39.7 | -36.4 | rise starts about 22.5 |
| Lone pats, top view | 23.3 to 27.6 | -28.9 / -29.2 | -28.5 | the music is now the scene, 9 dB over the room |
| Join to S4, time pass | 27.6 to 31.6 | -26.6, local swell to -26.1 at 28.8, gone by 31.6 | -26.6 / -28.9 | continuous, issue 4 |
| S4 glass, bell, call, silence | 31.6 to 50.5 | digital zero | -22.8 | yes (room tone only after the call: -45 LUFS, not dead) |
| Wounded enters at the swallow | 50.5 to 52.9 | -35.5 (audible from 50.8) | -28.9 | yes, very low |
| Cry | 52.9 to 55.2 | -29.5 | -26.2 | yes |
| "Be...ta" | 55.2 to 63.4 | -29.3 (voice 12 to 19 over) | -15.1 | yes, issue 8 |
| Swell after the word | 63.4 to 66.8 | -21.2 / -20.9 | -20.8 | soft swell, no drums, peak -21.0 at 65.4 |
| Over black into the hallway | 66.8 to 69.9 | -24.8, phrase swell -22.2 at 67.6, gone by 69.9 | -24.0 / -21.2 | continuous, issue 2 |
| Scene 5 after 69.9 | | no music, for two independent reasons: FINAL3 zeroed the F2 music from the top of Scene 5, and FINAL5's own Wounded tail at 66.8 to 69.6 is subtracted (residual under -57 dB) | | yes, no doubled music |

## 4. Lines (voice over music, intelligibility)

Whisper large-v3 and v3-turbo on the decoded MP4 (romanized; full output `sound/a5-whisper-roman.txt`).

| Line | Film | Mix LUFS | Over music | Whisper (v3) | Verdict |
|---|---|---|---|---|---|
| Beta: Khana kyun nahi... Dawai bhi khaani hai! | 0.18 to 2.46 | -15.8 | no music | khana kyon nahin kha rahi ho aap? dawai bhi khaani hai! | clear |
| Mummy: Be.. be.. bai.. bai.. | 5.96 to 8.96 | -18.2 | no music | bai bai | clear as intended (stutter) |
| Beta: Ab kya chahiye aapko? ... Kuch samajh nahi aa raha! | 8.81 to 12.77 | -13.5 | no music | ab kya chahiye aapko? kya bebe kya bol rahi ho? kuch samajh nahin aa raha | clear |
| Beta: Kuch chahiye toh ye button dabao... | 15.22 to 17.71 | -14.8 | 36.0 | kuch chahiye to ye button dabao, nurse didi aa jaayengi | clear |
| Mummy (S4 call): Be.. be.. | 47.06 to 48.92 | -13.6 | no music | be... be... | clear |
| Mummy: Be...ta (cry) | 55.2 to 63.4 | -13.7 / -17.2 / -15.2 | 18.9 / 12.4 / 12.1 | beta | clear |
| Tape: toddler babble | 81.0 to 82.96 | -12.8 | no music | no words, as designed (Whisper repeats one syllable) | ok |
| Tape: Nani, Arre bye bye? Kahan chale? | 83.76 to 86.93 | -12.2 | no music | are bai bai kahan chale | clear |
| Tape: Bye nahi Amma. Baitho bol raha hai. | 87.3 to 91.1 | -12.7 | no music | bai nahin amma, baitho bol raha hai | clear |
| Tape: Lo, baith gayi. / Kahin nahi ja rahi. | 92.3 to 96.18 | -13.6 / -12.9 | - / 17.1 | lo, baith gayi / kahin nahin ja rahi | clear |
| Mummy: Bai.. bai.. | 123.3 to 124.84 | -13.1 | 16.0 | bai, bai | clear |
| Beta: Baitha hoon, Mummy. Kahin nahi ja raha. | 128.88 to 131.51 | -12.9 | 17.3 | baitha hoon mummy kahin nahin ja raha | clear |
| Narrator (two sentences) | 138.39 to 147.29 | -12.9 / -12.7 | 13.1 / 14.1 | jab hum bol nahin paate the, maa tab bhi samajh leti thi. apnon ko share kijiye, comment kijiye aur aisi kahaniyon ke liye follow kijiye | clear, issue 9 |

No clipping: sample peak -1.42 dBFS max (S4), true peak -1.27 dBTP (4x, MP4). The S4 cry passes the scene limiter (2.4 dB max) and the
S4 bus limiter (1.2 dB max, 0.35 s over 1 dB, at 57.9): no audible flattening expected.

## 5. Effects on picture

Onsets from each effect's own stem (S1 per layer, S4 foley and voice stems) or matched into the film (S5). Frames looked at in
`sound/strips/` (onset frame boxed red).

| Effect | Sound onset | Picture event | Offset (frames) |
|---|---|---|---|
| S1 pat 1 to 4 | 5.714 / 6.314 / 6.984 / 7.714 | hand down on the sheet f 171 / 189 / 209 / 231 | 0 / 0 / 0 / 0 |
| S1 button | 16.050 (f 481.5) | finger reaches the button f 481, pressed f 482 | 0 |
| S1 latch | 21.258 (f 637.7) | his hand on the handle (held) | ok, no event to miss |
| S1 door creak | 21.438, peak 21.756 | door does not move; he dissolves out f 649 to 652 | issue 7 |
| S1 lone pats 1 to 3 | 23.296 / 25.404 / 26.500 | fist down f 698/699, 762, 795 | 0 / 0 / 0 |
| S4 tick | 34.300 (f 1029) | glass starts to tip f 1033/1034 | -4 to -5, issue 5 |
| S4 glass clank | 34.600 (f 1038.0) | glass lands on the tray f 1038 | 0 |
| S4 bell press 1 | 39.600 (f 1188) | wide shot, hand on the button (press too small to see) | ok |
| S4 bell press 2 / release 2 | 41.000 (f 1230.0) / 41.450 (f 1243.5) | thumb down f 1230 (blur 1228 to 1229) / thumb lifts f 1243 to 1244 | 0 / 0 |
| S4 cord tap | 42.52 (f 1275.6) | cut to the button swinging on the rail f 1275 | 0 to +1 |
| S4 tablet tick | 50.550 (f 1516.5) | tablet already at her lips, mid dissolve | no cause, issue 6 |
| S4 dry swallow / throat click | 51.674 (peak 51.84) / 52.364 | head tips back f 1546 to 1547, throat held / held swallow face | +4 to the pose (swallow follows the tilt), fine / ok |
| S5 latch, door swing | 67.068 / 67.142 | door opens by dissolve f 2016 to 2019 | as FINAL5 (unchanged), ok |
| S5 steps 1 to 6 | 67.56, 68.202, 68.842, 69.482, 70.122, 70.762 | step 2 foot lands f 2046 (0); others as WALK4 (designed on these times) | 0 |
| S5 thud, phone, torch, plastic, step 10 | 71.742, 71.772, 72.175, 73.925 / 74.675, 76.675 | unchanged from FINAL5: both streams shifted exactly 19.5 s (sounds found at the predicted film times, corr 0.90 to 0.98); not re-checked on frames | as approved |
| S5 removed camcorder step | (no sound at 77.317) | no settle or foot drawn at f 2319 to 2326 | consistent |

## 6. Background, loudness, joins

- Digital silence: no run of exact zeros over 5 ms anywhere in the master; no 50 ms window under -65 dBFS in the MP4 except the first and last 50 ms.
- Room bed: S1 -42 to -45 LUFS, S4 -41 to -45 LUFS per second; changes only at the street-to-room dive (1.2 to 3.3) and the S1 to S4 time cut, where the S1 room fades out by 28.3 and the S4 room is back to -43 by 28.6, under the music on black. No loop: waveform autocorrelation of the fan, inside and S4 room stems peaks at 0.03 to 0.04 (S5 dim room 0.14).
- Loudness (MP4 after AAC): integrated -14.8 LUFS, LRA 18.9, true peak -1.27 dBTP.

| Scene | Film | I (LUFS) | Short-term max | Phone band I | Mono minus stereo | L/R corr |
|---|---|---|---|---|---|---|
| S1 | 0 to 28.4 | -15.6 | -13.1 | -15.5 | +0.25 | 0.96 |
| S4 | 28.4 to 66.8 | -17.4 (designed silences) | -13.5 | -19.0 | -0.13 | 0.88 |
| S5 | 66.8 to 78.0 | -22.8 (designed quiet) | -21.5 | -24.1 | -1.41 | 0.50 |
| S6 | 78.0 to 99.5 | -13.4 | -11.3 | -13.7 | -0.04 | 0.93 |
| S7-8 + narrator | 99.5 to 149.7 | -14.1 | -9.9 (136.5) | -16.2 | -1.14 | 0.48 |

- Phone: speech over everything else in the phone band is 22 to 35 dB in S1 and S4 (scene QA files); the hallway steps stay 7 to 13 dB over the music in 500 Hz to 4 kHz. Mono fold-down loses at most 1.4 LU (S5, S7-8 stereo music and club), no line drops.
- Clicks at edits (second difference against the local 99.9th percentile; HF over 6 kHz in 5 ms against the local median):

| Seam | d2 ratio | HF vs local | Verdict |
|---|---|---|---|
| 27.6 S1 end fade (music taken off) | 1.00 | +3.7 dB | clean |
| 28.4 S1 to S4 | 0.82 | 0 dB | clean |
| 31.6 S1 tail end | 1.37 | +31 dB | her breath b0 (S4 t 3.1), not a click; the tail ends at -80 dBFS |
| 66.4 S4 room fade | 0.56 | +2 dB | clean |
| 66.8 S4 to S5 | 0.16 | 0 dB | clean |
| 69.6 / 69.9 removal end / continuation end | 0.45 / 0.23 | below local | clean |
| 77.22 walk window start | 0.28 | +8 dB at -77 dBFS | clean |
| 77.975 walk window end | 5.0 | +13 dB at -74 dBFS | a small waveform step at 77.9745 that is in FINAL5 itself (same sample, same size): inherited, inaudible in that quiet bed |
| 132.767 picture switch | 0.30 | below local | clean (one wav) |
| 137.067 ending3 join | 0.68 | 0 dB | clean |

## 7. What is good (keep it)

- The argument is music-free to the sample, and S4's glass, bell and call stretch has no music, only room tone: the silence after "Be.. be.." is room, never dead.
- Both joins are true continuations: no restart, no jump, no doubled music. FINAL5's own Wounded tail is gone (residual under -57 dB).
- Every new effect in S1 and S4 is on its frame except the tick and the tablet: pats, button, lone pats, clank, press 2 and release 2 are exact (0 frames).
- Wounded enters very low at the swallow and swells only after "Be...ta"; it never gets loud (max -21 LUFS 0.4 s, about 8 dB under speech).
- Every line is intelligible to Whisper on the AAC mix, including the S4 call and the tape voices; S4's call matches S1's loudest line (-13.6 vs -13.5).
- Loudness -14.8 LUFS, true peak -1.27 dBTP, no clipping; mono and phone folds hold.
