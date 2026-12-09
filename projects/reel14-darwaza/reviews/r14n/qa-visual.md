# Reel 14 Darwaza r14n: independent visual QA (report only, nothing fixed)

Render: `video/r14n/darwaza-r14n.mp4`, 2:13.97, 4019 frames, 30 fps. Reviewer did not build it. Skills applied:
reel-qa, continuity-check, reel-expression, hand-action. All times and frame numbers are r14n unless marked r14m.
Work files: `reviews/r14n/qa-visual-work/` (`f/` frames, `sh/` sheets and crops, `voice_db.json` per-frame voice level).

## Verdict: FAIL by the rubric (1 continuity break), but the feel clears the gate

**First-viewer craft score: 7.6 / 10** (r14m 7.2; gate 7.5). Scene 9 now has a cut-in, readable mouths and a
phone drop; the four old ghost dissolves and the cab jitter are gone; the "Ghar jaiye" two-shot has its wipe; the
bow rises on screen instead of jumping; 7 s of slack is cut. A first viewer feels a tighter, smoother reel.

Why still FAIL: the new hand-off-the-bell insert (1:56.93) puts a **different watch on his RIGHT wrist** (with a
white shirt cuff); in every other shot the black round watch is on his LEFT wrist with a mustard cuff. That is a
continuity break (critical by the reel-qa rubric), even if few first viewers will catch it in 0.5 s. One quick
paint fix plus the clipped phone hand (major) and this passes.

Counts (new in r14n): **1 critical, 1 major, 2 should, 5 nit.** Old items: 14 fixed, 2 partly, rest open (below).

### The 5 changes that raise it most
1. **Watch on the wrong wrist, 1:56.93-1:57.47 (3508-3524).** Paint the silver analog watch and white cuff out of
   the hand drawings; show a bare right wrist under the black coat sleeve with the mustard shirt cuff, as in the
   1:29.5 bell POV (2684). Wrist-only matte, everything else pixel-identical.
2. **Phone drop, 1:28.53-1:29.43 (2655-2683).** (a) The hand and phone at 2656-2658 are cut by a straight vertical
   matte line at about x 450: repaint the missing thumb and phone edge, or widen the matte. (b) The fall jumps about
   300 px in one frame (2655 to 2656): add one in-between at mid-chest. (c) A ribbed cuff-texture patch is left on
   the sweater after the arm goes (about x 960-1060, y 1420-1500, 2656-2683): inpaint with plain sweater.
3. **Shoes in her scene 9 close (1:18.60-1:23.53 and 1:24.57-1:26.00).** The pair behind her by the door is black,
   dust-patched, no toe caps and about 40% bigger (pair about 0.38 of the door width) than the child pair in the door
   insert 3 s later (brown-grey, toe caps, about 0.27). Repaint the background pair as the insert's pair, same scale.
4. **Her phone close is still 5.0 s of locked head before the insert (2358-2506).** Mouths now read well, but only
   mouth and blinks move. A breath in the shoulders and a slight head tilt on "Beta!" (feature-locked, region edit),
   or move the door insert earlier to split her close into about 2.5 s + 1 s + 2.5 s. (Pallu hand was rejected by
   Sourabh: do not bring it back.)
5. **The oldest open items in the first minute (unchanged frames):** S2 boy at the door one drawing for 2.8 s
   (0:06.2), S17 Mummy 48 closes 1.8 s + 2.7 s with a snap blink (0:23.6, 0:26.6), S8 Beta's "o" cheek pop (1:37.87),
   S9 her open mouth in silence before "Ji" (1:38.63-1:38.87). Fixes as in `reviews/r14l/qa-visual.md`.

## What was checked, and how much
- **First watch** of the whole reel at 1 fps sheets before reading the report (`qa-visual-work/watch1-01..05.png`),
  then the integrator report and SPLICE proof.
- **Every frame of every changed range with margins by eye** (about 1,300 frames: 590-670, 905-940, 1085-1125,
  1495-1600, 1885-1935, 2345-2700, 2795-2890, 3238-3375, 3495-3560, 3615-3660, 3660-3855, 3855-4019), on every-frame
  sheets; then 360 px and full-size crops of every face, mouth, hand, the shoes, the bell, the temples, the watch.
- **Lip sync charted** against the r14n voice stem per frame (`sound/r14n/stems-r14n-voice.wav`, 1/30 s RMS) for her
  phone close, his close, the wipe two-shot and the tight two-shot (`sh/m_her1.jpg`, `m_her2.jpg`, `m_him.jpg`,
  `m_wipe.jpg`, `m_two.jpg`).
