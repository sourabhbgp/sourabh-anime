# QA: darwaza-v3-step2.mp4 (video step 2, the whole reel, joined)

Render `anim/V3/darwaza-v3-step2.mp4`, joined by `anim/V3/join_step2.py` from seven segments (seg-H, seg-S3 by builder;
seg-S1, seg-S2 by builder2, rendered by the joiner with builder2's own code; seg-E1, seg-E2, seg-E3 by builder3).
Checked with the reel-qa skill. Sheets: `anim/V3/step2/_qa2/` (cuts_*, sheet_*, lip_*, safe.png), script
`step2/H/qa_step2.py`.

## 1. Verdict: PASS (0 critical, 0 major, 3 minor)

## 2. Issues

| # | Time | Severity | Category | What is wrong | Fix |
|---|---|---|---|---|---|
| 1 | 108 to 113.3 | minor | framing | the naap pats (E3-02) sit partly under the bottom caption band (y over 1500) | builder3 lifts E3-02 (orchestrator, 19:5x) |
| 2 | 92.83 to 92.93 | minor | lip | E1-03a's own drawn open mouth shows for 4 frames on her exhale before the sheet mouths start (one mouth style per shot) | builder3: start e13 mouths (state 1) from the cut |
| 3 | holds | minor | motion | freezedetect still reports the konte locked holds (H-07 3.17 to 6.57, the floor 83.0 to 86.9 and 88.6 to 91.0, E2-03 104.2 to 106.0): their changes (blink, feet, fingers, eyes, motes) are under the detector's threshold | none (designed holds) |

## 3. Scripted results

- 1080x1920, 30 fps, H.264, 3760 frames (125.33 s); AAC 48 kHz stereo; the v3b mix sample-aligned (0 offset at 0.5,
  60.0, 119.8 s); -14.1 LUFS integrated.
- blackdetect: only 123.83 to 125.30 (black on bell 8). flicker_scan 0 flash frames, dropout_scan 0 suspect frames.
- Every cut (`cuts_0..4.jpg`, 6 before to 12 after): hard cuts on their frames (bells, knock, thud, rings, ring cut,
  'beta', black), soft and dissolve joins clean, including the six cross-segment joins (H to S1 1.6 s, S1 to S2 1.3 s,
  S2 to S3 0.8 s, S3 to E1 hard, E1 to E2 1.0 s, E2 to E3 hard). No uncovered strip, no pop, no double face.
- Safe zones: no on-screen text anywhere; faces clear of the UI. Corrected 19:5x: the S2-07 thermometer and S3-04 plate inserts were flagged too; measured on the render (`_qa2/inserts_band.png`), their hand action is fully above y 1500 (lowest action point, the thermometer laid face down, about y 1410); only the glass, the pill strip and the table edge sit under the band. No change.

## 4. Lip sync (one strip per line, voice-stem flap under each frame)

All ten talking lines open on syllables and close in pauses with the head locked: 'Sourabh?' (o on Sau), 'Aayi beta',
'Wahan ki thand', his sweater line, 'Mudna nahi', 'Ghanti baji', 'Bilkul theek hoon', 'Kahin... khud toh nahi aa
raha?', the broken 'S... Sau...', 'Tumne kaha tha na'. Phone lines (his voice) keep her mouth closed. MATCH throughout.

Checked and closed: step 1's plate jump in the E3 zoom (119.5) is gone on builder3's final layers (the plate and
her hand hold their place through the b to c handover, `_qa2/plate.png`).

## 5. What is good
Real in-betweens where konte asked for motion (the Hook turn, run and sink; SLOW 1 to 4; the box push; the comb; the
plate; the sink as the light dies; the fingers on the floor; the palm down the sleeve; the reach), every room locked
under them, and the E3 zoom on the final layers ending black on the bell.
