# Darwaza r11: motion and transitions plan (report only, 2026-12-08)

Reviewer: motion agent (MOTION-R11-BRIEF.md). Nothing was edited or rendered.

**How I measured:** I decoded `video/r11/darwaza-r11.mp4` at 144x256. For every frame I took the frame-to-frame
difference, and the largest change in any 16 px block (a lip flap, a blink or a swap shows up there; the push alone does
not). From that I found the cuts and counted the local changes in each shot. I read 3-frame contact sheets of all
52 shots and 8-frame strips of every dissolve and dip. Times are r11 seconds. Shot ids come from `darwaza-r11-cam.json`
and the plans.

**What the numbers say:** apart from lip flap and the few drawn swaps, nothing in the reel moves except the push. The
only motion design layer in the whole r11 build is the rain shadow in the time jump. The scene 4 snow was cut with A8,
and the planned office snow (PLAN-scene5, PLAN-scene9: "snow falling, code") was never built. **17 of 52 shots have no
visible change for 1.5 s or more.** Six joins put one picture visibly on top of another; that is "wherever things are
merged".

Labels: ALIVE = something besides the push moves where the eye is. STILL = nothing but the push for most of the shot.
MERGE-BAD = two pictures ghost on top of each other. TRANSITION-BAD = a pop or a flash. CODE = no new art. ART = new
drawings (counted).

---

## 1. Every shot, in order

