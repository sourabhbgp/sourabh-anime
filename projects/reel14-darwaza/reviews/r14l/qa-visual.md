# Reel 14 Darwaza r14l: independent visual and technical QA (report only, nothing fixed)

Render: `video/r14/darwaza-r14l.mp4`, 2:21.43, 4243 frames. Reviewer did not build it. Skills applied: reel-qa,
continuity-check, reel-expression, hand-action. Times are r14l times, frames are r14l frame numbers (30 fps).

## Verdict: FAIL

6 must, 24 should, 9 nit. Fails on: a continuity break (bell side at 1:37.2), the key prop (school shoes) wrong in
scene 10, two face or limb double-exposures, and Sourabh's 2:03 note confirmed (lip flap and the overlap).

**First-viewer craft score: 6.5 / 10** (gate 7.5: not met). The story and the drawings carry it; the "still image" feel
(about 17 s of frames where only the push moves, plus several 3 to 5 s shots where only a mouth moves) and five
visible ghost dissolves are what a viewer feels as cheap.

### The 5 changes that raise it most
1. **2:00-2:04 close (his note):** one base drawing for the whole line, the finger-down and the gaze-down as
   features-only and arm-only changes (no full-drawing dissolve), mouths re-laid on that base with a closed M/B frame
   and a mid shape. Fixes M1, M2, M3.
2. **Kill every drawing-to-drawing ghost dissolve:** desk phone 0:44.8 (M6), Mummy 55 phone 0:50.2 (S4), face into
   trunk 1:05.4 (S5), airport head 0:30.8 (S15), the age flare swap 0:36.7 (S6). Use in-place limb drawings on the
   locked plate (hand-action method) or hard swaps on twos.
3. **Bring the five long stills alive:** corridor 1:23.3-1:28.4 (M7), the frozen listen 1:30.0-1:34.4 (M8), the boy at
   the door 0:06.2-0:08.9 (S2), the two-shot wipe 2:09-2:14 (S3), the last picture's sobs 2:17.6-2:20.4 (S20).
