# QA: hook-test-v9.1.mp4 (2026-10-27, re-QA of v9.0)

Independent QA (reel-qa skill). Render `out/hook-test-v9.1.mp4`, same clock as v9.0 (`cues.json`, 9.567 s, 287 frames).
All 287 frames dumped and diffed against v9.0; every frame from 2.30 to 5.20 s looked at (strips at 1x, 2x and 2.5x gain,
full size at every key change); jamb edges per frame (rows 240 and 380); room shift by phase correlation on the wall
only (x 850 to 1080, y 150 to 800, no hand in it). Frame sheets: `reviews/qa-v9.1-frames/`. Previous report:
`qa-hook-test-v9.0.md`.

## 1. Verdict: FAIL, on one item (0 critical, 1 major that is a continuity break, 6 minor)

v9.0's four crossfade majors are fixed: there are no double hands, heads or eyes left. The one blocker is a held item,
the K8 -> P1 cut (4.03 s). It is now a clean hard cut, but it changes the hand, the sleeve and the bangles, and the
rubric fails any continuity break. Everything else passes. If Sourabh accepts the hand change as a cut to a new drawing,
this render passes.

## 2. v9.0 issues re-checked

| v9.0 # | what | v9.1 | status |
|---|---|---|---|
| 1 | P2 -> P3 double head on the flash (f129, f130) | f128 P2 -> f129 P3 lit, one head on every frame | **fixed** (the jump is graded below) |
| 2 | P3 -> P4 two eyes (f144, f145) | f143 P3 -> f144 P4, one eye on every frame | **fixed** |
| 3 | K8 -> P1 crossfade | hard cut f120 -> f121, no blend | **fixed** as a cut; the hand change is held (item A) |
| 4 | K1..K5 ghost hands | hard cuts at f76, f79, f82, f85, f93, f102, f109; K1 fades in over the clean room f73 to f74 (one hand only) | **fixed** |
| 5 | room and jamb jumps | jamb left edge x 66 to 68 on every K and P frame (v9.0: 51 to 70); right edge 119 to 121 through K, 147 in P. Room (wall only) within about 3 px y through K1..K8; x moves -3 -> +4 at K7 -> K8 (f109) | **fixed** for the jamb; a 7 px x shift of the far wall at K8 remains (minor 5) |

## 3. Issues now

| # | timecode | severity | category | what is wrong | exact fix | blocks? |
|---|---|---|---|---|---|---|
| A | 4.03 s (f120 -> f121) | **major, continuity break** | hand / costume at a cut | The cut itself is clean and the jamb's left edge holds (x 67 -> 67). But it is plainly a different hand: K8 is a big fist (fingers about 120 px tall, reach about 380 px) **in front of** the jamb, with a loose saree sleeve on the forearm and **2 thick red bangles**. P1 is a slim hand about half the size whose fingers lie **to the right of** the jamb, with a bare thin forearm and **3 to 4 thin bangles** about 200 px lower. The jamb also gets about 26 px wider (right edge 121 -> 147) while the hand shrinks, so it does not read as a closer shot. Frame: `qa-v9.1-frames/f120-121-K8-P1-hand-bangles.png`. | Best: redraw or paint P1..P4's hand to match K8 (2 thick bangles, the sleeve edge, fist size within about 15%). Cheaper: scale P so the hand matches, and repaint the bangles to K's two. Or Sourabh accepts it as a cut to a new drawing (then write it into HOOK-TEST's Exceptions). | **Yes**, by the rubric (any continuity break), unless Sourabh accepts it |
| B | 4.30 s (f128 -> f129) | minor | staging | P2 -> P3: her head jumps about 430 px right (eye x about 390 -> 820) and grows. As a hard cut on the lightning frame it now follows the hook's own lightning rule (she moves only on a flash), so it reads as horror staging, not an error. One risk: P3's head is well inside the room, not peeking round the edge any more. | None needed. Optional: start P3 about 150 px further left so the peek holds. | No |
| C | 1.83 to 2.40 s (f55 to f72) | minor | room residue | Unchanged: a faint hand, hair and bangle beside the jamb in the "empty" J room, visible at 2.5x gain, nearly invisible at 1x. | Paint it out of the clean room, or keep it as a deliberate faint presence and write that down. | No |
| D | 2.43 s (f73, f74) | minor | taste / spec | Unchanged: K1 is a whole open hand fading in, not fingertips creeping round the edge. It reads clearly and fast, which is what Sourabh asked for ("a little faster"). | Sourabh's call. Update HOOK-TEST so it does not promise "tips appear". | No |
| E | 4.17 to 6.37 s | minor | ghost look | Unchanged: the eye is a glowing blue-white orb with a halo, strongest in the rush (f185 to f190). LEARNINGS says "milky WHITE eyes (no iris, not glowing)". QA does not block on it, but it goes against his written rule, so show it to him as a known gap. | Remove the bloom/halo, grey-white iris area, small specular. | No (his call) |
| F | 3.63 s (f109) | minor | background | K7 -> K8: the far wall shifts 7 px in x (-3 -> +4) while the jamb holds. Dark (luma about 11), barely visible. | Optional: shift K8's room to match by wall registration and crop the jamb from its own registration. | No |
| G | doc | minor | stale doc | HOOK-TEST still describes v8.7 (cut-out hands, crossfades, old timeline). | Rewrite the Picture section and timeline for v9.1. | No |