| # | Time (s) | Shot | Len | Verdict | What I see |
|---|---|---|---|---|---|
| 1 | 0.00-0.57 | H1 chair | 0.6 | ALIVE | hook pace, head up |
| 2 | 0.57-3.17 | H feet, fall F1-F4, floor face | 2.6 | ALIVE | drawn fall, 63 % of frames change |
| 3 | 3.17-5.20 | H9f floor wide, hand reach | 2.0 | ALIVE | hand reach 4.0-4.2 |
| 4 | 5.20-6.70 | soften + bloom to white > S2 | 1.5 | OK (approved) | a time jump through light: the right grammar |
| 5 | 6.70-10.23 | S2-01 boy at the door, over her shoulder | 3.5 | STILL | one grin swap at 9.6; the sunny leaf shadows on the floor and wall are frozen |
| 6 | 10.23-11.13 | S2-02 switch insert, press | 0.9 | ALIVE | press; frozen leaf shadows on the wall |
| 7 | 11.13-11.73 | S2 boy leaps | 0.6 | ALIVE | action |
| 8 | 11.73-13.40 | S2-03 hug | 1.7 | STILL | one drawing |
| 9 | 13.40-14.10 | hug > school shoes DISSOLVE | 0.7 | **MERGE-BAD** | the hug ghosts over the shoes (f407-f416); it is the same moment, so the dissolve says "time passed" when no time passed |
| 10 | 14.10-16.27 | S2-04 school shoes on the floor | 2.2 | STILL | sun patches on the floor frozen |
| 11 | 16.27-17.00 | shoes > sneakers dissolve | 0.7 | MERGE-BAD (mild) | a real time jump, but both pairs show half-transparent at f488 |
| 12 | 17.00-17.87 | sneakers, then the legs and trolley | 0.9 | **TRANSITION-BAD** | the legs and trolley POP in at f515 in one frame |
| 13 | 17.87-18.97 | legs walking in | 1.1 | ALIVE | step swap |
| 14 | 18.97-20.90 | S3-01a him at the door with the trolley | 1.9 | STILL | one change; the lane dapple is frozen |
| 15 | 20.90-22.90 | S3-02f her in the doorway, arms out | 2.0 | STILL | 0 changes |
| 16 | 22.90-24.90 | S3-02bc slippers + hand reach | 2.0 | ALIVE | two swaps |
| 17 | 24.90-27.37 | S3-03a her back at the door, the lane | 2.5 | ALIVE (weak) | three small changes |
| 18 | 27.37-29.90 | S3-03c-cu her face, looking up | 2.5 | STILL | 0 changes, a face |
| 19 | 29.90-32.60 | S3-03b doorway, medium | 2.7 | STILL | 0 changes; the same frame as #15 with nothing changed |
| 20 | 32.60-34.23 | S3-04fg him waving from the cab | 1.6 | ALIVE | lip flap |
| 21 | 34.23-35.97 | S3-04c cab drives off | 1.7 | ALIVE | the cab moves |
| 22 | 35.97-41.50 | S3-05cu her face | 5.5 | **STILL** | only a 20-frame 05b>05c features dissolve; 5.5 s of a face with no blink and no light |
| 23 | 41.50-41.90 | warm dip S3 > S4 | 0.4 | **MERGE-BAD** | at 6+6 frames it is really a tinted face-over-face dissolve: both faces ghost at f1252 |
| 24 | 41.90-48.77 | S4-03 her chair, phone, 48 | 6.9 | STILL (mostly) | exhale and hand at 43.9, tear; 44.0-48.7 is 4.7 s with only the tear; the sunny window behind is frozen |
| 25 | 48.77-49.77 | S4 > S5 DISSOLVE, same framing, 48 > 55 | 1.0 | **MERGE-BAD** | two braids and a ghost hand on her chest (f1469-f1486); a face-over-face dissolve, against the house rule |
| 26 | 49.77-50.37 | S5-01 her at 55 | 0.6 | OK | |
| 27 | 50.37-53.47 | S5-02 him at the desk, night | 3.1 | ALIVE (weak) + **POP** | some screen-light change; the colleague POPS into the window at 52.73 (f1571 > f1585); no snow |
| 28 | 53.47-57.90 | S5-03 his MCU | 4.4 | ALIVE | lip flap, phone down; the night window is dead |
| 29 | 57.90-63.13 | S5-04 her MCU | 5.2 | ALIVE | lip flap |
| 30 | 63.13-64.53 | S5-05 phone in her lap | 1.4 | STILL | the screen dims only about 5 % |
| 31 | 64.53-65.33 | phone > hall wide DISSOLVE | 0.8 | **MERGE-BAD** | her hands and the keypad ghost over the hall (f1945-f1955) |
| 32 | 65.33-67.53 | S5-06 hall wide, waiting | 2.2 | STILL | 0 changes; the planned "breath of curtain" is missing |
| 33 | 67.53-68.33 | S5-06 (55) > hook H1 (68) DISSOLVE | 0.8 | **MERGE-BAD** | two chairs and two heads in different places (f2031-f2046) |
| 34 | 68.33-70.73 | hook echo: feet, fall, floor face | 2.4 | ALIVE | |
| 35 | 70.73-73.30 | S6 boys at the door, dusk | 2.6 | ALIVE | five swaps |
| 36 | 73.30-74.00 | S6 switch press | 0.7 | ALIVE | |
| 37 | 74.00-74.27 | S6 boys run off | **0.27** | **TRANSITION-BAD** | 8 frames: it reads as a glitch, not a shot |
| 38 | 74.27-77.33 | S7-01 floor wide, head lifts | 3.1 | ALIVE then STILL | head lift at 74.8-75.1, then 2.2 s frozen; the warm line under the door is dead |
| 39 | 77.33-82.20 | S7 floor face CU | 4.9 | ALIVE | lip flap, eye change |
| 40 | 82.20-82.60 | warm dip S7 > S8-02 | 0.4 | **MERGE-BAD** | face over face again (f2469-f2472) |
| 41 | 82.60-84.40 | S8-02 her CU with the shoes | 1.8 | STILL | 0 changes |
| 42 | 84.40-85.70 | S8-03 shoes by the door | 1.3 | STILL | 0 changes; after A14 only the end key is left |
| 43 | 85.70-86.70 | S8-04 her at the gate | 1.0 | ALIVE | |
| 44 | 86.70-88.13 | S8-05 boys pass | 1.4 | ALIVE | |
| 45 | 88.13-90.13 | S8-04b her at the gate | 2.0 | ALIVE | lip flap |
| 46 | 90.13-92.53 | S8-06 boys laugh and run | 2.4 | ALIVE | |
| 47 | 92.53-94.13 | S8-07 her gate hold | 1.6 | STILL | |
| 48 | 94.13-95.13 | cold dip S8 > S9 (home > abroad) | 1.0 | OK, could be cleaner | a place jump through light is right; at f2842 his body ghosts over her face for 2 to 3 frames |
| 49 | 95.13-97.17 | S9-01 corridor walk | 2.0 | ALIVE | 4-drawing cycle; the snow outside is painted and does not fall |
| 50 | 97.17-99.90 | S9-02 her on the phone, hall | 2.7 | ALIVE | lip flap |
| 51 | 99.90-105.00 | S9-03 him, a step closer, slowing | 5.1 | **STILL** | 03a > 03b > 03c swaps at 101.9 and 104.1 only: he hangs frozen mid-stride for 2 s at a time |
| 52 | 105.00-111.80 | S9-04 his CU, her voice lands | 6.8 | ALIVE (faces) | features dissolves; window snow frozen |
| 53 | 111.80-113.30 | S9-05 two-shot, colleague at the door | 1.5 | STILL | |
| 54 | 113.30-114.00 | office > gate DISSOLVE | 0.7 | **MERGE-BAD** | the trolley and coat ghost over the office floor and the colleague (f3407-f3416); he is at picture left in one, right in the other |
| 55 | 114.00-114.50 | S10-01 his back at the gate | 0.5 | OK | |
| 56 | 114.50-115.50 | S10-02 switch press | 1.0 | ALIVE | |
| 57 | 115.50-117.50 | S10-03 his MCU, waiting | 2.0 | STILL | 0 changes; the porch lamp is in the frame |
| 58 | 117.50-120.47 | S10-04 her chair, lights up | 3.0 | ALIVE | lip flap |
| 59 | 120.47-122.37 | S10-06 door opens, empty | 1.9 | ALIVE | swaps |
| 60 | 122.37-123.87 | S10-07 low angle, him | 1.5 | STILL | lamp in the frame |
| 61 | 123.87-126.77 | S10-08 his CU, "Daantogi nahi?" | 2.9 | ALIVE | |
| 62 | 126.77-130.23 | S10-09 her CU, "aap kaun?" | 3.5 | ALIVE | |
| 63 | 130.23-135.43 | S10-10 his CU, tear | 5.2 | ALIVE | |
| 64 | 135.43-140.13 | S10-11 two-shot, "itna sa" | 4.7 | ALIVE (weak) | hand change, small mouths |
| 65 | 140.13-145.07 | S10-12 her MCU, the scold | 4.9 | ALIVE | |
| 66 | 145.07-146.67 | S10-13 hand slides off the switch | 1.6 | ALIVE | |
| 67 | 146.67-150.07 | S10-14 the bow | 3.4 | **STILL** | one swap at 147.1, then 3 s frozen under real sobs: "shoulders shaking" is not seen |
| 68 | 150.07-155.10 | S10-15 the pallu wipe | 5.0 | ALIVE (lip) | the wipe itself (the focus action) never moves |
| 69 | 155.10-157.50 | S10-16 her eyes lift to the lane | 2.4 | ALIVE | |
| 70 | 157.50-162.50 | S10-17 last picture + fade | 5.0 | **STILL** | 0 changes in 108 frames under his sobs: the ma is dead air |