4. **Continuity of the two story props:** the bell on the right of the door at 1:37.2 (M4), and the tiny dusty school
   shoes (scene 8's pair, child size) in every scene 10 wide (M5).
5. **Cab wave 0:20.2-0:21.8:** head and body on one locked plate, the wave as an arm-only matte, the mouth charted to
   "[laughs] Bilkul nahi!" (S1).

## What was checked, and how much

- **By script, every frame (4243 of 4243, no samples):** consecutive-frame residual with the push removed (ECC affine
  per frame pair, residual mean, p99.9, changed-pixel count and box), a second pass against the frame 10 earlier (catches
  slow dissolves), luma (flash), blackdetect, freezedetect, `flicker_scan.py`, `dropout_scan.py`, per-shot push speed,
  and the voice stem level per frame (for say-see and lip flap). Scan data: `reviews/r14l/qa-visual-work/scan.json`,
  `scan_lag10.json`, `voice_db.json`.
- **By eye:** about 2,600 distinct frames: all 2 fps sheets (283), every cut from -6 to +12 (58 cuts and swaps, about
  1,100 frames), every frame of every talking shot as a face strip with the voice level on each frame (about 1,800
  frames, 19 shots), every frame of every dissolve, dip, flare and fade (8), every drawn in-between run (hook steps and
  fall, the echo, the switch exit 1:00, the head lift 1:01, the waves, the boys, the hand off the switch 2:04, the bow
  2:05), and about 150 frames at full size (crops at 1x to 2x: faces, mouths, hands, shoes, the bell). Work files:
  `reviews/r14l/qa-visual-work/` (`cuts/`, `mouth/`, `full/`, `sheets/`).
- Not looked at frame by frame: the face strips of the hook seat (0.5 s), the "Pagal Dadi" boys and her close at
  2:14 (seen on the cut strips and sheets only).

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 141.433 s = 4243 frames (same as r14k) |
| blackdetect (0.1 s, pix 0.10) | only 2:21.30-2:21.40, the designed fade end |
| freezedetect (n 0.003, 1.0 s) | none (the push never stops: still stretches below are found by the push-removed scan) |
| flicker_scan | 0 flash frames |
| dropout_scan | 30 suspects, all looked at: the cab wave swaps (612-650), a blink (775-777), Beta's laugh and "o" mouths (3104-3105, 3124-3125, 3172-3173). No missing panel. 3172-3173 is a real fault (S8). |
| check_framing | "framing gate: ok (all camera scales <= 1.1)" |
| Camera | one push per shot, about 1.8 %/s in 40 of 47 shots (pull-outs at 0:52.5, 0:57.3, 2:16.4 by design). Off the house speed: hook 0.9 %/s, jet 4.2 %/s (N9), bell insert 2:04.4 static (N6). No speed jump inside a shot except the eased extra zoom after the shoe morph (0:15.8, r14i by design). |
| Safe zones | no text in the reel. Nothing that matters under the UI except: the trolley edges into the right band in the last picture (N7), his hand on the switch near the left margin in the POV at 1:41.7 (N8). `qa-visual-work/safe-zone.png`. |
| Loudness, SFX | left to the sound QA (`reviews/r14l/qa-audio.md`) |

## Issues (ranked inside each severity; must first)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| M1 | 2:02.27-2:02.60 (3668-3677) | must | merge (face over face) | **Sourabh's "overlap does not align" is real.** Between drawing 1 (finger up, eyes up-right) and drawing 2 (hand on pallu, eyes down-right) there is a 10-frame cross-dissolve of two different heads: two pairs of eyes, two brows, two mouths at 3673-3677. Frame: `qa-visual-work/full/diss_3670.png`. | No dissolve between whole drawings. Keep drawing 1's head and hair as the base for the whole shot; paste only the eyes and brows of drawing 2 (registered, 6-frame features dissolve, or a blink hard swap: eyes shut on 2 frames, open lowered); the finger lowering and the hand to the pallu as 3 arm-only drawings on twos on the locked plate. |
| M2 | 2:02.60-2:04.07 (3681-3685, 3694-3695, 3702-3704, 3712-3714) | must | pasted mouth | Drawing 2's "o" mouth is pasted over the closed smile: the smile's left tail and a small dark tick under the lip stay, and the "o" sits right of centre, so it reads as a crooked smirk at phone size. The same fault r14l fixed in scenes 5, 8 and 9, not fixed here. Frame: `full/m3680.png`. | Re-lay with `art/r14s5/remouth_r14l.py` on the 2:00 base drawing (lips, teeth and interior only from the source; base jaw, folds, smile lines). Add a closed and a mid shape. |
| M3 | 1:59.67-2:02.07 (3590-3662) | must | lip flap | "Aur aap ghanti aise mat bajaya kijiye": three mouths only (closed smile, wide open laugh, small "o"); the wide laugh is held 6 to 9 frames at a time through "mat ba-ja-ya" (lips must close on M and B), so she looks like she is laughing, not talking. This is what Sourabh saw as "lip syncing still looks off". Strip: `mouth/m_3584.jpg`. | Chart every vowel onset and every M/B/P on her stem (0-1 frame lead, hand-action step 5). Closed-lips frame on m, b; mid "a/e" shape for most vowels; the big laugh shape only on the soft laugh before "Mera". View the result at 360 px. |
| M4 | 1:37.23-1:38.70 (2917-2961) | must | continuity (bell side) | He presses a switch on the door's LEFT (he reaches across the door). Every other view has it on the RIGHT from outside: the insert 1:36.2 and 2:04.4, the POV 1:41.7 (picture-left from inside = right from outside), the wides 1:54.8 and 2:05.6, the lane 0:57.3. Frame: `full/doorside.png`, panel 2930. | Single-region edit on the plate: paint the switch out at the left, put the same brass switch on the wall right of the door frame at his fingertip, his arm re-angled to it (arm-only edit). Do not flop the plate (his grey temple would change side). |
| M5 | 1:54.77-1:59.43 (3443-3583), 2:05.60-2:08.97 (3768-3869), 2:16.43-2:21.4 (4093-4242) | must | continuity (the shoes) | The "tiny school shoes" by the door are adult size (as long as her sandals) and glossy black in the 1:54.8 wide; black in the 2:05.6 bow wide; grey and dusty (scene 8's pair) only in the last picture. One prop, three looks, the wrong size. (r14h's report listed the adult shoes; still open.) Frame: `full/shoes10.png`. | One shoe patch, made from scene 8's dusty pair (1:06-1:09), scaled to about 0.6 of her sandal length, pasted at the same floor spot in all three scene 10 wides (light matched per shot). |
| M6 | 0:44.77-0:45.03 (1343-1351) | must | merge (hand in two places) | Beta 30 lowers the phone through cross-dissolves of three drawings: two arms, two phones, two watches at once (1343-1349); the colleague ghosts from tapping his watch to walking away (1348-1350). Frame: `full/desk.png`. | Hand-action method: 3 to 4 in-place arm drawings (ear, cheek, chest, lap) on the locked plate, hard swaps on twos; the colleague's turn as a separate 2-drawing region swap. |
| M7 | 1:23.33-1:28.40 (2500-2652) | must | still (5.1 s) | The corridor: script says he walks between meetings; he never moves (only a tiny head change at 1:24). It plays under Mummy's happiest line. Worst still in the reel (r11 #25 still open). | A real walk (GIF method, a full L-R cycle, walk-physics memory) or, cheaper: head and shoulder bob on fours, laptop swing, snow drifting past the glass; or cut it to about 2 s. |
| M8 | 1:29.97-1:34.40 (2699-2832) | must | still (4.5 s) | The close after "...Mummy?": only the push moves for 4.5 s under "Rakhti hoon, Beta...". The script's "he does not move" is right, but a dead image is not; it reads as a paused frame. | Features only on the locked head: eyes widen over 1 s, one slow blink, lips part, the phone hand drops 10 to 15 px at "Rakhti hoon", one breath in the shoulders. |
| S1 | 0:20.20-0:21.80 (606-654) | should | lip flap + jitter | Cab wave: four whole drawings cycle on twos; his mouth is part of each drawing, so it opens and closes at 7.5 Hz with the hand, not with "[laughs] Bilkul nahi!" (closed on voiced 616-617, 622-623; open in the quiet laugh 608-611). Head, eyes and shoulders jump between drawings; whole-frame scale differs 0.45 % between drawings (609, 618, 621, 630, 633, 642, 645). Frame: `full/cab.png`. | One locked plate for head and body; the wave as an arm-only matte (3 to 4 drawings on twos); mouth pasted from the stem chart; laugh mouth only on the laugh. |
| S2 | 0:06.20-0:08.93 (186-268) | should | still (2.8 s) | Boy at the door, one drawing under "Ghanti tod doge kya! Ungli hatao!" (r11 #3 still open). | He bounces on his toes or presses harder (2 drawings on fours), grin widens (features only); her braid edge sways. |
| S3 | 2:09.00-2:14.00 (3870-4020) | should | still (5 s, mouth only) | Two-shot "Ghar jaiye, Beta...": the pallu never wipes; only her mouth moves (r11 #40 still open). His face now reads right (tears, hurt). | 3 wipe drawings of her hand and pallu on threes (region only); his shoulders shudder on 2 drawings. |
| S4 | 0:50.23-0:50.30 (1507-1508) | should | merge | Mummy 55 lowers the phone in a 2-frame dissolve: phone at the ear and phone in the hand at once, ghost hand. Frame: `full/m55.png`. | 2 to 3 in-place arm drawings on twos, hard swaps. |
| S5 | 1:05.40-1:05.80 (1962-1975) | should | merge | Floor face to trunk: 12-frame dissolve; her face floats over the trunk lid. | 6 frames at most, or a dip through the dark corner, or a hard cut on the hand entering. |
| S6 | 0:36.70-0:36.73 (1101-1102) | should | pop in flare | The 48 to 55 age flare swaps the drawing at about 50 % wash: head size, braid, window and chair jump visibly through the haze. Frame: `full/f1100.png`. | Peak the flare to near white for 2 frames at the swap, or register 55 to 48's head size and position first. |
| S7 | 1:55.00-1:59.43 (3453-3583) | should | expression rule | "Mera Beta? Woh toh itna sa hai": she laughs with closed crescent eyes for 4.3 s (memory eyes-open-laughing). | Features edit: eyes open, lower lids up, crinkle, on the same head. |
| S8 | 1:45.33-1:45.43, 1:45.73-1:45.77 (3160-3163, 3172-3173) | should | pasted mouth | Beta's "o" mouth brings its own puffed cheeks, so the cheek and jaw outline pops for 2 to 4 frames in "Daantogi nahi?". | Re-lay the "o" lips on the base jaw (remouth_r14l). |
| S9 | 1:46.10-1:46.37 (3183-3190) | should | lip flap | Her close opens on a wide-open mouth in silence for 8 frames before "Ji". | Start on the closed smile; open on "Ji". |
| S10 | 1:00.03-1:00.27 (1803-1808) | should | artifact | The ringer's arm leaves as a ghost (1803) then a vertical smear streak down the door edge for 4 frames (r11 #20 still open). | 2 clean drawings of the arm dropping, no trail. |
| S11 | 1:38.73-1:41.67 (2962-3050) | should | still (3 s, mouth only) | "Aa gaya! Mera Beta aa gaya!": script "she hurries"; only her mouth moves. | Rise in 3 drawings (hands push on the armrests, head lifts), on threes. |
| S12 | 0:05.77-0:06.13 (173-184) | should | rushed | Young Mummy hurrying down the hall is on screen 0.4 s, half of it inside the white flash; unreadable. | Hold it about 1.0 s (her steps on twos) or drop the shot. |
| S13 | 0:00.57-0:01.27 (17-37), echo 0:55.00-0:55.70 (1650-1670) | should | pop (steps) | Her hurried steps are two drawings; the step is one jump at 0:01.03 / 0:55.47. | 2 more step drawings on twos (feet and hem only, locked floor). |
| S14 | 0:16.27-0:17.47 (488-524) | should | pop (step) | Beta's legs: two drawings, one swap at 0:16.67. | One in-between, or hold one drawing. |
| S15 | 0:30.73-0:30.87 (921-925) | should | pop (head) | Airport: his head swaps from looking up to front through a 2-frame mix; the beanie changes shape and size. Frame: `full/air.png`. | Features and head-tilt in-betweens on the locked body, or start on the front drawing. |
| S16 | 2:04.67-2:04.70 (3740-3741) | should | pop (hand) | Hand off the switch: pressing finger to flat hand on the wall in one frame (r11 #37 partly fixed; the slide after it is good). | One in-between: finger lifting, fingers opening. |
| S17 | 0:23.60-0:25.43 and 0:26.57-0:29.27 (708-762, 797-878) | should | still (1.8 s + 2.7 s) | Mummy 48's wet-eyed close: between the slow tear change only the push moves. Her blink at 0:25.83 snaps open to shut with no half lid. | A breath, a hair strand in the doorway breeze, a half-lid blink frame, one tear rolling. |
| S18 | 0:34.07-0:35.90 (1022-1077) | should | still (1.9 s) | Mummy 48 smiling on the phone under "Khaana bhi kha liya, daanto mat!". | Breath and a blink, thumb shifting on the phone. |
| S19 | 0:37.97-0:39.97 (1139-1199) | should | still (2.0 s) | Beta 30 at the desk wide under her "Beta, is saal toh aaoge na?". | Mouse hand moves, screen light shifts, a blink. |
| S20 | 2:17.60-2:20.43 (4128-4213) | should | still (2.9 s) | Last picture: the script's sobs at her feet, but his shoulders never move; nothing but the pull-out. | Shoulders heave on fours (2 drawings), pallu edge stirs, lamp flicker. |
| S21 | 0:50.73-0:52.47 (1522-1574) | should | still (1.8 s) | Call-ended insert, nothing moves. | Her thumb slides off, the screen dims. |
| S22 | 2:09.00 and 2:16.43 cuts | should | continuity (pose) | He is in the full bow at 2:08.97, kneeling upright at 2:09.00 (her wiping), back in the full bow at 2:16.43, never seen rising or going down again. | Either start the two-shot on him lifting his head (2 drawings), or keep him bowed in the two-shot and wipe from above. |
| S23 | 0:57.33-0:59.87 (1720-1796) | should | continuity (switch) | The lane view shows a second small box on the pillar left of the door, besides the real switch right of the door. | Paint the extra box out. |
| S24 | 0:52.50 vs 0:45.47 | should | look | Age 55 reads right; but the chair and room colour jump from cool day (0:32.9 chair) to gold dusk (0:45.5) to soft orange (0:52.5) within one scene. | One grade per scene 5 shot (match 0:45.5). |
| N1 | 0:13.20-0:15.40 (397-462) | nit | still (designed) | School shoes hold, 2.2 s, only light shimmer moves. Designed hold. | Accept, or let the sun-dapple drift. |
| N2 | 0:15.53-0:15.70 (466-471) | nit | merge | Shoe morph through the flare: for 2 frames a half-white school shoe. | Accept (under flare). |
| N3 | 1:01.27-1:01.80 (1838-1852) | nit | look | Dark smear under the door gap while she lifts her head (the boys' shadows?). Reads as dirt at 360 px. | Make the shadows clearly feet, or soften. |
| N4 | 1:06.0 vs 0:13.2 | nit | continuity (shoes) | Scene 8's dusty shoes have toe caps; scene 2's school shoes have none. | Accept (aged), or match the design. |
| N5 | 1:18.23 (2347) | nit | transition | Beta's line starts while he is still 30 % through the white dip. | Start the line 6 frames later or the dip 6 frames sooner. |
| N6 | 2:04.40-2:05.57 (3732-3767) | nit | camera | The switch insert is the only shot with no push. | 1.8 %/s push like the rest. |
| N7 | 2:16.4-2:21.4 | nit | safe zone | The trolley edge sits under the right UI band (x about 830-1015, y 1000-1480). | Accept, or reframe 60 px left. |
| N8 | 1:41.70-1:43.17 | nit | safe zone | POV: his hand on the switch at x 10-95, inside the 60 px side margin. | Reframe 40 px. |
| N9 | 0:29.30-0:30.27 | nit | camera | Jet push 4.2 %/s against the house 1.8 %/s, speed jump in and out. | 2.5 %/s. |

## Still stretches (frames where nothing but the push moves, or only a mouth; over about 1.5 s)

| Time | Length | What is on screen | What could move |
|---|---|---|---|
| 0:01.63-0:03.13 | 1.5 s | hook: face down on the floor (designed shock) | fingers twitch toward the door light (optional) |
| 0:06.20-0:08.93 | 2.8 s | boy at the door, under her scold | bounce on toes, grin, her braid (S2) |
| 0:13.23-0:15.40 | 2.2 s | school shoes push-in (designed) | sun-dapple drift (N1) |
| 0:23.60-0:25.43 | 1.8 s | Mummy 48 wet-eyed close | breath, hair strand, half-lid blink (S17) |
| 0:26.57-0:29.27 | 2.7 s | same | a tear rolls, breath (S17) |
| 0:34.07-0:35.90 | 1.9 s | Mummy 48 on the phone, listening | blink, breath, thumb (S18) |
| 0:37.97-0:39.97 | 2.0 s | Beta 30 desk wide, listening | mouse hand, screen light (S19) |
| 0:45.47-0:50.20 | 4.7 s | Mummy 55 talking: mouth and two eye changes only | head nod on "haan haan", phone hand shift |
| 0:50.73-0:52.47 | 1.8 s | call-ended insert | thumb, screen dims (S21) |
| 1:08.07-1:09.60 | 1.5 s | shoes set by the door, her feet | one foot shifts |
| 1:20.60-1:23.30 | 2.7 s | Mummy 68 on the phone: mouth only | head bob, blink |
| 1:23.33-1:28.40 | 5.1 s | Beta 45 "walking" in the corridor | walk or bob (M7) |
| 1:29.97-1:34.40 | 4.5 s | Beta close, frozen listening | eyes, blink, phone hand, breath (M8) |
| 1:38.73-1:41.67 | 3.0 s | Mummy chair "Aa gaya!": mouth only | rise from the chair (S11) |
| 1:43.20-1:46.07 | 2.9 s | Beta grin close: mouth only | shoulders laugh, eyes wet shine grows |
| 2:09.00-2:14.00 | 5.0 s | two-shot: her mouth only | pallu wipe, his shudder (S3) |
| 2:17.60-2:20.43 | 2.9 s | last picture (hold 4.0 designed) | his shoulders heave (S20) |

Pure push only (no mouth): 17.2 s across 6 stretches by the 1-frame plus 10-frame scans; with mouth-only shots, about
40 s of the 141 s.

## Say-see sync (one row per line; times from the r14k/r14l voice stem, same audio)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0:00.20-0:01.07 | Aa rahi hoon... aa rahi hoon! | her seat (mouth open), then her feet | MATCH |
| 0:07.20-0:09.83 | Ghanti tod doge kya! Ungli hatao! | boy at the door, her back; bell insert | MATCH (picture still, S2) |
| 0:10.60-0:12.13 | (giggle) | jump, hug | MATCH |
| 0:17.47-0:20.07 | Aaoge toh ghanti aaram se bajana! | her door wide, flap small but changing | MATCH (starts on frame 1 of the shot) |
| 0:20.47-0:24.57 | [laughs] Bilkul nahi! Jab tak daantogi nahi, ungli nahi hataunga! | cab window, lane wide, her close | flap not synced at the window (S1); rest MATCH |
| 0:30.90-0:32.43 | Mummy! Pahunch gaya! | airport, flap good | MATCH |
| 0:33.57-0:35.77 | Khaana bhi kha liya, daanto mat! (phone) | her smiling, mouth shut | MATCH |
| 0:38.33-0:40.53 | Beta, is saal toh aaoge na? (phone) | Beta at the desk, mouth shut | MATCH |
| 0:41.33-0:44.87 | Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon. | his close, flap good | MATCH (ghost hand after, M6) |
| 0:45.67-0:50.37 | [laughs softly] Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon. | her close, flap good | MATCH |
| 0:54.63-0:55.50 | aa rahi hoon (echo) | seat, then feet | MATCH |
| 0:57.70-0:59.84 | Aa rahi hai! Bhaag, bhaag! | the boys laughing | MATCH |
| 1:01.77-1:03.23 | Beta...? | floor wide, head lifts | MATCH |
| 1:09.87-1:13.70 | Suno! Mera Beta nahi dikha? Tumhare saath hi padhta hai. | her gate close, boys (off), her close | MATCH |
| 1:14.20-1:15.83 | Pagal Dadi! | boys backing away | MATCH |
| 1:18.23-1:20.50 | Mummy, office mein hoon. Kaisi ho? | corridor, from inside the white dip | MATCH (N5) |
| 1:20.80-1:27.83 | Beta! School ki chhutti ho gayi? Seedha ghar aana... aur ghanti aaram se bajana! | her phone close (flap good), then him in the corridor | MATCH (listener still, M7) |
| 1:29.03-1:29.70 | ...Mummy? | his close | MATCH |
| 1:30.27-1:34.00 | Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai. | his frozen face | MATCH (M8) |
| 1:39.07-1:41.60 | Aa gaya! Mera Beta aa gaya! | her in the chair | MATCH (body still, S11) |
| 1:43.43-1:45.90 | [laughs softly] Daantogi nahi? | his grin close | MATCH (S8) |
| 1:46.57-1:48.57 | Ji... aap kaun? | her close | MATCH (open mouth before the line, S9) |
| 1:49.90-1:54.33 | Mummy... pehchaana nahi? Sourabh... tumhara Beta. | his crying close, flap good, tears start | MATCH |
| 1:55.00-1:59.07 | [laughs softly] Mera Beta? Woh toh itna sa hai. | wide, her hand at a child's height | MATCH (eyes shut, S7) |
| 1:59.67-2:04.07 | Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya. | her close, finger up, then hand to pallu | flap off (M3), ghost dissolve (M1), bad "o" (M2) |
| 2:06.30-2:08.13 | (sobs) | the bow | MATCH |
| 2:09.60-2:13.47 | Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi. | two-shot, flap good | MATCH (no wipe, S3) |
| 2:16.77-2:17.30 | (sob) | last picture | MATCH |

No listener makes the gesture of their own coming line. No panel carries more than about 4.5 s of lines (2:00 close
4.4 s).

## Continuity ledger (across the reel)

- **Ages:** Mummy 30 (back only, 0:06), 48 (0:17-0:36, grey streak), 55 (0:36-0:54), 68 (hook, 0:54 on): read right.
  Beta 7, 25 (cab, airport), 30 (desk), 45 (grey both temples): read right; r11 #27 fixed.
- **Bump:** absent before the fall (hook, echo), present from 1:00.9 on, in every later shot of her incl. the chair
  1:38.7 (r11 #30 fixed). Colour runs red, purple, faded brown: reads as healing.
- **Bell/switch:** brass box with a white button in scene 2, brass from scene 6 on (r11 #4 effectively fixed); side
  broken at 1:37.2 (M4); extra box on the pillar at 0:57.3 (S23).
- **Shoes:** M5, N4.
- **Trolley:** in every scene 10 wide, right of him, same bag. OK.
- **Door:** shut behind him while he rings (r11 #29 fixed); leaf on the right from inside at 1:41.7 (r11 #31 fixed).
- **Hands:** every hand counted at full size on the inserts, the switch, the wipe, the bow and the cab; no extra
  fingers. Faults are only the ghost hands in M6 and S4.

## What r11's QA had open (r13 has no `qa-visual.md`; the last visual QA on disk is `reviews/r11/qa-visual.md`)

Fixed since: #4 switch, #13, #14 (now a flare, see S6), #15 colleague pop, #18, #21 flash shot, #22 head lift (now
in-betweened, good), #23 bump, #26 Mummy 68 phone flap, #27 grey temples, #29 door state, #30 chair bump, #31 door
side from inside, #32 arms-out pop (beat gone), #38 the bow (now in-betweened, good), #40 his face (now reads hurt).
**Still open:** #3 boy at the door (S2), #16 desk phone lower (now dissolves: M6), #17 Mummy 55 phone lower (S4),
#20 ringer smear (S10), #25 corridor still (M7), #36 the 2:03 head change (now a dissolve: M1), #37 hand off the
switch (one pop left: S16), #39 bow still under the sobs (partly: her hand now reaches), #40 the wipe (S3).

## What is good (do not break it)

- Every hard cut is clean: no uncovered strip, no double exposure, no overlay on the wrong shot (58 cuts checked).
- One even push at one speed in almost every shot; no shake, no part-warp found in any plate.
- The bow (2:05.6) and the head lift (1:01) in-betweens read as real motion; the hand sliding down the wall at 2:04.6
  is the best payoff moment.
- Lip flap is good in the airport, the desk close, Mummy 55, the gate, Mummy 68 phone, Beta's crying close and the
  two-shot.
- The r14l re-laid mouths in scenes 5, 8 and 9: no seam, no jaw step at full size.
- No black, frozen, flash or dropout frame; no text, no em-dash, nothing private on screen.
