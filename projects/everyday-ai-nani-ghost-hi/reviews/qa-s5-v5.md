# QA: out/s5-v5.mp4 (hook + S2 v4 + S3/S4 v3 + S5 v5), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. I extracted every frame (f0 to f1988) and checked these: per-frame
diffs (whole frame and the door region), audio envelopes per frame against every picture event, mouth plans and
strips, 2x crops of the cuts, the lintel and the close, and an edge-band scan for stretched fill. `render_s5v5.py`,
`render_s2v4.py` and `render_s34v3.py` were read against the frames. The audio (`upto-s5-audio-v9`) is approved, so
only its sync is judged. Evidence is in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa5v5/`
(frames in `f/NNNN.jpg`, numbered by render frame).

## 1. Verdict: PASS (fix #1 before Sourabh sees it)

**0 critical, 1 major, 4 minor.** No MISMATCH, no continuity break. All five fixes from qa-s5-v4 landed, and the
+0.33 s shift holds: every SFX-picture event after 34.5 s is within 2 frames. No padding anywhere. The one new
problem comes from the N5o fix itself: she vanishes from the gap in one frame.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 64.17 (f1925 to f1926) | **major** | jump cut / staging | `O_CUT` is a hard cut from N5m to N5o on the **same framing**, 0.2 s after the clink, in silence. Her steps away come only at 65.17. On f1925 she is crouched in the gap with her hand on the leaf, and on f1926 she is simply gone, so she vanishes without moving. The jamb light also changes on the same frame: N5o lights both jamb edges up the full door height, which N5m does not. In a ghost story, a mother who disappears in one frame reads as a glitch or as something supernatural. Frames: `clink2.png` (panels 3 and 4 = f1925, f1926), `close2.png`. | Hide the change in a real cut. **(a)** Cut away to his face (N5g-r, already held) from about f1923 for 0.4 to 0.5 s, then cut back to the door on N5o with the leaf already moving. The close still ends on the thud, since there is 0.75 s from the clink to the thud. Or **(b)** drop N5o and close over a drawn N5m variant with her arm already drawn back (an edit of the N5m master). Either way, match N5o's jamb light to N5m's: light only the bottom third of the jambs near the diya. Then check f1918 to f1943 frame by frame. |
| 2 | 64.63 to 64.70 (f1939 to f1941) | minor | door continuity | The handle no longer pops, but it fades in over 3 frames while the leaf is still sliding. The leaf's panel rails also switch inside those 3 frames. It is fast, but the handle is the brightest thing on the door. Frame: `close2.png` (1939 to 1941). | Lengthen the settle to 6 frames (`CLOSE[1] - 6 / FPS`), or start it when the edge is within 40 px of the shut line. |
| 3 | 61.0 to 66.3 | minor | lighting | The derim (v4 #6) took the warm rim from orange to **pink-magenta** on his hair (red is kept while green is cut). The rim is still there, now in a colour no light in the room explains. Frame: `rim1880.png`, `rim1960.png`. | In `_derim`, pull the warm excess toward N5g's own pixel (`r - 0.5 * (r - BASE)` inside the warm mask) instead of subtracting `[1.0, 0.55, 0]`. Or reduce R by the same amount as G. |
| 4 | 57.60 to 61.0 | minor | framing | On the tight Mummy framing, the crown of his hair pokes in at the bottom edge (about x 900 to 1080, y 1830 to 1920). It sits under Instagram's caption zone, but on a clean view it reads as a stray object. Frame: `faces.png` (panels 1 and 2). | Raise the framing about 40 px (`(W / 2, 780)`) or let the crown out of frame. Optional. |
| 5 | 35.07 to 36.30 | minor | lip flap (carried from qa-s2-v1 #11) | Y7's floating lower-lip shadow under the open states. Frame: `y7strip.png`. | As in qa-s2-v1 #11. |

## 3. Fixes from qa-s5-v4, checked

| v4 # | Status in v5 |
|---|---|
| 1 Y6/Y7 room match | **Fixed.** In the f908 to f909 diff, only his head ellipse changes (`y67diff.png`). The chair, towel, curtain light and the hand on the blanket hold. At 2x the ellipse edge is clean, with no Y6 hair ghost (`y7head.png`, `y7head_talk.png`). |
| 2 N5i to N5j cut | **Fixed.** A hard cut at f1728 (57.60). Her voice onset is at f1727 to f1729, so the cut is on the first word. It goes from the wide on his face, with the door top-left, straight into the 1.30 framing on her face. It reads as a real cut-in, not a jump (`reveal.png`). |
| 3 gap column above the lintel | **Fixed.** At gamma 2.6 on f1728 and f1760, the gap's top sits on the frame's top rail with no step (`tops.png`). |
| 4 handle pop at the close start | **Fixed.** N5m's own leaf slides from f1929, and the handle comes in only at the shut (see #2, minor). |
| 5 the door closing across her arm | **Fixed as asked:** she is gone before the leaf moves. But the way she goes is #1. |
| 6 rim light | Halved, but now pink (#3) |
| 7 Y7 lip shadow | Not done (#5) |
| 8 floor pool | The pool narrows with the gap, and a thin strip of light stays under the shut door. Good. |

## 4. Say-see

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 20.80 to 30.3 | S2 to Y6 | identical to v4 (PSNR 50.5 dB average, grain only) | MATCH (passed before) |
| 30.05 to 34.4 | MUMMY off screen "Sourabh, utho! ... Jhalar lagani hai!" | Y6, then a cut to Y7 at 30.30 on "Sourabh" (voice rises from 30.20); his mouth is closed and the push continues | MATCH |
| 35.05 to 36.30 | BETA "Aa raha hoon!" (clip at 34.81, voice from 35.05) | Y7 lip flap opens on f1052 (voice f1052) and closes on f1090 (voice ends f1089) | MATCH |
| 37.03 to 46.33 | S3, S4 | v2 moved +0.33: phone lit at f1138 (37.93), wick at f1261 (42.03), bag cut at f1297 (43.23) | MATCH |
| 47.25 to 52.90 | her six steps | glow from step 3 (49.40), audio onsets at 47.27, 48.52, 49.42, 50.86, 51.60, 52.91 | MATCH |
| 54.90 | creak (audio f1646) | the leaf starts easing at f1647 and is visible by f1648 | MATCH (+1 to 2 frames, eased) |
| 57.60 to 60.6 | MUMMY "Phone rakho, so jao. ... Kal Diwali hai." | N5j lip flap; closed in the pause f1790 to f1802 (59.67 to 60.07); one frame late opening at f1748 | MATCH |
| 61.37 to 62.9 | breath, BETA "Haan, Mummy." | push onto his face (f1830 to f1848), closed through the breath, open f1868 to f1896 | MATCH |
| 63.97 | clink (audio f1919) | a cut to N5m at f1920 | MATCH (+1) |
| 64.17 | (silence) | N5m to N5o, she vanishes | #1 |
| 64.72 | thud (audio rises f1940, peaks f1943) | the leaf shuts on f1942 | MATCH |
| 65.17, 65.77 | steps away | the steady glow under the door, his relief face | MATCH |

## 5. SFX (after 34.5 s)

| Cue | Audio | Picture | Offset |
|---|---|---|---|
| phone lit (buzz) | 37.93 | f1138 | 0 |
| wick catch | f1260 | flame f1261 | +1 |
| steps 1 to 6 | 47.27 to 52.91 | glow and feet on the step clock (T0 46.35) | at most 1 frame |
| creak | f1646 | leaf from f1647 to f1648 | +1 to +2 |
| clink | f1919 | N5m f1920 | +1 |
| thud | f1940 to f1943 | shut f1942 | 0 to +2 |

The audio after 33 s is shifted +0.33 against v4 (correlation 0.89 to 1.0). S5 is +0.31 and the picture is +0.33,
so the S5 picture is now about 0.02 s later relative to the sound than in v4. That is under one frame. There is a
60 ms designed dip at the S4 to S5 cut (46.31 to 46.37, down to -91 dB at its centre). It is the same as v4's
approved join, not a dropout.

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 66.300 s, 1989 frames.
- blackdetect, freezedetect, silencedetect (-45 dB, 1 s): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the hook,
  unchanged from v4.
- ebur128: -14.6 LUFS integrated, true peak -1.4 dBTP.
- check_framing.py: ok.
- Hook 0 to 20.8: identical to v4 (PSNR inf). S3/S4: same content +0.33 s (37.4 dB, grain differs).
- Padding: an edge-band scan for stretched fill on every 15th frame from f624 found nothing. One hit at f1839 is a
  dark drawn wall.
- Not done: QuickTime playback end to end, phone listening, safe_zone_sheet.sh.

## 7. What is good (keep)

- Y7 on Y6-ext's plate: the cut changes only his head. This is the right method.
- The reveal is now a real cut-in on her first word, from his wide to her face.
- The lintel is clean, the close slides one leaf, and a thin strip of light stays under the shut door with his relief
  face held to the end.
- Every SFX after the shift lands within 2 frames, and both S5 lip flaps follow the voice.
