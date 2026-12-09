# r14i: trim the opening (CUT-R14I-BRIEF.md, Sourabh 2026-12-09)

Base: `video/r14/darwaza-r14h.mp4` (168.633 s, 5059 frames at 30 fps). Scene 5 starts at r14h f1581 (0:52.70).
Every shot start in r14h's opening is a closed-GOP IDR, so cuts on shot edges are stream copies; a cut inside a shot
re-encodes only that shot's GOP (x264 crf 16 slow, the master's settings).

## Every shot, 0:00 to the start of scene 5 (r14h timecodes)

| # | Shot | r14h frames | r14h time | Lines on it | Call | Saved |
|---|---|---|---|---|---|---|
| 1 | Hook: chair, run, fall, floor face, white bloom | 0-172 | 0:00.00-0:05.77 | her cry | KEEP (floor-face hold untouched) | 0 |
| 2 | Scene 2: the boy at the door, the bell, the scold, the jump, the hug | 173-395 | 0:05.77-0:13.20 | "Ghanti tod doge kya? Ungli hatao!", his laugh | KEEP (no dead air worth a cut: the scold, the bell and the jump fill it) | 0 |
| 3 | Shoes: school shoes push-in | 396-463 | 0:13.20-0:15.47 | none | KEEP (the emotional point) | 0 |
| 4 | Shoes: the sneakers appear | 464-487 | 0:15.47-0:16.27 | none | KEEP | 0 |
| 5 | Shoes: his legs standing in the sneakers, trolley | 488-527 | 0:16.27-0:17.60 | his "Mummy, flight chhoot jayegi!" 0:16.30-0:18.32 | TRIM: keep 488-499 (0.40 s), cut 500-527; the line goes (it is part of the hug exchange) | 0.93 |
| 6 | Shoes: his step out | 528-552 | 0:17.60-0:18.43 | (line, cut) | KEEP | 0 |
| 7 | S3 01a: over her shoulder, trolley over the step | 553-610 | 0:18.43-0:20.37 | her "Beta, ek baar gale toh..." 0:18.44-0:20.86 | CUT | 1.93 |
| 8 | S3 02f: her open arms (the hug ask) | 611-670 | 0:20.37-0:22.37 | (her ask, tail) | CUT | 2.00 |
| 9 | S3 02bc: the feet-touch insert | 671-730 | 0:22.37-0:24.37 | his "Pahunch ke phone karta hoon." 0:22.34-0:23.64 | CUT | 2.00 |
| 10 | S3 03a: behind her, arms open on the empty step | 731-804 | 0:24.37-0:26.83 | none | CUT | 2.47 |
| 11 | S3 03c-cu: her hurt close-up after the hug is refused | 805-880 | 0:26.83-0:29.37 | none | CUT (not in the brief's keep list; it answers the hug, which is gone) | 2.53 |
| 12 | S3 03b: front camera, her in the door, the tease | 881-961 | 0:29.37-0:32.07 | "Aaoge toh ghanti aaram se bajana!" | KEEP (hands already low at her waist from f881: no hug gesture to explain; checked at phone size) | 0 |
| 13 | S3 04: him at the cab window, waving | 962-1010 | 0:32.07-0:33.70 | "Bilkul nahi! Jab tak..." | KEEP | 0 |
| 14 | S3 04c: the cab goes through the gate | 1011-1062 | 0:33.70-0:35.43 | "...daantogi nahi," | KEEP (the line runs over it) | 0 |
| 15 | S3 05cu: her smile, then wet eyes (the peak) | 1063-1234 | 0:35.43-0:41.17 | "ungli nahi hataunga!" (off screen) | KEEP, whole hold ("Mummy gets emotional") | 0 |
| 16 | S4 1: dusk porch, she looks up at the plane, + 0.7 s dissolve | 1235-1275 | 0:41.17-0:42.53 | none | CUT (hard cut from her wet close-up straight to the jet; the jet carries "he flies") | 1.37 |
| 17 | S4 1b: the jet above the clouds | 1276-1314 | 0:42.53-0:43.83 | none | TRIM: keep 1276-1305 (1.00 s), cut 1306-1314 | 0.30 |
| 18 | S4 2: snowy airport, him on the phone | 1315-1404 | 0:43.83-0:46.83 | "Mummy! Pahunch gaya!" | TRIM: cut 1315-1326 (the first 0.40 s), keep 1327-1404 (0.6 s of him looking up at the snow before the line, 0.4 s of grin after) | 0.40 |
| 19 | S4 3: her chair, held breath, relief, hand to chest | 1405-1580 | 0:46.83-0:52.70 | phone: "Aur haan, khaana bhi kha liya!" | TRIM: keep 1405-1495 (silent relief + the line), cut 1496-1556 (2.03 s of the after-line hold), keep 1557-1580 (her hand lowers, the age flare into scene 5) | 2.03 |
| | **Total** | 479 frames | | | | **15.97 s** |

Per scene: hook 0, scene 2 0, shoes 0.93 s, scene 3 10.93 s, scene 4 4.10 s.
Opening: 52.70 s > **36.73 s**. Scene 3 becomes 11.80 s (shots 12 to 15), scene 4 becomes **7.43 s** (jet 1.00, airport
2.60, chair 3.83). The reel: 2:48.63 > **2:32.67**.

## How the joins are made

- Picture: kept r14h frames, in order: [0, 500) + [528, 553) + [881, 1235) + [1276, 1306) + [1327, 1496) + [1557, end).
  Stream copied: [0, 396), [881, 1235), [1581, end). Re-encoded (their GOPs only): shoes [396, 500) + [528, 553), the jet,
  the airport, the chair.
- Two cuts sit inside one held drawing under a slow push (shoes standing legs > step at f500/528: plate 1.5 % apart;
  chair hold f1495 > f1557: 2.4 % apart). The camera would jump there. Fix: the frames BEFORE each cut get a gently
  eased extra zoom about the push's own centre (measured by image registration) so the last kept frame lands on the
  next kept frame's framing; the push only runs a little faster for 1 to 3 s. The frames AFTER the cut are untouched
  (the chair side ends in the flare into scene 5, which must match f1581 exactly).
- Voice: no take changes, no stretch. Every line keeps its exact offset to the picture. "Mummy, flight chhoot jayegi!",
  "Beta, ek baar gale toh..." and "Pahunch ke phone karta hoon." leave with their shots. Joins sit in silence.
- Scene beds: equal-power crossfades at each cut, placed in the beds (R1 0.25 s before the cut so the step's own sound
  keeps its lead; R3 a 0.3 s J-cut so the jet's rumble leads the cut, as r13 did; R4 the gust on the cut as r13, the
  airport bed then ends 0.4 s early on its own 20 ms fade at the chair cut). The trolley thumps, the cab honks and the
  porch bed of the cut shots go with them.
- Score: one continuous mix. Removed at three musically matched points (not tied to the picture cuts), picked by the
  best spectral and level match inside held notes or rests, away from note attacks, each an equal-power 0.6 s
  crossfade: the 11.87 s of shoes + scene 3, the 2.07 s of the porch + jet + airport trims, and the 2.03 s chair hold.
  Ducks under lines stay with their lines.
- Mix: r13's glue + limiter chain (as mix_r14h.py) on the new stems, copied into the result only between r14h's own
  samples before (to 13.0 s) and r14h's samples shifted after (from scene 5 + 1.8 s), 20 ms blends. PCM proof both sides.
- Checks: whisper every kept line of the opening against r14h, a strip of every new cut (`reviews/r14/r14i-cuts.png`),
  each join at phone size, loudness on the final MP4, decoded-frame and packet proof that everything from scene 5 on is
  r14h shifted by 479 frames.

## Result (built)

`video/r14/darwaza-r14i.mp4` (= `~/Desktop/darwaza-r14i.mp4`), 2:32.67 (4580 frames), exactly as the table above.
Proof: `video/r14/SPLICE-r14i-cut.md` (PASS). Score joins actually used (pitch-matched, 0.6 s equal power, r14i clock):
13.44 s (G# into G#, on the hug > school shoes cut: 11.87 s removed), 29.40 s (B into B, 0.7 s), 30.64 s (D# into D#,
1.37 s), 37.24 s (Sa into Sa, 0.5 s into scene 5, 2.03 s). `sound/r14/reel-r14i.json` has every join.

## Further cuts (rest of the reel)

Scenes 5 to 10 in r14h run 0:52.70-2:48.63 (115.9 s). r14i time = r14h time minus 15.97 s. Ranked by seconds saved
per story lost. None of these is built; each is his call.

### Safe (set-up, repeats, long transitions)

| # | r14h time | What | Cut | Saves | Story lost |
|---|---|---|---|---|---|
| 1 | 1:11.43-1:14.27 | Scene 6, the hook echo inside (the ring, her run, the fall, replayed) | the whole echo; scene 6 opens on the boys outside, the thud from inside carries the fall | 2.8 s | Low. Both blind judges read it as a loop or a recycle. The boys' shot already holds the ring, the thud and the bell stopping. Risk: a viewer may need a beat to place "the hook's day"; the thud on the boys' faces does that. |
| 2 | 1:28.33-1:29.13 and 1:32.73-1:33.73 | Scene 8 shoe beat: the second and third polish rubs; the end of the hold on the set shoes | keep one rub and 0.6 s of the shoes by the door | 1.4 s | Low. One rub says "she polishes them"; the shoes come back in the last picture. |
| 3 | 1:08.47-1:11.43 | Scene 5, "next evening": the wide of her in the seat, phone silent (holds 3.0 s) | trim to 2.0 s, keeping the whole age change to 68 | 1.0 s | Low. Repeats the phone-in-lap beat just before it. |
| 4 | 2:01.67-2:02.53 | Scene 10 opening wide: him at the doorstep with the trolley | the whole shot; open on his finger on the switch | 0.9 s | Low. The trolley is seen again in the two-shot (2:21.6). The scene 3 trolley rhyme is already gone in r14i. |
| 5 | 1:59.83-2:01.67 | Scene 9 last shot: corridor wide, the colleague holds the door, he does not move | trim 1.8 to 1.0 s | 0.8 s | Low to medium. The refusal still reads in 1.0 s; less of the stillness. |
| 6 | 2:03.53-2:05.53 | Scene 10: him at the door, finger on the bell, grinning | trim 2.0 to 1.5 s | 0.5 s | Low, if the long ring still runs under her rising (it does: her shot carries it). |

Safe total: about **7.4 s** (r14i 2:32.7 > about 2:25).

### Small, cost a little emotion (offer one by one)

| # | r14h time | What | Saves | What it costs |
|---|---|---|---|---|
| 7 | 1:40.57-1:42.60 | Scene 8: her alone at the gate after the boys run, smiling at the lane | trim 2.0 to 1.3 s: 0.7 s | Her smile is the beat (the script's HOLD 1.2): less time to feel she did not understand. |
| 8 | 2:31.20-2:32.80 | Scene 10: the switch, his hand falls from it | trim 1.6 to 1.1 s: 0.5 s | The object beat that closes "the long ring" thread; shorter it reads as a cutaway. |

### Cuts that hurt the story (listed honestly, not recommended)

| # | r14h time | What | Saves | Why it hurts |
|---|---|---|---|---|
| 9 | 1:53.39-1:54.63 | Scene 9: his "...Mummy?" | 1.2 s | His first moment of knowing, in his voice. Without it the turn rests on his face alone. |
| 10 | 1:25.93-1:33.73 | Scene 8 shoe beat back to the old 3.3 s | 4.5 s | The approved R14-S8 plan: the trunk, the polish and the set are what make the last picture's shoes land. |
| 11 | 1:06.67-1:08.47 | Scene 5: the "call ended" screen in her lap | 1.8 s | The reveal that she was smiling into a dead line. The scene's point. |

### Never

The scene 7 floor face and its hold (1:20.87-1:25.93), his close after "Rakhti hoon" (1:53.03-1:59.83), every scene 10
face from "Aa gaya!" to the last picture (2:05.53-2:48.63: aap kaun, pehchaana nahi, itna sa, the scold, the bow, the
pallu, her eyes on the lane, the last picture hold).
