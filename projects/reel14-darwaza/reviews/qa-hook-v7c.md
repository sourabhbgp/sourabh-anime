# Reel 14 Darwaza: hook v7c, builder's own QA (reel-qa)

Render: `video/hook/hook-v7c.mp4` (12.20 s, 366 frames, plan `director/PLAN-hook-v2.md`, audio `sound/hook/hook-v2.wav`).
Reviewer: the builder (not independent; an independent QA and the blind panel still come before Sourabh).
Method: every frame dumped (`video/hook/qa_v7.py` -> `video/hook/work/qa-v7c/`), every cut stepped 6 before to 12
after, per-frame phase-correlation motion scan, mouth crops per frame, safe-zone overlays, stems measured against cuts.

## 1. Verdict: PASS with 3 minors open (0 critical, 0 major)

Found and fixed on the way (drafts `hook-v7-draft1`, `hook-v7`, `hook-v7b`, deleted):
- Phone slide in H2 was see-through (blur sub-frames at partial alpha): now opaque phone + 35 % trailing ghost.
- H1c lips shut during the pants (f27 to 33; v6 QA #2 again): parted until 1.12.
- H2 tilt stepped 3.4 px/frame: now at most 2 px, one direction (v6 QA #5).
- H7: sliding H7c's arm out dragged its drawn smear and tore the door jamb (f231 to 234): now H7c as drawn, one
  55 % fade frame (234), the empty switch from 235 (plan timing).
- H1: the push (anchored left) carried Beta's photo into the right button column by 1.5 s: push now anchored right,
  the photo stays left of x 940 on every frame (the drawn photo reaches x 819 of 941, past the brief's 780).

## 2. Open issues

| # | Timecode | Severity | Category | What is wrong | Fix |
|---|---|---|---|---|---|
| 1 | 6.60 to 7.45 (H6c, f198 to 223) | minor | safe zone | The smallest boy's face sits in the right button column (x about 960 to 1060, y about 1020 to 1100); in H6a/b only his shoulder is in it. The approved H6c drawing has him at x 870 to 941 of 941 (the plan asked for left of 760), so no framing fixes it. He is running out of frame on "bhaag"; he is not the point of the shot. | Redraw H6c with the two near boys shifted about 120 px left, or accept (v6 QA #11 accepted the same). |
| 2 | 9.57 to 9.73 and 10.07 to 10.23 (H9, f287 to 294, f302 to 309) | minor | crossfade | The 8-frame hand crossfades (as the plan asks) show faint doubled fingers for about 3 frames mid-blend; at phone size the hand is about 60 px and it reads as a soft slide. | Accept, or hard-swap the hands on the frame (H9b at 291 on the slide sound, H9c at 306). |
| 3 | 11.20 to 12.20 | note | placeholder | The dissolve target is S1-H9-plate graded to bright afternoon (registered exactly, same camera): the real scene 2 frame replaces it. The light line under the door still glows in the placeholder. | Scene 2's first frame. |

Small notes, not issues: H6c redraws a few step edges (the plate is not pixel-identical under the boys, visible only
as a slight step-line change on the turn at 6.60); H4 F1's first two frames (f93, f94) are pixel-identical (the
accelerating follow starts from rest); H9 frames 277 and 278 identical (the 1 %/s push, by design).

## 3. Say-see

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.15 to 1.12 | (effort grunt, two pants) | H1a, H1b (drawn parted lips), H1c parted from 0.90 | MATCH |
| 1.14 to 1.55 | "Aa rahi hoon..." | H1c flap: closed 1.13 to 1.20, aa from 1.23, parted on the dips, cut at 1.55 | MATCH |
| 1.55 to 1.88 | "...hoon" | H2 her hand and the phone (off face, as planned) | MATCH |
| 2.84 to 3.66 | "...aa rahi hoon!" | H3c catch, H4 F1 mouth open calling, F3 gasp | MATCH |
| 4.36 | (winded breath) | H5 mouth open on the floor | MATCH |
| 4.95 to 5.27 | (ringer's laugh) | H6a/b, ringer open laugh, the near boys bobbing | MATCH |
| 5.27 to 7.41 | "Aa rahi hai! Bhaag, bhaag!" | ringer flap (closed grin / half / open laugh, per syllable, closed in the gaps); the near boys turn at 6.60 on the first "bhaag" | MATCH |

## 4. SFX on picture (stems `sound/hook/stems/v2/`, measured)

| Cue | Sound | Picture | Offset |
|---|---|---|---|
| bell from frame 0 | 0.00 | H1a | 0 |
| creak | 1.55 | cut to H2, hand on the armrest | 0 |
| phone drop | onset 1.94 | phone lands on the seat f58 (1.933), settle f59 | 0 to 1 frame |
| slap | 2.30 | H3b (land) f69 = 2.300 | 0 |
| catch | 2.74 | H3c (toe under the runner) f81 = 2.700 | 1 frame |
| knee knock | 3.44 | H4 F3 (knees on the tile) f104 = 3.467 | 1 frame |
| gasp | 3.66 | F3 mouth open | 0 |
| THUD | 4.000 | hard cut into H5 f120 = 4.000 | 0 |
| giggle J-cut, snap | 4.55, 4.90 | H5 still / hard cut to H6 f147 = 4.900 | 0 |
| bell STOP | 7.51 (stem drop at 7.53) | H7b finger off f226 = 7.533 | 0 to 1 frame |
| chappals | from 8.067 | soft cut into H8 (244 to 247), boys running | 0 |
| cut into silence | 9.20 | hard cut to H9 f276 = 9.200 | 0 |
| hand slide | 9.70 | H9a > H9b crossfade centred on f291 = 9.700 | 0 |
| young bell | 11.40 | inside the dissolve (11.20 to 12.20) | as planned |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264; AAC 48 kHz stereo; 366 frames = 12.20 s = `hook-v2.json` length_s 12.2. Audio
  sample-aligned with `hook-v2.wav` (cross-correlation offset 0 ms).
- blackdetect (d 0.05, pix 0.10): none. freezedetect (n 0.003, d 0.5): none. silencedetect (-45 dB, 0.5 s): none.
- `flicker_scan.py`: 0 flash frames. `dropout_scan.py`: 0 suspect frames.
- ebur128: -13.6 LUFS integrated, peak -1.7 dBFS.
- Motion scan: largest in-shot steps are the designed H5 jolt (f121 5.3 px, decaying) and the H8 pull (2.2 to 2.5
  px/frame, one direction); H2 at most 2 px/frame. No pop elsewhere.
- Safe zones: `video/hook/work/v7/safe-zones-v7c.png` and `qa-zones-h1.jpg`: photo clear; issue #1 only.
- Not done: a QuickTime end-to-end play (single render, not a join; every frame was decoded and looked at in strips).

## 6. Good, do not break

- Every cue lands within a frame of its picture event; the thud cut and the bell stop are frame exact.
- The phone visibly slides off her lap onto the seat (cut-outs from S1-H2a and S1-H2, gravity, lands on its sound).
- Real steps and the catch (three drawings), the four-drawing fall with the F3 hold, the H5 jolt now renders.
- The ringer's hand is on the same side in H6 and H7, the switch matches, no green shoulder, no hand in the soft cut.
- H9: the hard cut into silence, the slow push, the hand reaching and stopping.
