# QA: hook-test-v9.0.mp4 (2026-10-27)

Independent QA (reel-qa skill). Render `out/hook-test-v9.0.mp4`, spec `hook-test/HOOK-TEST.md` (+ v9.0 note: K1..K8 and
P1..P4 as whole panels), clock `hook-test/cues.json` (9.567 s, 287 frames), code path `render_hook.py` FULLKP. Frame N =
N/30 s, 0-based. All 287 frames dumped; every frame from 2.20 to 6.37 s looked at (contact strips at 1x and 2.5x, full
size at every key change), jamb edges and room shift measured per frame, audio envelope at 10 ms around every event.
Frame sheets: `reviews/qa-v9.0-frames/`.

## 1. Verdict: FAIL (0 critical, 4 major, 5 minor)

FAIL on more than 3 majors. All four majors have one root: every key change in the grab and the peek is a **2-frame
whole-frame crossfade** (`render_hook.py` FULLKP: `prev * (1 - w) + frame * w`), written for "same room" panels. Where two
drawings differ in pose, size or position, the in-between frames show two hands, two heads or two eyes. The lightning,
the rush, the hit, the black, the rewind and the card are clean.

## 2. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 4.30 to 4.33 s (f129, f130) | **major** | transition / double exposure | P2 -> P3 crossfade: P2's head (eye at x about 430) and P3's head (eye at x about 750, larger) are both on screen: **two heads and two glowing eyes side by side**, and f129 is the lightning flash, the brightest and most-seen frame of the peek. Then the head has jumped 320 px right in 3 frames. Frame: `qa-v9.0-frames/f128-131-double-head-P2-P3.png`. | Hard cut P2 -> P3 on the flash frame (f129 = P3 lit, no blend). Better: put the P3 head where P2's was (shift/scale P3 so the eye moves at most about 60 px) so it reads as one head leaning out, not a jump. |
| 2 | 4.80 to 4.83 s (f144, f145) | **major** | transition / double exposure / ghost rule | P3 -> P4 crossfade: P3's eye and P4's tilted eye are 35 to 40 px apart, so for 2 frames she has **two milky eyes**, right on "Be" of "Beta...". Sourabh's look rule is one eye showing. Frame: `qa-v9.0-frames/f143-146-two-eyes-P3-P4.png`. | Hard cut P3 -> P4 (or align P4 so its eye sits on P3's eye and only the head angle changes). |
| 3 | 4.03 to 4.10 s (f121, f122) | **major** | cut / hand continuity | K8 -> P1 is not the hard cut the brief describes: it is the same 2-frame crossfade, so the big fist and the slim P1 hand are on screen together (f121, f122). And P1 is not a closer drawing for the hand: the jamb grows (54 -> 80 px wide, room shifts 154 px up, 74 px right) but **the hand shrinks to about half** (K8 fingers about 120 px tall each, reach about 380 px; P1 fingers about 70 px, reach about 190 px), the heavy sleeve arm becomes a bare thin wrist and the bangles go from 2 to 4 and drop about 200 px. Reads as a different hand. Jamb left edge holds (x 54 -> 51: good). Frame: `qa-v9.0-frames/f120-123-K8-P1-hand-shrinks.png`. | Make it the hard cut (no blend at `j4`). Then either scale P1..P4 so the hand matches K8 (fingers within about 10%), or end the grab on a drawing whose hand is P1's size. Keep the bangle count the same across K and P (redraw or paint out). |
| 4 | 2.47 to 2.83 s (f74, f76, f77, f79, f80, f82, f83, f85) | **major** | transition / hand anatomy | K1 to K5 change every 3 frames and 2 of every 3 frames are blends: f79/f80 show two open hands overlaid (10 fingertips), f82 shows K4's raised finger over K5's grip, f85 K4's nails over K5's knuckles. During the first 0.4 s of the grab the hand is a ghost double exposure about two thirds of the time; at full size it reads as extra fingers. Frame: `qa-v9.0-frames/f79-86-K-dissolves-ghost-hands.png`. | Hard cuts between K panels (on twos: each drawing 2 to 3 clean frames). If a softening is wanted, blend 1 frame at most and only where the hands overlap closely (K5 -> K6 -> K7 are close enough). |
| 5 | 2.43 to 4.00 s (f72 -> f75, f82 -> f83, f108 -> f111) | minor | background stability | Each K panel carries its own room: room region (x 780 to 1080, y 200 to 1100) jumps about 10 px vertically when K1 arrives, the jamb shifts 5 to 7 px left in K4 (f83 to f85, edges 62/113 vs 67/120) and 13 px left at K8 (f110, 54/108), the room 9 to 10 px at K8. Dark (luma about 11) so faint at 1x, but it is the room shaking under a held shot. | Register K1..K8 rooms to K1 (shift each panel so the jamb edges and the lamp land on the same pixels, as done for the jamb across K8 -> P1). |
| 6 | 1.83 to 2.40 s (f55 to f72) | minor | room / residue | The "empty" J room is not empty: at 5x gain a dim hand, arm, hair and a bangle sit beside the jamb (x 50 to 270, y 600 to 1200), rising with the room. Barely visible at 1x, visible at 2.5x (bright phone, dark room). Frame: `qa-v9.0-frames/f54-72-room-residue-5x.png`. | Use a truly clean J room (paint out the residue), or make the dim presence a choice and write it into HOOK-TEST. |
| 7 | 2.43 s (f73, f74) | minor | spec / taste | K1 is a full open hand (5 digits, palm out) fading in over 2 frames, not "tips appear". The creep of fingers coming round the edge is lost; the hand arrives whole. | Either a K0 with just 2 to 3 fingertips for 3 to 4 frames, or note the change in HOOK-TEST. |
| 8 | 4.10 to 6.37 s | minor | ghost look | The eye reads as a glowing blue orb with a halo and a specular dot (strongest in the rush f185 to f190). LEARNINGS: "milky WHITE eyes (no iris, not glowing)". | Drop the halo/bloom, desaturate the eye to grey-white; keep the specular dot small. |
| 9 | doc | minor | stale doc | HOOK-TEST still describes v8.7 (K hand cut-outs on the J room, scale 0.92, "K8 -> P1 hard cut" vs the 2-frame dissolve actually in code; the timeline table says grip 3.43, peek 4.23, line 4.53, rush 5.97). | Rewrite the Picture section and the table for v9 (`cues.json`: K1 2.43, K5 2.83, K6 3.10, K7 3.40, K8 3.63, P1 4.03, P2 4.17, P3 4.30, P4 4.80, rush 6.03, hit 6.17, black 6.37). |

