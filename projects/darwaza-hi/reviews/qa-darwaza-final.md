# QA: darwaza-v3-step2.mp4, final (polished, 2:05.3)

Render `anim/V3/darwaza-v3-step2.mp4` (polish round 1, `POLISH-BRIEF-R1.md`), checked against
`darwaza-v3-step2-prepolish.mp4` and `reviews/qa-darwaza-v3-step2.md` with the reel-qa skill. Read-only QA.
Working sheets and frames (scratch, not kept): contact sheets at 2 fps, a strip at every changed cut, 2x face crops,
mouth strips for every E line, the safe-zone sheet.

What the polish changed (frame diff against the prepolish film, mean abs diff over 0.8): 2.73 to 3.13 (H-06),
3.57 to 7.73 (H-07 floor hold), 27.40 to 33.97 (S1-08 / S2-01 push), 62.93 to 70.87 (S3-A1, S3-A2, S3-A3),
91.03 to 123.80 (E1 to E3). Everything else is pixel-identical.

## 1. Verdict: FAIL (1 critical, 3 major, 6 minor)

Fails on the rubric: one continuity break (113.4, the shawl, the cracked lens and the black eye vanish across the
cut; the new dissolve softens it but does not remove it). The 3 majors alone would not fail the film (limit is 3),
but two of them are new from this polish round (the box hold went dead and lost its sounds' cause, and the 113.4
dissolve now shows two faces at once).

## 2. Polish items, each checked

