# Independent QA: render/s1-test-C7.mp4 (Scene 1, music "In This Moment")

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C7-indep/` (all 1059 frames in `all/`, `fNNNN.jpg`, t = (N-1)/30).
Not covered: nothing was heard by ear or watched in real time. Sound checks are measured only.
Not reported, as told: pill box position between shots, tablet strip on the tray.

## 1. Verdict: FAIL

2 critical, 5 major, 10 minor.

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 18.40 to 18.63 (f553 to f560) | CRITICAL | Transition | The crossfade 09c to 09d shows two heads. His head sits about 100 px apart in the two plates, so f555 to f558 are face over face: two noses, two earbuds, hair over hair, the door post through his hair. Plain to see at phone size. New in C7. Proof: `xf-head.jpg`, `I-xf.jpg`. | No dissolve on the head. Draw 3 in-between heads (09c to 09d, region limited to head and neck, body and room untouched) and swap them on twos across 18.35 to 18.68 under the push, same method as the pats. This keeps the soft change his 2026-11-03 rule asks for (pose changes crossfade under the move) without face over face; the rest of the frame needs no dissolve because the room already matches. |
| 2 | 20.35 cut (f611 to f612), through 23.35 | CRITICAL | Continuity | The call button is in his hand with the rail holder empty (I, 16.95 to 20.33). At the cut to H it is back on the rail with its cord (S1-08a), and at 23.35 it is in her hand. Rail is also empty in K and M. Same fault in C6 (S1-09M), so not new, but not on the accepted list and nothing in the notes clears it. Proof: `rail.jpg`, `cont.jpg`. | Region edit of S1-08a only: remove the button and coiled cord, leave the empty holder as drawn in 09c/09d. |
| 3 | 4.70 (f141 to f142) | MAJOR | Hand pop | The builder chose this hard cut ("a crossfade showed two hands"); this overrules that choice. With the camera still, her hand jumps in one frame from the plate rim to the bed: about 180 px up, a new arm angle, hand about 20% shorter (about 340 to 268 px). This is the only arm size change in the pats. About 22% of the frame's pixels change, so food and sheet texture also redraw at that frame. Proof: `cutB.jpg`. | Use the 0.5 s 04b hold: 3 or 4 drawings of the hand drawing back from rim to bed, on twos, 4.50 to 4.70, ending on p1 at p1's size. A crossfade is not the fix (it showed two hands). |
| 4 | 4.70 to 5.20, 7.27 to 7.63, 30.50 to 31.73 | MAJOR | Timing | The pats are not on twos. Real holds per drawing: B 3,1,2,3,1,2,3; C 1,2,3,1,2; L 1,2,3,1,2,3,3,1,2,3,1,3,2,3,1,2,3,1. One-frame drawings beside three-frame holds give a stutter, and the same pat differs each cycle (contact p7 holds 3, 3, then 1 frame). Cause: `snap()` in `build/make_hf_s1test.py` line 439 rounds to 3 decimals, so 4.767 falls after frame time 4.76667 and that drawing lands one frame late. F is clean (7,6,6,6,6,6,5) because its times round down. | Line 439: `return math.floor(round(t * FPS) / FPS * 1000) / 1000`. Rerun and confirm holds of 2,2,2 in the diff. Not tested here. |
| 5 | 4.90 (f148 to f150) | MAJOR | Hand drawing | S1-04p4, the top of the lift: the thumb turns into a dark flat oval tucked under the palm, while p3 and p5 have a light thumb on the near side. Thumb pops dark and back. Proof: `pat-apex-2x.jpg`. | Redraw p4's thumb in p3/p5's place and tone. |
| 6 | 15.233 to 15.40 (f458 to f463) | MAJOR | Paint patch | S1-07g7: a pink patch with a hard straight edge beside the box. It cuts into the heel of her hand and thumb tip, and the tray's top edge is missing there. Proof: `fall-458.jpg`. | Region redraw of g7: restore the tray edge and full thumb, bed behind the box only. |
| 7 | 15.233 to 15.567 (f458 to f468) | minor | Fall motion | The box does not vanish abruptly, but it hangs. It sits still in the air for 6 frames at g7, jumps far right, then hangs 5 frames cut off by the frame edge with 4 pills frozen in a column. A falling object that stops reads as a slideshow. Proof: `fall-1.jpg`. | In `build/c7-plan.json` set fall holds to `[7,6,6,6,10,4,3]`: contact g6 stays 15.033 and the hit stays 15.60. g7 moves to about 15.37, so the rattle cue must follow; rerun the cues. |
| 8 | 5.20 to 6.70; 20.37 to 23.37 | MAJOR | Dead still | Two real freezes under speech (freezedetect). B holds p8 for 1.5 s under "Be.. be.." (5.55). H is one frozen frame for 3.0 s under "Yahan toh roz ka yahi hai". Breaks "a frozen frame under speech fails" and the saved rule that every shot has a slow push or pull. | Slow push 1.00 to 1.03, sine, across each whole shot (B must keep the drawings locked to one layer so no hand slips). Her face in H stays held. |
| 9 | 33.07 to 35.30 | minor | Dead still | M has no move once the grade ends; 2.2 s frozen, no speech. | Slow push 1.00 to 1.02. |
| 10 | 30.50 to 31.73 | minor | Hand | L reads as up and down but is small (fingertip 743 to 688, 55 px; B about 108, C about 100). Each lift starts with a 6 to 13 px sideways hop (p7 to p2), and button and cord redraw slightly per drawing (known). | Fix #4 first, then judge. If it still shimmers, paste one fixed button and cord over all p drawings. |
| 11 | 6.70 to 9.40 | minor | Paint | Bright pink blot on the sheet near her fingers, about x 980, y 1300, in every C drawing (`pat-C2.jpg`). Softer smudge in B at about x 590, y 680. | Clean both on the plates. |
| 12 | 15.233 | minor | Prop logic | Pills fly out while every lid is closed; lids only open on the floor. Tray box has teal, no orange; floor box has orange, no teal. | Open one lid in g7. Colours: his call. |
| 13 | 30.30 | minor | Continuity | K ends with the button in her hand, L opens with it lying beside her flat hand. Reads as "she put it down", so not scored a break. | Builder to confirm it is intended. |
| 14 | 23.67, 28.55 | minor | SFX | Button and door sounds have no visible event: J is a held drawing, the door in K is already open and still. | Accept, or lower both. |
| 15 | 15.03 to 15.57 | minor | Safe zone | The knock-off happens at x above 940, y 1180 to 1500, under the Instagram buttons. K's button hand is below y 1500. | Slide F left about 100 px if the plate allows. |
| 16 | all | minor | Framing gate | `check_framing.py` on C7's composition: 10 lines over 1.10. A, D, J are unmarked moving shots (1.25, 1.20). I ends at 1.12. Beta in I is 0.71 to 0.80 of the height (builder's own note). Character stays beside visible room at first, middle and last frame. The default project path only tests old `video/`. | Mark the lines `/* moving-shot */`. Sourabh should know about Beta's size. |
| 17 | whole | minor | Loudness | -15.0 LUFS, skill target about -14. LRA 18.4 LU. Deliberate per notes. | None, unless he finds it quiet. |

## 3. What he asked to check

- **Pats go up and down?** Yes, all three. B and C clearly; L small but visible.
- **Pop, jump, shimmer?** Pop at 4.70 (#3), thumb at 4.90 (#5), stutter everywhere (#4). Between drawings the rest of the room is steady: all change is inside the hand region (B x<640, y 495 to 876; C x>520, y 1175 to 1440; L x<625, y 600 to 947).
- **Arm size at a cut?** Only at 4.70. Arm thickness otherwise agrees across B, F, L (about 106 to 125 px).
- **Box gone abruptly?** No. It hangs instead (#7).
- **Beta's mouth from 19.0?** PASS. Closed to f570, opens at 19.00 (f571), voice audible at 19.03, 4 shapes, closes at 20.13 as the sound decays (-27 dB), stays closed to the cut. Follows the travel with no slip or seam (`mouth-I.jpg`). One mouth style.
- **Crossfade 18.35 to 18.68?** Doubling yes (#1). Room jump no: fan, window, lamp, TV, door jamb and her face match within 1 px between plates, tray and shoes within about 2 px. Correlation on the flat lintel, knob and floor boxes gave nonsense values (27 to 57 px), so those were checked by eye: f549 and f562 show the same door, the only change is the push and the post his hair uncovers (`door2x.jpg`).
- **Other grips:** K's button sits in her open palm, cord over the wrist, no pass-through (`k-hand2.jpg`). J's finger and button grip is clean. His button hold in I is clean.

## 4. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.15 | Khana kyun nahi kha rahi ho aap? Dawai bhi khaani hai! | him, travel to her | MATCH |
| 5.55 | Be.. be.. | her patted hand, speaker off screen | MATCH (frozen, #8) |
| 6.73 | bai.. bai.. | her face, flap on the sound, closed in the gap | MATCH |
| 9.40 | Ab kya chahiye aapko? Kya be-be... Kuch samajh nahi aa raha! | his head, travel to her | MATCH |
| 19.00 | Haan bhai, aa raha hoon! | him, flap | MATCH |
| 20.40 | Yahan toh roz ka yahi hai. | her shame | MATCH (frozen, #8) |
| 23.86 | Kuch chahiye toh ye button dabao. Nurse didi aa jayengi. | hands, button | MATCH |

## 5. SFX

| Cue | Time | Event | Offset |
|---|---|---|---|
| scrape | 4.20 | 04b swap f127 | 0 |
| pat1 | 5.10 | p7 f154 | 0 |
| pat2 | 7.60 | p7 f229 | 0 |
| rustle | 14.23 | g2 f427 | +1 f |
| knock | 15.033 | g6 f452 | 0 |
| rattle | 15.233 | g7 f458 | 0 |
| clack, lids, skitter | 15.60 on | hard cut f469 | 0 |
| pat3 | 30.80 | p7 f925 | 0 |
| pat4 | 31.22 | p7 f938 | under 1 f |
| pat5 | 31.65 | p7 f952 | 1.5 f, will close with #4 |

## 6. Scripted results

1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 35.30 s, 1059 frames. Black 0. Flash 0. Dropout suspects f147 to f149: looked at, the pat drawings, hand present, false hit. Freeze: 5.20 to 6.70 (real, #8), 6.70 to 9.40 (false: flap and pat are under the threshold), 20.37 to 23.37 (real, #8), 33.07 to end (#9). -15.0 LUFS, true peak -2.1 dBTP. No silence over 1 s at -45 dB. Music stem: silent to 16, rises from 16.24 (about -54 dB at 18), -43 to -47 under lines 3, -33 at 28, peak -23 at 32.5, no steps at 0.5 s resolution; not judged by ear. Safe-zone sheet `safezone.png`: no text; faces clear of the UI.

## 7. Good, do not break

- The pat arcs in B and C, with the shadow separating on the lift and the sheet dent at contact.
- F's hand reach and contact, sync to the knock.
- Beta's flap and the travel starting 0.22 s after the line.
- The drawn finger release in J: grip correct, button stays in her hand, no pop.
- Room lock between 09c and 09d.
- Hard cut to the floor on the hit.
