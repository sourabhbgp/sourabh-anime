# First half v1: audio and technical QA (AUDIO+TECH reviewer, 2026-12-02)

Render: `media/half1/HALF1-v1.mp4` (80.0 s: Scene 1 0 to 28.0, transition 28.0 to 29.0, Scene 2 29.0 to 55.5,
Scene 3 55.5 to 80.0). Skills: `reel-qa`, `sound-mix`. Times are half time; Scene 3 times in brackets are scene time
(half = scene + 55.5). Frames are 0-based at 30 fps (frame n = n/30 s). Evidence strips (temporary, rebuildable from the
frame numbers) are in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel13/7c97dea1-8969-41c8-b67b-0fd7e3c7904d/scratchpad/m/`
(`s3-02.png`, `s3-02-tight.png`, `s3-03.png`, `s3-04.png`, `s3-04-tight.png`, `s3-05.png`, `s3-05-tight.png`,
`s3-06.png`: mouth every frame with a green bar where the voice stem is on) and `.../scratchpad/f/` (`door.jpg`,
`hands5.jpg`, `s307.jpg`, `drop.jpg`, contact sheets `cs01` to `cs04`).

I cannot listen. Every sound finding below is measured (stems, LUFS, band levels, sample steps), so Sourabh's ear is
the final check.

**Verdict: PASS** on the reel-qa rule (0 critical, 1 major, 11 minor, no MISMATCH, no continuity break found in my
checks). The file, the music bed and the loudness are clean. The one major is Maa's first line in Scene 3.

## Issues (by time)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix | Who |
|---|---|---|---|---|---|---|
| 1 | 55.20 to 55.50 (1655 to 1665) | minor | transition | Scene 2's white flash holds pure white (255) for 10 frames, then hard-cuts to the dark kitchen (luma 44) in one frame. The reference (ref 53.8 to 54.4) ramps up to about 228 and comes DOWN over about 5 frames into the kitchen, with no white hold. On a phone in a dark room the snap from full white to dark reads as a flash. The S1S2S3 preview he saw had the same join, so he may accept it. | Shorten the white hold to 2 or 3 frames and dissolve white into S3-01a over 5 to 6 frames (55.30 to 55.50), like the reference. Audio needs nothing (music is held at -8.5 across it, the burner pre-roll starts under the white). | build |
| 2 | 57.73, 58.00, 58.33 (1732, 1740, 1750) [2.23, 2.50, 2.83] | minor | pop | The door opens in three single-frame jumps about 0.3 s apart (closed, ajar with half the boy, wide with the whole boy, wider). The squeak peak at 58.0 lands on the middle jump, so the sync is right, but the door snaps rather than swings. | Two in-betweens per step on 2s (door leaf only), or one eased transform of the leaf from 57.7 to 58.4. | drawing |
| 3 | 60.43 to 62.13 (1813 to 1864) [4.93 to 6.63] | **major** | lip sync | Maa, "Le beta, tera tiffin." For the first 0.6 s ("Le beta,", 1813 to 1832) her mouth holds one half-open teeth shape that hardly changes. The two clear opens land late: 61.10 to 61.27 (1833 to 1838) on the soft tail of "beta" after the loud part, and 61.73 to 61.80 (1852 to 1854). Then it is closed from 61.87 to 62.13 (1856 to 1864) while "-ffin" is still sounding (-16 to -24 dB). It is a medium shot with a small face, so at phone size she looks like she says two syllables. | Re-flap from the voice stem: open on "Le" (60.47), "be" (60.60), "-ta" (60.75), close in the dip at 61.33 to 61.43, open on "te" (61.47), "-ra" (61.57), "ti" (61.73), a smaller open on "-ffin" (61.90 to 62.05), closed from 62.13. Use the shot's own mouth set, a size bigger than the current open. | drawing |
| 4 | 66.60 to 66.80 (1998 to 2004); 68.27 to 68.40 (2048 to 2052) [11.10 to 11.30; 12.77 to 12.90] | minor | lip sync | Maa close (S3-03): overall sync is right (mouth openness peaks at 0 frames lag against the voice, r 0.42), and the mouth is closed in every pause. Two flaps are late: on "-khein" the mouth is closed for 7 frames under the loudest part (-9 dB) and opens in the tail at 66.83; on "nahi" it is closed for 5 frames under the voice and opens at 68.43 to 68.50 as the voice ends. | Move those two opens about 5 frames earlier (to 66.60 and 68.27) and close them as the voice falls. | drawing |
| 5 | 68.60 to 70.24 (2058 to 2107) [13.10 to 14.74] | minor | pace / emotion | The cut to the boy is 0.15 s after Maa's last word, and he starts "Koi baat nahi, Mummy" 0.6 s later, so the tears fill under his own line, not in a silence. The one held beat (0.9 s) comes after his reassurance. The cloudy-eye reveal is the painful moment, and his reaction to it is the shortest gap in the scene. This is where it now feels rushed. | Add about 0.5 s before "Koi baat nahi" (keep the cut at 68.6, move his lines and everything after +0.5). If one more is wanted, +0.3 s before "Thank you, Mummy" (see #8). Scene 3 becomes 24.8 to 25.3 s; the music is one continuous read, so it only needs extending. | sound + build |
| 6 | 69.20 to 70.24 (2076 to 2107) [13.70 to 14.74] | minor | lip sync (phone size) | The boy's mouth set in S3-04 is small: a line, a slit, a dot and a half-moon about 50 x 25 px at 1080 (about 12 x 6 px on a phone). "Koi baat nahi" gets three opens, and "Mummy" is a closed line for 0.45 s (2092 to 2105). It reads at phone size only just. The rules say the boy's mouths stay small but must be visible. | Make the half-moon open about 1.3x taller, and give "Mu-" one small open (about 2094 to 2098). Keep the closed line in the silence after. | drawing |
| 7 | 72.13 to 72.60 (2164 to 2178) [16.63 to 17.10] | minor | lip sync | "Sach mein" opens once (2168 to 2170) for two syllables; "mein" is a closed line under the voice. | Add one small open on "-ein" (about 2173 to 2176). | drawing |
| 8 | 73.13 to 73.20 (2193 to 2196) [17.63 to 17.70] | minor | pop | Maa's hands drop from under the bundle to open, empty palms in two jumps (two frames). The "settle" SFX lands on it (sync OK), but the release snaps. The shot is only 1.8 s and his line starts 0.65 s in, so the handover is rushed. | One or two in-betweens of her hands sliding out from under, from 73.07 to 73.27. If #5 adds time, give this shot +0.3 s first. | drawing |
| 9 | 73.40 to 74.47 (2202 to 2234) [17.90 to 18.97] | minor | lip sync | "Thank you, Mummy": a big open on "Thank" and a dot on "you", then a closed line for 0.37 s (2212 to 2222) and thin slits to the end. "Mummy" barely moves at phone size. | One small open on "Mu-" (about 2216 to 2220) and a slightly larger one on "-my" (2224 to 2230). | drawing |
| 10 | 72.80 [17.30] | minor | SFX sync | The cloth cue starts at 72.80 ("both his hands close on the knot and pull"), but nothing in the picture moves until 73.13 (#8); his hands are already on the bundle at the cut. | Start the cloth rustle at 73.05, or draw a small tug of his hands at 72.85. | sound |
| 11 | 78.20 (2346) [22.70] | minor | pop | The door starts closing with a one-frame jump of the leaf (the squeak lands on it, sync OK), then moves smoothly. | One in-between at 2345 to 2346. | drawing |
| 12 | 68.0 to 68.5 [12.5 to 13.0]; 58.0; 29.5 | minor | music (placeholder) | The music never drops in the mix: the drawn gain is smooth everywhere (checked against the raw track). But "At Rest" has its own rests: at 68.0 to 68.5 the music is 7 dB under the room bed (300 Hz to 4 kHz) for 0.5 s, then a new chord enters 13 dB louder exactly on the cut to the boy (68.6). There are smaller ones at 58.0 (8 dB, under the door squeak) and 29.5. On the real score, a listener may hear the 68.0 one as the music stopping. | Nothing for the placeholder. When the real score is placed, check no rest sits under the end of Maa's line, or bridge it with a held note. | sound (later) |
| 13 | 17.0 to 19.0; 23.0 to 26.5; 37.5 to 40.5 | minor | music masked | Under the class laughs (Scene 1 shot 05 and 07, Scene 2 shot 04), the music sits 7 to 21 dB under the laugh beds in 300 Hz to 4 kHz for 2 to 3.5 s at a time, so the viewer will not hear it there. These are the approved scenes; the music level itself never drops (the gain is smooth). | Accept (laughs are the story), or ride the music up 3 to 4 dB under the 37.5 to 40.5 roar so the bed stays felt. Ask Sourabh. | sound |

**Not issues (checked):** the dropout scan's 2 suspects (2158, 2159) are the boy's designed blink in S3-04. Every cut
lands within one frame of its plan. The S1 > transition > S2 joins have no picture step.

## Music continuity (Sourabh's rule: never drops, only lowers)

- One read of "At Rest" (placeholder, CC BY) from 0.7 s for the full 80 s. The music stem's gain against the raw track is
  smooth everywhere after the hook entry (1.7 to 3.2). The deepest designed lowering is the Scene 2 lid (47.0 to 49.6:
  a 4 dB dip over 2 s, back up over 1.6 s). Every short dip in the stem level (29.5, 58.0, 68.0) is the track's own
  rest, not the mix (#12).
- Across the joins, music LUFS: 26 to 28 s -24.5, 28 to 29 -23.0, 29 to 31 -26.5 (the glide to Scene 2's level);
  53.5 to 55.5 -22.1, 55.5 to 57.5 -19.3 (a planned rise into the kitchen, not a drop). No two tracks overlap anywhere.
- The bell in the transition (2.16 kHz) is 11 to 17 dB over the music in 1 to 5 kHz, so it reads.
- The music is over the beds (300 Hz to 4 kHz) wherever it should be heard, except under the laughs (#13), the track
  rests (#12) and 48.5 to 49.2 (the close window rain coming in, 1 to 4 dB under for under 1 s, while the music is rising).

## Loudness and file

| Check | Result |
|---|---|
| ffprobe | 1080x1920, H.264, 30 fps, 2400 frames; AAC 48 kHz stereo; 80.000 s video and audio. Clips 840 + 30 + 795 + 735 = 2400. PASS |
| Audio vs `HALF1-mix.wav` | sample-aligned (0 offset), same length. PASS |
| ebur128 (final MP4) | -14.6 LUFS integrated, LRA 10.7, true peak -1.8 dBTP, max short-term -10.8 LUFS. PASS (0.6 under -14; the joined reel will be normalised anyway) |
| Speech per scene (voice stem) | S1 -11.2, S2 -11.2, S3 -11.3 LUFS: within 0.1 LU. PASS |
| Per line (voice stem, active) | -10.7 to -15.6 dB; within a speaker's line 2 to 3.3 dB (Maa: "aankhein" -10.7 loudest, "dikhta nahi" -14.0). Inside the 2 to 4 LU rule. A level check only: whether Maa's tone is steady needs his ear. |
| Mixes per scene | S1 -14.4, S2 -15.7, S3 -13.5 LUFS (S3 lost its quiet stretches; speech is equal) |
| Pre-limiter peak | +1.75 dBFS at 16.5 s (the bully's laugh in the approved Scene 1), 3.65 dB over the ceiling. It was in the approved Scene 1 already; tame it on the voice stem when Scene 1's mix is next touched. |
| Mono fold-down | -17.4 vs -14.6 stereo (2.8 LU, the expected 3 dB for centred content: no cancellation). Phone band (500 Hz to 8 kHz) -20.5. PASS |
| Voice placement | Pans follow the picture: S2 bully and KID2 on the right (-4.25 dB L/R); Maa right in S3-02 (-3.5) and S3-06 (-2.8); boy left in S3-05 (+2.8); closes centred. PASS |
| blackdetect (0.2 s), freezedetect (n 0.003 d 1.5 and n 0.001 d 0.5) | none. The fade to black 27.63 to 28.23 dips below luma 10 for only 5 frames. PASS |
| flicker_scan | 0 flash frames. PASS |
| dropout_scan | 2 suspects (2158, 2159) = designed blink. PASS |
| silencedetect (-45 dB, 1 s) | none; the beds stay under every pause. PASS |
| Clicks | No step at the joins (28.0, 29.0, 55.5). The high-band scan hits only consonant onsets ("Toh", "ch", "t") and the SFX (lid, chews). PASS |

## Cuts (detected vs plan)

| Join or cut | Plan | Picture | Note |
|---|---|---|---|
| S1 cuts | 1.7 d, 5.53, 11.77, 15.47 d, 19.93, 22.83 d | 1.70 to 1.73, 5.53, 11.80, 15.47 to 15.50, 19.93, 22.80 to 22.90 | on time |
| S1 end / transition | fade 27.6 to 28.0, transition 28.0 to 29.0 | black 27.93 to 28.07, up by 28.23 | music held across; no audio step |
| Transition > S2 | 29.0 | no step (rendered into S2's first frame) | clean |
| S2 cuts | 31.2, 33.93, 36.2, 44.27, 48.53 | 31.20 to 31.23, 33.93, 36.20 to 36.23, 44.27 to 44.33, 48.50 to 48.60 | on time |
| S2 > S3 | white 55.2 to 55.5, hard cut | white held 10 frames, then a hard cut to luma 44 | #1 |
| S3 cuts | 59.2, 62.25, 68.6, 72.75, 74.55, 77.0 (4 to 6 frame dissolves) | 59.20, 62.23 to 62.30, 68.57 to 68.67, 72.73 to 72.80, 74.53 to 74.60, 76.97 to 77.07 | on time; plate changes 03b (65.6) and 04b (70.35) are soft |

## Say-see sync

Scenes 1 and 2 use the approved drawings and mouths unchanged (only overlays were added), so I did not re-audit them
frame by frame. I spot-checked S2-02 and S2-03 (mouths closed in the pauses at 31.67 to 31.73 and 32.80 to 32.87).

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 3.18 to 6.16 | BULLY: Abey... tera khaana jala hua kyun hai? | S1-02, approved | MATCH (approved) |
| 7.79 to 11.79 | SON: Mummy ne banaya hai. / Sach mein achha hai. | S1-03, approved | MATCH (approved) |
| 12.22 to 17.37 | BULLY: Toh teri mummy ka khaana... bahut bekaar hoga. (laugh) | S1-04, S1-05, approved | MATCH (approved) |
| 31.27 to 34.15 | BULLY: Abey, teri mummy ne phir koyla bhej diya? | S2-02; closed in the pauses | MATCH |
| 34.07 to 38.5 | KID2: Oye, sab dekho! Iska khaana phir jal gaya! (laugh) | S2-03, then small in the high wide | MATCH |
| 60.43 to 62.13 | MAA: Le beta, tera tiffin. | S3-02, she turns and holds it out | MATCH (picture); lip flap fails #3 |
| 62.60 to 68.45 | MAA: Maaf karna beta... kal bhi jal gaya tha na? ... Meri aankhein... ab theek se dikhta nahi. | S3-03 close; mouth opens 1 frame before the voice, closed in all three breaths, eyes down (03b) before "Meri aankhein" | MATCH; two late flaps #4 |
| 69.20 to 70.24 | BOY: Koi baat nahi, Mummy. | S3-04, his wet eyes | MATCH; small mouth #6, pace #5 |
| 71.14 to 72.60 | BOY: Achha tha. Sach mein. | S3-04b, the forced smile after the 0.9 s beat; the blink at 71.80 to 71.97 is in the gap | MATCH; #7 |
| 73.40 to 74.47 | BOY: Thank you, Mummy. | S3-05, he takes the bundle; in-breath 73.13 to 73.40 with the mouth slightly open, as planned | MATCH; #9 |
| 75.03 to 75.87 | MAA: Thank you, beta. | S3-06, her hand on his cheek; her mouth flaps with the words, his mouth is under her hand | MATCH |

No listener makes the gesture of their own coming line. Visual events come every 2 to 3.5 s in Scene 3.

## SFX on picture (Scene 3)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| burner and sizzle high, then down | 56.6 to 58.4 | the flame animates strongly until about 57.6, then calmer | OK |
| door squeak | 58.0 peak | door jumps 57.73 / 58.00 / 58.33 | OK (the door pops, #2) |
| gamchha rustle | 59.45 to 60.75 | she turns (59.50, 59.93) and holds the bundle out | OK |
| sizzle off | 68.6 | cut to the boy's close | OK |
| cloth on the knot | 72.80 | no movement until 73.13 | +0.33 s early (#10) |
| tiffin settles | 73.20 | her hands release, 73.13 to 73.20 | OK |
| bangles | 74.80 | her hand rises 74.60 to 74.97 | OK |
| sizzle back | 77.0 | cut to the doorway | OK |
| door squeak close | 78.20 | the leaf starts its swing at 78.20 | OK (#11) |

## What is genuinely good (keep it)

- **The music never drops.** One read, a smooth drawn gain, no fades to silence at any join; the old Scene 1 fade, the
  transition hole and Scene 2's 10 dB lid drop are all gone.
- Speech is the same level in all three scenes (0.1 LU), the true peak and short-term loudness are in spec, and there
  are no clicks, silence holes, black, frozen or flash frames.
- Every cut is on its planned frame, and the S1 > transition > S2 joins are seamless.
- Scene 3's retime has every line in order with natural breaths, and Maa's close (S3-03) has good lip sync: on time,
  closed in every breath.
- Voices are placed where the speakers are.

## Top fixes in order

1. Re-flap Maa's "Le beta, tera tiffin" (#3).
2. Give the boy's reaction time: +0.5 s before "Koi baat nahi", and +0.3 s for the hand-over if wanted (#5, #8).
3. One extra open each on "Mummy" (S3-04, S3-05) and "mein", with a slightly bigger open in the boy's set (#6, #7, #9).
4. Ease the white flash into the kitchen like the reference (#1).
5. In-betweens for the door opening and closing and for Maa's hands releasing (#2, #11, #8). Move the cloth cue to 73.05 (#10).

**Score: 7.5/10.** On sound and file it is ready: the music continuity he asked for is there, and the loudness and joins
are clean. A first-time viewer would stay. What holds it back is Maa's first line mouth, the small boy mouths and the
reaction beat after "dikhta nahi", which is a little rushed for the emotion to land.
