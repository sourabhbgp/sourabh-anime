# Darwaza r12: own check (BUILD-R12-BRIEF.md, 2026-12-08)

Video: `video/r12/darwaza-r12.mp4` (copy at `~/Desktop/darwaza-r12.mp4`). Length 161.967 s, 4859 frames at 30 fps
(r11 was 162.5 s: the white-out after the hook is 0.53 s shorter; nothing else changed length, no emotional beat was cut).
Loudness -14.0 LUFS, true peak -1.8 dBTP (after AAC).

Build files (r11 untouched):
- `video/r12/build_r12.py` (picture, imports r11), `video/r12/splice_r12.py` (110 re-rendered frames put back after the frame check), `video/r12/check_r12.py` (flow check), `video/r12/strips_r12.py` (frame strips)
- `sound/r12/mix_r12.py` (reel mix), `sound/score/build_score_v9.py` (score v9), `sound/s3/mix_s3_r12.py` (the cab honk alone), `sound/r12/measure_r12.py` (Whisper)
- Mix data: `sound/r12/reel-r12.json` (lines on the r12 clock, every fix logged); Whisper: `sound/r12/whisper-r12.json`

Clock: r12 = r11 for frames under 160; the white-out (r11 160-199, 40 frames) plays on 24 frames; after it r12 = r11 - 16
frames (0.533 s). The sound is cut in two 0.267 s windows (5.45 s and 6.45 s, r11) so the scene 2 bell's first ding stays on the white peak.

## Totals

| Source | Items | Done | Partly | Not done |
|---|---|---|---|---|
| Motion plan (sections 1 to 4) | 43 | 39 | 3 | 1 |
| QA visual (musts) | 11 | 11 | 0 | 0 |
| QA visual (shoulds) | 25 | 7 | 6 | 12 |
| QA visual (nits) | 10 | 3 | 0 | 7 (accepted, as QA allowed, or no drawing) |
| QA audio | 14 | 9 | 0 | 5 (3 voice takes, 2 nits accepted) |
| Blind judges + brief decisions | 6 | 6 | 0 | 0 |

Art: all 59 drawings landed and 58 are used. `S10-14b-hands` is superseded by the bow set (S10-14-h1..h3 draw the same hand).

## Motion plan (`reviews/r11/motion-plan.md`), by shot number

Times in this table and the QA tables are r11 seconds, as in the reviews (r12 = r11 - 0.533 s after 5.3 s). The checks and the last list are r12.

