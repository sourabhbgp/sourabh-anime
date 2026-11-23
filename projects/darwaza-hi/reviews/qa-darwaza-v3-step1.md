# QA: darwaza-v3-step1.mp4 (video step 1, the whole reel)

Render `anim/V3/darwaza-v3-step1.mp4`, built by `anim/V3/build_v3.py`. Checked against the reel-qa skill, with step 1's
scope (no lip flap, no in-betweens, no motion design: those are the motion step, not fails here).

## 1. Verdict: PASS for step 1 (0 critical, 0 major, 3 minor, plus one open drawing issue carried from the frames)

## 2. Issues

| # | Time | Severity | Category | What is wrong | Fix |
|---|---|---|---|---|---|
| 1 | 119.2 to 119.8 | open (frames) | continuity | E3-03c/c2 are outpaints of E3-03b, not b2, so his plate she pushed in b2 (117.3) slides back about 10 cm as the b layer fades into c (the drawer flagged it in SESSION-drawer2.md) | redraw E3-03c and c2 with the plate where b2 left it (or patch the plate region), then rerun build_v3.py |
| 2 | 113.6 to 116.4, 118.0 to 119.8 | minor | E3 zoom | Codex redrew the room around her in E3-03b and c, so the layers' rooms do not match. Built around it: her figure (rembg matte) stays sharp from the inner layer and only the room dissolves, behind her, while the camera is slowest (0.4 to 0.7 s of a soft room change, no doubled face) | motion step: outpaint b and c again keeping the inner drawing pixel-exact, or accept |
| 3 | pose fades | minor | step 1 | pose changes are short crossfades (4 to 16 frames), so a moving hand ghosts for a few frames (E3-03 c to c2 120.1, E3-01 stroke, S3-04, E3-02 pats) | in-betweens in the motion step |
| 4 | 33.99 to 34.49 | minor | timing | S2-02, the bell box, is 0.5 s with hard cuts in and out (konte v3); under the 1 s fully-in guideline | konte's call; keep unless Sourabh finds it a flash |

## 3. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264 yuv420p, 3760 frames (125.33 s); AAC 48 kHz stereo 320k, 125.31 s.
- Audio: the v3b mix unchanged, sample-aligned (0 sample offset at 0.5, 33.9, 83.0, 119.8 s).
- Loudness: -14.1 LUFS integrated, true peak -2.1 dBTP.
- blackdetect: only 123.83 to 125.30 (the designed black on bell 8).
- freezedetect (n 0.003, d 1.5): 3.17 to 6.60 (H-07 hold), 83.03 to 85.53 and 88.53 to 91.03 (the floor and E1-01,
  konte LOCKED), 102.97 to 106.03 (E2-03 the empty hall, konte HOLD under her off-screen line). All designed holds.
- flicker_scan 0 flash frames; dropout_scan 0 suspect frames.
- check_framing.py not applicable (it reads HyperFrames HTML; this build is python); no on-screen text in the reel.

## 4. Cuts

Every cut stepped from 6 frames before to 12 after (`anim/V3/_qa/cuts_*.jpg`): hard cuts land on their frame (bells at
the measured onsets 0.00, 33.99, 65.89 dong, 82.53; knock 2.72; thud 83.01; rings 91.01, 92.81; ring cut 95.61; 'beta'
106.01; black 123.81), soft cuts are clean 6 to 8 frame blends with no uncovered strip or pop, dissolves are 1.6 s
(into S1), 1.3 s (into S2), 0.8 / 0.6 / 1.0 s at the other time jumps. Locked same-plate runs (H-07 to S3-07j to
E1-01a, E1-04 to E2, S3-A3 to S3-B1, S1-08 to S2-01) were registered with SIFT and offset to within 0.1 px, so the
room does not shift through the dissolves.

## 5. Say-see

| Time | Line | On screen | Verdict |
|---|---|---|---|
| 0.55 | Sourabh? Aayi beta, aay... | H-00b, H-01b, H-02a, H-05a | MATCH |
| 7.65 | Haan... ekdum naap ka bana hai | S1-01 feet and suitcase (after the 1.6 s dissolve) | MATCH |
| 10.55 | Wahan ki thand alag hoti hai, beta | S1-02a, the pats | MATCH |
| 13.39 | Mummy... itna bhaari sweater kaun pehnega? | S1-02b, he lifts it out (in on 13.44) | MATCH |
| 17.18 | Yahin rehne do. Aake pehnunga. | S1-03 over his back, her hurt held 18.88 | MATCH |
| 20.85 | Mudna nahi! Jaate waqt peeche nahi dekhte! | S1-07 from the lane, she waves | MATCH |
| 31.45 | Mummy! Aaj pehli salary aayi hai! (phone) | S2-01 the master, she draws the plate back 33.45 | MATCH |
| 34.89 | Ghanti baji toh laga... tum aa gaye | S2-03 half risen | MATCH |
| 38.33 | Main nahi hoon, Mummy! Parcel hai... (phone) | S2-03 then S2-04 the courier's box | MATCH |
| 45.07 | two minutes mein meeting hai... tabiyat theek hai? (phone) | S2-05 then S2-06 | MATCH |
| 50.93 | Bilkul theek hoon, beta... | S2-08a | MATCH |
| 54.50 | Achha. Main call back karta hoon. (phone) | S2-08a, the push from 56.29 | MATCH |
| 72.84 | Mummy, aaj shaam ek surprise... (voice note) | S3-B1 then S3-03 | MATCH |
| 76.55 | Kahin... khud toh nahi aa raha? | S3-03b, hope | MATCH |
| 83.91 | Aunty ji? ... Parcel bahar rakh diya hai! | S3-07 the floor, feet go 85.66 | MATCH |
| 92.86 | S... Sau... | E1-03 her face on the floor | MATCH |
| 103.96 | Kitne duble ho gaye ho, beta. | E2-03 the empty hall (off screen, konte) | MATCH |
| 107.91 | Tumne kaha tha na... aake pehnunga. | E3-02 at the sweater | MATCH |
| 120.91 | Bajne do, beta. Tum khao. | E3-03 the zoom out, c2 hand out | MATCH |

No lip flap in step 1 (mouths still under lines): motion step.

## 6. What is good (keep it)

The bells, knock, thud and rings cut exactly on their sounds; the same-plate time dissolves (floor to Scene 1, door to
Scene 2, the E2 days) hold the room perfectly still; every non-held shot has a visible eased push; the E3 zoom is one
continuous move with her face steady and sharp from close-up to the whole hall, black exactly on bell 8.
