# Independent QA: render/s1-test-C9.mp4 (Scene 1, 38.50 s)

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C9-indep/` (all 1155 frames in `all/`, t = (N-1)/30).
Bar, by Sourabh's ruling: only breaks obvious at a glance at phone size. Not raised, as told: 5.10 hard cut, fallen box, tablet strip, K to L button, hands clasped in H.
Not covered: nothing heard by ear or watched in real time. Frames after 21.95 are C8's drawings moved +1.00 s: checked on contact sheets and scans, not stepped again.

## 1. Verdict: PASS

0 critical, 0 major, 3 minor. None is obvious at a glance.

## 2. C8 blocker

0.067 to 0.167 (f3 to f6): CLOSED. Mouth closed on f1 to f6, no open mouth in silence, same style into the first flap at f7 (`a-start.jpg`).

## 3. New checks

- **Son's view P, 16.95 to 18.95:** PASS. Push is smooth, 1.00 to 1.04. Phone hand correct: left hand, thumb on picture-left, four fingers round the back, screen to him, soft foreground blur, nothing shown on the screen (`p-full.jpg`). Box and tablets clear of the UI.
- **Cut G to P (f509 to f510):** clean hard cut, the same box, the look reads as his.
- **Cut P to W1 (f569 to f570):** clean hard cut. The box sits on his side of the bed in P, so it is correctly hidden in the wide.
- **Wide I, W2 to W8 head turn, 19.67 to 20.47:** PASS. One turn on 4 frame holds, room and body hold, no doubling (`heads.jpg`).
- **W7 to W8:** still the largest step (12.6% of the head area changes, the others 8 to 10%): hair goes browner and looser, head about 10 px lower. Small in this wide. Minor #1.
- **Neck join:** clean on all eight drawings at full size. No seam or step at the collar.
- **Wall halo:** a soft lighter band round the head exists, but I can see it only with contrast raised 5x (`halo.jpg`). At normal contrast a faint rim at full size only. Not visible on a phone. Minor #2.
- **Line 3 mouth:** PASS. Closed to 20.60, flaps with the line, round on "hoon", closed from about 21.73 to the cut (`mouth3.jpg`). Closed runs fall under loud voice at about 20.73 to 20.83 and 21.00 to 21.10, but the beat reads as speech at phone size. Minor #3.
- **Tiny tablets:** PASS. Three in the wide, steady through all W drawings, read as tablets, no pop (`tabs.jpg`).
- **Pat at 7.80:** PASS. On p7 (f235). Mix -26 dB at the pat against a -38 dB bed, 12 dB clear. Correction: in C8 this pat was not audible (no rise in the mix), and my C8 SFX table listed it from the cue time only. That row was wrong.

## 4. Minor

| # | Time | What | Fix |
|---|---|---|---|
| 1 | 20.47 | W7 to W8 hair and head step | Leave, or regrade W2 to W7 hair toward W8 |
| 2 | 18.95 to 21.95 | Faint wall rim round the head, full size only | Leave |
| 3 | 20.73, 21.00 | Lips shut under loud voice | Leave; the map was set by hand |

## 5. Scripted

1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 38.50 s, 1155 frames. Black 0, flash 0, dropout suspects 0. Freeze only 7.80 to 9.40 in C (flap under the threshold to about 8.6, then a short real hold). -15.0 LUFS, LRA 18.2, true peak -2.6 dBTP. No silence over 1 s at -45 dB. `check_framing.py` fails 9 lines, the same unmarked moving shots A, D, J; nothing new. Beta in the wide about 0.45 by eye (notes 0.46 to 0.47).

Safe zone: as C8 for the old shots. New shots: P's lower hand and shoes under the caption, box and tablets clear. I's faces and the button clear, table stand and bed under the caption, two tablets near the buttons column.

## 6. Good, do not break

- P as his look: phone in hand, box beyond, shoes in frame.
- The wider bed in I.
- The clean opening frames.
