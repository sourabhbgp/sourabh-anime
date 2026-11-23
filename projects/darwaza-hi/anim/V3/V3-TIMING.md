# Darwaza v3, video step 1: timing

Render: `anim/V3/darwaza-v3-step1.mp4`, 1080x1920, 30 fps, 3760 frames, the approved v3b mix
(`audio/V3/darwaza-v3b-mix.wav`, 125.31 s) muxed as AAC 320k, nothing re-timed. Build: `anim/V3/build_v3.py`
(frames read from `board/frames/` at render time: a redrawn frame is picked up by running it again).
Clock: reel seconds. Cut = the cut time from `timing-v3b.json` (audio_start, else its konte start; S3-06 is on
bell 6's measured onset 82.53, 2 frames before the listed 82.61). Visible = first to last frame the shot is on
screen, joins included. Camera: box = slow continuous eased push (konte box), box_stop = push easing to a stop at a
scene end, still = locked hold, s107 = S1-07's pull back, s208 = S2-08's push on her face, zoom = E3-03.

Joins: dissolves 1.6 s into Scene 1 and 1.3 s into Scene 2 (timing-v3b), konte's 0.8 / 0.6 / 1.0 s at the other
time jumps; hard cuts where konte says (the Hook's cuts on action, the knock, the bells, the floor thud, the rings,
the ring cut, 'beta', black); soft 6 to 8 frame cuts elsewhere. Black from 123.81 (bell 8) to the end.

E3-03, the zoom out: E3-03a inside E3-03b inside E3-03c, registered with SIFT (`register_e3.py`,
`e3-register.json`: a in b scale 0.450 rot -0.76 deg, b in c scale 0.461 rot -1.10 deg, so about 5.1x to 1x with a
small start inside a). One camera in E3-03c pixels, log-space eased (slow, a little faster, slowest at the end), her
face sliding from its spot in a to its spot in c, the slight roll of the layers undone gradually. The outpaints
redrew the room around her, so the rooms do not match: her figure (rembg mattes, `e3_masks.py`) stays sharp from the
inner drawing, its room hands over to the outer room early while the camera is slowest, then the figure fades as it
shrinks (a by about 116.4, b by about 119.6, before bell 7). Pose plates: a2 laugh 114.71, b2 plate pushed 117.15, c2
hand out 120.10.

QA (reel-qa): `reviews/qa-darwaza-v3-step1.md`, PASS for step 1. Open: E3-03c/c2 were outpainted from b, not b2,
so the plate she pushes (117.3) slides back as b fades into c (about 119.5): redraw c/c2 with the plate moved, rerun.

Not in step 1 (motion step): lip flap, in-betweens (SLOW 1 to 4 are plain holds and pose fades), the sweater
parallax and the shiver in E3-03, the bell-box tremble, dust and hair life.

| Shot | Cut | Join in | Visible | Camera | Pose fades | Note |
|---|---|---|---|---|---|---|
| H-00 | 0.00 | hard | 0.00 to 1.15 | box | H-00a to H-00b 0.35 (6 fr) | Bell 1 at 0.00; her eyes lift, head to the door, b in by 0.55; 'Sourabh?' 0.58. |
| H-01 | 1.15 | hard | 1.15 to 1.65 | box | none | Hard cut on action (she shoves up); chair scrape 1.20; 'Aayi beta,'. |
| H-02 | 1.65 | hard | 1.65 to 2.25 | box | none | Hard on her leaving the chair; feet 1.68, 1.93. Push 1.00 to 1.04. |
| H-05 | 2.25 | hard | 2.25 to 2.72 | box | none | Hard on her stride; the box 2.38, 'aay...' cut off; near silence. |
| H-06 | 2.72 | hard | 2.72 to 3.15 | still | H-06a to H-06b 2.86 (4 fr) | Hard on the knock 2.72, no push no shake; a to b (the sink) 2.86 to 3.00, glasses 3.00. |
| H-07 | 3.15 | hard | 3.15 to 8.05 | still | none | Hard on the body settling 3.15; LOCKED hold to 6.45 (bell 2 4.35). |
| S1-01 | 6.45 | dissolve 1.6 s | 6.45 to 10.65 | box | none | 1.6 s time dissolve 6.45 to 8.05 from the floor; 'Haan... ekdum naap ka bana hai.' 7.65 to 10.43. Push 1.00 to 1.04. |
| S1-02 | 10.55 | soft 6 fr | 10.45 to 17.18 | box | S1-02a to S1-02b 12.97 (14 fr) | Soft 6 fr; 'Wahan ki thand...' pats 11.00, 12.28; fold 12.89; a to b in on the lift 13.44; his line 13.39 to 16.83. Push 1.00 to 1.06. |
| S1-03 | 17.08 | soft 6 fr | 16.98 to 20.75 | box | S1-03a to S1-03b 19.88 (8 fr) | Soft 6 fr on his turn; 'Yahin rehne do. Aake pehnunga.' 17.18 to 18.88; HOLD her face 18.88 to 19.88; the small smile 19.88 (8 fr); horn 20.35. |
| S1-07 | 20.65 | soft 6 fr | 20.55 to 27.58 | s107 | S1-07a to S1-07b 21.90 (12 fr); S1-07b to S1-07c 24.75 (12 fr) | Soft 6 fr on the horn's tail; from the lane on the crop [18,26,64,64], slow drift; 'Mudna nahi!' 21.26; a to b (hand back over his shoulder) 21.90; b to c (he has got in) in by the car door 25.15; THE ONE MOVE: pull back 25.45 to 27.25, 1.56 to 1.00, log eased. |
| S1-08 | 27.45 | soft 8 fr | 27.32 to 31.85 | box_stop | S1-08a to S1-08b 27.62 (10 fr) | Soft 8 fr; the door shuts, b in on 27.95; her palm on the door HOLD to 30.55. Push 1.00 to 1.02, easing to a stop. |
| S2-01 | 30.55 | dissolve 1.3 s | 30.55 to 33.99 | box | S2-01a to S2-01b 33.05 (12 fr) | 1.3 s time dissolve on the same plate 30.55 to 31.85; 'Mummy! Aaj pehli salary aayi hai!' 31.45 to 33.87; she draws his plate back, in on the clink 33.45. Push continues 1.02 to 1.05. |
| S2-02 | 33.99 | hard | 33.99 to 34.49 | still | none | Hard on bell 3 33.99, locked, 0.5 s (konte). |
| S2-03 | 34.49 | hard | 34.49 to 40.87 | box | S2-03a to S2-03b 34.95 (10 fr) | Hard on the dong 34.49 (her rise under way); she laughs at herself 34.95; 'Ghanti baji toh laga... tum aa gaye.'; his 'Main nahi hoon, Mummy!'. Push 1.00 to 1.05. |
| S2-04 | 40.77 | soft 6 fr | 40.67 to 44.37 | box | S2-04a to S2-04b 42.00 (14 fr) | Soft 6 fr; the door open 40.72; the box taken 41.67; the hug in on 42.47, HOLD to 43.57. Push 1.00 to 1.03. |
| S2-05 | 43.57 | dissolve 0.8 s | 43.57 to 45.47 | box | none | 0.8 s years dissolve 43.57 to 44.37; the ring 43.57; cough 44.57; answer 44.82. Push 1.00 to 1.04. |
| S2-06 | 45.37 | soft 6 fr | 45.27 to 49.13 | box | none | Soft 6 fr (phone to her ear); 'two minutes mein meeting hai... tabiyat theek hai?'. Push 1.00 to 1.04. |
| S2-07 | 49.03 | soft 6 fr | 48.93 to 50.93 | box | S2-07a to S2-07b 49.30 (10 fr) | Soft 6 fr; the thermometer face down, in on the tap 49.63; HOLD to 50.63. Push 1.00 to 1.02. |
| S2-08 | 50.83 | soft 6 fr | 50.73 to 59.29 | s208 | S2-08a to S2-08b 56.49 (10 fr); S2-08b to S2-08c 57.79 (6 fr) | Soft 6 fr; 'Bilkul theek hoon, beta. Abhi so ke uthi thi.'; 'Achha. Main call back karta hoon.'; the line dies 56.29: THE ONE MOVE 1.02 to 1.11 on her face over 1.9 s; the smile goes 56.49; bell 4 57.79 her head to the door. |
| S2-09 | 59.19 | soft 6 fr | 59.09 to 63.39 | box_stop | S2-09a to S2-09b 60.72 (14 fr) | Soft 6 fr on her rise; nobody, a box on the mat; lift 60.39, set on the stack in on 61.19; HOLD to 62.59. Push 1.00 to 1.03, easing to a stop. |
| S3-A1 | 62.59 | dissolve 0.8 s | 62.59 to 65.89 | box | S3-A1a to S3-A1b 63.86 (10 fr) | 0.8 s years dissolve 62.59 to 63.39; dusk, the clock; the roti turns 64.19; bell 5 65.39. Push 1.00 to 1.10 toward her. |
| S3-A2 | 65.89 | hard | 65.89 to 69.89 | box | S3-A2a to S3-A2b 66.79 (15 fr); S3-A2b to S3-A2c 67.99 (15 fr) | Hard on the dong 65.89; SLOW 2 65.89 to 69.29: shoulders lift (b in by 67.29) and sink (c in by 68.49); box out 68.79, scooter 68.99. Push 1.00 to 1.06 toward the door. |
| S3-A3 | 69.29 | dissolve 0.6 s | 69.29 to 72.69 | still | S3-A3a to S3-A3b 70.69 (6 fr) | 0.6 s dissolve 69.29 to 69.89 (later that night); the scrape 69.69 to 70.59; the door shut in on the latch 70.89; HOLD on the box to 72.09. Locked. |
| S3-B1 | 72.09 | dissolve 0.6 s | 72.09 to 73.74 | still | none | 0.6 s dissolve on the same plate 72.09 to 72.69 (night to afternoon); chime 72.39; his voice note from 72.84. Locked. |
| S3-03 | 73.64 | soft 6 fr | 73.54 to 79.31 | box | S3-03a to S3-03b 76.40 (10 fr); S3-03b to S3-03c 78.69 (8 fr) | Soft 6 fr under his voice note; hope wakes 76.40; 'Kahin... khud toh nahi aa raha?' 76.55 to 78.76; phone down 78.84, the comb in on 78.96. Push 1.00 to 1.08. |
| S3-04 | 79.21 | soft 6 fr | 79.11 to 80.51 | box | S3-04c to S3-04a 79.71 (4 fr); S3-04a to S3-04b 79.88 (4 fr) | Soft 6 fr; the palm wipes the wool 79.31; the plate comes 79.71; it touches down in on 80.01. Push 1.00 to 1.03. |
| S3-05 | 80.41 | soft 6 fr | 80.31 to 82.53 | box | S3-05a to H-01a 81.58 (16 fr) | Soft 6 fr; the wait HOLD; the light dies gold to blue, her back sinks, in on 82.11 (16 fr, same plate). One push 1.00 to 1.11 toward her face. |
| S3-06 | 82.53 | hard | 82.53 to 83.01 | still | none | Hard on bell 6 82.53 (the measured onset; timing's 82.61 is 2 frames after the ding), locked. |
| S3-07 | 83.01 | hard | 83.01 to 91.01 | still | H-07 to S3-07f 85.46 (6 fr); S3-07f to S3-07g 86.79 (24 fr); S3-07g to S3-07j 87.81 (24 fr); S3-07j to E1-01a 90.11 (8 fr) | Hard on the thud 83.01; locked. Courier 83.91 to 86.44; the feet go, in on the box 85.66; the strip warms 86.79 to 87.59; the light dies to night 87.81 to 88.61 (F hold 88.29 to 89.61). E1-01 from 89.61 on the same plate: ringtone, her eyes move 90.11 (8 fr). |
| E1-02 | 91.01 | hard | 91.01 to 92.81 | box | E1-02a to E1-02b 92.41 (4 fr) | Hard on the second ring 91.01; the phone creeps on ring 3 92.41. Push 1.00 to 1.04. |
| E1-03 | 92.81 | hard | 92.81 to 95.61 | box | E1-03a to E1-03b 92.96 (8 fr); E1-03b to E1-03c 94.01 (18 fr); E1-03c to E1-03b 94.95 (15 fr) | Hard 92.81; 'S...' 93.23, 'Sau...' 94.61; SLOW 3: the hand lifts 94.01 to 94.61, comes down 94.95 to 95.45. Push 1.00 to 1.03. |
| E1-04 | 95.61 | hard | 95.61 to 98.61 | box_stop | none | Hard on the ring cut 95.61; the long hall, nobody; HOLD, push 1.00 to 1.02 easing to a stop by 97.61. |
| E2-01 | 97.61 | dissolve 1.0 s | 97.61 to 100.81 | still | E2-01a to E2-01b 99.21 (9 fr) | 1.0 s dissolve 97.61 to 98.61 (grey morning); the hand falls 99.21. Locked at E1-04's end framing. |
| E2-02 | 99.81 | dissolve 1.0 s | 99.81 to 103.01 | still | none | 1.0 s dissolve 99.81 to 100.81 (another day, noon). Locked. |
| E2-03 | 102.01 | dissolve 1.0 s | 102.01 to 106.01 | still | none | 1.0 s dissolve 102.01 to 103.01 (days later, dusk, she is gone); clock stops 103.51; 'Kitne duble ho gaye ho, beta.' 103.96 to 105.99. Locked. |
| E3-01 | 106.01 | hard | 106.01 to 107.91 | box | E3-01a to E3-01b 106.55 (10 fr) | Hard on 'beta' 106.01; her palm down the flat sleeve 106.55 to 106.88. Push 1.00 to 1.04. |
| E3-02 | 107.81 | soft 6 fr | 107.71 to 113.41 | box | E3-02a to E3-02b 111.13 (8 fr); E3-02b to E3-02c 111.42 (4 fr); E3-02c to E3-02b 111.85 (4 fr); E3-02b to E3-02c 112.12 (4 fr) | Soft 6 fr; 'Tumne kaha tha na... aake pehnunga.' 107.91 to 111.40; SLOW 4: palms lift, pat 111.55, lift, pat 112.25; HOLD her face to 113.31. Push 1.00 to 1.06. |
| E3-03 | 113.31 | soft 6 fr | 113.21 to 123.81 | zoom | none | Soft 6 fr; THE ZOOM OUT 113.31 to 123.81 over E3-03a in b in c (about 5.2x to 1x, log eased: slow, a little faster, slowest at the end); laugh 114.81; the plate pushed 117.3; bell 7 119.91; her hand out 120.1; 'Bajne do, beta. Tum khao.' 120.91 to 122.76; HARD to black on bell 8 123.81. |