## 3. Cuts and transitions 2.3 to 5.2 s (every frame looked at)

| cut | frames | blend? | jamb x (left/right edge) | verdict |
|---|---|---|---|---|
| J room -> K1 | f72 -> f74 | 2-frame fade | 68/117 -> 67/117 | OK (room +10 px, issue 5) |
| K1 -> K2 -> K3 -> K4 | f76, f79, f82 | 2-frame crossfade | 67/120 | double hands (issue 4) |
| K4 -> K5 | f83 -> f86 | 2-frame crossfade | 62/113 -> 66/120 | jamb 5 to 7 px jump, K5 fingers about 15% fatter than K4; ghost nails f85 |
| K5 -> K6 -> K7 | f93, f103 | 2-frame crossfade | 67 to 70/120 | clean (close drawings) |
| K7 -> K8 | f109, f110 | 2-frame crossfade | 67/121 -> 54/108 | jamb 13 px left, minor |
| K8 -> P1 | f121, f122 | 2-frame crossfade | 54/108 -> 51/131 | issue 3 |
| P1 -> P2 | f125, f126 | 2-frame crossfade | 51/131 | OK (eye fades in) |
| P2 -> P3 | f129, f130 | crossfade on the flash | 49/130 | issue 1 |
| P3 -> P4 | f144, f145 | 2-frame crossfade | 119/124 (push) | issue 2 |

No black bars, no uncovered strips, no frame with the jamb missing. The 4% push drifts the jamb right smoothly (x 122 to
105 by f180).

## 4. Hands at full size