- **Every join** into and out of every changed range, -6..+12 frames, including the 4 new deletion joins.
- **Spot check of the identical claim:** frames 100, 800, 1300, 2200, 3100 vs r14m 100, 800, 1300, 2248, 3312:
  mean 0.0, max 0 on all 5. Claim holds.
- Sound is left to the sound QA (I cannot hear picture and sound together here); only say-see timing is below.

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30/1 fps, H.264, AAC 48 kHz stereo, 133.967 s = 4019 frames (as reported) |
| blackdetect (0.1 s, pix 0.10) | 1:03.50-1:03.67 (new designed dip to black, face to trunk) and 2:13.80-2:13.93 (designed end fade) |
| freezedetect (n 0.003, 1.0 s) | none |
| flicker_scan | 0 flash frames |
| dropout_scan | 69 suspects, all looked at: 613-650 cab hand and mouth swaps, 775-777 blink, 1635 echo zoom, 2367-2564 her mouth swaps, 2880-2949 his laugh and "o" mouths (r14m frames, S8), 3288-3289 her blink. No missing panel. |
| ebur128 | -13.8 LUFS integrated, -1.8 dBTP (as r14m) |
| check_framing | "framing gate: ok (all camera scales <= 1.1)" |
| Safe zones (changed frames) | nothing that matters under the UI; last picture trolley still reaches into the right band (N7, nit) |

## New issues in r14n (by time)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| r-4 | 0:30.63-0:30.87 (919-925) | nit | face (eye colour) | In the airport head-turn drawings his far eye (his left, dark brown by design) turns gold at 919 and pale grey at 921-925; a lighter skin patch on nose and cheek at 919-921. 0.25 s, barely visible at phone size. | Recolour the far iris dark brown and even the skin on the 4 in-betweens. |
| r-5 | 1:33.93/1:33.97 (2818/2819) | nit | timing | Chair rise is 3 drawings on about 10-frame holds; the push-up pose to full standing is one swap. Approved by Sourabh (chair r1-r3). | Optional: one half-risen in-between at 2818-2819. |
| r-3 | 1:18.60-1:26.00 vs 1:23.57-1:24.53 | should | continuity (key prop) | Background shoes in her phone close differ from the door insert's child pair: black, dust patches, no toe caps, about 40% bigger (`sh/her_bgshoes.jpg` vs `sh/door_2520_shoes.jpg`). | Change 3 above. |
| r-6 | 1:18.60-1:23.53 (2358-2506) | should | still | Her close holds one locked head 5.0 s before the insert. Much better than r14m (mouths read, insert follows), still the flattest stretch. | Change 4 above. |
| r-2 | 1:28.53-1:28.60 (2656-2658) | **major** | hand (matte) | Phone hand and phone clipped by a straight vertical edge at about x 450 for 3 frames (`sh/him_low.jpg`, `sh/him_low2.jpg`). | Change 2a. |
| r-7 | 1:28.50/1:28.53 (2655/2656) and 1:28.53-1:29.43 (2656-2683) | nit | timing, plate | The fall jumps about 300 px in one frame; a ribbed cuff patch stays on the sweater after the arm leaves (`sh/him_low.jpg` right side). | Change 2b and 2c. |
| r-1 | 1:56.93-1:57.47 (3508-3524) | **critical** | continuity (watch side) | Hand sliding off the wall is his RIGHT hand (back of hand, thumb picture-left) wearing a silver analog watch on a strap and a white cuff (`sh/watch_3508.jpg`). Everywhere else: black round watch on the LEFT wrist, mustard cuff, the bell hand bare (`sh/watch_check.jpg`: POV 1:29.6, bell wide 1:31.3; wipe two-shot 2:03.1; last picture). | Change 1 above. |
| r-8 | 2:03.13, 2:03.73, 2:04.87, 2:05.47 (3694, 3712, 3746, 3764) | nit | swap | The wipe drawings are whole-picture swaps: his head re-angles and the hair outline changes between the base and the wipe drawings (not limb-only), so his head bobs a little at each stroke. Reads as motion at phone size; approved. | Accept, or redo the 2 wipe drawings as arm-and-pallu-only edits on the base. |

Not issues (checked): his heterochromia in scene 9 (gold right eye, brown left) is the lead's design
(`FRAMES-S2-BRIEF.md`); her squeeze blinks at 2443-2444 and 2495-2496 use both eyes; the 2683/2684 hard cut from his
stunned face to his finger on the bell reads as "he came home", not as a jump.

