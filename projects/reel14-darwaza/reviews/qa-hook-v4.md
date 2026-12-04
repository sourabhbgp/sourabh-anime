# QA: video/hook/hook-v4.mp4 (builder's own reel-qa pass, 2026-12-04)

**Verdict: PASS with known limits** (0 critical, 0 major after fixes, 4 minor). Not an independent QA: the builder
checked it. Build notes and timing table: `video/hook/NOTES.md`.

## Scripted
| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo, 10.710 s (= hook-final.json length_s) |
| blackdetect, freezedetect (d=1.0 s) | none |
| flicker_scan / dropout_scan | 0 flash frames / 0 suspect frames (321 frames) |
| loudness | -13.9 LUFS integrated, true peak -1.8 dBTP; silencedetect: none |
| audio vs hook-final.wav (13:19:36, after sound QA) | lag 0 ms; thud onset 4.00 s = H5's first frame |

## Fixed during QA (v1 to v4)
| # | Issue | Fix |
|---|---|---|
| 1 | H1's lips moved from 0.15 on the grunt and pants; the words (1.14-1.88) fell almost all over H2 | H1 holds to 1.70 ("aa rahi" on her lips), H2 is a 0.3 s insert under "hoon" with the phone drop (1.72); grunt and pants capped to closed/parted lips |
| 2 | The fall read as three equal steps (7/8/9 frames) | 11/7/6 frames (long tip, then faster) + an accelerating camera follow down-left |
| 3 | H8 pull front-loaded (most of the move in the first second) | smooth ease, in motion at the soft cut, easing out at the end of the dissolve |
| 4 | H8 start: the running boys under the caption zone | start framed lower (door and lamp still lead); boys clear the zone in about 0.4 s |
| 5 | v3 may have muxed a half-written mix (sound QA rewrote the wav during the render) | v4 rendered after the wav was stable |

## Cuts (every frame, 4 before to 8 after)
H1>H2 1.70, H2>H3a 2.00 (3 frames before step 1), H3a>H3b 2.60 (3 frames before step 2), H3b>H4 3.20 (the trip),
H4 drawings 3.57 and 3.80, H4>H5 4.000 hard cut on the thud, H5>H6 4.90 hard cut on the snap, H6>H7 7.40 (pressing
drawing 3 frames), lift 7.50 (bell dead 7.51), H7>H8 6-frame soft cut 8.20-8.40, dissolve 9.70-10.71. All clean, no
uncovered strips, no pops; the soft cut is the plan's designed 6-frame blend.

## Say-see
| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.15-1.12 | (grunt, pants) | her face, lips closed or parted | MATCH |
| 1.14-1.68 | aa rahi | her face, lip flap from frame 35 | MATCH |
| 1.68-1.88 | hoon... | hand on the armrest, phone sliding (H2) | MATCH (speaker off face, her hand) |
| 2.84-3.66 | aa rahi hoon! | toe under the runner (H3b), then the fall with her mouth open (H4) | MATCH |
| 4.95-7.41 | [laugh] Aa rahi hai! Bhaag, bhaag! | ringleader's head turned to us, lip flap (closed grin / half / laugh) | MATCH |

## SFX on picture
creak 1.32 (H1, her hand on the armrest at lower left: minor, the push is seen in H2), phone 1.72 (H2 insert), step1
2.10 (heel lifting, H3a), step2 2.70 + catch 2.93 (H3b), gasp 3.66 (airborne H4b), thud 4.00 (cut), breath 4.36
(H5), snap 4.90 (cut), stop 7.51 (finger off at 7.50), run 7.63 (arm swinging away in H7, boys running in H8), moth
8.56 (moth at the lamp), scooter and crow (off screen, designed), young bell 10.16 (inside the dissolve).

## Minor, left as they are
1. **Fall still has a stepped feel (3 whole drawings).** It reads as one fast fall at phone size but you can see three
   poses; 1 to 2 in-betweens between H4b and H4c would make it fluid. No drawings invented (brief).
2. **H8 boys are cutouts of the approved drawing**: they recede in correct perspective with a running bob, but their
   legs do not cycle (frozen stride). At their size and speed it passes on a phone; a 2-pose stride would fix it.
3. **H2 phone and H6 laughing boys are held drawings** under camera moves (no part animation, per the no-part-warp
   rule). H7 holds 0.8 s on the lifted finger with only a 1.2 % push (the plan's "none, hold").
4. **Dissolve target is a placeholder:** the H8 clean plate in a bright-afternoon grade; its porch lamp still reads lit.
   Scene 2's real "years earlier" frame replaces it.

## Good, keep
Frame 0 = her face + the door (the hook); hard cut on the thud frame-exact; the press-then-lift swap on the bell stop;
the mouth pastes (no seams or boxes, head locked); the clean lane plate (no ghost of the boys or shadows).