- K1 to K3: one left hand, palm out, thumb on picture right, 4 fingers + thumb, long dark nails, 2 to 3 red bangles: correct.
- K4: 4 visible fingers (one up, three gripping with nails at the edge). K5 to K8: backs of the fingers (accepted by
  design), knuckle rows read as 4 fingers + thumb tip on top; bangles 2 to 3.
- P1 to P4: 4 fingers wrapped on the jamb (index nail at the top), thumb hidden behind the jamb: plausible. 4 bangles,
  a thin bare forearm: does not match K8 (issue 3).
- No extra or missing digits in any single drawing; the extra fingers come only from the blends (issue 4).

## 5. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 4.76 to 5.36 (voice heard; cue `line` 4.60, the file has its lead) | "Beta..." (whisper; "Be" 4.76 to 4.90, "ta" 5.00 to 5.36) | P3 then P4 (head tilt lands on "Be"); mouth not on screen (spec: voice in your head) | MATCH (but the two-eye frames f144/f145 sit on "Be", issue 2) |

## 6. SFX / sound table

| cue | time | visual event | offset |
|---|---|---|---|
| thunder 1 (far) | 0.00 to 0.08 | strike 1, f0 lit | 0 |
| thunder 3 (mid) | crack 0.37 to 0.43 | flash f11 (0.367) | 0 to +1 frame |
| thunder 4 (close) | crack 1.09 to 1.12 | flash f32 (1.067) | +1 frame |
| peek thunder (soft) | onset 4.30, -18 dB by 4.35, gone by 4.60 | P3 flash f129 (4.30) | 0; ends before "Be" (4.76) |
| hit | onset 6.16 (10 ms window -45 -> -11 -> -3) | f185 (6.167), last rush frame, 5x eye | 0 |
| hit cut dead | 6.37 (-34.5 dB gap) | black f191 (6.367) | 0 |
| laugh x3 | from 6.38 | black, rewind, card | -11.3 / -18.5 / -25.0 phone: steps down |
| tail | 9.30 -27 -> 9.54 -45 | card | fades, no click |

`measure_hook.py`: "Beta" -15.1, hit -6.4 (**+8.7 over "Beta"**, rule 8), loudest thunder -13.5 (**+7.2**, rule 6),
gap before the hit -45.3 full band. No music, no synthesized whoosh/creak/stinger. All sound rules hold.

## 7. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 9.566 s, 287 frames (= cues.json 9.567).
- blackdetect: 0.67 to 1.07, 1.40 to 2.43 (dark holds and the dark J room), 6.37 to 7.37 (designed black), 8.37 to 9.53
  (card on near-black): all designed.
- freezedetect: none. flicker_scan: 2 frames, 1.067 (close strike, designed) and 8.20 (f246, the reversed close strike in
  the rewind, designed). dropout_scan: f1, f2, f11, f12, f13, f36, f246: all lightning pulses or the rewind strike.
- ebur128: -14.9 LUFS integrated, LRA 14.6 LU, true peak -1.4 dBTP. silencedetect (-45 dB, 1 s): none.
- check_framing.py / safe-zone sheet: skipped (no STORYBOARD). By hand: nothing that matters above y 230 (hair top) or
  under y 1500 (saree, bed); right band x 940+ y 900 to 1500 only hair edge; fingers reach 190+ px so a 48 px side crop
  keeps them. Frame 0: lit room with her in the doorway, a good preview.
- Card: "3 din pehle..." Latin, white bold, centred (y about 950), f251 to f286 = 1.2 s, no em-dash.

## 8. What is good (do not break it)

- The room strikes 0 to 1.8 s: frame 0 lit, she holds in each dark frame, moves only on a flash, leaves in the dark;
  the H -> J room change is a hard cut inside the darkest frame.
- The whole-panel grab reads at once: palm out, the turn, the grip on the jamb, the squeeze; the jamb's left edge sits
  at x 51 to 70 the whole time, so "the edge of your phone" stays put.
- The peek flash (f129 room luma 12.6 -> 27, dip, 23, settle) now reads as lightning, with its thunder on the same frame.
- The rush: 4 accelerating frames, the hit on f185 to the frame, sharp 5x eye, shake, cut dead into black; levels clear
  every rule. Rewind and card clean.
