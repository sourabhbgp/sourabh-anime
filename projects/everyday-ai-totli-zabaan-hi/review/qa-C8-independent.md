# Independent QA: render/s1-test-C8.mp4 (Scene 1, 37.50 s)

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C8-indep/` (all 1125 frames in `all/`, t = (N-1)/30).
Not covered: nothing heard by ear or watched in real time.
Not raised, as told: hard cut at 5.10, fallen box position, tablet strip.

## 1. Verdict: FAIL, one small blocker

0 critical, 1 major, 11 minor. The skill fails any open mouth in silence and any mouth style switch; #1 is both. Everything else blocking in C7 is closed.

## 2. C7 items

| C7 # | Item | C8 |
|---|---|---|
| 1 | Double head in the crossfade | CLOSED. No dissolve, no doubling on any frame 18.47 to 19.40 |
| 2 | Button on the rail in H | CLOSED. Holder empty in H (f640, f710), matches I and K |
| 3 | Hand jump | Overruled by the director, not raised |
| 4 | Pat stutter | CLOSED. Measured holds: B 5,5,5,5,5,5,5; C 5,5,5,5,5,5; L 4 x5, 5 x6, 6 x7 |
| 5 | p4 thumb | CLOSED. Light near-side thumb, matches p3 and p5 (`thumb.jpg`) |
| 6 | g7 patch | CLOSED. Tray edge and thumb whole (`g7.jpg`) |
| 7 | Box hangs | CLOSED. Holds 7,6,6,6,10,4,3 measured; rattle on g7 at 15.367 |
| 8 | Frozen under speech, B and H | CLOSED. Push on both; freezedetect no longer hits either |
| 9 | M frozen | CLOSED. Push runs to the end |
| 10 | L small, sideways hop, button wobble | Wobble CLOSED (see section 3). Same hand drawings, hop not remeasured, slower holds make it calmer |
| 11 | Pink blot in C, smudge in B | OPEN, minor |
| 12 | Pills from a closed box, box colours | OPEN, minor |
| 13 | K to L button in hand, then on the bed | OPEN, minor |
| 14 | Button and door SFX with no visible event | OPEN, minor |
| 15 | Knock-off under the buttons | OPEN, minor |
| 16 | Framing gate | I now ends at 1.07, cleared. 9 lines left, see section 5 |
| 17 | Loudness | -15.0 LUFS, unchanged, minor |

## 3. New checks

- **Head turn 18.47 to 19.40:** PASS. Reads as one turn from the box to her on 4 frame holds. Body and room hold. One soft spot: h7 to h8 at 19.27 is the biggest step (13.6% of the head area changes, against 3.2% for h8 to 09d). The hair goes from dark tight curls to the looser, browner 09d hair and the head drops about 15 px (`head2x.jpg`). Minor.
- **Line 1 mouth:** FAIL at the start only (#1). From 0.17 on it PASSES: follows the voice, closes in the gap 1.29 to 1.47, closes at 2.42, stays closed through the travel, no seam (`mouth-line1.jpg`, `a-start.jpg`).
- **Line 3 mouth:** PASS. Closed to f588, opens 19.60, closes 20.74, closed to the cut (`mouth-line3.jpg`). Minor: the new short closures at 19.74 to 19.77, 20.07 to 20.10 and about 20.43 land where the voice is still loud (-15 to -20 dB). The first fits "bhai"; the others read as flap. Minor, taste: the open mouth with teeth under angry brows at 20.14 to 20.37 and 20.47 to 20.57 is close to a shout, against "careless, never a shout face".
- **Blink 22.55:** PASS. About 22.53 to 22.77, soft, no seam, moves with the push (`blink1.jpg`). Subtle, as her eyes are already down.
- **Blink 35.90:** PASS. 35.90 to 36.07, half, closed, half, open; reads well (`blink2.jpg`).
- **S1-12p button 31 to 34.5:** PASS. Red dot stays within 0.7 px across, 0.9 px down, largest step 0.5 px, over 106 frames. Button and cord read as still (`btn.jpg`).

## 4. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.067 to 0.167 (f3 to f6) | MAJOR | Mouth | Line 1 starts closed on f1 and f2, then the plate's own parted mouth shows for 4 frames in silence (voice is audible from about 0.19). It is a different mouth from the sheet set. It is the first thing in the reel. The composition sets the closed overlay until 0.1667, so it should cover this. Likely the opacity 0 `init()` and the opacity 1 `tl.set` both sit at time 0 and collide once the seek leaves 0. Not confirmed. | Bake the closed mouth into `A-S1-03b` so the plate has no open mouth, or move the set in `s1test.html` line 55 to 0.001. Then check f3 to f6. |
| 2 | 19.27 | minor | Turn | h7 to h8 hair and head step. | Regrade h1 to h7 hair toward 09d, or redraw h8 halfway. |
| 3 | 19.74, 20.10, 20.43 | minor | Mouth | Closures under loud voice; shout-like open mouth. | Keep the closure on "bhai", use slight on the other two. His call on the open shape. |
| 4 | 15.50 to 15.60 | minor | Paint | New in g8: tray corner by her fingers is square (rounded elsewhere), small brown wedge under the fingertips (`g7.jpg`). 3 frames. | Leave, or round the corner. |
| 5 | 6.70 to 9.40 | minor | Paint | Pink blot on the sheet, about x 980, y 1300 (`c-blot.jpg`). Soft smudge in B, about x 590, y 680. | Clean both plates. |
| 6 | 15.37 | minor | Prop | Pills fly out with lids closed. Tray box has teal, floor box orange. | Open one lid in g7. Colours: his call. |
| 7 | 30.90 | minor | Continuity | Button in her hand in K, beside her hand in L. Reads as put down. | Confirm intended. |
| 8 | 20.95 | minor | Continuity | Her palm is up waiting for the button in I, hands clasped on her chest in H. Reads as a drop of hope. | Confirm intended. |
| 9 | 24.27, 29.15 | minor | SFX | Button and door sounds have no drawn event. | Accept or lower. |
| 10 | whole | minor | Loudness | -15.0 LUFS against about -14, LRA 17.9, true peak -2.6 dBTP. Notes say gain to -14.3. | Check the final stage. |
| 11 | whole | minor | Framing gate | 9 lines, see below. | Mark them `/* moving-shot */`. |
| 12 | see section 5 | minor | Safe zone | See below. | Slide F left about 100 px if the plate allows. |

## 5. Framing and safe zone

`check_framing.py` on C8's composition: FAILS, 9 lines, all unmarked moving shots: A 1.25, D 1.20, J 1.20. The default project path only tests the old `video/`.
Beta in I: 0.71 to 0.76 of the height (f512, f590, f620). Number only.

Under Instagram UI (`safezone.png`):
- **Bottom, y over 1500:** tray and food in A, B, C, F, H, L, M; floor pills, floor box and his shoes in I; her hand with the button in K for the whole shot; button in J until about 24.8. It is clear (y 1390) by "button" at about 25.2, so the word is safe.
- **Right, x over 940, y 900 to 1500:** the box leaving the tray 15.03 to 15.60; her fingertips in C at about x 970; pill box and glass edges in B.
- **Top, y under 230:** Beta's hair and forehead at the end of A's travel, from about 2.3 s, after his line; ceiling fan; Mummy's hair and head top in M, her eyes clear at about y 280.
- **Clear:** every speaking face, all pats in B and L, the head turn, H, the release in J, Beta at the door. No text anywhere.

## 6. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.15 | Khana kyun nahi kha rahi ho aap? Dawai bhi khaani hai! | him, travel to her | MATCH |
| 5.55 | Be.. be.. | hand lift over the bed | MATCH |
| 6.73 | bai.. bai.. | her face, flap, her hand moving | MATCH |
| 9.40 | Ab kya chahiye aapko? ... Kuch samajh nahi aa raha! | his head, travel to her | MATCH |
| 19.60 | Haan bhai, aa raha hoon! | him, flap | MATCH |
| 21.00 | Yahan toh roz ka yahi hai. | her shame, push | MATCH |
| 24.46 | Kuch chahiye toh ye button dabao. Nurse didi aa jayengi. | hands, button | MATCH |

## 7. SFX

| Cue | Time | Event | Offset |
|---|---|---|---|
| scrape | 4.20 | 04b | 0 |
| pat1 | 6.10 | p7 f184 | 0 |
| pat2 | 7.80 | p7 f235 | 0 |
| rustle | 14.23 | g2 f427 | +1 f |
| knock | 15.033 | g6 f452 | 0 |
| rattle | 15.367 | g7 f462 | 0 |
| clack group | 15.60 | hard cut f469 | 0 |
| pat3 | 31.767 | p7 f954 | 0 |
| pat4 | 32.767 | p7 f984 | 0 |
| pat5 | 33.967 | p7 f1020 | 0 |

## 8. Scripted results

1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 37.50 s, 1125 frames. Black 0. Flash 0. Dropout suspects 0. Freeze: only 7.63 to 9.40 in C; her flap runs to about 8.6 under the threshold, then 0.8 s of real hold, allowed. No silence over 1 s at -45 dB.

## 9. Good, do not break

- The head turn: a real look from the box to her, no dissolve.
- Pat rhythm, with L's hand tiring 4, 5, 6.
- The fall holds and the fixed g7.
- Both blinks, and the still button.
