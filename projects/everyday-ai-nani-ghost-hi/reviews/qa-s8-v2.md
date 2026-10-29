# QA: out/s8-v2.mp4 (hook to S8, 109.5 s), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: every qa-s8-v1 fix, Sourabh's notes on s8-v1 (darker night, R8d
then R8v3 on the hit, peek 2 closer, peek 3 = same corridor minus her, diya out of the caption zone, steps with a
picture, lips closing on the m's, visible shuts) and readability of the new night grade (S5 to S8). Audio is approved:
only its sync is judged. I read `render_s8.py`, `grade_night.py` and the `mix_s8_v2` clock, pulled every frame from
94.5 s to the end, measured luma on every key region, diffed P8a/P8b/P8c art, and checked exact frame indices at the
hit with signalstats. Evidence:
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa8v2/`
(`peeks.jpg` peeks 1/2/3 side by side; `v1v2.jpg` s8-v1 vs s8-v2 at 85 s and peek 1; `b8.jpg`; `cutb8.jpg` the step
section; `shut1.jpg`; `r8.jpg` R8d to R8v3; `r8full.jpg` with safe-zone lines; `mouthstrip.png`; `sheet01-13.jpg`;
full frames in `f/`).

## 1. Verdict: FAIL (1 critical, 3 major, 3 minor; no MISMATCH)

Most v1 fixes landed (peek 2 closer, peek 3 a true edit of the same master, lips, shuts, R8d to R8v3 on the hit).
The new grade went too far for the peeks: her figure in peeks 1 and 2 is at luma 5 to 6 (0 to 255) on a 2 to 3
surround. On a phone at mid brightness the corridor is a black slot and she is not there. That is the reel's key
picture, so it blocks. The diya is still in the caption zone, the steps still play with no picture of steps, and the
bedroom door has lost its shape in S5 to S7.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 98.63 to 103.88 (peeks 1, 2) | **critical** | readability / key picture | Her figure is invisible at phone mid brightness. Measured on f3000 (peek 1): figure mean luma 5.7, 99th pct 21, the end door behind her 2.0. f3090 (peek 2): figure 5.6 (p99 24) on 3.0. Whole frame mean 3.6 to 3.9; blackdetect (pix_th 0.10) flags all of peek 1 (98.67 to 101.03), peek 2 (101.57 to 103.93) and peek 3 (104.37 to 107.93) as black. Two causes stack: the new P8 art is half as bright as v1's (P8a mean 9.6 vs 17.4), and `grade_night.py`'s toe (in 20 -> out 8, 10 -> 3) then crushes her pale sari and hair into the floor. In s8-v1 she read clearly (`v1v2.jpg`, third panel). Frames: `peeks.jpg`, `f/f3000.jpg`, `f/f3090.jpg`. | Make her the light source of the peek: the moon window and its floor pool plus her pale sari must survive the grade. Either skip `grade_night` on the P8 peeks (they are already graded in render_s8) or add a mask to the grade that keeps the window, the floor pool and her figure at their pre-grade level. Target on the phone frame: her sari and hair edges about luma 45 to 70 against a corridor of about 8 to 15, the window patch brightest. Keep the rest dark. Re-measure: figure mean at least 4x its surround and above 35. |
| 2 | 98.63 to 107.9, every peek | **major** | safe zone (not fixed from v1 #3) | The dead diya and its smoke still sit at about y 1660 to 1830 in peeks 1 and 2 (bowl about y 1810), inside the bottom 420 px caption zone. In peek 3 (zoom 1.18) the bowl is cut by the frame bottom (`peeks.jpg`, right). The render still frames every peek at cy 1280 in drawing px, so the bowl (drawing y about 2400) maps to about y 1800. | Frame the peeks lower in the drawing so the bowl lands at y 1350 to 1450: cy about 1700 (drawing px) at zoom 1.0, with the push adjusted. Or move the bowl up in P8a and edit P8b/P8c from it. Use the same position in all three peeks. |
| 3 | 94.83 to 95.93 | **major** | SFX with no cause / staging (v1 #4 not fixed) | The two barefoot steps (audio onsets f2855 = 95.17 and f2870 = 95.67) now play over S7's last frame: him still lying in bed, looking at the door, with a slow push (`cutb8.jpg`). Footsteps over a boy lying still read as someone else walking in the house. Then a hard cut at f2878 (95.93) puts him at the door. No frame shows him stepping. | Cut to the B8 wide at about 95.1, before step 1. That wide already shows his bare feet on the floor (f2878). Give each step a swapped pose (one foot lifting, then landing on 95.17 and 95.67) as edits of B8, then push in for the whisper. Alternative: a tight insert of his bare feet stepping onto the moonlit floor on each step, then the wide. |
| 4 | about 57.6 to 94.8 (S6, S7 bed wide) | **major** | readability (the door) | The bedroom door has lost its frame and panel lines. Only the handle and the threshold glow read. Compare `v1v2.jpg` panels 1 and 2 (85 s): in v1 the frame, two panels and hinge plates read; in v2 the door is a black hole on a black wall. The S7 slams shake the whole frame, but with no door edges on screen a viewer barely sees what is being hit. Sourabh asked for the door to still read. | Exempt the door's outline from the toe: keep the frame edges and panel bevels at about luma 12 to 20 (a thin cold rim from the moon) and let the threshold glow light the bottom 15 to 20 percent of the leaf. Keep the wall darker than the door edge. |
| 5 | 107.63 to 107.90 (R8d) | minor | readability | R8d (the door closing from his POV) is luma about 2 (full range) with only the handle visible for 8 frames. It reads as "black, then her". The door-closing beat is carried by the sound only. | Lift R8d's leaf edge and the handle by the same rim as fix #4. Low priority: the hit works anyway. |
| 6 | 107.93 (cut to R8v3) | minor | continuity check | R8d shows the handle on picture-left (his door: handle left, hinges right, as in B8). R8v3 shows a lever handle at the picture-right edge, beside her. If R8v3 is meant as the same door from his side, the handle has flipped sides. On a 1 s scare hold almost nobody will track this. | Confirm what R8v3's door is meant to be. If it is his door from his side, mirror the handle to her left or crop it out of R8v3. |
| 7 | 96.0 to 107.6 | minor | framing (carried over from v1 #10) | B8's push still puts his body across most of the frame width. It was accepted as a deliberate tension push. | No change; Sourabh's taste call. |

## 3. qa-s8-v1 fixes and Sourabh's notes, checked

| Item | Status |
|---|---|
| v1 #1 / note: peek 2 clearly closer | **Fixed in the drawing.** P8b is an edit of the P8a master (pixel diff confined to her region, x 613 to 1275). She is about 1.5x taller (y 520 to 940 in peek 1, y 480 to 1100 in peek 2) and her feet are lower. Only visible once #1 is fixed. |
| v1 #2 / note: peek 3 = same corridor without her | **Fixed.** P8c differs from P8a only inside her region (0.6 percent of pixels). Same window, same end door. |
| v1 #3 / note: diya clear of the caption zone | **Not fixed** (#2). |
| v1 #4 / note: steps with a picture | **Not fixed** (#3): the picture is now him in bed, not a step. |
| v1 #5: hit frame-exact | **Fixed.** Exact frame index via signalstats: n 3237 is R8d, n 3238 (107.933) is R8v3. The hit's audio rises in the f3237 window (107.90 to 107.93): R8v3 lands +0.5 to +1 frame after the onset. The S7 to S8 join (n 2842 to 2846) shows no doubled frame. |
| v1 #6 / note: lips close on the m's | **Fixed.** Line 1: closed f2882 to 2884 (M), open f2885 to 2888, closed f2889 to 2890 (mm), open f2891 to 2897, closed from 2898. Line 2: closed to f2932, open 2933 to 2934, closed 2935 to 2936, open 2937 to 2947, closed from 2948 (`mouthstrip.png`, `s8-v2-mouths.txt`). |
| v1 #7 / note: visible door shuts | **Fixed.** Peeks 1 and 2 end with the leaf's dark edge sweeping in from the right over 4 frames, then about 3 frames of black, then B8 (f3024 to f3031, `shut1.jpg`). Reads as the door closing. |
| v1 #8: two closing motions in peek 3 | **Fixed.** The crack now narrows, then R8d takes over with one eased pan. |
| Note: R8d then hard cut on the hit to R8v3, about 75 percent of frame, one milky eye | **Landed.** R8d f3230 to 3237, hard cut at f3238. She fills about 85 percent of the frame width (a bit more than 75 percent, fine). One milky eye at about (800, 790), the brightest thing on screen, clear of the right UI band (x < 940). Hair through the face. The jolt and the push-in work. |
| Note: the whole night much darker | **Landed, overshot** in the peeks (#1) and on the door (#4). His face reads in S6, S7 and B8 (eye whites and skin lit, `b8.jpg`, `f/f2940.jpg`). The phone screen, the threshold glow and the R8v3 eye read. |

## 4. Say-see (S8)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 94.83 to 95.93 | two steps (95.17, 95.67) | S7's last frame, him lying in bed, slow push (#3) | MISMATCH-adjacent: steps with no stepping picture (major #3) |
| 95.93 | (cut) | B8 wide: him at his door, barefoot, hand on the handle | MATCH |
| 96.09 to 98.33 | BETA [whispering] "Mummy...? ...Mummy..." | B8 pushing in to his face, lips closing on each m | MATCH |
| 98.67 | latch, creak | crack opens over 0.35 s | MATCH (picture unreadably dark, #1) |
| 98.98 to 100.98 | peek 1, drone rising | P8a, her far at the end door: luma 5.7 (#1) | MATCH timing, not readable |
| 100.98 | soft shut | edge sweep, black, B8 | MATCH |
| 101.53 to 103.88 | peek 2, clink 102.73 | P8b, her closer, 1.5x: not readable (#1) | MATCH timing, not readable |
| 103.88 | fast shut | edge sweep, B8 | MATCH |
| 104.33 to 107.63 | peek 3 empty, drone drops, relief breath 106.2 | P8c: same corridor, empty; look-around drift, settle on the breath | MATCH |
| 107.63 to 107.90 | door closing | crack closes, R8d with an eased pan | MATCH (dark, #5) |
| 107.90 | ONE hit | R8v3 at f3238 (+0.5 to +1 frame) | MATCH |
| 108.97 to 109.5 | ring-out, black | black | MATCH |

## 5. SFX (S8)

| Cue | Audio onset | Picture | Offset |
|---|---|---|---|
| step 1 | f2855 (95.17) | none: him lying in bed | n/a (#3) |
| step 2 | f2870 (95.67) | none | n/a (#3) |
| whisper 1 | f2883/2884 | mouth opens f2885 after the M closure | +1 (by design) |
| whisper 2 | f2931/2932 | mouth opens f2933 | +1 (by design) |
| latch and creak | f2960/2961 | crack opening from f2960 | 0 |
| soft shut | about f3029 | edge sweep f3025 to 3028 | within 2 |
| clink | f3082 (102.73) | far, unseen: none needed | n/a |
| relief breath | f3186/3187 (106.2) | camera settles | MATCH |
| door closing | f3229 (107.63) | R8d starts f3230 | +1 |
| hit | f3237 (107.90) | R8v3 f3238 | +0.5 to +1 |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 109.51 s, 3285 frames.
- ebur128: -14.8 LUFS integrated, true peak -1.3 dBTP, LRA 18.1.
- blackdetect (d 0.2, pix_th 0.10): 57.60 to 61.07, 98.67 to 101.03, 101.57 to 103.93, 104.37 to 107.93, 108.97 to
  109.47. Only the last one is the designed black. The three peeks register as black frames (#1). freezedetect:
  none. silencedetect (-45 dB, 1 s): none.
- flicker_scan: 3285 frames, 0 flash frames. dropout_scan: 16 suspects: f108 to 111, 150 to 153, 298 to 299 (hook,
  known), f2372 to 2374 (S7 blink, designed), f2681, 2690, 2691 (S7 slam shake, designed). None in S8.
- Safe zones: B8 face and hands clear; the R8v3 eye at about (800, 790), clear; the diya fails (#2).

## 7. Genuinely good (keep)

- R8d then a hard cut to R8v3 on the hit: the milky eye is the brightest thing in the night and the scare lands. Keep
  this exact cut, the jolt and the 1 s hold.
- P8b and P8c built as edits of one master: the corridor is truly identical; only she changes.
- The m closures in both "Mummy" lines, and the B8 push onto his frightened face (it reads in the dark).
- The shut sweeps on peeks 1 and 2, and peek 3's look-around drift settling on the relief breath.
- The darker night works in the bedroom: his face, the phone screen and the threshold glow are the only lights and
  it feels like horror. Only the peeks and the door outline need to come back up.
