# QA: Darwaza Scene 2 step 1 v1 (anim/S2/S2-slideshow-v1.mp4 and HS12-joined-v1.mp4)

Builder's own QA by the reel-qa checklist (2026-11-22). Not an independent review. Step 1 = slideshow: pose dissolves
and no lip flap are expected at this step.

## Verdict: PASS (0 critical, 0 major, 3 minor)

## Scripted (both files)
- ffprobe: 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo. Scene 2: 971 frames, 32.37 s. Joined: 2198 frames, 73.27 s
  (reel 0 to 73.28).
- Audio: Scene 2 = S2-mix.wav unchanged (rms vs the wav 0.0006, AAC noise). Joined = H-mix to 5.50, S1-mix to 40.78,
  S1-tail to 40.91, S2-mix (the audio/S2 recipe, each file placed at its reel time; the listen file's 20 ms drift is
  not copied). Every section matches its source (rms 0.0006 to 0.0013), cross-correlation lag 0 samples in Scene 2.
  -15.4 / -15.3 LUFS, peak -1.9 / -1.8 dB; no silence over 1 s.
- blackdetect: none. freezedetect: Scene 2 none; joined only 4.43 to 6.10 (the Hook's approved H-04 hold).
- flicker_scan: 0 flash frames; dropout_scan: 0 suspect frames (both files).
- Seams in the joined file: Hook to Scene 1 identical frames; Scene 1 to Scene 2 a smooth run (S1-08's push easing
  out, then the time dissolve), no step.
- Motion: frame-difference spikes only at dissolves and the S2-08 push. Still frames only 69.31 to 69.48 (S2-08 held
  after its push, as konte says, before the join) and the eased stop at 73.28.

## Frames
- Contact sheet at 2 fps (all) and every 4th frame around the bell: the time dissolve keeps the room still (S2-01a
  registers on S1-08b within 0.1 px; S2-01's push starts at S1-08's end framing); the bell box is clean from bell 3 to
  the dong; S2-03 arrives on her laugh.
- Every join one dissolve, no uncovered strip, no pop. Pose swaps 10 to 14 frames (double images, replaced in step 2).
- S2-08: the slow push lands on her face after the line dies; b (smile gone) and c (head to the door) on time.

## Say-see
| time | words | on screen | verdict |
|---|---|---|---|
| 41.06 | Mummy! Aaj pehli salary aayi hai! | S2-01, she beams on the phone | MATCH (his voice on the phone) |
| 44.89 | (laughs softly) Ghanti baji toh laga... tum aa gaye. | S2-03, half risen, laughing at herself | MATCH |
| 48.53 | (laughs) Main nahi hoon, Mummy! Parcel hai, maine bheja hai. | S2-03 then the courier at the door | MATCH |
| 55.87 | Mummy, two minutes mein meeting hai... tabiyat theek hai? | S2-05 then S2-06, eyes on the thermometer | MATCH |
| 61.93 | Bilkul theek hoon, beta. Abhi so ke uthi thi. | S2-08a, the sweet lie | MATCH |
| 65.56 | Achha. Main call back karta hoon. | S2-08a, then the line dies | MATCH |

## SFX on picture
| cue | time | picture | offset |
|---|---|---|---|
| plate | 43.01 | S2-01b in (his plate drawn back) | 0 |
| bell 3 / dong | 43.91 / 44.41 | the bell box, clean | 0 |
| chair | 44.59 | heard over the bell box; she is half risen at 44.89 | +0.30 (off screen cause) |
| door open | 51.02 | S2-04 the open door at 51.07 | 0 |
| box take / hug | 51.97 / 52.77 | S2-04 a to b, in on the hug | 0 |
| ring / answer | 54.42 / 55.62 | S2-05, the phone on the table | 0 |
| thermometer | 60.63 | S2-07b in (face down) | 0 |
| call drop | 67.38 | S2-08 the push starts | 0 |
| bell 4 | 68.88 | S2-08 b to c, her head to the door | 0 |
| door open 2 | 69.66 | S2-09 the open door at 69.68 | 0 |
| box set | 71.78 | S2-09b in | 0 |

## Minor
1. S2-02 is 1.18 s, under the 1.5 s floor: the audio plan gives it 0.58 s; held longer it would push her laugh off
   screen. Flag for Sourabh.
2. The chair scrape (44.59) is heard over the bell box, before we see her risen (reads as off screen).
3. No bell box tremble (konte's 2 px on each tone) and no in-between moves yet: step 2.

## Good, keep
The same-plate time dissolve out of Scene 1, the comparison cameras (wide, medium, door) repeating exactly, the one push.
