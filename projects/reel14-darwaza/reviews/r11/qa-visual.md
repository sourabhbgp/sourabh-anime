# Reel 14 Darwaza r11: independent visual and technical QA

Render: `video/r11/darwaza-r11.mp4` (162.5 s, 4875 frames). Reviewer: fresh agent, did not build it. Method: `reel-qa`,
`continuity-check`, `reel-expression`, `hand-action`. I watched the reel as labelled 2 fps sheets first. Then I checked
every hard cut (frames -2 to +6), every dissolve and dip frame by frame, and full-size frames for hands, doors, bumps and
hair. Motion was measured per frame with optical flow, with the camera push taken out, and drawn as a per-shot heat map.
I read the context docs and the builder's CHECK.md only after that pass. Evidence frames are in `reviews/r11/qa-visual-frames/`.
Times are r11 seconds (frame = s x 30).

## 1. Verdict: FAIL

| Severity | Count |
|---|---|
| must | 11 (4 continuity breaks, 2 merges, 5 one-frame pops on story beats) |
| should | 22 |
| nit | 9 |
| still stretches (table 3) | 36, 10 of them 4 s or longer |

There is no black frame, flash, freeze, text or em-dash. Loudness and format pass. Hands are correct at full size.

Sourabh's r10 words were "looks like an image, merges look bad, transitions not proper, small things everywhere". The
measurements back all four:
- **Image.** Every shot is a held drawing under the same push (0.0178 z/s from 1.000; 46 of 49 shots). The only things
  that move are mouths and, at changes, whole-drawing swaps.
