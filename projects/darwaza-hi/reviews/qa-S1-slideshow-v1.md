# QA: Darwaza Scene 1 step 1 v1 (anim/S1/S1-slideshow-v1.mp4 and HS1-joined-v1.mp4)

Builder's own QA by the reel-qa checklist (2026-11-22). Not an independent review. Step 1 = slideshow: pose dissolves
and no lip flap are expected at this step.

## Verdict: PASS (0 critical, 0 major, 3 minor)

## Scripted (both files)
- ffprobe: 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo. Scene 1: 1062 frames, 35.40 s (audio file 35.41 s, last 10 ms
  trimmed to the picture). Joined: 1227 frames, 40.90 s.
- Audio: Scene 1 = S1-mix.wav from its start; joined = H-mix.wav 0 to 5.50 then S1-mix.wav. Decoded against the
  source wavs: only AAC noise (rms 0.0008 to 0.0013), no offset. -15.2 LUFS, peak -1.8 dB in both; no silence over 1 s.
- blackdetect, freezedetect: none. flicker_scan: 0 flash frames. dropout_scan: 0 suspect frames (both files).
- Hook to Scene 1 seam (joined frames 160 to 170): consecutive frames identical (the Hook frames are rendered by
  anim/H/build_step2.py in the same encode; the first build decoded the Hook mp4 and left a 1.3-level brightness step:
  fixed). Hook part vs the approved H-step2-v1.mp4: mean difference 0.05 (codec noise).
- Motion: frame-difference spikes only at the dissolves and the pull back (peak 21 at 38.2 s, a smooth eased zoom, no
  reversal). Still frames only where designed: H-04 5.50 to 6.00 and the stop at 40.91.

## Frames
- Contact sheet at 2 fps (all of it) and every 4th frame of the time dissolve: the door stays in the same place from
  H-04 into S1-01; the cold floor warms into the golden hall.
- Every join: one 0.4 s dissolve, no uncovered strip, no pop. Pose swaps: 10 to 14 frame dissolves as the brief asks
  (double images for a few frames, replaced in step 2).
- The pull back (S1-07, every 5th frame 37.2 to 39.4): continuous, ends on the full plate before the join.
- Shortest shot S1-05 at 1.80 s; nothing under 1.5 s.

## Say-see
| time | words | on screen | verdict |
|---|---|---|---|
| 5.50 | Haan... ekdum naap ka bana hai. | H-04, then S1-01 feet (her heels up at his shoulders) | MATCH (off screen voice by design) |
| 8.78 | Wahan ki thand alag hoti hai, beta. | S1-02a, she spreads and pats the sweater | MATCH |
| 11.69 | (laughs) Mummy, wahan heater hai... | S1-02b, he holds it up, laughing | MATCH |
| 18.04 | Yahin rehne do. Aake pehnunga. | S1-03a, sweater on the chair, her face | MATCH |
| 22.95 | Jao, beta. Khoob bada banna... | S1-04, her close-up at the door | MATCH |
| 29.35 | Bas two-three saal, Mummy... | S1-06, him in the doorway | MATCH |
| 32.71 | (laughs) Mudna nahi! Jaate waqt peeche nahi dekhte! | S1-07, she waves from the door, he grins | MATCH |

## SFX on picture
| cue | time | picture | offset |
|---|---|---|---|
| fold / lift | 11.07 / 11.74 | S1-02 a to b 11.30 to 11.77 | in |
| chair | 17.78 | cut to S1-03 at 17.72 | 0 |
| horn | 20.78 | S1-03 smile swap 20.73 | 0 |
| clink 1 | 22.54 | S1-04 her bangles at his collar | 0 |
| bend | 27.13 | cut to S1-05 27.25 | +0.12 |
| clink 2 | 27.97 | S1-05 her hand on his head | 0 |
| wheels | 32.49 to 35.39 | S1-07 suitcase | 0 |
| car door | 37.01 | S1-07c fully in 37.00 | 0 |
| pull | 37.31 | the pull back starts | 0 |
| door shut | 39.61 | S1-08b fully in 39.61 | 0 |

## Minor
1. Pats (9.23, 10.51), the zip (21.40) and the door opening (22.10) have no visible action yet: step 2 drawn moves.
2. The S1-07 crop (1.56x of the plate, konte) is a little soft at full size; fine at phone size.
3. Note for the art step (not changed here, approved frame): S1-07a/b Mummy laughs with closed crescent eyes; the
   house rule is eyes open when laughing.

## Good, keep
The time dissolve on the matched door, one smooth camera move per shot, the single pull back as the scene's move.