## 4. Cuts 2.3 to 5.2 s (every frame)

| cut | frame | type | jamb L/R | notes |
|---|---|---|---|---|
| J room -> K1 | f73 to f74 | 2-frame fade-in of K1 (designed) | 68/117 -> 68/119 | one hand only |
| K1 -> K2 | f76 | hard | 67/120 | clean |
| K2 -> K3 | f79 | hard | 67/120 | clean |
| K3 -> K4 | f82 | hard | 68/120 | clean |
| K4 -> K5 | f85 | hard | 66/120 | K5 fingers a little fuller than K4, reads as the squeeze; fine |
| K5 -> K6 | f93 | hard | 68/119 | clean |
| K6 -> K7 | f102 | hard | 67/120 | clean |
| K7 -> K8 | f109 | hard | 67/121 | wall 7 px x (F) |
| K8 -> P1 | f121 | hard | 67/147 | item A |
| P1 -> P2 | f125 | hard | 65/146 | the eye appears; clean |
| P2 -> P3 | f129 | hard, on the flash | 64/145 | item B; flash f129, dip f130, aftershock f131 (dropout_scan hits f130, f131: designed) |
| P3 -> P4 | f144 | hard | 134/138 (push) | head tilt on "Be"; one eye |

No black bars, no uncovered strips, no double exposure in any frame, no frozen frame.

## 5. Hands at full size

K1 to K3 open left hand, palm out, thumb picture right, 5 digits. K4 to K8 grip, backs of the fingers (accepted), 4
fingers + thumb tip, 2 thick bangles. P1 to P4 4 fingers on the jamb, thumb hidden, 3 to 4 thin bangles (item A). No
drawing has extra or missing digits.

## 6. Unchanged after the picture: confirmed

- Frames f185 to f220 (hit frame, shake, hold, black) and f239 to f286 (rewind tail, card) are identical to v9.0
  (mean abs diff under 1.5). f221 to f238 differ only because the rewind replays the new grab and peek; looked at, clean.
- Hit: onset 6.16 s on f185 (last rush frame, 5x eye), cut dead at 6.37 into black f191. Black 6.37 to 7.37. Rewind
  7.37 to 8.37 (f246 the reversed close strike, designed flash). Card "3 din pehle..." f251 to f286, 1.2 s, Latin, no
  em-dash.
- Sound identical: `measure_hook.py` "Beta" -15.1, hit -6.4 (+8.7 over "Beta"), loudest thunder -13.5 (+7.2), peek
  thunder -22.1 (onset 4.30 = flash f129), laughs -11.3 / -18.5 / -25.0, gap -45.3. ebur128 -14.9 LUFS, LRA 14.6, TP
  -1.4 dBTP.

## 7. Scripted results

ffprobe 1080x1920, 30 fps, H.264, AAC 48 kHz, 9.566 s, 287 frames. blackdetect: 0.67 to 1.07, 1.40 to 2.43, 6.37 to
7.37, 8.37 to 9.53 (all designed). freezedetect: none. flicker_scan: 1.067 and 8.20 (designed strikes). dropout_scan:
f1, f2, f11, f12, f13, f36 (strikes), f130, f131 (peek flash dip and aftershock), f246 (rewind strike): all designed.

## 8. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 4.76 to 5.36 | "Beta..." | P3, then the P4 tilt on "Be" (one eye); mouth not on screen by design | MATCH |

## 9. What is good (do not break it)

- Hard cuts on twos give the grab a stop-motion jerk that reads as horror, and every frame is one clean drawing.
- The jamb's left edge is locked at x 66 to 68 from K1 to P4: the "edge of your phone" never moves.
- The P3 lightning cut (flash, dip, aftershock, thunder on the same frame) is the strongest beat before the rush.
- Rush, hit, black, rewind, card and the whole mix are unchanged and pass.
