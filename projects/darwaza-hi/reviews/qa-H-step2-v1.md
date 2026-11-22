# QA: Darwaza Hook step 2 v1 (anim/H/H-step2-v1.mp4)

Builder's own QA by the reel-qa checklist (2026-11-22). Not an independent review.

## Verdict: PASS (0 critical, 0 major, 3 minor)

## Scripted
- ffprobe: 1080x1920, 30 fps, 180 frames, H.264; AAC 48 kHz stereo; 6.000 s (matches H-TIMING.md).
- Audio: decoded samples identical to the approved H-slideshow-v2.mp4 (max difference 0.0). -15.2 LUFS, peak -1.8 dB
  (the approved mix, unchanged).
- blackdetect: none. freezedetect: only 4.43 to 6.0 (H-04, locked by design).
- flicker_scan: 0 flash frames. dropout_scan: 0 suspect frames.
- Frame-difference profile: one spike at f108 (the planned hard cut, 3.60); the rest are drawing changes in the turn
  (largest f16, the rise) and the run, and the two join dissolves.
- Push: room in the H-01b hold drifts 0.23 to 0.33 px per frame (lamp) and 0.49 to 0.73 (table), one direction,
  no wobble; outside the masks every frame of a shot is the same plate.

## Frames
- Every frame of the talking shot: mouth strip every 2nd frame f18 to f95 at full size. 4 distinct shapes, no ghost,
  no double lip line, no patch edge, closed in both pauses (1.23 to 1.53, 1.77 to 2.07), never open more than 4 frames.
- Turn f7 to f22 and run f84 to f107: one drawing per frame, no blended pose frames. Run feet alternate
  (R, L at f91, R at f98, L slides at f104 to f105).
- Fall f106 to f129: glasses one sprite per frame, reflection under them, body change on the thud.
- Hands at full size: turn f13, f15, f16, f17 (5 digits each visible hand, bangles stay on her right wrist,
  picture-left); run f91, f98, f103, f105 (arms joined, feet on the tile, the slipping left foot with its skid mark);
  fall: her hand and bangles behind the glasses unchanged except the settle.
- Frame 0 (H-01a with the bell): clean, no mask seam.
- Continuity: table items, sweater, lamp, door identical through H-01 (H-01b's room under the mask); glasses end at
  the H-03b spot, which H-04 continues.

## Say-see
| time | words | on screen | verdict |
|---|---|---|---|
| 0.68 to 1.20 | Sourabh? | H-01b, S slightly parted, "Sau" rounded, "rabh" open | MATCH |
| 1.56 to 1.84 | (gasp, rising) | mouth opens 1.57 to 1.73 | MATCH |
| 2.08 to 2.80 | Aayi beta, | flap on syllables | MATCH |
| 2.92 to 3.42 | aayi! | flap until the join dissolve ends 3.17, then off screen over the run | MATCH |

## SFX on picture
| cue | time | picture | offset |
|---|---|---|---|
| bell 1 | 0.03 | H-01a, turn starts 0.30 (eyes) | by design |
| step 1 | 3.02 | left foot contact f91 (3.033) | +1 frame |
| step 2 | 3.27 | right foot contact f98 (3.267) | 0 |
| slip | 3.50 | H-02b f105 (3.500) | 0 |
| glasses hit | 3.64 | glasses touch f109 (3.633) | 0 |
| skid | 3.98 | glasses sliding f117 to f122 | 0 |
| thud | 4.08 | body settles f122 (4.067) | 0 |

## Minor
1. f16: the rise (e04 to e05) is the biggest single-frame change of the turn. Fix if he flags it: one more
   in-between between e04 and e05.
2. 1.45: the chair scrape plays while she is already risen (same as the approved step 1).
3. H-04 stays fully still: the finger-relax edit was dropped (it would pop or ghost).

## Good, keep
The fixed-mask method (nothing outside her moves), the alternating run, the glasses reflection that follows the bounce.