| Item | Result | Evidence |
|---|---|---|
| No ghost fade 101 to 104 s | **Fixed.** She is solid in every frame of E2-02 and E2-03 (the dusk dissolve keeps her in place); hard cut at 103.97 (frame 3119) to her hand on the sweater on "Kitne" (word onset 103.76 heard / 103.96 listed). The neglect (box, dead plant, dusk) is in the room around her. | strip 99.8 to 104.5, every 6th frame |
| The floor hold alive (H-07, 3.15 to 8.05) | **Fixed.** One blink at 4.40 (frame 132, eyes fully closed one frame, eased); the strip under the door flickers at 4.90, 5.60 and 6.70 (brightness dips 124 to 113, 130 to 118, 132 to 122); a slow push in runs through the hold. freezedetect no longer reports 3.17 to 6.57. | face crops every 3rd frame, strip brightness per frame |
| No slapstick flakes at the slam (H-06) | **Fixed.** No plaster flakes in the air, no airborne arc or motion lines, in any frame 2.73 to 3.15. Forehead on the wall, eyes squeezed, glasses off her face falling straight down by the cheek. Two small plaster chips lie on the floor by her head in H-07 (quiet, reads as damage, fine). | `slam` strip, frames 80 to 97, new vs prepolish |
| The dissolve at 113.4 | **In, but it makes a new fault.** E3-02 to E3-03 now dissolves 113.20 to 113.50. The two faces do not line up, so for about 5 frames (113.27 to 113.40, frames 3398 to 3402) there are two faces, two pairs of glasses and four eyes on screen. The shawl, the cracked left lens and the yellow black eye still vanish across it. See issues 1 and 4. | frames 3392 to 3415 |
| The box alone (S3-A3, 69.3 to 72.7 in the film) | **Feet removed** (S3-A3a's pink sari feet at the open door are gone; nobody reads as leaving). But the shot is now one frozen plate for 2.2 s, and the approved mix still plays the box scrape (69.69 to 70.59) and the door latch (70.89) over a closed door that never moves. See issues 2 and 3. Note: the brief says 66 to 68 s; in the film this shot is at 69.29 to 72.69 (66 to 68 is S3-A2, eating alone, no feet). | frames 2060 to 2190 new vs prepolish |
| Ending graded to the flat anime look | **Partly.** E1 to E3 are smoother: edge energy down about 25% (94 s: 18.0 to 13.2; 110 s: 20.1 to 15.1; 121 s: 7.8 to 5.7) with the warm palette kept. Side by side with 18 to 63 s it still reads as a more painted, semi-realistic drawing (fine wrinkles, hair strands, skin texture); a grade cannot turn it into flat cel. It now sits close to the Hook and S3 (81 to 91) look, so the old-age world is at least one style. See issue 6. | `grade` crops, prepolish vs polished |
| Sags 27 to 36 and 63 to 69 (push in) | **Done.** S1-08 holds push toward her at the door through the S2-01 dissolve; S3-A1 pushes toward her eating, S3-A2 toward the door. | contact sheets 4 and 8 |
| Audio unchanged | **Yes.** The audio stream is bit-identical to the prepolish film (max sample diff 0.0) and sample-aligned to `darwaza-v3b-mix.wav` (0 offset at 0.5, 30, 60, 90, 119.8 s, correlation 0.9997 or more; the residual is AAC only). | |

## 3. Issues (by time)

| # | Time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 113.20 to 113.50 | **critical** | continuity | E3-02 (shawl on, cracked left lens, yellow black eye, bump) cuts to E3-03 (no shawl, glasses intact, no black eye) inside one continuous moment. The dissolve softens it but the change still reads. Frames: 3392 vs 3410. | Best: redraw E3-03a (and its b, c outpaints, or only a, since the figure fades by 116.4) with the shawl and the cracked lens, from E3-02 as the reference. Cheaper: hold E3-02 and push it down to the hands on the sweater over the last 0.5 s so the outgoing shot has no face and no shawl in frame, then dissolve to E3-03. The orchestrator may choose to accept it as the ending's time slip; then say so in the notes, because the rubric counts it as a break. |
| 2 | 113.27 to 113.40 | major | transition | Face-over-face dissolve: two different drawings of her face overlap (two noses, two pairs of glasses, four eyes) for about 5 frames. Frames 3398 to 3402. | Same move as fix 1: before the dissolve, push E3-02 down onto her hands and the sweater (or cut to the sweater close) so the dissolve runs from no face to her face. Never dissolve face to face. |
| 3 | 69.29 to 72.69 | major | motion | The box hold is one frozen plate: freezedetect 69.83 to 72.17, max frame diff 0.012 (nothing moves for 2.2 s). Before the polish the feet and the door gave it motion. | Give it life without her: the door ajar at the start (S3-A3a with the feet masked out, or an edit of S3-A3b with the door open a hand's width) swinging shut onto the latch at 70.89, plus the strip of streetlight under the door narrowing as it closes; a very slow push on the box. |
| 4 | 69.69 to 70.89 | major | SFX | The mix (locked) still has the box scrape 69.69 to 70.59 and the latch at 70.89; on screen the box sits still at a door already shut. A sound with no visible cause. | Picture fix (audio stays): fix 3 covers it. The door closes on 70.89; during 69.69 to 70.59 the box slides the last few cm into its place by the door (a 0.9 s move of the box layer), so the scrape has a cause. |
| 5 | 100.33 | minor | transition | Inside the E2-01 to E2-02 room dissolve she pops in one frame from sitting by the door (right) to standing mid-room (frame 3009 to 3010). No fade (as the brief asked), but it reads as a teleport inside a soft transition. | Hard cut the whole picture at 100.33 (a clean time cut), or keep the room dissolve and swap her on a 2 to 3 frame dip; do not fade her body. |
| 6 | 87 to 123.8 | minor | look | The ending is smoother but still reads as a different drawing style from 18 to 63 s (see the table). | No more grading (it is near its limit; more smoothing will look smeared). Accept, or redraw only if Sourabh calls it. |
| 7 | 117.9 to 118.4 | minor (pre-existing) | zoom seam | During the E3-03 b to c handover the foreground chair and sweater (bottom left) go semi-transparent and a hard horizontal layer edge shows along the bottom (about y 1850 to 1890, x 0 to 420) for about 0.5 s. Mostly under the caption band. Frames 3540, 3548 (same in the prepolish film). | Cross the chair and sweater over with the room (same timing as the outer layer), or feather the b layer's bottom edge 60 px. |
| 8 | 2.93 to 3.15 | minor | physics | After the a to b change the glasses stop mid-air beside her chin for 6 frames, then the cut. | Let them drop 30 to 40 px over those frames, or end the shot 3 frames earlier on the fall. |
| 9 | holds | minor | motion | Designed konte holds still under the detector: the floor 83.03 to 86.87 and 88.57 to 91.03 (courier line and light change carry them); E1-04 95.67 to 97.60 (push to 1.02, barely visible); E2-02 100.87 to 102.00 (locked, 1.1 s). | None needed for the floor (designed, earned). Optional: a little more push on E1-04 (to 1.04) so the hall is not read as frozen. |
| 10 | 14 to 16 | minor (pre-existing) | safe zone | In S1-02 Mummy's braid, shoulder and body sit under the right button column (x over 940, y 900 to 1500); her face and hands are clear. Unchanged by the polish. | None (face and the action are clear). |

## 4. Say-see (one row per line)

Lines in segments the polish did not touch are unchanged from `qa-darwaza-v3-step2.md` (all MATCH) and listed for
completeness; the changed ones were checked again frame by frame.

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.58 to 2.40 | Sourabh? Aayi beta, aay... | her face lifts to the door, she shoves up, runs (unchanged) | MATCH |
| 7.65 to 10.43 | Haan... ekdum naap ka bana hai. | S1-01 sweater over the dissolve (unchanged) | MATCH |
| 10.55 to 12.79 | Wahan ki thand alag hoti hai, beta. | S1-02 her pats, fold (unchanged) | MATCH |
| 13.39 to 16.83 | (laughs) Mummy... itna bhaari sweater kaun pehnega? | he lifts it, laughing (unchanged) | MATCH |
| 17.18 to 18.88 | Yahin rehne do. Aake pehnunga. | S1-03 he lays it on the chair (unchanged) | MATCH |
| 20.85 to 24.80 | (laughs) Mudna nahi! Jaate waqt peeche nahi dekhte! | S1-07 he waves back, she waves (unchanged) | MATCH |
| 31.45 to 33.87 | Mummy! Aaj pehli salary aayi hai! | S2-01 she laughs on the phone at the table, new push (changed) | MATCH |
| 34.89 to 38.88 | (laughs softly) Ghanti baji toh laga... tum aa gaye. | S2-03 (unchanged) | MATCH |
| 38.33 to 42.37 | (laughs) Main nahi hoon, Mummy! Parcel hai, maine bheja hai. | S2-03/04 (unchanged) | MATCH |
| 45.07 to 48.88 | Mummy, two minutes mein meeting hai... tabiyat theek hai? | S2-06 thermometer, her face (unchanged) | MATCH |
| 50.93 to 54.38 | Bilkul theek hoon, beta. Abhi so ke uthi thi. | S2-08 (unchanged) | MATCH |
| 54.50 to 56.17 | Achha. Main call back karta hoon. | S2-08, her mouth closed (unchanged) | MATCH |
| 72.84 to 76.37 | Mummy, aaj shaam ek surprise aa raha hai! Ghar pe hi rehna, haan? | S3-B1 / S3-03 phone (unchanged) | MATCH |
| 76.55 to 78.76 | Kahin... khud toh nahi aa raha? | S3-03 (unchanged) | MATCH |
| 83.91 to 86.44 | Aunty ji? ... Parcel bahar rakh diya hai! | the floor, courier feet at the strip (unchanged) | MATCH |
| 92.86 to 95.46 | (exhales) S... Sau... | E1-03: mouth open on the exhale from the cut (92.83, sheet mouth, no drawn-mouth swap: the step-2 minor is closed), closed 93.4 to 94.2, "o" on Sau 94.37 to 94.47, open on the breath to the ring cut | MATCH |
| 103.96 to 105.99 | Kitne duble ho gaye ho, beta. | hard cut 103.97 to her hand on the sweater (speaker shown by her hand, solid) | MATCH |
| 107.91 to 111.40 | (laughs softly) Tumne kaha tha na... aake pehnunga. | E3-02 face: flaps open on syllables, close in the pause before "aake", one mouth style | MATCH |
| 114.81 to 115.81 | (soft laugh) | E3-03 a2 laugh | MATCH |
| 120.91 to 122.76 | Bajne do, beta. Tum khao. | E3-03 hand out; flaps on "Bajne do, beta"; "tum" opens about 0.2 s after its onset (122.14 heard), mouth stays open about 0.2 s after 122.78 | MATCH (within 0.25) |

## 5. SFX on picture (changed segments)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| knock | 2.72 | hard cut to the slam, 2.73 | 0 fr |
| glasses | 3.00 | glasses change a to b 2.93 to 3.00 | 0 fr |
| body | 3.15 | hard cut to the floor, 3.17 | 1 fr |
| bell 2 | 4.35 | the blink, 4.40 | 1 to 2 fr |
| bell 3 / dong 3 | 33.99 / 34.49 | hard cuts 34.00 / 34.50 | 0 fr |
| dong 5 | 65.89 | hard cut 65.90 | 0 fr |
| scrape | 69.69 to 70.59 | **nothing moves** | no cause (issue 4) |
| latch | 70.89 | **door already shut** | no cause (issue 4) |
| ring 2 | 91.01 | hard cut 91.03 | 1 fr |
| ring 3 | 92.41 | phone creeps 92.41 | 0 fr |
| ring cut | 95.61 | hard cut 95.63 | 1 fr |
| 'Kitne' | 103.96 | hard cut 103.97 | 0 fr |
| palm down sleeve | 106.55 | E3-01b 106.57 | 1 fr |
| bell 8 | 123.81 | black 123.83 | 1 fr |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, 3760 frames (125.333 s); AAC 48 kHz stereo, 125.31 s.
- blackdetect: 123.83 to 125.30 only (black on bell 8, designed).
- freezedetect: 69.83 to 72.17 (**new**, the box hold, issue 3), 83.03 to 86.87 and 88.57 to 91.03 (designed floor
  holds). The H-07 (3.17 to 6.57) and E2-03 (104.2 to 106.0) freezes from step 2 are gone.
- flicker_scan: 3760 frames, 0 flash frames. dropout_scan: 0 suspect frames.
- ebur128: -14.1 LUFS integrated, LRA 14.2 LU, true peak -2.1 dBTP. silencedetect (-45 dB, 1 s): none.
- check_framing.py: "ok", but it scans `video/compositions/*.html`, which this project does not have, so it checked
  nothing; framing and safe zones were checked by eye on the safe-zone sheet (top 220, bottom 420, right 140 from
  y 900 to 1500): no text anywhere, faces and the point of every changed shot clear (the E3-02 pats now sit above
  y 1500: step 2's minor 1 is closed).
- Cuts: strips 6 before to 12 after at 27.4, 34.0, 34.5, 62.6, 65.9, 69.3, 72.1, 91.0, 92.8, 95.6, 97.6, 104.0,
  107.8, 123.8: hard cuts on their frames, dissolves clean, no uncovered strip, no pop (except 100.33, issue 5).

## 7. What is good (keep it)

- The ghost read is gone: she is solid to the end of E2 and the hard cut to her hand on "Kitne" lands the line on her.
- The slam is clean and serious now; the floor hold breathes (blink on bell 2, light flicker, push) without losing
  its stillness.
- The pushes give the 27 to 36 and 63 to 69 holds a subject.
- Audio untouched and sample-locked; every cut still lands on its sound.
- E-line lip sync is clean, one mouth style per shot.