## Old ids (r14m report) and what happened

| Id | Status | Evidence |
|---|---|---|
| S-n2 scene 9 two locked faces 14.6 s | **PARTLY** | Now 2.4 s corridor, 5.0 s her, 1.0 s door insert on "aur ghanti aaram se bajana", 1.5 s her, 3.4 s him with "...Mummy?", dead line and phone drop. Remaining: r-6. |
| S-n3 her thin mid mouth | **FIXED** | Closed, mid and open shapes follow the stem; open on the loud vowels, closed in every dip (`sh/m_her1.jpg`, `m_her2.jpg`). One mid frame in silence at 2394 and 2398: fine. |
| n-9 "...Mummy?" barely shows | **FIXED** | Closed 2611-2612, round "o" 2613-2617 on "Mu", closed on "mm" 2618-2619, then parted lips held as the stunned face. |
| S1 cab wave jitter | **FIXED** | Head locked, hand drawings swap cleanly (606-654), five fingers each, wave curl at 614. |
| S15 airport head ghost | **FIXED** (nit r-4) | 4 in-place drawings on twos, no double head. |
| S6 age flare pop | **FIXED** | Dissolve through white 1095-1110, no pop. |
| S4 Mummy 55 phone ghost | **FIXED** | Phone lowered in clean drawings 1507-1511, bangle and hand consistent. |
| S5 face into trunk dissolve | **FIXED** | Dip to black 1900-1910, no face-over-trunk. |
| S11 chair "Aa gaya!" only a mouth | **FIXED** (nit r-5) | Seated, push-up, standing drawings; phone stays on the seat when she stands. |
| S-n1 coat pop | **GONE** | The trolley move is replaced by her close, his crying close and the tight two-shot (3250-3359). |
| S16 hand off the switch pop | **REPLACED** | New hand-slide insert 3508-3543, smooth, but r-1 (watch). |
| S22 pose jump bow to kneel | **FIXED** | He rises in the wide (3628-3645: bow, head up on hands, kneeling upright) before the cut to the wipe two-shot. |
| S3 no wipe | **FIXED** (nit r-8) | Two pallu strokes, out and back on threes. Her mouth follows "Ghar jaiye, Beta..." and closes in the pause 3701-3715 (`sh/m_wipe.jpg`). |
| S21 call-ended insert still 1.8 s | **FIXED** by the trim | Now 0.83 s (1521-1546). |
| S20 last picture heave | kept | Heave on fours from 3876, full fade at the end. |
| n-1 bell plate shape | **OPEN** | Bell wide 1:30.47 (2714) still a tall rectangular plate; every insert and the two-shots use the square one. |
| n-3 bow ease-in quick | **OPEN** | 3544-3555 unchanged. |
| N5 corridor line in the white dip | **OPEN** | 1:16.2 unchanged. |
| n-6, n-7, n-8 | **OPEN** | 0:44.87 office phone; 0:53.63 slipper sliver; 0:59.3 echo ends on knees, 1:00 lying flat. |

Still open from r14l, unchanged frames (r14n times): S2 boy still 0:06.2-0:08.9; S8 Beta's "o" cheek pop
1:37.87-1:38.30; S9 open mouth before "Ji" 1:38.63-1:38.87; S10 ringer smear 0:58.10-0:58.27; S12 young Mummy 0.4 s
0:05.8; S13 hook step pop 0:01.0 and echo step 0:53.9; S14 Beta's legs 0:16.7; S17 Mummy 48 stills 0:23.6 and 0:26.6;
S18 0:34.1; S23 second box on the pillar 0:55.3-0:57.9; S24 scene 5 grade (now less visible: the wide is 1.3 s).
Nits N1-N4, N6 (the new 1:57 insert has a push), N7 trolley in the right band 2:09-2:14, N8 POV hand in the side
margin 1:29.5-1:30.4, N9 jet push 0:29.3.

## Joins (every changed range, -6..+12 frames)

