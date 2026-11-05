# Independent QA: render/s1-s5-E1.mp4, Scene 4 v6 (2026-11-05)

Scope: Scene 4 (film 49.90 to 99.00) frame by frame, the joins at 49.90 and 99.00, Scene 5 spot check. Judged against `board/DIRECTOR-S4-v6.md` and the top notes of `concepts/scene4-locked.md`. Build notes treated as unverified.
Numbers: frame = absolute frame of the film (film time x 30). t = seconds from Scene 4 start, film = 49.90 + t, Scene 4 frame = frame - 1497. The peak was measured in plate coordinates (the push undone per frame).
Not done: QuickTime playback. Sound is measured only, nothing was heard.

## Verdict: FAIL

3 major, 13 minor, 0 say-see mismatches. It fails on one rule: M2 is a prop continuity break, and one break blocks. Not on the count of majors.
**The peak, the main risk, is clean.** Head, tear, jaw and mouths all pass by measurement. All three majors are local patches, no new story art.

## MAJOR

| # | Time | Category | What is wrong | Phone speed? | Exact fix |
|---|---|---|---|---|---|
| M1 | t 2.17 to 2.63, film 52.07 to 52.53, frames 1562 to 1576 (worst 1568 to 1572) | Join, double face | Shot 1 to 2 is a 14 frame dissolve between two scales of the same room, so a large face fades in beside the small one: two heads, two bindis, two lamps, ghost hands over the tray, for about 0.4 s. This is the only face-on-face join in the scene. Arm pose also differs (straight in the wide, bent in the medium), which adds to the ghosting. | **Yes.** Visible as a big ghost head, and it is the first thing after the night opens. | Scale-matched dissolve: in `make_hf_e1.py` push W-wide up and start MED scaled down over these 14 frames so bindi and ear land on the same pixels; only then cross. If it still doubles, a 4 frame dissolve at a slow push. |
| M2 | t 23.20 to 27.40, film 73.10 to 77.30, frames 2193 to 2319 | Continuity, cord | Shot 11 has no cord. In every other shot it hangs over the rail, lies along the top of her far arm and runs to the button (frames 1625, 2120, 2390). In shot 11 the rail and the far arm are in frame, and both are bare. This is not the cord leaving frame with the button: in the medium it leaves the rail, lies on the upper arm from the sleeve to the elbow, then drops along the outer side of the forearm. In frame 2240 the sleeve (about x 870, y 1270), the upper arm, the elbow (about x 1000, y 1420) and the blanket right of the forearm are all inside the frame with nothing on them. Compare crops of 1625 and 2240 at x 550 to 1080, y 900 to 1600. It comes right after the scene's cord beat (tilt at shot 7), on a 4.2 s hold. The button being out of frame right is fine. | Attentive viewer, yes: long hold, and the cord was just the point of the story. Casual viewer, maybe not. | Add the cord to the C-call plate as a baked static layer: copy from M-medium, about 1.5x, loop over the rail at picture-right, along the top of the arm, out of frame right, under nothing. Check it at full size against frame 1625. |
| M3 | t 12.23 to 13.13, film 62.13 to 63.03, frames 1864 to 1891 | Part-warp, background | The hand6 patch carries a piece of warped room. While the second press is on, the bottom corner of the nightstand bends into a curved hook, the floor tile lines next to it bow, and a small scratch sits on the cord (about x 755, y 1259). All of it pops in with the hand and pops out on release. The notes say "nothing animates", but it does switch. Press 1 is fine (a very small nick only). Compare 1860 with 1872 at x 780 to 1000, y 1100 to 1400. | Faint: the eye is on the hand. Obvious on a freeze. Graded major only because a part-warp is a major by the skill and his no-part-warps rule. | In `make_e1_states.py`, limit the hand6 patch and its +30 px falloff to the blanket and hand. Outside the blanket edge, keep M-medium's pixels. Then diff 1860 against 1872 outside the arm: only the zoom should remain. |

