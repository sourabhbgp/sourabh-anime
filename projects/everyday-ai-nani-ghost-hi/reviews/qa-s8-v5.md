# QA: out/s8-v5.mp4 (hook v12b to S8, 110.03 s), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: the new hook v12b (0 to 19.93 s), the three qa-s8-v4 fixes, and a
regression check of everything after the 26-frame (0.867 s) shift. Audio is approved: only its sync is judged.
Read `cues_v12b.py` and NOTES (v12, v12b, s8-v5). Measured per-frame luma and frame difference over all 3301 frames,
the audio envelope (10 ms) for every step, clink, bell and hit onset, and cross-correlated v5 audio and picture against
s8-v4. Evidence in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa8v5/`
(`zoom.jpg` f246 to 316 every 2nd frame; `eye.jpg` f300 to 323; `f/f305.png` the face frame full size; `jolt.jpg`;
`steps.jpg` f2814 to 2852; `lip1b.jpg`, `lip2.jpg` B8 mouths; `peeks_hit.jpg` peeks 1/2/3, R8d, R8v3; `luma.txt`;
`psnr.txt`; `sheet01-13.jpg`).

## 1. Verdict: PASS (0 critical, 0 major, 3 minor; no MISMATCH, no continuity break)

The hook does what the brief asks: one shadow flash, the steps and clink in near silence, a smooth eased zoom into the
gap, one soft flash with her face already there (dim, the milky eye the only bright thing), the bell 2 frames later on a
small jolt, then the J-cut ring into the morning. All three qa-s8-v4 fixes landed. Everything from 12.13 s to the end is
the s8-v4 picture and sound moved by exactly 26 frames, so every earlier sync, lip flap and SFX check carries over.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 11.30 to 12.13 | minor | everything moves | After the flash fades the camera stops: frames 339 to 363 differ only by grain (diff 0.5 vs 1 to 2 during the zoom). That is a 0.83 s still under the bell before the cut. Under the 1.5 s dead-still limit, and the bell carries it. | Optional: let the zoom keep creeping (for example 2.35 to 2.40) through to the cut. |
| 2 | 10.67 to 11.27 | minor | flash shape | The flash decay undershoots: frame mean goes 22.7 (before) to 34 (flash) to 18.8 at f323, then climbs back to 22.8 by f338. Watched at speed, the room seems to brighten again a little after the flash, a faint second swell. | Optional: end the decay at the pre-flash level (22.7) with no dip, or hold the dip to the cut. |
| 3 | 10.17 to 10.60 | minor | readability (taste) | Her face is seen for about 0.45 s (f305 to 318) and the eye is about 40 px wide at a 1080 width (`f/f305.png`). On a phone it reads as "an eye in the gap", the hair as a shape; the face itself barely registers. This is what was asked (dim, mostly shadow). | None needed. If Sourabh wants more face, raise the face from x0.4 toward x0.55, not the eye. |

## 3. Hook v12b and qa-s8-v4 fixes, checked

| Item | Status |
|---|---|
| One shadow flash only | **Yes.** The only hard luma pulses in the whole hook are f108 and f112 (3.60 s, flash 1, frame mean 51). Flash 2 (v4 f150 to 153) is gone; nothing else above diff 4 before f305. |
| Footsteps | Audio onsets 5.23, 5.78, 6.32, 6.86, 7.43, 7.93 vs cues 5.20 to 7.90: within 1 frame, rising. Unseen, behind the door (designed). |
| Bangle clink | Onset 8.40 vs cue 8.37 (1 frame). Off screen, behind the door (designed). |
| Slow eased zoom to the gap | Smooth over f246 to 304 (`zoom.jpg`): no jumps, per-frame diff 1.1 to 2.4 easing down to 0.75 at f304. Ends very close on the gap. Near silence under it: 8.52 to 10.18 measures mean -54.8 dB, max -30 dB: room tone, not digital silence. |
| ONE soft flash, face at once | **Yes.** f305 (10.167, the cue frame): frame mean 22.7 to 34.2 in one frame, no on/off pulses, decay to f323 (0.6 s). Her face is in the gap on f305, not before (f304 clean): hair, a shadowed face and the one bright milky eye (`f/f305.png`). |
| Bell 2 frames later with a jolt | Bell onset 10.23 = f307. Jolt frame diff 1.8 and 2.3 on f307 and f308, then settles. Small and clean, no punch-in. |
| J-cut ring into the morning | Hard cut f364 (12.133) to YA; the ring runs under it. Morning picture is s8-v4's (PSNR about 37 dB at the 26-frame offset, i.e. the same frames); morning audio cross-correlates at exactly 0.8666 s shift at 12.3, 14.5, 16.5, 19.0 s. |
| v4 #1: B8 on step 2 | **Fixed.** Step 1 onset 94.31 on N6d (cut in at f2818, 93.93); step 2 onset 94.81, hard cut to B8 at f2844 (94.800): he is at the door on step 2 (`steps.jpg`). |
| v4 #2: handle mismatch R8d vs R8v3 | **Fixed.** R8d (f3245 to 3252) now shows the lower leaf only, no handle; R8v3 keeps its handle at the right (`peeks_hit.jpg`). Nothing to flip. |
| v4 #3: peek 3 brightness | **Fixed.** Peek 3 median 8 to 9, the same as peeks 1 (8) and 2 (9). Window, floor patch and end door read. blackdetect still flags it (104.87 to 106.33, 107.17 to 108.43) only because she is not in it: peeks 1 and 2 escape the flag through her figure. |
| Hit frame-exact | Audio onset 108.44; R8v3 first frame f3253 (108.433). 0 frames. |

## 4. Regression after the shift

- Audio vs s8-v4, cross-correlated at 25, 45, 70, 88 and 100 s: shift 0.8666 s = 26.00 frames every time (corr 0.97
  to 0.99). Picture vs s8-v4 at the same 26-frame offset: identical (PSNR inf) from 20 s to 92 s and from 102 to 107 s;
  the differences are only where the fixes are (93 to 101 s: N6d/B8 timing; 108 to 110 s: R8d). So every line's lip
  flap, every slam, the S5 clink, S7 knock and every v4-checked SFX sits on its picture exactly as in s8-v4.
- B8 "Mummy...? ...Mummy..." (95.27 to 95.66, 96.86 to 97.34): mouth closed before the line, opens on the syllables,
  closes in the gap (`lip1b.jpg`, `lip2.jpg`). Same states as v4.
- dropout_scan suspects all map to v4's known ones minus 26 frames: f108 to 111 (flash 1), 2345 to 2347 (S7 blink),
  2634, 2654, 2663, 2664 (slam shakes), 3199 to 3201 (peek 3 drift). The hook's former f150 to 153 and 298 to 299 are
  gone with flash 2.

## 5. Say-see and SFX (hook; S2 to S8 unchanged from qa-s8-v4, minus 0.867 s)

| Time | Event | On screen | Verdict |
|---|---|---|---|
| 0 to 3.6 | door, creak, gust | D0 to D1, curtain | MATCH |
| 3.60 | flash 1 + thunder | the shadow on the wall | MATCH |
| 5.23 to 7.93 | six steps | the door, holding and creeping | MATCH (off screen, designed) |
| 8.40 | bangle clink | the gap, zoom starting | MATCH (off screen) |
| 8.4 to 10.17 | near silence | eased zoom into the gap | MATCH |
| 10.17 | soft flash | her face in the gap, the eye | MATCH, 0 frames |
| 10.23 | bell | jolt f307 | MATCH, 0 frames |
| 12.13 | ring continues | hard cut to the morning | MATCH |
| 94.31 / 94.81 | steps | N6d sitting up / B8 at the door | MATCH |
| 108.44 | hit | R8v3 f3253 | MATCH, 0 frames |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 110.03 s, 3301 frames.
- ebur128: -14.7 LUFS integrated, true peak -1.1 dBTP, LRA 19.1.
- blackdetect (d 0.2, pix_th 0.10): 56.73 to 60.20 (S5, as in v4), 97.77 to 97.97 (crack opening), 104.87 to 106.33 and
  107.17 to 108.43 (empty peek 3, see section 3), 109.47 to 110.00 (designed black). freezedetect: none.
- silencedetect (-45 dB, 1 s): 8.52 to 10.18 (designed near silence under the zoom, room tone at about -55 dB) and
  91.78 to 94.20 (Sourabh's designed silence after the diya).
- flicker_scan: 0 flash frames. dropout_scan: 14 suspects, all explained above.
- check_framing: ok (applies to the scene scales; the hook's 2.35 gap zoom is a deliberate push).
- Safe zones: the eye at about x 535, y 905 at f305, clear of every UI band.

## 7. Genuinely good (keep)

- The hook is cleaner with one shadow flash: the night now builds steps, clink, silence, zoom, and the eye lands once.
- The face being there on the very first lit frame (f305), with no build-up pulses, is a real jump.
- The bell 2 frames after the face, with only a small jolt, hits harder than a punch-in would.
- The near silence under the zoom is room tone, not dead air: the bell is the loudest thing in the hook.
- The 26-frame shift is exact for both picture and sound everywhere after the hook.