| Join | Frames | Result |
|---|---|---|
| Mummy 30 to cab, cab to gate | 605/606, 654/655 | clean hard cuts |
| Mummy 55 to call-ended insert | 1520/1521 | clean |
| insert to wide (new deletion join) | 1546/1547 | clean; wide holds 1.3 s, then |
| wide to bell insert (new deletion join) | 1586/1587 | clean; echo starts on the insert |
| face to trunk | 1899-1910 | dip to black, clean |
| corridor to her, her to door, door to her, her to him | 2357/2358, 2506/2507, 2536/2537, 2580/2581 | clean hard cuts, same grade per place |
| him to bell POV (new deletion join) | 2683/2684 | clean hard cut, office blue to warm doorstep |
| chair push-up to stand | 2818/2819 | drawing swap (r-5) |
| chair to doorway, doorway to his close (new deletion join) | 2847/2848, 2871/2872 | clean |
| two-shot / her close / his close / tight two-shot / her finger close | 3249/3250, 3291/3292, 3315/3316, 3359/3360 | clean hard cuts |
| her close to hand insert, insert to wide | 3507/3508, 3543/3544 | clean (r-1 inside) |
| wide rise to wipe two-shot | 3645/3646 | clean, pose matches (kneeling upright) |
| her close to last picture | 3868/3869 | clean |

## Say-see (lines inside the changed ranges)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0:17.5-0:24.6 | his goodbye line (cab) | cab wave 0:20.2-0:21.8, mouth flaps, hand waves | MATCH |
| 0:30.9-0:32.5 | his airport line | head turns to camera 0:30.6, then talks | MATCH |
| 0:45.7-0:50.4 | her phone line (Mummy 55) | phone lowered at the end 0:50.23 | MATCH |
| 0:53.05-0:53.95 | aa rahi hoon (echo) | bell insert | MATCH |
| 1:16.2-1:18.6 | Mummy, office mein hoon. Kaisi ho? | corridor | MATCH (N5) |
| 1:18.6-1:26.0 | Beta! School ki chhutti ho gayi? Seedha ghar aana... aur ghanti aaram se bajana! | her close; door insert on "aur ghanti aaram..." | MATCH |
| 1:27.0-1:27.75 | ...Mummy? | his close, "o" then closed on "mm" | MATCH |
| 1:28.07 | (dead line beeps) | phone starts down 1:28.17, gone 1:28.63 | MATCH |
| 1:32.3-1:34.9 | Aa gaya! Mera Beta aa gaya! | chair rise 1:33.63 | MATCH |
| 1:48.3-1:49.7 | [laughs softly] Mera Beta? | her close, talking, blink 1:49.60 | MATCH |
| 1:50.1-1:51.6 | Woh toh itna sa hai. | his crying close as listener, then tight two-shot: her hand low at child height, mouth closes in silence 1:51.63 | MATCH |
| 1:56.9-1:57.9 | (gap after "aa gaya") | his hand slides off the wall, then the empty switch | MATCH |
| 2:02.1-2:06.0 | Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi. | wipe two-shot, charted mouth, two pallu strokes | MATCH |
| 2:09.3-2:10.1 | (sob) | last picture, heave | MATCH |

No listener makes the gesture of their own coming line.

## Continuity ledger (changed ranges)
- **Watch:** LEFT wrist, black round, mustard cuff in the office, scene 9, bell wide, wipe two-shot, last picture.
  Broken only in the 1:57 insert (r-1).
- **Beta 45 grey temples:** both temples grey in the corridor, his close, the doorway, his crying close, the tight
  two-shot, the rise, the wipe and the last picture.
- **Bump:** on her forehead in every Mummy 68 frame of scenes 9 and 10; absent in the echo fall (correct).
- **Bell:** right of the door everywhere; square plate in the inserts and two-shots; tall plate in the bell wide (n-1).
- **Shoes:** small dusty child pair by the door in the door insert, the tight two-shot (left edge) and the last
  picture; the pair in her scene 9 close is drawn differently (r-3).
- **Phone (her):** on her lap seated, left on the chair seat when she stands (1:34).
- **Trolley:** right of him in the bow wide and last picture.
- **Hands:** every hand in the changed ranges counted at full size: five fingers, thumb side right for the hand
  shown. Faults: r-1 (watch) and r-2 (matte edge).

## What is good (do not break it)
- Scene 9 now tells the story: her happy mouth reads at phone size, the door insert lands on "ghanti", his "Mummy?"
  shows on his mouth, the dead line and the dropped phone say it without words.
- The bow rises on screen and the cut into the wipe matches his pose; the wipe finally happens.
- The four old ghost dissolves and the cab jitter are gone; the trunk now dips to black.
- The 2:00 lost-mind close, the bell wide and the last picture are untouched (frame-identical, 5 of 5 spot checks).
- No black, frozen, flash or dropout frame outside designed fades; no text, no em-dash, nothing private on screen.
