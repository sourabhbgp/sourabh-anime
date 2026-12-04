# Reel 14 Darwaza: independent visual/technical QA of `video/r5/hook-s2-s3-r5b.mp4` (hook + scene 2 + time jump + scene 3)

Reviewer: independent QA (did not build it), 2026-12-05. Skills: reel-qa, continuity-check, reel-expression, hand-action.
Every frame was extracted (`reviews/qa-r5b-visual-frames/all/`, half size). Every cut and dissolve was stepped one
frame at a time (`.../cuts/`). Faces, hands and contact were checked at full size (`.../full/`), faces also at phone
size (`.../phone360.png`), and safe zones on an overlay sheet (`.../safezone.png`). Frame numbers are 0-based at 30 fps.
Timecodes are reel seconds.

## 1. Verdict: FAIL

**3 must, 9 should, 8 nit.** It fails on the must items: two dissolves put two different-size drawings of her face
on screen at once (four eyes for about 10 frames), and the cab-door SLAM is heard while the car door is still open on
screen, with her face growing out of the back of her own head. All three come from the "0.7 s dissolves everywhere"
rule meeting shots of the same face at different sizes. The technical scans are clean.

## 2. Issues (by time)

| # | Timecode (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00-7.43 and 7.43-13.43 (0-402) | should | camera | The push speed changes about 11x between shots, which is exactly his r4b note ("sometimes very fast, sometimes very slow"). Every shot runs 1.00 to 1.04 whatever its length, so short shots push fast: H1 18.7e-4 per frame, H3 15.0, S2 bell insert 10.5, S2 hall 6.8, scene 3 2.2-6.0, the jump 1.6. On H1 (0.57 s) and the bell insert (1.3 s) the push reads as a zoom. | Use one RATE for every shot, not one ratio: about 3e-4 scale per frame (0.9 % a second), end scale = 1 + rate x frames, capped at 1.04. Short shots then end near 1.01. H4 and H5 stay as approved actions. |
| 2 | 7.93 (238) | should (already in the approved scene 2) | pop | Young Mummy pops into the empty hall mid-stride from nothing (237 empty, 238 her). Then the same walking drawing is held still for 0.8 s (238-261), which reads as a frozen walk. | Start the shot with her already in frame, or dissolve her in over 6-8 frames on the same plate. Shorten the held walk pose to 0.4 s or add a second walk drawing. |
| 3 | 8.73 (262) | should (already in the approved scene 2) | pop | On the same camera she jumps from mid-hall to standing at the door with her hand on the lever, and her dupatta goes from held in her hands to draped on her shoulders. It is an unannounced jump cut. Frames: `cuts/a262.png`. | A 0.7 s dissolve on the same plate between S2-00a-up and S2-00b-up (only the figure changes, so there is no background ghost), or a hard cut to a different angle. |
| 4 | 20.93-21.13 (628-634) | should | ghost | b1 > b2: his jeans leg fades in as a see-through leg over the sneaker for 6 frames (`cuts/b1b2b3.png`, 630-632). | Hard cut on the action (same plate) at 631. |
| 5 | 21.80-21.90 (654-657) | should | ghost / continuity | b2 > b3: two pairs of legs, two trolleys and a fading side-lying sneaker on screen together for 4 frames (`cuts/b3ghost.png`). The sneaker lying on its side disappears: he is wearing one shoe in b2 and both in b3. | Hard cut at 655. Better: a b2 where he has stepped into both shoes, so nothing vanishes. |
| 6 | 21.87-23.60 (656-708) | should | dead still | b3 is one mid-stride drawing of walking legs held for 1.75 s under the honk. It reads as a freeze frame of a walk. | Cut to 01a on the honk (22.98, frame 689) to trim it to about 1.1 s, or add a second step drawing (GIF method). |
| 7 | 23.60-23.63 (708 > 709) | should | continuity (who holds what) | The trolley changes hands. In b3, seen from behind, it is on picture-right, his RIGHT side. In 01a, where he faces the camera, it is in his LEFT hand (picture-right) and the phone is in his right. | Mirror the trolley in b2/b3 to his left side (picture-left from behind). Or redraw 01a with the trolley in his right hand and the phone in his left. |
| 8 | 23.63-26.67 (709-800) | nit | stillness | In 01a he is one frozen drawing (bent over the trolley, phone in hand) for 3.0 s while she says "Beta, ek baar gale toh...". The push is the only movement. | A second drawing of him straightening or glancing at his phone around 25.3 s (features or upper body only, on the locked plate). |
| 9 | 28.00-30.67 (840-920) | should | continuity (who is where) | The feet shot is staged INSIDE the hall: the front door, the threshold and the outside doormat are about 2 m behind her slippers (`full/f880-half.png`). In 02f (26.0-28.7) and 03a (30.0) she stands IN the doorway and he is outside on the porch. Viewers get only 2 s, but by the stage rule it is a placement break. (S3-02b/02c were approved frames, so this one is his call.) | Re-plate the background to match 02f: low camera on the porch, the threshold strip right behind her heels and the hall interior beyond. Change the background only; keep the hand and slippers (in-place edit). |
| 10 | 26.00-26.67 and 28.00-28.67 (780-800, 840-860) | nit | dissolve | 01a > 02f and 02f > feet. Her front face ghosts over his back (01a > 02f), then over her own slippers (02f > feet), for about 10 frames each. No face sits on a face, so it is only busy. | Accept. Or shift each dissolve 4 frames so the 50 % point falls between the faces. |
| 11 | **32.83-33.50 (985-1005)** | **must** | **say-see + face ghost** | (a) The SLAM lands on frame 985 while 03a still shows the cab's rear door OPEN, with him outside the car loading the trolley. For about 10 frames you hear the door shut and see it open: MISMATCH. (b) The dissolve from her back to her front close-up grows her face out of the back of her own head and braid (993-1000, `cuts/d985.png`). | Hard cut 03a > 03c-cu exactly on the slam, frame 985. BUILD-R5-BRIEF already allows hard cuts on the slam ("the thud, the slam, the cab honk"). That fixes (a) and (b) together. Keep 03c-cu's 2.2 s push. |
| 12 | **35.00-35.67 (1049-1069)** | **must** | **face-over-face dissolve** | 03c-cu > 03b: the big close face and the small medium face are both on screen for about 12 frames (1055-1066: two noses, four eyes, `cuts/d1049.png`). Her tease starts at 1060, so the small mouth flaps inside the ghost of the big pressed-lip face. | Hard cut on the hold at 1060, the first syllable of "Aaoge" (reel-qa: a hard cut, never a face-over-face dissolve). If he insists on dissolves only, the alternative is a dissolve to a 03b crop at the close-up's face size, i.e. a zoom-through, which he rejected. So the hard cut is the fix; tell him why. |
| 13 | 35.33-38.70 (1060-1161) | should | expression at phone size | The tease is meant to have "eyes wet the whole line". In the medium 03b her face is about 120 px wide, the wet lower lids disappear at phone size, and she reads as a plain, happy tease (`phone360.png`, 1100). | Features-only edit of 03b and 03b-m-closed: inner brows up harder and lower lids brighter and fuller (one shine line each). Check at 1/8 with `face_check.py phone`. Or play the line on a closer framing of 03b. |
| 14 | 38.03-38.67 (1141-1160) | nit | dissolve | 03b > 04f: his big face over her small body for about 10 frames. These are different people, so it is busy but not a ghost of one face. | Accept, or a hard cut at his first laugh (1150). |
| 15 | 39.37-41.43 vs 30.0-33.5 | nit | set | The lane changes: in 03a the gate opens onto a yellow house across the road, and in 04c across the road is a compound wall with trees and a strongly leaning pole. The 01a lane is different again. | Accept (different directions), or straighten the pole in 04c. |
| 16 | 41.43-42.40 (1243-1272) | should | eyeline | "ungli nahi hataunga!" lands on 05a, whose plan says "eyes to the switch". Her pupils look up-right, ABOVE the brass switch at her nose height (`full/f1260-mid.png`). In the 05b/05c close-ups the switch sits at the far right edge and she looks over it, so it reads as looking down the lane, not at the bell. | Features-only pupil edit on 05a: irises right and slightly DOWN onto the switch. For the close-ups, either keep the switch plate visible at the right edge with her gaze level on it, or accept that she is looking at the lane (then the bell beat is carried by 05a only). |
| 17 | **42.63-43.10 (1279-1290)** | **must** | **face-over-face dissolve** | 05a > 05b-cu: the medium face and the close face are on screen together, with four eyes and two bindis (`cuts/d1273.png`). | Hard cut on the hold at about 1280, after "hataunga!" ends (1265). Same reasoning as #12. |
| 18 | 44.43-48.30 (1343-1449) | should | expression arc | 05c-cu, the peak of the act ("level 3"), is almost the same face as 03c-cu ("level 2"): brows up, lips pressed, eyes brimming, looking up-right, same size (`phone360.png` 1030 vs 1400). The peak does not climb. | Features-only edit of 05c-cu: inner brows higher and knitted, chin pushed up (AU17), mouth corners pulled down a little, lower lids fuller with one bright line each. No falling tear, no red. Judge it next to 03c-cu at 1/8. |
| 19 | 45.73-45.92 | nit | say-see | The breath catch is still in the mix, but the catch frames were cut, so a breath is heard over a perfectly still face. | Remove the breath from the mix (sound QA), or a 4-frame chin/shoulder lift on the locked plate. |
| 20 | 33.5-35.0, 42.4-48.3 vs 03b/05a | nit | light | The close-ups are lit flat and dim, like an indoor shot, while the mediums of the same moment are on a sunlit porch. | Warm and brighten the close-ups about 8-10 % toward 03b's skin tone, or accept. |
| 21 | 23.6-30.67 vs 30.0-33.5 | nit | set | The door leaf is bright orange in 01a and the feet shot, but dark brown in 03a and the close-ups. | Match 03a's door colour to 01a (colour grade), or accept. |
| 22 | 14.03-16.03 (421-470) > 16.03 | nit | continuity | The boy still has his shoes on in her arms, and the next shot has the shoes kicked off on the floor. The 0.7 s dissolve lets it pass as time passing. | Accept. |

