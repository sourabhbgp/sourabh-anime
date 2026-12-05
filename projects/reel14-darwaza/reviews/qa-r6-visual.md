# Reel 14 Darwaza: independent VISUAL/technical QA of `video/r6/hook-s4-r6.mp4` (hook, scene 2, time jump, scene 3, scene 4)

Reviewer: independent QA (did not build it), 2026-12-05. Skills: reel-qa, continuity-check, reel-expression, hand-action.
First pass blind (render only), then `director/EMOTION-PACING.md`, `BUILD-R6-BRIEF.md`, `director/PLAN-scene4.md`,
`script-roman.txt`, `sound/r6/CLOCK.md` + `reel-r6.json` (line times), then `video/r6/CHECK.md`, then the r5b QA.
Frames: `reviews/qa-r6-visual-frames/` (2 fps sheets `sheet_01-08.png`, every cut stepped in `cuts/cut_<frame>.png`,
dissolves `cuts/s2open.png`, `cuts/timejump.png`, `cuts/s3s4.png`, `cuts/s4_1b.png`, faces at phone size `phone360.png`).
Frame numbers are 0-based at 30 fps; timecodes are reel seconds.

## 1. Verdict: FAIL

**5 must, 4 should, 8 nit.** The technical scans are clean and almost every r5b fix holds. Four of the five musts are
the same problem: **a pose change on one locked plate with no in-between drawing.** Three are one-frame snaps in
scene 4 (his head drops, her hand jumps from the phone to her chest, her head tilts). The fourth is the new scene 2
same-plate dissolve, which now puts two young Mummys on screen at once (two faces, three arms). The fifth is a
continuity break in scene 3: her braid hangs down her back in the back views and over her right shoulder in the
front views.

## 2. Issues (by time)