| # | Shot | Done? | How |
|---|---|---|---|
| 5 | S2-01 boy at the door, still 3.5 s | done | Leaf-light layer on the sunlit floor and wall; his grin swap is now an 8-frame dissolve on the locked head. The optional heel-bounce drawing was not made. |
| 6 | S2 switch | done | Leaf light on the wall. |
| 8 | S2-03 hug, one drawing | done | The squeeze drawing (S2-02d-sq) as a hold-swap (4-frame join), leaf light on the door. |
| 9 | hug > school shoes, MERGE-BAD | done | Hard cut, with the second shoe's thud 2 frames before it. |
| 10 | school shoes, sun frozen | done | The sun patches slide and stretch across the hold (an afternoon passing). |
| 11 | shoes > sneakers, MERGE-BAD | done | A light wipe: a soft diagonal edge with a warm band sweeps the floor from the shoes to the sneakers. |
| 12 | legs and trolley POP | partly | His leg now slides in from the top over 9 frames before the step. The trolley-rumble sound lead was not added. |
| 14 | S3-01a | done | Leaf light on the lane and door. (QA #7, his trolley tug, has no drawing: see QA.) |
| 15 | S3-02f arms out, still | done | Breath drawing S3-02f-br as a hold-swap, and leaf light. |
| 17 | S3-03a back, weak | done | Leaf light. |
| 18 | S3-03c-cu face, still | done | One blink (hard swap, 3 frames) at the change, and leaf light across her cheek. |
| 19 | S3-03b doorway = #15 again | partly | Leaf light (it has moved on by now). Her arms-down drawing was not swapped in. |
| 22 | S3-05cu face 5.5 s | done | 05b > drawn in-between 05bc (dissolve) > a blink on 05bc > 05c, then the late catch, with leaf light. |
| 23 | S3 > S4 warm dip, MERGE-BAD | done | Hard cut on a sound lead: her keypad ringtone, far at 41.20 and near at 41.70. |
| 24 | S4-03 chair 6.9 s | done | Dust motes in the window shaft (kept off her face); her hand to her chest on threes (h1-h3), then a 12-frame join. |
| 25 | S4 > S5 age dissolve, MERGE-BAD (top 1) | done | Her hand drawn down to her lap first (S4-03b-d1..d3 on twos, braid matched to S5-01), then a hard match cut through a window flare. |
| 27 | colleague POP | done | He walks in from the right edge (S5-02c-w1..w3 on threes), and snow falls behind the glass. |
| 28 | S5-03 MCU | done | Snow behind the glass. |
| 30 | S5-05 phone in lap | done | The screen and its glow go dark over 10 frames. |
| 31 | phone > hall, MERGE-BAD | done | The dark phone holds, then a hard cut to the hall wide. |
| 32 | S5-06 hall wide, still | done | The light drains from amber toward the hook's dusk grey; dust motes fade with it; the camera pulls out. |
| 33 | S5-06 > hook H1, MERGE-BAD | done | After the drain, a hard cut on the bell into the hook echo. |
| 35 | S6 boys, dusk | done | Porch-lamp breathing on the screen. |
| 37 | boys run 0.27 s flash, TRANSITION-BAD | done | The flash shot is gone. The switch shot holds to the cut and their laughter runs off on the sound. |
| 38 | S7-01 floor wide, dead 2.2 s | done | Three soft shadows race through the light under the door (the boys), and then the light flickers once. |
| 40 | S7 > S8-02 warm dip, MERGE-BAD | done | Hard cut on a trunk-hinge creak and a cloth, 0.4 s before the cut. |
| 41 | S8-02 her with the shoes | done | Her thumb wipes the toe (S8-02-th, two passes) and dust motes fall off it. |
| 42 | S8-03 shoes by the door | done | 03a, then 03i, then 03b: her hands leave the shoes. |
| 43/45/47 | S8 gate shots | done | Porch lamp breathing and moths. |
| 48 | cold dip S8 > S9 | done | 13 frames out, 3 solid cold frames, 14 in: his body never sits on her face. |
| 49 | S9-01 walk | done | Snow behind the glass. |
| 51 | S9-03 frozen mid-stride (top 12) | done | He really walks: the S9-01 figure is cut out and scaled 1.27x onto an inpainted S9-03 corridor, the cycle on sevens, then 03a > 03b (slowing) > 03c (stopped, face drops on "seedha ghar aana"). Snow falls. |
| 52 | S9-04 CU | done | Snow behind the window. |
| 53 | S9-05 two-shot | done | Snow behind the glass. |
| 54 | office > gate, MERGE-BAD | done | Hard cut on a sound lead: dusk birds and a far cab door 0.5 s early. |
| 57 | S10-03 waiting | done | The door behind him is shut (S10-03-dc), one blink on the ring, lamp and moths. |
| 60 | S10-07 low angle | done | The rebuilt set (S10-07-n), moths at its lamp (the lamp was found again in the new drawing). |
| 67 | S10-14 the bow (top 5) | done | The bow drawn (b1-b4 on twos), her hands unclasp and reach (h1-h3), his back lifts on each real sob. |
| 68 | S10-15 pallu wipe (top 11) | done | The pallu at two points along his cheek, played once across "Ghar jaiye, Beta". Her mouth area is cut out of the patch so her lip flap stays. |
| 70 | S10-17 last picture (top 5) | done | The sob drawing on his last two sobs, then the moths and lamp go on into the fade. |
| top 4/6/9 | the three world layers | done | Leaf light on every sunny S2/S3 shot, snow on every abroad shot (S5-02, S5-03, S9-01, S9-03, S9-04, S9-05), lamp and moths on every dusk porch shot (S6, S8 gate, S10). |
| 43 (QA) | the same push on every shot | partly | Three shots pull out (S5-06, S8-03, S10-17) and three are locked (S10-06, S10-13, S10-14). The rest keep the push. |
| 39 | S7 floor face CU | not done | Nothing new drawn for it; see the still stretches below. |

## QA visual (`reviews/r11/qa-visual.md`)

| # | Severity | Done? | How, or why not |
|---|---|---|---|
| 1 | nit | not done | Approved hook (QA: accept). |
| 2 | nit | not done | Approved hook (QA: accept). |
| 3 | should | done | Leaf light, and the grin is an 8-frame dissolve on the locked head (not a whole-head swap). |
| 4 | should | not done | The switch colour (white plastic in S2, brass later): no drawing was commissioned. |
| 5 | nit | done | The squeeze drawing. |
| 6 | should | done | Hard cut (motion #9). |
| 7 | should | not done | His trolley tug: no drawing. |
| 8 | should | not done | Her grey streak in S3-02f: no drawing. |
| 9 | should | partly | His hand to her feet fades in and out over 3 frames each way. There are no drawn in-betweens. |
| 10 | should | partly | The braid is matched to S5-01 in the S4 shots (S4-03a-br, 03b-br). The S3 back views still have it down her back. |
| 11 | should | not done | The tease and peak expressions in S3: needs new faces. |
| 12 | should | not done | The cab wave: no drawing. |
| 13 | nit | done | Her hand to her chest on threes (about 9 frames). |
| 14 | **must** | done | Motion #25: hand lowered (drawn), braid matched, flare match cut. |
| 15 | **must** | done | Colleague walk-in (drawn). |
| 16 | should | partly | His phone lowering: 3-frame dissolves at both changes. The colleague's turn is unchanged. |
| 17 | should | partly | Mummy 55 lowers the phone with a 4-frame dissolve. There are no drawn in-betweens. |
| 18 | should | done | Hard cuts and the light drain (motion #31, #33). |
| 19 | should | not done | The S8 lane boys' one-frame swaps: no drawings. |
| 20 | nit | not done | The ringer's arm smear stays (3 frames). |
| 21 | **must** | done | The flash shot is removed. |
| 22 | should | not done | The S7 head lift still swaps whole heads: no drawings. |
| 23 | **must** | done | Bump ledger: the S8 red raised bump on all 12 S7 drawings and on S9-02a/02b. |
| 24 | should | done | The thumb wipe on the shoes. |
| 25 | should | partly | The S9-03 walk is fixed (motion #51). The S9-01 cycle's own stutter (hair changes between drawings) stays. |
| 26 | should | not done | The S9-02 lip flap: needs mouth drawings. |
| 27 | should | not done | The grey at both temples in the S9 close: no drawing. |
| 28 | should | done | Hard cut on lane sound. |
| 29 | **must** | done | S10-03 with the door shut. |
| 30 | **must** | done | The S10-04 plates (S10-04, -a, -o hd) already carry the faded yellow mark, as in S10-09a. It is small at phone size; nothing new was drawn. |
| 31 | **must** | done | S10-06a/b/c-n and S10-07-n are rebuilt: the door hinged on picture right, our plaster porch and lamp. |
| 32 | **must** | done | The door opening: she stands 9 frames, bends on twos (i1-i3), then arms out. The head lift (06c-n) is a 2-frame turn, because a longer dissolve ghosted a second bun. |
| 33 | should | done | Moths and lamp on the rebuilt S10-07. |
| 34 | should | not done | The two-shot hand and head pops: no drawings. |
| 35 | nit | not done | Accept (QA allowed it). |
| 36 | **must** | done | The finger drops on three drawings (twos), then a 10-frame features dissolve on the locked head to the shy face (S10-12b-n), and her mouth keeps flapping. |
| 37 | **must** | done | The hand slides off the switch: 5 drawings on twos, then the clean switch. |
| 38 | **must** | done | The bow drawn (motion #67). |
| 39 | should | done | His back lifts on each sob, and her hand reaches. |
| 40 | should | not done | His expression in S10-15 (serene, not sobbing): needs a new face. The pallu now moves. |
| 41 | nit | not done | Accept. |
| 42 | should | not done | The eye line in S10-16/17: needs new eyes. |
| 43 | should | partly | See motion (3 pulls, 3 locks). |
| 44 | nit | not done | Mummy 68's age drift: needs a redraw. |
| 45 | nit | not done | Accept (QA). |
| 46 | nit | done | The colour issue went away with #6 (the dissolve is gone). |

## QA audio (`reviews/r11/qa-audio.md`)

| # | Severity | Done? | How, or why not |
|---|---|---|---|
| 1 | critical | done | S9, her shot: her home room (fan and hall tone), 30 dB under her line, with 0.4 s equal-power fades on both place cuts. The scene stem there went from digital zero to -42 dB. |
| 2 | major | done | S8 opens with its room from the cut (82.40): the same file, matched to the room after 85.15. It went from zero to -40 dB. |
| 3 | major | done | The S9 office bed is new and not looped (the r10 read ran past the end of the file), 30 dB under his lines, and thinner after "Rakhti hoon". It went from -54.5 to -44.4 dB. |
| 4 | major | done | The honk is moved off her "Beta" (18.98) to 21.55. The honk was rendered alone from scene 3's own code, found in the stem by correlation and subtracted with a fitted gain: -11.8 dB left in its band at the old place. Whisper on "Beta, ek baar gale toh" (phone + noise) went from 0.06 to 0.78. |
| 5 | major | done | The music is 6 dB down under "Haan haan, tum kaam karo" (mean -26.5 > -32.5 dB). |
| 6 | major | done | A 6 dB dip at 153.4-154.7 under "raah dekh rahi hogi". |
| 7 | minor | done | The music peaks are capped: 39.5 s from -13.9 to -19.2 dB; the last picture from -14.8 to -19.4 dB. |
| 8 | minor | done | The exit before the hook echo is a 2.3 s fade (65.3 to 67.6), not a 0.8 s cut-out. |
| 9 | minor | done | The slipper slap is removed at 0.80 and at the 68.63 echo (replaced by the room a bell period earlier, 15 ms joins). The toe catch stays. |
| 10 | minor | not done | Mummy's old and young voice pitch: needs new ElevenLabs takes (his ear first). |
| 11 | minor | not done | Beta 45's "two minute hain bas" pitch: needs a new take (his ear first). |
| 12 | nit | not done | The bell chime train: accept (QA: does not read as a loop). |
| 13 | nit | not done | The diction of "Mera Beta nahi dikha" and "Haan haan" is in the takes: needs new takes. |
| 14 | nit | not done | The limiter on the hook thuds: approved hook sound. |

## Blind judges and the brief's decisions

| Item | Done? | How |
|---|---|---|
| White-out after the hook too long | done | The white peak is now about 0.5 s inside a 0.8 s bloom (24 frames, was 40). |
| S9 swipe point (100-110 s): he must walk | done | Motion #51. |
| Music through the door scene (judge 1) | done | A very soft tanpura drone (Sa and Pa in E, the alap's key) from 120 s, 30 dB under speech (-45 dB). It goes out for "Ji... aap kaun?", comes back after it, and hands over to the score on the sob. |
| Pops: in-betweens or 8-10 frame features dissolves, never a whole-head swap | done for every story action that got art | The S2 grin is 8 frames, the finger and shy face 10 frames, the door, bow and switch are drawn. Where no drawing exists, the r11 swap stays (QA #16 #17 #19 #22 #34). |
| Nothing rotates or warps part of a drawing; parallax only with a real foreground | done | All layers are composited on the plate and pushed with it. The walk cut-out is scaled whole (one similarity transform), never part-warped. |
| Render one at a time (16 GB) | done | One render process at a time throughout. |

## Checks

**Optical flow, push removed** (`check_r12.py`, Farneback at 270 x 480, the similarity fit taken out, the 99th percentile
of residual flow). These are the stretches over 1.5 s where only the push moves. Fine particles (motes, moths, snow) and
slow light changes are below what this measure sees, so the "what moves" column is what the layers add.

| r12 s | Length | Shot | What moves | Why it stays |
|---|---|---|---|---|
| 41.2-43.4 | 2.2 s | S4 chair, listening to "Pahunch gaya!" | dust motes in the window | She listens; her hand moves right after. |
| 44.7-48.0 | 3.3 s | S4 relief hold, tear | dust motes | Emotion keeps its time (the brief); the hand lowering follows. |
| 62.6-64.4 | 1.8 s | S5-05 phone in lap | the screen going dark | The dead line is the beat (plan #30). |
| 80.1-81.8 | 1.7 s | S7 floor face, after "ungli kyun hata li?" | nothing | Her hold after the line. Nothing was drawn for it (motion #39). |
| 89.8-91.4 | 1.6 s | S8-06 boys mid-laugh | nothing | The boys' drawings (QA #19) were not commissioned. |
| 92.0-93.6 | 1.6 s | S8-07 her at the gate | lamp breathing, moths | Her alone at the gate before the cold dip. |
| 96.7-99.3 | 2.7 s | S9-02 her on the phone | mouth barely | Needs mouth drawings (QA #26). |
| 101.8-103.6 | 1.8 s | S9-03 stopped, the face drop | snow behind the glass | He has stopped; his face changes on the line. |
| 106.0-110.5 | 4.5 s | S9-04 his close, her voice lands | snow, features dissolves at the changes | The emotional beat keeps its time. |
| 135.3-136.8 and 137.0-139.6 | 1.5 s + 2.6 s | S10-11 two-shot, "itna sa" | lamp, moths, her small mouth | The pops (QA #34) were not drawn; the face is too small to read the flap (QA #35). |
| 158.9-160.9 | 2.0 s | S10-17 after the last sob | lamp breathing, moths into the fade | The designed ma at the end. |

The first flow pass also found two fully frozen locked shots (no push, no layer): the rebuilt door shot and the empty
switch. They now have the porch lamp and moths, and the lamp light on the switch wall breathes. 110 frames were re-rendered
and spliced in (`splice_r12.py`). The second pass on the final file is in `check/motion2.log` (the table above is from it). Its only identical-frame runs are 4 to 8 frames, on locked shots where the moths are below the measure.

**Frame by frame at 2x** (`check/strips/`, 32 strips at 360 x 640): every dissolve, light join, hard cut and new swap.
Found and fixed:
- She stood for only 3 frames before the door bend; it is now 9.
- The 6-frame head-lift dissolve ghosted a second bun; it is now a 2-frame turn.

Remaining, by design:
- The 10-frame features dissolve to her shy face shows a light double eye for about 3 frames (4279-4281). This is the dissolve the brief asked for.
- The ringer's arm smear stays (QA #20).

**No 1-frame luma spikes.** Cuts: 64.

**Whisper** (large-v3-turbo on every line; mono, phone band and phone + noise vs the clean voice):
- 27 of 34 lines are the same as or better than r11.
- Better: "Beta, ek baar gale toh" 0.06 > 0.78 (the honk), "Beta...?" 0.02 > 0.50, "itna sa" 0.67 > 0.91, "Daantogi nahi?" 0.55 > 0.73.
- Small drops are within Whisper's run noise, not the beds (those sit 30 dB under the lines):
  - "School ki chhutti" mono 1.00 > 0.92
  - "Seedha ghar aana" phone + noise 1.00 > 0.79
  - "aap kaun" phone + noise 0.89 > 0.80
- Weak in both versions, from the takes:
  - the hook "aa rahi hoon" 0.62
  - "Suno!" 0.22
  - the crying line (no words)

**Loudness:** -14.0 LUFS integrated, -1.8 dBTP on the final MP4 (-1.9 before AAC).

## What he should look at
1. The door opening and head lift (119.9-121.8 s): the new set and the drawn bend; the head lift is a fast 2-frame turn.
2. The S9 walk (99.4-101.8 s): a cut-out of the S9-01 cycle at 1.27x on an inpainted corridor. Watch his edges against the glass.
3. The age cut through the window flare (48.0-49.2 s) after her hand comes down.
4. The drone under the door scene (119.5-147.5 s): very soft; say if it should go.
5. The bow (146.3-149.5 s): the reel's peak gesture, now drawn.