## MINOR

| # | Time | What is wrong | Phone speed? | Exact fix |
|---|---|---|---|---|
| m1 | Frames 1795, 1796 (s4 298, 299); 1810, 1811 (313, 314); 1864, 1865 (367, 368); 1890, 1891 (393, 394); **2066 to 2068 (569 to 571, fist, not in the builder's list)** | Ghost hands at pose changes. Two hands are clear on a freeze; 1865 and 2067 are the worst. | Each lasts 2 to 3 frames: no second hand reads. What reads is the hand jumping about a hand's width in 0.1 s, a snap rather than a weak press. | Accept for now, or one drawn in-between per direction (in-between method) to meet the plate push benchmark. Do not lengthen the fades. |
| m2 | Frames 2517, 2627, 2628, 2763, 2829 to 2831 | Brows go grey and soft while the eye states fade. 2517 and 2829, 2830 are not in the builder's list. Brow box level moves under 1.5 outside the two blinks, so no brightness flash. | At most a faint softness. 2829 to 2831 is the most likely to show. | Replace the alpha fade on the brow area with a hard swap on one frame, or a 3 step morph. Eyes can keep the fade. |
| m3 | Frames 2824 to 2836 | The smile fade doubles the upper lip at the picture-right corner. | No, reads as the mouth easing. | Fade over 8 frames, or leave. |
| m4 | t 32.23 to 32.57, t 32.83 to 33.00 | The two sobs run about 10 and 6 frames at -28 dB; the mouth has a 3 frame press, the first one under the fade up. | Slight. | Hold press across each sob, or leave: closed mouth sobs are believable. |
| m5 | t 27.40 to 29.20, frames 2319 to 2373 | Shot 12 is one drawing: the hand is already holding the tablet, the bowl already empty, and it never moves. The plan says the hand picks it. The push keeps it from a dead still; clear on screen about 1.2 s. | Yes, as a frozen hand, though short. | Second drawing with the fingers down at the tablet in the bowl, crossfaded under the push. Or tell him and keep. |
| m6 | Frames 1488 to 1527, join at 49.90 | The plan says a slow dissolve from Scene 2's last frame. The film dips to black (0.3 s down, baked into C17, 1.0 s up). No jump, no double, and it reads as time passing. | Yes, but it works. | His call. Keep unless he wants the light to drain on the frame. |
| m7 | t 45.25 to 46.25 | Plan says slow fade; it is a 1.0 s dip, and the smile sits at full strength only 0.48 s before the dark starts. Disclosed by the builder. Frames 2868 to 2870 blend big face and wide, but mean luma is 7 of 255: seen only with gamma lifted, so no double face at normal brightness. | The short smile, yes. The blend, no. | Show him. More smile time means moving the fade later, which is a cost to shot 15. |
| m8 | t 5.50 to 6.10, frame 1670 | Bowl and glass top view are near-identical steel circles, centred on each other, so the dissolve can read as the tablet vanishing from the same bowl, not a new object. I3b's rendering is also shinier than the cel frames (builder noted). | Possible for a first time viewer. | Shift the glass off centre so the rims do not sit inside each other, and show the tray edge if the art allows. |
| m9 | Shots 1, 15 against 2 to 9 | The wide has the tray on an over-bed table with a central leg. The medium shows it lying on the blanket with no leg, though its bottom edge is in frame. Also straight arm against bent arm. | No. | Leave (his placement note). |
| m10 | Shots 2, 4, 5, 6, 8, 9, 13 (tray), shot 11 (glass, bowl) | Tray from about y 1545, and shot 11's glass and bowl from about y 1560, sit in Instagram's bottom zone. Button, press, plug, socket, shot 12's tablet and all faces are clear of every zone. The story objects get their own inserts. | Only with a long caption. | Leave. |
| m11 | t 37.14 to 37.84 | No breath is audible: the take has digital silence, film level -45.1 dB, room only. Plan and picture say breath. Mouth closed, blink in the gap. | For his ear. | Uncomment hit `b7` if he wants one. |
| m12 | Whole film | -16.7 LUFS against about -14. | Quieter than other reels. | Leave until the full reel; the -27.5 Scene 5 is by design. |
| m13 | t 11.50 to 12.00, frames 1842 to 1857 | M5 to M6 is a 14 frame morph that reads as a small head turn. v6 has no head turn (the cloth cues were removed for that reason), so it has no sound under it. No doubling, soft, and it suits "confused". | Yes, as a small natural move. | His call. Keep, or add back one tiny cloth at t 11.6. |

Not worth a fix: tablet shows a score line in shot 12 and none in the bowl (freeze only). Shot 9's forearm is heavier than the open pose (reads as strain).

## His special checks

| Check | Result |
|---|---|
| Framing, half frame | PASS, at the limit at the end of the peak. Traced outlines of her head and body (blanket and pillow not counted): 48 % of the frame at the end of the peak (frame 2855), 30 % in shot 11 (frame 2240). A colour mask failed (wall, pillow and skin are too close), so these are hand traces, about +/- 3. Head 35 % of height at the end (y 590 to 1270). Lamp, jug, rail, picture, window visible throughout the peak. Shot 11 head about 30 %, hair touches the left edge (plate limit, noted by builder); the plan's "about a quarter" is missed slightly. |
| Near arm dead and still | PASS. Curled at chest in every shot; no movement seen in the 11.27 to 12.27 strip or through the peak. Only the far arm changes. Two arms in every shot. |
| Hands, grip | PASS at full size: pressing hand, fist, shot 12 pinch (thumb picture-left, correct for a left hand back to camera, fingers down). Ghosts: m1. |
| Medium chain | No face doubles. M5 to M6 does read as a head turn: m14. M8 to M9 (t 18.9 to 19.1) reads as the face tightening; it looks older for a moment, acceptable as strain. M to M4 and M6 to M8 are hidden by inserts. |
| Double faces at joins | FAIL at t 2.40 only (M1). All other joins cross a face with an object or room, not a face. |
| t 32 black fade | PASS. Frame 2456 old face, 2457 full black, 2458 new face. Never two faces. |
| Peak head steady | PASS. No step or jump on any frame. Plate diffs on every frame 2472 to 2850 against one reference: jaw max 2.17, hair max 3.63, nose max 5.6 of 255, median close to max. Lamp and wall hold at 0.9 to 1.0 on ten sampled frames, so the push undo is good across the room. |
| Tear steady | PASS. Tear box max 1.65, no step. Shot 13 and shot 11 dry. Tear already there at the first frame of shot 14, by the plan's one-head design. |
| Brows | PASS with m2. No flash in brightness. |
| Mouth to voice | PASS. Every burst of `peak-test-A.wav` compared frame by frame with mouth opening: all open and close on the take within 1 to 2 frames. "aa" at 2570 opens 2 frames before the loud part. Stutter b.. b.. b.. on 2637 to 2654 flaps with each burst. |
| Mouth open through "ta" | PASS. aa 2745 to 2756, ee 2757 to 2760, closed 2761; the voice falls to -45 at 2761. |
| Closed in pauses | PASS. True closed line on every pause; dark pixels fall to the closed level. One mouth style throughout. |
| Smile | PASS. Small, only the picture-right corner lifts. |
| Click sync | PASS. Press sounds 59.90 and 62.195, hand full on frames 1797 and 1866. Release 60.295 on 1809. Second release 62.945, picture 1889: 0.02 s, invisible. |
| Tray, bowl, glass | PASS. Tablet in the bowl through shot 11, empty from shot 12 (frames 2340, 2420, 2925). Glass empty, upright. Strip one empty pocket. |
| Button, cord | Button PASS. Cord FAIL in shot 11 (M2). |
| Charger | PASS. Nowhere. |
| Sides | PASS. Head left, door right, droop side steady. Shot 10 keeps door right, working foot on the correct side. |
| Shot 15 at phone size | PASS. At 360 px wide: head turned to the door, eyes open, tray, button all clear; dried tear only on zoom. |
| Join 99.00 | PASS. Fade to black 98.77 to 99.03, black to 99.10, hall rises. Scene 5 matches D4 shifted +2.70 (two frames sampled, PSNR 43.5 and 44.6 dB). Room crosses with no drop. |
| Join 49.90 | PASS with m6. No level step: -26.7 then -28.4 LUFS. |

## Say-see

| Time (film) | Words | On screen | Verdict |
|---|---|---|---|
| 73.60 to 75.46 | Be.. be.. | Her face and the door, one frame. Open 2213 to 2218, 2250 to 2257, slight on the edges, closed after | MATCH |
| 82.10, 82.70 | sobs | Face, press | MATCH (m4) |
| 83.90 to 87.04 | Be.. be.. bai.. bai.. | One head, mouth on every burst | MATCH |
| 87.04 to 87.74 | (gap) | Closed, blink | MATCH (m11) |
| 87.74 to 92.15 | b.. b.. b.. be-ta | Flap on stutter, ee on held be, aa through ta | MATCH |
| 92.10 to 94.00 | silence | Closed, eyes wide | MATCH |
| 94.55 | smile breath | Closed, smile | MATCH |

## Sound (measure only)

| Item | Result |
|---|---|
| Format | H.264, 1080x1920, 30 fps, AAC 48 kHz stereo, 112.90 s, 3387 frames |
| Loudness from the MP4 | Whole -16.7 LUFS, Scene 1 and 2 -15.1, Scene 4 -19.1, Scene 5 -27.5, LRA 21.5, true peak -2.4 |
| Dropouts | None in film 49 to 100. Lowest 50 ms -51.9 dB at 77.55 (room). Longest near zero run 0.2 ms. No 1 s silence at -45 dB |
| Room | Held at about -45 dB: shot 7 -45.3, after the word -44.7, shot 15 -45.7. Shot 7 has room only |
| Voice on top (stems) | Call -21.6 against room -48.3. Cry -20.8 against music -39.6, room -48.5. Word -23.4, no music, no foley. Confirms the sound notes |
| Whisper on the MP4 audio | Call: "be, be". Word from t 40.1: "beta". Cry and whole word: loops "ba ba", as the notes say. Reads, but a stutter defeats it |
| Clicks | Peak -4.5 and -3.9 dBFS in a -45 dB room, the sharpest thing in the scene. Fits the plan. For his ear |
| Swallow | Sound 79.85 to 81.2, gulps 80.50 and 80.75. Picture state changes 79.80, 80.40 to 80.53, 81.30: on the sound |
| Heel | 71.80, foot move complete on frame 2154 |

## Scripted results

Flicker 0, dropout scan 0 of 3387. Black (from film 46): dips at 49.87, 81.83, 95.57, 98.80, all designed. Freeze: none of 1 s or more from film 46. `check_framing.py` fails on two old `s1s3.html` pushes, outside this build; it did not report shot 14's 1.15 push, which is over its 1.1 limit and was approved. Safe zones read from full frames.

Builder's claims: confirmed for hand frames, click frames, black at 2457, Scene 5 match, levels. Understated: ghost frames (fist missing), brow wash frames (2517, 2829, 2830 missing). Wrong: "nothing animates" for the hand6 falloff (M3). Not mentioned: the double face at t 2.40, the missing cord.

## Genuinely good, do not break

The peak: one head, no jump, mouths on the take, true closed state, "ta" held open. Black swap at t 32. The medium chain's soft morphs. Click sync. The cord tilt to the empty socket reads instantly. Shot 15 reads at phone size.