(Rows 1-70 include the transitions as their own rows; there are 52 shots.)

---

## 2. Fixes for every STILL shot

One rule across all of these: **one atmosphere layer per place, on one clock across the scene.** The same leaves drift
in every sunny scene 2 and 3 shot, the same moths circle every scene 10 porch shot, and the same snow falls in every
abroad shot. That way it reads as a world, not as a sticker per shot. Nothing below rotates or warps part of a
drawing: these are light layers and particles composited over the plate, pushed with the plate (plate pixels, as the
r8 breath puffs were).

### Sunny day, scenes 2 and 3 (one "leaf light" layer)
A soft dapple pattern (a few blurred blobs from a fixed noise field) drifts slowly, about 4 px/s at 1080 wide, with a
little sway. It is multiplied (darker) and screened (warmer) only inside a mask of the already-sunlit floor and wall,
which is a luminance threshold on the plate. Strength is 6 to 10 %. It reads as a breeze in the tree outside without
touching the tree. **CODE, about 45 min for the generator + 5 min a shot.**

| Shot | Move | Cost |
|---|---|---|
| #5 S2-01 boy at the door | leaf light on the floor and the door wall. Also ART option: 1 in-between, his heels up and down (an excited bounce) as a hold-swap at 8.4 | CODE 5 min (+ ART 1, optional) |
| #6 switch | leaf light on the wall (the drawn shadows are already there; the overlay makes them breathe) | CODE 5 |
| #8 hug | **ART 1:** "the squeeze": her arms tighten and his head tucks into her neck, both eyes shut. Swap at 12.6 as a hold, not a loop. Leaf light on the door. | ART 1 + CODE 5 |
| #10 school shoes | the sun patches on the floor **slide and stretch across the hold** (the window light moving = an afternoon passing). This also sets up #11. | CODE 20 |
| #14 S3-01a | leaf light on the lane and the door | CODE 5 |
| #15 S3-02f arms out | leaf light on the wall; **a breath**: shoulders and arms 1 % up, ART 1 drawn pair (whole drawing, hold-swap once) | CODE 5 + ART 1 |
| #18 S3-03c-cu face | **one blink at the change** (when his voice starts or her eyes move: ART 1 closed-eyes patch on the locked head) + leaf light crossing her cheek | CODE 10 + ART 1 |
| #19 S3-03b doorway | this is the #15 frame again: make the return show one change. Her arms are down now (S3-02a/02b exist, check which fits) and the leaf light has moved. | CODE 5 (+ ART 0 if 02a fits) |
| #22 S3-05cu, 5.5 s | the scene 3 hold. (a) Swap the 20-frame 05b > 05c features dissolve for one drawn in-between (05bc: half smile, eyes dropping) with a blink on it, which is the change. (b) Leaf light drifting across her face and the door frame. (c) Late in the hold, the lower lid fills (S3-05c-catch-cu exists: check it is used). | ART 1 + CODE 15 |