Frame paths for the must items: `reviews/qa-r5b-visual-frames/cuts/d985.png`, `cuts/d1049.png`, `cuts/d1273.png`.

### Rushed or too long?
- Nothing in scene 3 feels rushed now. The empty step (2.8 s), the close-up after the slam (2.1 s effective) and the
  final hold on 05c (3.9 s) breathe as the pacing plan asks.
- **Too long / too still:** from the hug to 01a (16.0 to 23.6 s) there are 7.6 s of shoes and legs in three nearly
  still pictures (shoes 3.2 s, sneakers about 1 s, frozen walking legs 1.75 s). Trimming b3 (#6) and fixing the ghost
  legs (#4, #5) make it flow. The shoe > sneaker match dissolve itself is strong: keep it.
- 01a (3.0 s, him frozen) is the other spot that sits still too long (#8).

## 3. Say-see (one row per spoken line; voice stem `sound/r4/stems/voice.wav`)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.00-1.08 | Aa rahi hoon... aa rahi hoon! (old Mummy) | H1 her, mouth open (0-0.57) > H3 her feet hurrying | MATCH |
| 2.03-3.18 | groans after the fall | H5 her face on the floor | MATCH |
| 4.81-5.05 | breath | H9f on the floor, hand to the light under the door | MATCH |
| 9.63-11.27 | Ghanti tod doge kya! | over her shoulder: the boy grinning, finger on the bell | MATCH |
| 11.54-12.32 | Ungli hatao! | the same > cut to the bell insert 12.13; finger lifts 12.43 as the bell dies | MATCH |
| 13.46-15.07 | (giggle, Chhota) | jump > hug, his laughing face | MATCH |
| 21.14-22.91 | Mummy, flight chhoot jayegi! (Beta) | his foot into the sneaker > walking legs with the trolley (approved reorder, HANDOFF) | MATCH |
| 24.48-26.84 | Beta, ek baar gale toh... (Mummy) | 01a her back, her hand reaching > 02f her arms open | MATCH |
| 28.36-29.45 | Pahunch ke phone karta hoon. (Beta) | the feet shot: his hand barely touches her slipper (touch at 28.90) | MATCH |
| 32.83 | (SLAM) | 03a: the cab door still OPEN, him outside the car | **MISMATCH** (#11) |
| 35.33-37.77 | Aaoge toh ghanti aaram se bajana! | 03b, lip flap visibly opening and closing (`mouth-03b.png`); starts inside the face ghost | MATCH (ghost #12) |
| 38.3-40.0 | [laughs] Bilkul nahi! Jab tak daantogi nahi, | 04f/04g in the cab window, lip flap open and closed | MATCH |
| 40.0-42.2 | ungli nahi hataunga! | 04c the cab pulls away > 05a her (full on "ungli" 41.43) | MATCH (eyeline #16) |
| 45.73-45.92 | breath catch | 05c-cu completely still | weak (#19) |

## 4. SFX on picture (visual side only; the mix is SOUND-QA-R5's job)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Thud | 1.57 (47) | hard cut to her face on the floor with the approved jolt | 0 |
| Bell rings / dies | 7.4-12.43 | the boy's finger on the switch; it lifts at 12.43 (373) | 0 |
| Honk | 22.98 | off-screen; the cab is seen at 23.63 | off-screen cause, fine |
| Slam | 32.83 (985) | **no slam on screen; the door is shown open** | contradiction (#11) |
| Cab rolls away | 40.0-41.0 | the car eases left out of 04c | on picture |

## 5. Scripted results

- ffprobe: 1080x1920, H.264, 30 fps, AAC 48 kHz stereo, 49.333 s (1480 frames). Matches CHECK.md.
- blackdetect: black only 48.27-49.30 (the planned end). freezedetect (0.003, 1.0 s): none.
- `scripts/flicker_scan.py`: 0 flash frames. `scripts/dropout_scan.py`: 0 suspect frames.
- ebur128: -14.1 LUFS integrated, true peak -1.8 dBFS, LRA 10.5 LU. silencedetect (-45 dB, 0.5 s): no digital silence.
- Camera log (`video/r5/hook-s2-s3-r5b-cam.json`): every shot is linear, no frame-to-frame steps. Pushes 1.035-1.04.
  Speeds range from 1.6e-4 to 18.7e-4 per frame (#1). H4/H5 are the approved action moves (1.00 > 1.08 > jolt 1.21 > 1.05 > 1.00).
- Safe zone (`safezone.png`): no face, contact point (hand on slipper), bell, cab or wave under the UI. The
  side-lying sneaker's toe sits in the right-button zone on b1/b2, as approved in r4.
- Not run: `check_framing.py` (it reads HyperFrames HTML; this is a python build). QuickTime playback: not possible
  from here, but every frame was decoded and none is frozen or duplicated beyond the designed holds.

## 6. What is good (do not break it)

- Every hard cut is a clean single step. No black, flash or dropout anywhere, and loudness is on target.
- Era and age continuity hold: old Mummy (white hair) in the hook; young Mummy (bun with a claw clip, blue floral
  nightie) in scene 2; Mummy at 48 with grey temple streaks in EVERY scene 3 shot, mediums and close-ups alike. The
  same hall carries through (flower picture, key hooks, shoe rack), aged in the hook.
- The boy's gold RIGHT eye (picture-left) is correct in 02b, the hug, the cab close-up and 04g, as briefed in refs1.
- The hand on her slipper is clean: five fingers, the fingertips just touch, the sleeve matches 01a (denim, yellow cuff).
- The door stays on the same side in every camera (leaf picture-right from inside, picture-left from the porch), and so
  does the bell switch (picture-left from inside, picture-right from outside).
- Faces at phone size: 03c-cu (holding back hurt), 05b-cu (wet-eyed smile) and 02f (hopeful, stalling) read as planned.
  Wet eyes show as shine only, with no red and no falling tear, as the plan wants.
- The shoes > sneakers match dissolve (576-596) and the 05b-cu > 05c-cu features dissolve (1323-1343, no ghost) are
  the best transitions in the cut.
- The lip flap visibly changes on both talking shots (03b and 04f/04g).