- **Merges.** Three dissolves mix unrelated pictures (two Betas, a boy's face on the floor, a ghost hand and braid).
- **Transitions and small things.** About 20 in-shot changes are one-frame swaps with no in-between.

## 2. Issues (by time)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.10-0.17 (4-5) | nit | pop (approved hook) | H1 to H1b: her whole body jumps from leaning forward to upright in one frame. | Accept (approved). Or add 1 in-between on the locked chair plate. |
| 2 | 3.17-5.50 | nit | still (approved hook) | The floor wide: nothing moves for 2.3 s. | Accept, or let her fingers creep 2 drawings toward the door light. |
| 3 | 6.70-9.57 (201-287), 9.60 (288-289) | should | still + head swap | The boy at the door is one drawing for 2.9 s under "Ghanti tod doge kya!". At 9.60 his whole head swaps in one frame (grin to closed smirk; the hair changes). | Head locked, features only: a 6-8 frame features dissolve grin to smirk. His pressing finger bounces 2 drawings on twos, and her head over the shoulder shakes once (2 drawings) on "Ungli hatao!". |
| 4 | 10.23-11.13 vs 21.0, 70.7, 73.3, 114.5, 145.1 | should | continuity (the switch) | S2's switch is a white plastic square on a cream wall. From S3 on it is a brass box. Beat 2 of scene 10 calls it "the old switch", the same one. | Single-region edit of the S2 insert (and the switch in the 6.7 s wide): the same brass box, newer and brighter. Or age the brass box from S2's white one. Pick one object. |
| 5 | 11.73-13.40 | nit | still (r6 #10 open) | The hug is one drawing for 1.7 s, and the jump before it is one mid-air drawing held 0.6 s. | Accept, or 2 drawings of her swinging him round. |
| 6 | 13.40-14.10 (402-423) | should | merge | The hug to shoes dissolve is not uniform. Her head fades first while the boy's grinning face stays solid and floats across the floor over the shoes (410-418). His hair turns brown mid-way. Frame: `hug-shoes-dissolve-398-428.jpg`. | A plain uniform 12-frame dissolve. Better: a hard cut to the shoes on the giggle's end, with the push carrying it. |
| 7 | 19.17 (575) | should | pop | Beta 25 drags the trolley in 2 drawings: one swap, then he is frozen for 1.7 s. | 2 more drawings on twos (a step and a tug), or hold the first drawing and cut earlier. |
| 8 | 20.90-22.90 | should | age (48) | S3-02f, her front with arms open: the hair is nearly all black and she reads about 30. The close at 27.4 has a clear grey streak. Frame: `door-hinge-...jpg`, panel 627. | Single-region hair edit: the left-temple grey streak exactly as in 03c-cu (27.4). |
| 9 | 23.43 (703), 23.83 (715) | should | pop (hand) | His hand to her feet snaps down in one frame and snaps back in one frame. | 2 in-place in-betweens each way (hand-action method: forearm and hand only, the rest = plate pixels). |
| 10 | 24.90-27.37 vs 20.9 / 27.4 on | should | continuity (braid; r6 #2 STILL OPEN) | Back views show the braid down her back. Front views show it over her right shoulder in front. | As r6 #2: edit the back-view plates (S3-01a, S3-03a) so the braid goes forward over the shoulder. |
| 11 | 29.90-32.60, 36.0-41.5 | should | expression (r6 #6, #7 still open) | The tease in the wide reads as a plain cheerful tease at 360 px (wet eyes invisible at about 50 px). The 05c peak at 41 is nearly the same face as 03c-cu at 27.4. | As r6 #6 and #7 (phone-size test with `face_check.py`). |
| 12 | 32.60-34.23 | should | still | Cab window: "Bilkul nahi!" with his hand raised mid-wave, but the hand never waves. Only the mouth moves. | 3 wave drawings on twos (the hand only, locked plate). |
| 13 | 43.93-44.10 (1316-1321) | nit | timing | The hand leaves the phone for her chest in 5 frames. This is r6 #4, now in-betweened, but it snaps on a tender beat. | Retime the same drawings on twos (about 10 frames). |
| 14 | **48.77-49.77 (1463-1493)** | **must** | **merge (ghost hand, two braids)** | The ageing dissolve 48 to 55: her hand on her chest fades out in place while 55 has it down. For about 20 frames there is a translucent ghost hand on the saree and two braid tails (one ending at the waist, one lower and greyer). Frame: `age-dissolve-1460-1494.jpg` (1470, 1478, 1486). | Make both plates share the pose. Either lower her hand with 3 in-place drawings on the 48 plate before the dissolve, or edit the 55 plate to keep the hand on her chest. Match the braid length and path. Then the dissolve changes only hair colour, face, bindi and light. |
| 15 | **52.70-52.73 (1581-1582)** | **must** | **pop (person appears)** | The colleague appears at the glass door from nothing in one frame, while Mummy's question plays. Frame: `colleague-pop-52-phone-57.jpg`. | Let him walk in from the right edge (3 drawings over about 10 frames), or have him there from the shot's first frame. |
| 16 | 57.27, 57.40 (1718, 1722) | should | pop (hand, background) | He lowers the phone in two one-frame jumps (ear, chest, lap). The colleague turns away in one frame at 1722. | 3 in-between arm drawings on twos; 2 for the colleague's turn. |
| 17 | 62.67 (1880) | should | pop (hand) | Mummy 55 lowers the phone from her ear in one frame. | 2-3 in-place arm drawings on twos. |
| 18 | 64.53-65.33, 67.53-68.33, 68.33 (2049-2050) | should | merge + pop | Two 0.8 s dissolves between unrelated framings. The phone insert ghosts over the wide. Then a faint face from the 55 wide floats over the hook chair (68.20-68.30). Right after the dissolve, H1b pops to H1c in one frame (left by the A11 trim). | Dips (as the A8/A13 warm dips) or hard cuts. Start the hook echo on H1c so no swap lands right after the dissolve. |
| 19 | 72.43 (2173), 86.83 (2605), 87.03 (2611), 90.33 (2710), 91.93 (2758) | should | pops + plate jump | Every action of the lane boys is a one-frame swap: laughing to running, walking to standing, standing to belly pat, standing to recoil, recoil to run. At 86.83 and 90.33 the house and wall also jump, so the plate is not locked. Frames: `boys-pops-72-75.jpg`, `boys-pops-86-92.jpg`. | Lock one plate per shot. 2 in-betweens per change on twos (GIF method, bodies only). |
| 20 | 73.50-73.60 (2205-2208) | nit | artifact | The ringer's arm leaves with a warm vertical smear above the hand for 3 frames. | Clean the smear, or a 2-frame exit without the trail. |
| 21 | **73.97-74.27 (2219-2228)** | **must** | **flash shot** | A 3-frame dissolve into an 8-frame (0.27 s) shot of the boys running, then a cut to the floor. It reads as a flicker. CUT-PLAN A12 meant to remove this shot. Frame: `flash-run-shot-2215-2230.jpg`. | Do what A12 says: hard cut from the empty switch (73.97) to her on the floor. Or keep at least 1.0 s of the run, with a hard cut in. |
| 22 | 74.87 (2246), 75.07 (2252) | should | pop (head) | "Beta...?": she lifts her head in two whole-head swaps. The face drawing, size and angle change each time. Frame: `floor-headlift-2245-2253.jpg`. | 3-4 in-place drawings of the head rising on twos, with one face drawing (features pasted, not new heads). |
| 23 | **77.33-82.57 (S7) vs 82.57-84.4 (S8), 97.2, 127** | **must** | **continuity (bump)** | The bump is a small pink swelling in S7. The same evening (S8-02) it is a large raised red-purple bump, then purple in S9 and a faint yellow mark at the door. The first jump, within one evening, is a break. Frames: sheet 7, 77.5 vs 82.5. | One bump ledger. S7 (both shots), S8 and S9: one size and colour (S8's red bump, as the script says). S10: faded (days later) is fine. Single-region edits on S7-1 and S7-cu. |
| 24 | 82.57-84.40 | should | still | Her face with the shoes: nothing moves for 1.8 s. | Her thumbs move over the shoes (2-3 drawings), or a slow head tilt. |
| 25 | 95.13-97.17, 99.90-105.00 | should | walk | Beta 45's walk swaps whole drawings every 7 frames (about 4 fps). The hair and head shape change each swap (95.37 vs 95.47), so it stutters. At 99.9-105 he barely moves for 5.1 s although he is walking, and the script's "his steps slow, he stops" never shows. | Walk cycle on twos with the head locked (one head drawing pasted per frame), 8-12 drawings. A visible slow-down and stop on "aur ghanti aaram se bajana", as the beats ask. |
| 26 | 97.17-99.90 | should | lip flap | "Beta! School ki chhutti ho gayi?": the mouth stays in one open-laugh shape. It never closes on the B or the ch. At phone size it reads as a frozen laugh. Frame: `lipflap-nani-97.jpg`. | Chart vowels on her stem and paint open/closed mouth strokes on the key's own face (hand-action step 5). |
| 27 | 105.00-111.80 | should | continuity (grey) | In the S9 close the grey shows only at his picture-right temple. In the walk (95-105) and at the door (115+) both temples are grey. Frame: `beta45-grey-...jpg`. | Hair-region edit: grey at both temples as in the 100 s wide. |
| 28 | 113.30-114.00 (3399-3420) | should | merge | The office to gate "match" dissolve does not match. The front-facing Beta in a sweater (left), the boss, and the back-view Beta in a coat (right) are all on screen for about 10 frames. The trolley shows through his legs. Frame: `office-gate-dissolve-3395-3425.jpg`. | Put the gate Beta where the office Beta stands (a true match), or dip through white like 94.1, or hard cut on the bell press sound. |
| 29 | **115.50-117.50 (S10-03)** | **must** | **continuity (door state)** | While he waits at the bell, the door behind him is OPEN, with the lit hall visible. 1.5 s earlier (114.0) it is shut, and she only opens it at 120.5. Frame: `door-open-behind-him-115.jpg`, `beta45-grey-...jpg` panel 3. | Single-region edit of S10-03: a closed door leaf, matching 114.0. |
| 30 | **117.50-120.47 (S10-04)** | **must** | **continuity (bump)** | Her chair shot reuses the hook drawing: no bump or bruise on her forehead, between the purple bump at 97 and the yellow mark at 127. | Features-region edit: the faded bruise as at 126.8, same side and size. |
| 31 | **120.47-123.87 (S10-06, S10-07)** | **must** | **continuity (door side, set)** | From inside, the door leaf hangs on picture-LEFT. Every other view has it on picture-right from inside (S2 6.7, S3 24.9) and picture-left from outside (20.9, 135.4, 146.7, 157.5). The porch is also another set: wooden beams, a lantern on a chain, no steps, the gate just past the doormat. The real porch is plaster, with the lamp on the ceiling and steps down to the lane. Frame: `door-hinge-230-753-3620-3700-4063-627.jpg`. | Rebuild both plates from the S3 inside plate (753), dusk-graded. The leaf goes on picture-right, with the plaster porch and steps. His raised arm stays to picture-left: from inside, that is the switch side, which is correct now. |
| 32 | **120.73-120.77 (3622-3623)** | **must** | **pop (setup of the twist)** | She opens the door. In one frame she goes from standing with a hand on the lever to bent double with both arms out low, and the door leaf jumps wider. This "arms out at a child's height" beat sets up the twist. Frame: `door-open-pop-120.jpg`. | 3-4 in-place drawings (the hand leaves the lever, the body bends, the arms go out and down) on twos, with the leaf swinging in 2 steps. |
| 33 | 122.37-123.87 | should | still | Beta at the door: one drawing for 1.5 s. | A grin growing (features-only dissolve) or a breath in the shoulders. |
| 34 | 135.73-135.77 (4072-4073) | should | pop | Two-shot: her hands jump from clasped at the chest to one arm out low ("itna sa") in one frame. His head turns in pops. | 3 in-place drawings of her arm, 2 for his head. |
| 35 | 135.43-140.13 | nit | lip flap | In the two-shot her face is about 70 px tall, so the flap cannot be read at phone size. | Accept (her close follows), or the line's first half on her close. |
| 36 | **143.00-143.03 (4290-4291)** | **must** | **pop (whole head)** | Under "mujhe laga woh aa gaya" her raised finger vanishes in one frame and the whole head swaps to a new tilted drawing with lowered eyes: the "bulb blinking" pop (reel-expression). Frame: `pops-143-145-147.jpg` row 1. | Head locked, features only: eyes lower and the smile softens through an 8-10 frame features dissolve. The hand drops in 3 in-place drawings. |
| 37 | **145.27-145.30, 145.63-145.67 (4358-4359, 4369-4370)** | **must** | **pop (the payoff)** | "His hand slides off the switch" pays off "ungli nahi hataunga". The finger jumps in one frame from the button to flat on the wall below, then the hand vanishes in one frame. Frame: `pops-143-145-147.jpg` rows 1-2. | 5-6 drawings: the finger lifts, the hand slides down the wall on twos, then 2-3 more as it exits (or it stays until the cut). |
| 38 | **147.07-147.10 (4412-4413)** | **must** | **pop (the peak action)** | The full bow, the reel's peak gesture, is a one-frame swap from kneeling upright to his forehead at her feet. Her hands swap on the same frame (clasped to one hand out). Frame: `pops-143-145-147.jpg` row 3. | Hand-action / GIF method on one locked plate: 5-6 drawings of him going down over 0.6-0.8 s on twos. Her hand reaches out 6-8 frames later in its own 3 drawings. |
| 39 | 147.10-150.07 | should | still under sobs | The bow: nothing moves for 3 s under his sobs. | His shoulders heave (2 drawings alternating on fours, shoulders only), and her hand trembles toward his head. |
| 40 | 150.07-155.10 | should | expression | He is meant to be sobbing at a stranger's touch (script, beats 12-13). He reads as a serene, content smile with tear lines at phone size. Only her mouth moves for 5 s, and the pallu never wipes. | His features-only edit: brows up and together, mouth corners down, chin quiver, wet eyes, no smile. Her pallu hand makes 2 wipe strokes (3 drawings each). |
| 41 | 150.07 | nit | cut | From his forehead on the floor to him kneeling upright, face up: we never see him rise. | Accept (time passes on the cut), or 1 rising drawing at the end of the bow shot. |
| 42 | 155.60-161.50 | should | eye line | "She looks past him, down the lane": in the close and the last picture she looks up and to the right, which reads as looking at the sky. The lane is below the porch, behind him. | Features edit: eyes level-to-down toward picture-right, head a little forward. Same in the last picture's face. |
| 43 | whole reel | should | camera | 46 of 49 shots run the identical push (z 1.000 to about 1.05-1.10 at 0.0178/s). There is never a pull, lateral drift, rack or locked frame with action. Together with held drawings this is the "still image" feel. | Vary by beat. Locked frames where the character acts. A slow pull on the empty step and the last picture. Lateral drift with parallax only where a real foreground exists (door frame, gate). |
| 44 | mixed | nit | age (68) | Mummy 68 drifts. The hook and S7 faces are deeply lined (reads 75). The door close at 126.8 is rounder and smoother (reads about 62). | Single face reference for 68 (the S10 door close is closest to the brief); judge the hook's face against it later. |
| 45 | 17.03-17.80 | nit | safe zone | The front sneaker sits partly under the caption bar (y > 1500). | Accept (the object's top reads). |
| 46 | 13.40 | nit | colour (r6 #11 open) | The hug's hair turns warmer, brown, in the dissolve. | Solved by #6. |

Five dropout suspect runs at 980-1017, 3724-3793 and 4214-4333 were checked. They are mouth changes inside talking
shots, not dropouts.

## 3. Still stretches (over 1.5 s with nothing but the push and, at most, a mouth)

Measured: optical flow with the camera fit removed, then a heat map per shot (`motion-heat-0..2.jpg`). "Mouth only" =
heat only on the mouth.

| Time | Length | What moves now | What could move |
|---|---|---|---|
| 3.17-5.50 | 2.3 s | nothing (hook, approved) | her fingers toward the door light, one breath |
| 6.70-9.57 | 2.9 s | nothing (her line over it) | his finger bouncing on the switch, her head shake, his weight shift |
| 11.73-13.40 | 1.7 s | nothing | her swing turning him, his legs kicking |
| 14.10-17.03 | 2.9 s | nothing (designed object hold) | leaf-shadow drift on the tiles, a lace settling |
| 19.17-20.90 | 1.7 s | nothing | his tug on the trolley, her hand reaching |
| 20.90-22.90 | 2.0 s | nothing, under "gale toh" | arms opening wider, a lean toward him |
| 24.90-27.37 | 2.5 s | nothing | the cab door, him getting in far off, her arms slowly lowering (script) |
| 27.37-29.90 | 2.5 s | almost nothing | one held breath (shoulders), a slow blink |
| 29.90-32.60 | 2.7 s | mouth only | her hand to the door frame, head tilt on "bajana" |
| 32.60-34.23 | 1.6 s | mouth only | the wave (#12) |
| 35.97-41.50 | 5.5 s | features dissolves only | a turn of the head to the switch, breath |
| 41.90-43.93 | 2.0 s | nothing | fingers tightening on the phone |
| 44.53-48.77 | 4.2 s | the tear only | breath, the hand pressing on the chest, an exhale |
| 50.37-52.70 | 2.3 s | nothing | fingers on the mouse, the screen glow flicker |
| 53.47-57.27 | 3.8 s | mouth only | eyes flicking to the screen, a nod |
| 57.90-62.67 | 4.8 s | mouth only | the small laugh in her shoulders, a head tilt |
| 63.13-64.53 | 1.4 s | nothing | thumb on the keypad |
| 65.33-67.53 | 2.2 s | nothing | her eyes going to the door (features), the light dimming |
| 75.10-77.33 | 2.2 s | mouth only | the head lift (#22) done as motion |
| 77.33-82.23 | 4.9 s | mouth only | fingers on the floor, a smile growing, hair strands in the breath |
| 82.57-84.40 | 1.8 s | nothing | thumbs on the shoes |
| 88.13-90.13 | 2.0 s | mouth only | hand on the gate, a lean toward the boys |
| 92.53-94.13 | 1.6 s | nothing | eyes following the boys (features), hand off the gate |
| 97.17-99.90 | 2.7 s | mouth barely | flap (#26), a bob of joy |
| 99.90-105.00 | 5.1 s | nothing | walk, slow-down, stop (#25) |
| 105.00-111.80 | 6.8 s | mouth and brows once | a breath, his grip on the phone, eyes filling over time, the phone lowering a little |
| 111.80-113.30 | 1.5 s | nothing | the colleague's hand on the door, snow outside |
| 115.50-117.50 | 2.0 s | nothing | the finger held on the bell (tension in the arm), a swallow |
| 117.50-120.47 | 3.0 s | mouth only | rising from the chair (she "hurries", beat 4-5) |
| 120.77-122.37 | 1.6 s | nothing | arms sinking, head lifting (beat 7) |
| 122.37-123.87 | 1.5 s | nothing | grin growing, breath |
| 123.87-126.77 | 2.9 s | mouth only | the laugh in his shoulders |
| 126.77-130.23 | 3.5 s | mouth, features | head tilt as she turns polite |
| 130.23-135.43 | 5.2 s | mouth and tear only | the grin falling slowly, chin quiver, the hand on the bell |
| 135.77-140.13 | 4.4 s | nothing (face too small) | his head dropping, her hand patting the air |
| 140.13-145.07 | 4.9 s | mouth only, then a head swap | the finger wagging softly, a head tilt |
| 147.10-150.07 | 3.0 s | nothing, under sobs | shoulders heaving (#39) |
| 150.07-155.10 | 5.0 s | her mouth only | pallu strokes, his chin quiver (#40) |
| 155.10-157.50 | 2.4 s | eyes swap only | her look travelling down the lane |
| 157.50-161.50 | 4.0 s | nothing (designed last hold) | his shoulders, the lamp flicker, her sari edge in a breeze |

## 4. Say-see (34 lines; times from `sound/r11/reel-r11.json`)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.20 | aa rahi hoon! | her in the chair, mouth open | MATCH |
| 7.73 | Ghanti tod doge kya! Ungli hatao! | over her shoulder on the boy | MATCH (still, #3) |
| 17.13 | Mummy, flight chhoot jayegi! | his feet and the trolley | MATCH (off-face) |
| 19.03 | Beta, ek baar gale toh... | her back, him with the trolley | MATCH |
| 23.03 | Pahunch ke phone karta hoon. | the feet touch | MATCH (hand pops, #9) |
| 29.88 | Aaoge toh ghanti aaram se bajana! | her at the door, wide | MATCH, flap visible |
| 32.61 | (laugh) Bilkul nahi! | him in the cab window | MATCH (hand static, #12) |
| 34.24 | Jab tak daantogi nahi, ungli nahi hataunga! | the cab leaving, then her close | MATCH (off-face; ends on her close, as planned) |
| 42.10 | Mummy! Pahunch gaya! (phone) | her on the phone | MATCH |
| 44.27 | Aur haan, khaana bhi kha liya! (phone) | her, hand to chest, tear | MATCH |
| 50.77 | Beta, is saal toh aaoge na? (phone) | him at the desk | MATCH (colleague pops in under it, #15) |
| 53.77 | Dekhta hoon, Mummy... kal karta hoon. | his medium, mouth moving | MATCH |
| 58.13 | Haan haan, tum kaam karo... | Mummy 55 close | MATCH |
| 68.03 | aa rahi hoon! | hook echo | MATCH |
| 71.10 | Aa rahi hai! Bhaag, bhaag! | the boys at the door | MATCH |
| 75.92 | Beta...? | floor wide, head lifting | MATCH (pops, #22) |
| 77.46 | Abhi toh daanta bhi nahi... | floor close | MATCH |
| 86.03 | Suno! | her at the gate | MATCH |
| 86.70 | Mera Beta nahi dikha? | the boys (her off screen) | MATCH |
| 88.33 | Tumhare saath hi padhta hai. | her close | MATCH |
| 90.30 | (laugh) Pagal Dadi! | the boys recoil | MATCH |
| 95.23 | Mummy, two minute hain bas. | his walk | MATCH (stutter walk, #25) |
| 97.37 | Beta! School ki chhutti ho gayi? | her on the phone | MATCH in timing; flap fails (#26) |
| 100.33 | Seedha ghar aana... aur ghanti aaram se bajana! (phone) | his walk | MATCH in timing; "he stops" not shown (#25) |
| 105.60 | ...Mummy? | his close | MATCH |
| 106.83 | Rakhti hoon, Beta... (phone) | his close | MATCH |
| 117.90 | Aa gaya! Mera Beta aa gaya! | her in the chair | MATCH (no bump, #30) |
| 124.10 | Daantogi nahi? | his close at the door | MATCH |
| 127.23 | Ji... aap kaun? | her close | MATCH |
| 130.57 | Mummy... pehchaana nahi? Sourabh... tumhara Beta. | his close | MATCH |
| 135.67 | Mera Beta? Woh toh itna sa hai. | two-shot, her hand low at his waist | MATCH (pop, #34) |
| 140.33 | Aur aap ghanti aise mat bajaya kijiye... | her close, finger raised | MATCH (head swap, #36) |
| 147.37 | (sobs) | the bow | MATCH; no visible sob (#39) |
| 150.67 | Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi. | the wipe two-shot | MATCH; his face does not cry (#40) |

There is no MISMATCH. Note that "Mummy, flight chhoot jayegi!" plays before "gale toh" (line s3 LA). The order differs
from script v1 but is consistent with the picture.

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 162.500 s (CHECK.md says the same).
- blackdetect (d 0.2, pix_th 0.10): none. The end fade (161.5-162.5) does not reach the threshold.
- freezedetect (n 0.003, d 1.5): none. The constant push defeats it; see table 3 for real stills.
- flicker_scan: 0 flash frames. dropout_scan: 48 suspect frames, all mouth or limb swaps (checked).
- ebur128: -13.9 LUFS, true peak -1.7 dBTP, LRA 8.6. silencedetect (-45 dB, 1 s): none (the bed holds).
- check_framing.py does not apply: it scans HyperFrames HTML, and this is a Python build. Camera from
  `darwaza-r11-cam.json` instead: every shot is one constant push. Rates are 0.012-0.018/s; the hook pull is
  -0.041/s, and the hook echo's compressed pull is -0.151/s over 1.3 s, mostly over the shake (it reads as the
  approved hook).
- Safe zones (`safe-zones-2s.png`): there is no text. Faces, the switch, the shoes by the door and the last picture
  are all clear. Only nit #45.
- QuickTime playthrough: not done (I cannot play video). A frame-by-frame read of all 4875 frames' flow and difference
  showed no frozen or skipped stretch.
- SFX on picture: out of scope here (QA-R11-SOUND-BRIEF covers sound). Picture events the sound QA should time against
  (r11 s): bell press 10.23 / 114.53, finger off 73.50 / 145.30, thud 1.60 / 69.43, phone pickup 50.37, call ended
  63.13, bow 147.10, door open 120.47.

## 6. Earlier QA (`reviews/qa-r6-visual.md`, read after this pass): what is still open

| r6 # | Status in r11 |
|---|---|
| 1 young Mummy double in the S2 dissolve | GONE (A2: one walking drawing, then a hard cut) |
| 2 braid back vs front | **OPEN** (#10) |
| 3 S4 head snap (airport) | GONE (A8 cut the shot) |
| 4 hand teleport to chest | FIXED with in-betweens; nit on speed (#13) |
| 5 head tilt pop 03a to 03b | FIXED (12-frame features dissolve at 44.1-44.5) |
| 6 tease wet eyes at phone size | **OPEN** (#11) |
| 7 05c peak face same as 03c | **OPEN** (#11) |
| 8, 9 S3 to S4 dissolve, two planes | GONE (A8) |
| 10 jump drawing held | open, nit (#5) |
| 11 hug hair colour | open, nit (#46) |
| 12-17 | accepted then; nothing new (12: one sneaker worn and one on the floor, still 2 sneakers, fine) |

## 7. Good (do not break)

- The two warm dips (41.5 and 82.2) are clean. There is no face on face, and they read as one soft breath.
- Every hard cut is clean: no uncovered strip, no stray frame, no overlay on the wrong shot.
- The outside switch (brass, right of the door from outside) is consistent from 21.0 to 157.5. So are the trolley
  beside him and the small school shoes by the door in S9's background, S10's two-shots and the last picture. The
  shoes callback reads.
- Hands at full size are correct: 5 fingers, the grips on the phone, shoes, pallu and trolley, thumb sides right.
- The phone voice on her shot (A8) works. Her face holds the whole line.
- The last picture's composition, with her in the doorway, him at her feet, the trolley and the shoes, reads at 360 px.
- The hook is untouched and still lands.

## 8. Top fixes in order

1. Door and porch continuity in S10: the open door behind him (#29), the mirrored hinge and the wrong porch (#31).
2. The bump ledger: S7 to S8 (#23) and the missing bump at S10-04 (#30).
3. The three story-beat pops: the door opening low (#32), his hand sliding off the switch (#37), the bow (#38). Then
   the head swap at 143 (#36).
4. Merges: the ageing ghost hand and braid (#14), the colleague popping in (#15), the 0.27 s run flash (#21), the
   office to gate double Beta (#28), the hug to shoes face (#6).
5. The still feel: at least one non-mouth motion in every stretch over 1.5 s in table 3 (breath, hands, the walk),
   starting with the ten stretches of 4 s or longer, and a varied camera (#43).