### Home at 48 and 55, window light (one "window" layer)
| Shot | Move | Cost |
|---|---|---|
| #24 S4-03 chair, 6.9 s | dust motes drifting in the window's sun (15 to 25 slow specks, only inside the bright window shaft, behind her: use the existing `facemask4` to keep them off her face) + the leaf light on the wall from the sunlit tree in the window | CODE 25 |
| #30 S5-05 phone | **the screen goes dark** properly (the lit display and its glow on her fingers fall to off over 10 frames). The dead line IS the beat. | CODE 10 |
| #32 S5-06 hall wide | **the window light drains across the hold:** the amber shaft on the floor shortens, then the room cools and darkens toward the hook's dusk grey over 2 s. (PROVEN: darkening on a held frame = time passing.) Dust motes in the shaft while there is sun. This replaces dissolve #33 (see 3). | CODE 30 |

### Abroad (one snow layer, already written)
`snow()` in `video/r8/build_r8.py` (two depths, drift, sway) reused, **masked to the window glass** of each plate
(a mask per plate, from luminance or a hand box). Behind glass: one depth only, small, 60 % alpha.

| Shot | Cost |
|---|---|
| #27 S5-02 desk at night (+ fix the colleague pop: have him there from frame 1, or not at all) | CODE 15 |
| #28 S5-03 his MCU | CODE 5 |
| #49 S9-01 walk, #52 S9-04 CU, #53 S9-05 two-shot | CODE 20 |
| #51 S9-03 frozen mid-stride: the plan says "the shot 1 setup a step closer, same plate". So **play the S9-01 cycle (01a-01d, already drawn) scaled to the S9-03 size** for the first 2 s, then 03a > 03b (the slowing steps) > 03c (stopped). He walks, slows and stops on her line. Snow behind. | CODE 25 |