| # | Timecode (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | **7.73-8.33 (232-250)** | **must** | **face-over-face dissolve** | S2-00a-up > S2-00b-up, the 0.7 s same-plate dissolve r5b #3 asked for. The figure changes pose AND position (mid-stride with the dupatta in her hands > standing at the door, hand on the lever). For about 12 frames there are two young Mummys: two overlapping faces in profile (four eyes, two noses at 240-244), a third arm reaching for the lever, a doubled dupatta. Frame: `cuts/s2open.png` row 3 col 9 to row 4 col 4; full size: `cuts/s2ghost-234-246.png`. | Do not dissolve between two poses. Best and cheapest: drop S2-00b-up and hard cut from the walking shot (end it about 7.9 s, frame 237) to the over-her-shoulder door shot, with the bolt sound on the cut (a new angle on the action). Second best: 2 in-between drawings on the locked plate (her last step, her hand going to the lever), held on threes (GIF method), then 00b. |
| 2 | **22.27-25.00, 29.00-31.47 vs 25.00-27.00, 31.47-46.60 (668-1397)** | **must** | **continuity (hair)** | Her braid changes place across cuts four times in 24 s. Back views (01a over her shoulder, 03a her back at the door, and S4-01a at 47.3) show it hanging DOWN HER BACK. Front views (02f arms open, 03c-cu, 03b, 05a, 05b/05c-cu, S4 shot 3) show it in FRONT over her right shoulder (picture-left). At phone size the thick black braid is one of the most visible shapes in the frame. | Single-region edit of the three back-view plates only (S3-01a, S3-03a, S4-01a): the braid goes over her RIGHT shoulder to the front, so from behind only its top curve shows at the right side of her neck and the back of her blouse is clear. The five front frames stay as they are. Re-check each edit against 02f at full size. |
| 3 | **52.80 (1583 > 1584)** | **must** | **pop (head snap)** | S4-02c > 02a in one frame: his whole head drops from looking up at the snow to facing front, and the phone, hair and beanie jump with it, on the first syllable of "Mummy!". The plan asked for a 4-frame dissolve. The builder chose a hard cut to avoid a double head, which is right, but a full-head swap on a locked plate is the "bulb blinking" pop Sourabh rejected (reel-expression). Frame: see the pair 1583/1584 in `cuts/cut_1554.png` row 2. | 2 in-between drawings of the head coming down (in-place edits of 02c: head a third and two thirds of the way down, phone following), on twos at 1578-1583, so the move ends as "Mummy!" starts. No dissolve. |
| 4 | **56.47 (1693 > 1694)** | **must** | **pop (hand teleport)** | S4-03c > 03a: her right hand jumps in one frame from the phone (both hands clasped at her ear) to flat on her chest. Her head and braid also shift. It lands on "Khaana", so the eye is on her. CHECK.md lists it as a deliberate hard swap. Frame: `cuts/cut_1693.png` row 1 col 6 > 7. | Hand-action method: 3 or 4 in-place drawings of the right hand leaving the phone and settling on her chest (forearm and hand only, the rest = 03c's pixels), on twos over about 0.25 s, starting just after "Pahunch gaya" ends. Keep the 12-frame features dissolve for the face, on a locked head. |
| 5 | **57.87 (1735 > 1736)** | **must** | **pop (head tilt)** | S4-03a > 03b in one frame: her head tilts toward the phone, the eyes and mouth jump, and a tear line appears from nothing. This is on the hold the whole scene builds to (the relief beat). CHECK.md: the dissolve was tried and gave four eyes. Frame: `cuts/cut_1735.png` row 1 col 7 > 8. | Rebuild 03b as a features-only edit on 03a's head (no tilt): soft smile, glassy eyes, the one thin tear line. Then a 10-12 frame features dissolve on the locked head (the same method as 05b-cu > 05c-cu, which works). If the tilt is wanted, add 2 in-between head drawings instead, never a one-frame swap. |
| 6 | 34.00-36.70 (1020-1100) | should | expression at phone size (r5b #13 still open) | 03b's tease is meant to have wet eyes. Art v4 has them at full size, but in the medium her face is about 40 px wide at 360 px and the shine disappears. She reads as a plain, cheerful tease (`phone360.png`, panel 3). | As r5b #13: features-only edit with the inner brows up harder and the lower lids brighter and fuller. Or play the line on a closer framing (a crop of 03b to medium close). Judge it at 1/8 with `face_check.py phone`. |
| 7 | 41.07-46.60 (1232-1397) | should | expression arc (r5b #18 still open) | 05c-cu, the peak of the act ("level 3"), is still nearly the same face as 03c-cu ("level 2"): same brows, pressed lips, brimming eyes, same size and gaze (`phone360.png` panels 2 and 6). The peak does not climb. | As r5b #18: features-only edit of 05c-cu. Inner brows higher and knitted, chin pushed up, mouth corners a little down, fuller lower lids with one bright line each, no red, no falling tear. Judge it next to 03c-cu at 1/8. |
| 8 | 46.60-47.30 (1398-1418) | should | dissolve | S3 > S4 (0.7 s, the plan said 12 frames): her close face fades through the porch tree, so for about 10 frames there are leaves across her face (1404-1412). Her front face (top) and the back of her head (bottom left) are also on screen together. It reads muddy, not "hours later". `cuts/s3s4.png` rows 1-2. | Use the plan's 12 frames, and start it on her held face so the mix passes through quickly. Or dissolve the sky first (a soft top-down wipe dissolve) so her face clears before the tree comes in. |
| 9 | 50.27-51.00 (1508-1530) | should | dissolve | 1 > 1b: two different planes are in the sky at once (the small contrail jet up top and the big jet in the middle) for about 15 frames. Then the ghost of her head and the lane poles sit over the cloud sea until 1528, after the jet is solid. `cuts/s4_1b.png` rows 2-3. | Fade the shot-1 jet sprite out over the first 4 frames of the dissolve (or let it leave frame before 1508), so only one plane exists. Keep the 0.7 s plate dissolve. |
| 10 | 12.73-13.33 (382-399) | nit | stillness (approved S2) | The boy's jump is one mid-air drawing held about 0.5 s. | Accept (approved), or a second drawing on the way down. |
| 11 | 13.33-15.00 vs 8.73-13.33 | nit | continuity (hair colour) | Young Mummy's bun is near-black with the claw clip over her shoulder, then a warmer red-brown in the hug. | Colour-match the hug's hair to 02b (grade the hair region), or accept. |
| 12 | 20.33 > 21.17 (610 > 635) | nit | continuity | b2: one sneaker on his foot, the other still lying on its side. b3: both on. Across a hard cut this reads as time passing. | Accept. |
| 13 | 22.27-25.00 vs 29.00-31.47 | nit | set (r5b #15, accepted) | It is the same door at the same moment, but 01a looks down a long tree-lined lane with a car parked far off, while 03a looks straight across at a yellow house. 04c's lane is a third view. | Accept (approved), or regrade 01a's lane toward 03a. |
| 14 | 29.00 vs 27.00 | nit | staging | In 02f and the feet shot she is on the doorstep or porch. In 03a she stands about 1.5 m back inside the hall, arms open. | Accept (she stepped back as he left), or crop 03a so the threshold sits nearer her feet. |
| 15 | 23.6-31.5 vs 31.5-46.6 | nit | set (r5b #21, accepted) | The door leaf is bright orange in 01a and the feet shot, and brown in 03a and the close-ups. | Accept, or grade 03a toward 01a. |
| 16 | 47.30-50.27 | nit | framing | S4-01a: the back of her head sits low, partly in the caption zone (head about y 1190-1630). Her lost profile and the plane are above it. | Accept. Or nudge the push anchor 5 % up. |
| 17 | 50.97-51.80 | nit | pacing | The flight shot is solid for only 0.83 s between a 0.7 s dissolve and the gust cut. The plan budgeted 1.2 s, and it is the one beat that says "he flew". | Add 0.3-0.4 s to 1b if the length allows (the jet slide extends the same rate). |

Frame paths for the musts: `cuts/s2ghost-234-246.png` (#1), `braid-700-780-900-1060-1215.png` (#2), `cuts/s4-pop-1583-1584.png` (#3),
`cuts/s4-pops-1693-1694-1735-1736.png` (#4, #5).

### Rushed or too long?
- **Nothing is rushed in scene 3 now.** The empty step (2.5 s), the close-up after the slam (2.5 s), the tease (2.7 s)
  and 05b/05c-cu (5.5 s) breathe as the pacing plan asks. Scene 4's shape is right: 3.7 s on her and the plane, his
  arrival 3.5 s, then her relief at 8.1 s with the fade.
- **A bit long:** the hug-to-honk run of objects (15.7-22.27, 6.6 s: shoes about 2.6 s, sneakers 1.7 s, b2 0.8 s,
  b3 1.1 s) is the stillest stretch of the reel. It works now that b3 is cut on the honk; do not add to it.
- **A bit short:** the flight (#17). The hug (1.67 s) shows his face, not hers, so the "love we will lose" beat
  the pacing plan wanted on HER laughing face is not in the picture (approved scene 2, so his call).

## 3. Say-see (one row per spoken line; times from `sound/r6/reel-r6.json`)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.20-1.02 | Aa rahi hoon... aa rahi hoon! | H1 her, mouth open (0-0.57) > her feet hurrying | MATCH (approved hook) |
| 8.93-11.59 | Ghanti tod doge kya! Ungli hatao! | over her shoulder: the boy grinning, finger on the bell > bell insert 11.43; the finger lifts after the line | MATCH |
| 12.7-14.0 | (giggle) | jump > hug, his laughing face | MATCH |
| 20.43-22.18 | Mummy, flight chhoot jayegi! | his foot into the sneaker (20.33) > walking legs with the trolley (approved reorder) | MATCH |
| 23.13-25.48 | Beta, ek baar gale toh... | 01a her back, her hand reaching > 02f her arms open at 25.0 | MATCH |
| 27.13-28.09 | Pahunch ke phone karta hoon. | the feet shot: his fingertips touch her slipper toe (about 28.0) | MATCH |
| 31.47 | (SLAM) | hard cut 03a > 03c-cu on the slam | MATCH (r5b #11 fixed) |
| 33.98-36.61 | Aaoge toh ghanti aaram se bajana! | cut to 03b at 34.00, lip flap 25 flips | MATCH (phone-size eyes #6) |
| 36.71-38.34 | (laugh) Bilkul nahi! | 04f/04g in the cab window, lip flap 14 flips (these are the 14 dropout-scan suspects, 1103-1140) | MATCH |
| 38.34-40.0 | Jab tak daantogi nahi, | 04c the wide, the car waits, then pulls away left and is gone behind the gate post by 39.6 | MATCH |
| 40.0-41.06 | ungli nahi hataunga! | 05a: her eyes on the brass switch (r5b #16 fixed) | MATCH |
| 52.80-54.36 | Mummy! Pahunch gaya! | S4-02a/02b lip flap (13 flips, closed in the gap 1603-1610) | MATCH (head pop on the first frame, #3) |
| 56.46-58.35 | Khaana bhi kha liya, daanto mat! (phone) | her relief face, no lip (she listens) | MATCH (hand pop at 56.47, head pop at 57.87: #4, #5) |

No mouth moves in silence; no listener makes her own coming line's gesture. A visual event every 2-3.5 s throughout.

## 4. SFX on picture (visual side only; the mix is in `qa-r6-audio.md`)

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Thud | 1.57 (47) | hard cut to her face on the floor (approved H5) | 0 |
| Bell / bell dies | 6.7-12.5 | the finger on the switch; it lifts in the insert | 0 |
| Honk | 22.27 (668) | cut 03-b3 > 01a on it; the cab is seen at 29.0 | off-screen cause, fine |
| Slam | 31.47 (944) | hard cut to her close-up (the door slam is off screen) | 0 |
| Cab pulls away | 38.9-39.6 | the car eases left, out behind the gate post | on picture |
| Jet | 47.3-51.8 | the plane crosses in shot 1 and shot 1b | on picture |
| Snow gust, jet stops dead | 51.80 (1554) | hard cut to the airport | 0 |
| Breath puffs | 1574 / 1604 / 1634 | faint white puffs at his mouth (seen at 1604-1610) | on picture |

## 5. Scripted results

- ffprobe: 1080x1920, H.264, 30 fps, AAC 48 kHz stereo, 63.333 s (1900 frames). Matches CHECK.md and the sound clock.
- blackdetect (0.2 s): none. At 0.05 s: 63.20-63.33 (the last 3 frames of the 1.0 s fade, designed).
  freezedetect (n 0.003, 1.5 s): none.
- `scripts/flicker_scan.py`: 0 flash frames. `scripts/dropout_scan.py`: 14 suspects (1103-1140), all the 04f/04g mouth
  flips (looked at every one: same head, only the mouth and jaw change).
- ebur128: -14.1 LUFS integrated, true peak -1.7 dBFS, LRA 6.4 LU. silencedetect (-45 dB, 1.0 s): no digital silence.
- Camera (`hook-s4-r6-cam.json`, every frame): every shot after the hook pushes at 3.0e-4 per frame. The long shots are
  capped at 1.04 and run at 1.65-2.15e-4 (the jump, 05b/05c-cu, S4 shot 3). There is no pull, pan or speed change
  inside any shot. The hook's crash-in (39-46) and eased pull-out (47-95) are the approved H4/H5 actions. r5b #1 fixed.
- Cuts (scene-change detector + the camera log): 28 joins, all as CHECK.md lists them. Every hard cut is one clean step.
- Safe zones: the builder's `safezone.png` and my frames agree. No face, contact point, bell, plane or wave is under the
  UI. Only #16 (the back of her head) is low. No on-screen text anywhere; the airport signs are pictograms only.
- `check_framing.py`: not run (it reads HyperFrames HTML; this is a python build, as in r5b). QuickTime playback: not
  possible from here, but every frame was decoded and none is frozen or duplicated beyond the designed holds.

## 6. r5b fixes, checked (read after my own pass)

| r5b # | Item | Now |
|---|---|---|
| 1 | one camera rate | FIXED (measured 3.0e-4 per frame) |
| 2 | young Mummy pops in | FIXED (7-frame fade-in at 214) |
| 3 | 00a > 00b jump cut | **REPLACED BY A NEW FAIL** (#1: the same-plate dissolve doubles her) |
| 4, 5 | ghost legs b1 > b2 > b3 | FIXED (hard cuts 610, 635) |
| 6 | b3 too long | FIXED (cut on the honk at 668, b3 1.1 s) |
| 7 | trolley changes hands | FIXED (his left hand in b3 and 01a) |
| 9 | feet shot staged inside | FIXED (porch, the threshold right behind her heels, hall beyond) |
| 10, 11, 12, 14, 17 | dissolves to hard cuts (slam, "Aaoge", laugh, "hataunga") | FIXED: no face-over-face dissolve left in scene 3; the slam no longer shows an open door |
| 13 | tease eyes wet | PARTLY: wet at full size, not at phone size (#6) |
| 16 | 05a eyeline | FIXED (pupils on the switch) |
| 18 | 05c peak face | OPEN (#7; not in the r6 brief) |
| 20 | close-ups warmed | FIXED (skin now close to 03b) |
| 8, 15, 21, 22 | accepted | unchanged |

## 7. What is good (do not break it)

- Clean technically: no black, flash, freeze or dropout; loudness on target; one camera rate everywhere.
- Scene 3 cutting is now right. Hard cuts on the honk, the slam, "Aaoge", the laugh and "ungli", and the only same-face
  dissolve (05b-cu > 05c-cu) is registered with no ghost.
- Faces read at phone size where it matters: 02f (hope stalling), 03c-cu (holding back hurt), 05b-cu (wet smile), and
  all three of her scene 4 faces (held breath > relief > soft smile with one thin tear line). No red under any eye. Her
  tears stay light, as briefed.
- Hands: his fingertips on her slipper (five digits, denim sleeve with the yellow cuff, matching 01a); his phone hand
  and trolley hand at the airport match the plan; her bangles stay on both wrists in every shot.
- Era and props hold: white-haired Mummy in the hook, young Mummy in scene 2, grey temples at 48 in every scene 3 and 4
  shot; sindoor and bindi throughout (Papa alive). Her cream plastic chair, the stool with his school photo and the
  steel glass in scene 4 are the same objects as the hook, which pays off well. The door and the bell switch keep their
  sides in every camera. His gold right eye (picture-left) is right at the cab window and the airport.
- Scene 4 code motion works: the plane moves left to right in both sky shots, two depths of snow, breath puffs, and a
  hard cut on the gust. The travel reads as lane > sky > abroad.