### Hook-era dusk, floor (scene 7)
| Shot | Move | Cost |
|---|---|---|
| #38 S7-01 floor wide | **the boys' shadows race across the warm light strip under the door** (three dark soft blobs, one direction, 0.6 s), timed with their laughter fading. Then the strip flickers once, softly. This is story: the world outside going on without her. | CODE 25 |
| #41 S8-02 her with the shoes | dust motes falling off the shoes in the light; **ART 1: her thumb wipes the dust off the toe** (`hand-action`: one in-between, a small contact move). This is a Kore-eda hand beat. | CODE 10 + ART 1 |
| #42 S8-03 shoes by the door | restore the end of the placement that A14 cut. S8-03i > S8-03b already exist: her hands lift away from the shoes in the first 0.4 s, then the shoes alone. | CODE 10, ART 0 |
| #47 S8-07 her gate hold | the porch lamp layer (below). Optional: hair-wind on her loose wisps (outdoor dusk breeze, `hair-wind` skill). I would skip it: high cost, small gain. | CODE 5 |

### Scene 10 porch at dusk (one "porch lamp" layer)
Three or four small moths circle the porch lamp on slow loops (1.5 to 3 s a loop, slightly irregular). Their soft
shadows touch the wall near the lamp. The lamp's light on the wall and on faces breathes 2 to 3 % (a filament, never a
strobe). Use it on every shot where the lamp or its pool is in the frame: S6 boys #35, S8 gate #43 #45 #47, S10-01,
S10-03, S10-07, S10-08, S10-10, S10-11, S10-14, S10-15, S10-16, S10-17. **CODE, about 60 min for the layer + 3 min a
shot.**

| Shot | Move | Cost |
|---|---|---|
| #57 S10-03 waiting | moths + lamp. One blink when the ring starts (the change). | CODE 5 + ART 1 patch |
| #60 S10-07 low angle | moths at the lamp behind his head (no halo: keep the lamp as drawn) | CODE 3 |
| #67 S10-14 the bow | **ART 1: his back and shoulders lifted** (a sob drawing), swapped in on each audible sob (the sobs at f1148-1203 drive it: hold, up, hold, down, never a regular loop). ART 1 more: her hands lifting halfway (14b says "hands lifting"). | ART 2 |
| #68 S10-15 pallu wipe | the wipe is the focus action and it is frozen. **ART 2:** the pallu at two points along his cheek (`hand-action`: one locked plate, in-place edits, one shared shoulder), played slowly once across "Ghar jaiye, Beta". | ART 2 |
| #70 S10-17 last picture, 5 s | **ART 1:** S10-17 with his shoulders lifted (a sob), swapped on his last two sobs, then still. Moths and the lamp breathing go on into the fade. So the ma is alive and the last thing moving is the light. | ART 1 + CODE 5 |

---

## 3. Every bad merge and transition: what to do instead

| # | Join (time, frames) | Now | Instead | Cost |
|---|---|---|---|---|
| 25 | S4 > S5, 48.77 (f1463-1493) | 1 s face-over-face age dissolve: two braids, a ghost hand | **Hard match cut, same framing, through a window flare.** Over 8 frames the window behind her blooms warm-white (the morning sun peaks), and the cut 48 > 55 lands on the brightest frame (f1475). Then it settles over 10 frames into S5's amber evening. Same framing + a sudden older face = the years, read in one look. The push stays locked as now. | CODE 20 |
| 23 | S3 > S4, 41.50 (f1245-1257) | warm dip, both faces ghost | **Hard cut on a sound lead.** Her keypad ringtone starts 0.5 s before the cut, faint and far, under the end of her close (#22). Cut on the 2nd ring to the S4 chair shot. The sound says "later, he calls" and the faces never touch. | CODE 10 + sound 15 |
| 40 | S7 > S8-02, 82.20 (f2466-2478) | warm dip, face over face | **Hard cut with a sound lead:** the old trunk's hinge creak and a cloth unwrapping, 0.4 s before the cut, over her floor face (she has already got up in our minds). Cut to her with the shoes. If the dip must stay (the "memory" warmth), make it a true dip: 5 frames out to solid warm, 3 frames of solid colour, 5 in. Never both faces at once. | CODE 10 + sound 10 |
| 31 | S5-05 > S5-06, 64.53 (f1936-1960) | hands ghost over the hall | screen off (above), hold the dark phone 0.3 s, **hard cut** to the hall wide (the next evening). The lower light says the time; no dissolve needed. | CODE 5 |
| 33 | S5-06 > hook H1, 67.53 (f2026-2050) | two chairs, two heads, different places | **Light drain, then a hard cut:** S5-06's amber drains to the hook's grey dusk across its hold (above). Cut to H1 when the two lights match, with the hook's doorbell ring leading by 3 frames. Same room, same light, the woman 13 years older. | CODE (in the #32 30 min) |
| 9 | hug > school shoes, 13.40 (f402-423) | same-moment dissolve | **Hard cut on action:** his legs kick up in the hug (the #8 squeeze drawing). Cut to the shoes on the floor with the thud of the second shoe landing, the sound 2 frames before the picture. | CODE 5 + sound 5 |
| 11 | shoes > sneakers, 16.27 (f488) | soft double image | **Light wipe at the time jump:** the sun patch from #10 sweeps across the floor (a bright band moving left to right over 10 frames). The swap to the sneakers happens under the band, so the band itself wipes the years. | CODE 15 |
| 12 | the legs and trolley pop in, 17.17 (f515) | one-frame pop | **Sound lead + a step:** the trolley wheels rumble on the tiles from 0.4 s before. Then either (a) ART 1, a mid-step drawing (one foot in, the wheels at the top edge) for 4 frames, or (b) a hard cut to the legs shot #13 and drop the pop. (b) is cheaper and fine. | CODE 5 (b) / ART 1 (a) |
| 37 | boys run off, 74.00 (f2220-2228) | 0.27 s flash | Either 0.6 s (take 10 frames from the switch tail) or drop it and let their laughter and slap-feet run off-screen over S7-01 (that is the #38 shadow gag). I would drop it. | CODE 5 |
| 54 | office > gate, 113.30 (f3399-3420) | mismatched dissolve | **Hard cut on a sound lead:** dusk lane birds and a cab door shutting come in 0.5 s early over the office two-shot. Cut to his back at the gate. "He came" is a decision, and a cut says it. A dissolve says drift. | CODE 5 + sound 10 |
| 48 | cold dip S8 > S9, 94.13 | mostly good | keep the place jump through cold window light, but hold 3 solid white-blue frames at the peak so his body never sits on her face (f2836-f2848) | CODE 5 |
| 27 | the colleague pops in, 52.73 | a pop | in from frame 1, or remove | CODE 5 |
| 4, 77 | hook bloom, end fade | good | keep | 0 |

Rule check: after these, the only dissolve-like joins left are the hook bloom (a time jump), the two light joins at time
jumps (the window flare at 48 > 55, the sun band at shoes > sneakers) and the cold dip (a place jump). There is no
face-over-face dissolve anywhere, and no pose-to-pose dissolve.

---

## 4. Top 15 by viewer impact

| Rank | Fix | Why it matters | Cost |
|---|---|---|---|
| 1 | **#25 S4 > S5:** window-flare match cut instead of the 48 > 55 face dissolve | the ugliest merge: double braid and ghost hand on her face, mid-story | CODE 20 min |
| 2 | **#31 + #33 + #32:** phone screen off > hard cut > S5-06 light drains to dusk > hard cut into the hook echo on the bell | two muddy dissolves back to back, and one STILL shot becomes the "13 years" beat | CODE 45 min |
| 3 | **#23 and #40:** the two warm dips become hard cuts on sound leads (ringtone; trunk creak) | face over face twice, at two emotional hinges | CODE 20 + sound 25 |
| 4 | **Snow on all abroad shots** (#27 #28 #49 #51 #52 #53), r8's `snow()` behind the glass | 25 s of the reel where the world is frozen; the plan asked for it | CODE 45 min |
| 5 | **#70 + #67:** the ending and the bow, sob drawings swapped on the real sobs + moths into the fade | the last 8.4 s are the whole payoff, and they are frozen under sobbing | ART 2 + CODE 10 |
| 6 | **Porch-lamp moths and breathing light** on every dusk porch shot (S6, S8, S10) | makes the whole back third feel like a living evening; one layer, many shots | CODE 60 min + 3/shot |
| 7 | **#22 S3-05cu:** drawn in-between + blink + leaf light on the 5.5 s face hold | the longest still face in the reel, at the scene 3 emotional peak | ART 1 + CODE 15 |
| 8 | **#54 office > gate:** hard cut on lane sound | a muddy ghost at the reel's turn into the finale | CODE 5 + sound 10 |
| 9 | **Leaf-light layer** on all sunny S2/S3 shots (#5 #6 #14 #15 #18 #19) | 14 s of a sunny past with frozen shadows: the "images, not video" feeling starts here | CODE 45 + 5/shot |
| 10 | **#9 + #11 + #10:** hug > shoes hard cut on the thud; the sun patch slides across the shoes and wipes to the sneakers | the scene 2 > 3 time jump becomes light, not a double image | CODE 40 |
| 11 | **#68 S10-15:** the pallu wipe drawn in 2 positions | the focus action of the finale does not move | ART 2 |
| 12 | **#51 S9-03:** play the existing S9-01 walk cycle scaled, then slow and stop | he hangs frozen mid-stride for 2 s at a time: reads as broken | CODE 25 |
| 13 | **#38 S7-01:** the boys' shadows race through the light under the door | turns a 2.2 s dead hold into a story beat (the world leaves her on the floor) | CODE 25 |
| 14 | **#12 + #37 + #27:** remove the three pops and flashes (legs pop, 0.27 s boys, colleague pop) | each reads as a glitch | CODE 15 |
| 15 | **#41 + #42:** thumb wipes the dust off the shoes; restore 03i > 03b hands leaving the shoes | 3.1 s of still inserts become the Kore-eda hand beat | ART 1 + CODE 20 |

**Total:** about 8 h of code (one builder can do 1-4, 6, 8, 9, 10, 12, 13 and 14 in one r12 pass, since they share three
layer generators: leaf light, snow, porch lamp). The new drawings are **8** (#5 bounce is optional): hug squeeze, S3-02f
breath, S3-05bc in-between, 2 blink patches (S3-03c-cu, S10-03), S8-02 thumb wipe, S10-14 sob + hands, S10-15 pallu x2,
S10-17 sob. Do 1-4 first: they are pure code and remove every merge he can see.

Not recommended: hair-wind on the S8 gate wisps (costly, small gain); parallax anywhere (the only real foreground object
is her shoulder at the left edge of S2-01 and S3-01a, which needs a clean plate behind it: an ART edit for under 4 s of
screen time); a curtain in breeze in S5-06 (no open window is drawn, and a curtain sway would be a part warp).
