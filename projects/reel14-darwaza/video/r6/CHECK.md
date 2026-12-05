# r6 own check (BUILD-R6-BRIEF.md, 2026-12-05)

**Output: `video/r6/hook-s4-r6.mp4`**, 63.33 s (1900 frames, 1080x1920, 30 fps), hook + scene 2 + time jump + scene 3
+ scene 4. Audio `sound/r6/reel-r6.wav` from
`mix_r6.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 63.333333` (frame-exact: s2 202, s3 550, s4 1398, end 1900;
s4 is 1 frame later than the nominal 46.583 because the S3 "out" is frame 848). Build `build_r6.py` (imports r4,
untouched), check `check_r6.py`, sheets in `work/check-hook-s4-r6/` (camera.png, strips.jpg, mouths.jpg, safezone.png).
Art: the latest Studio versions (b2/b3 v2, 02b/02c v2, 03b/03b-m-closed v4, 05a v5, all S4 v1), upscaled in `src/`.

## Camera: one rate (camera.png)
Every shot is a push toward a fixed anchor (no pan or tilt), z = 1 + 3.00e-4 x frames, measured constant (max
frame-to-frame step 0.01e-4). Shots over 134 frames are capped at 1.04, so they run slower: the jump 1.84e-4 (218 f),
05b/05c-cu 2.15e-4 (187 f), S4 shot 3 1.65e-4 (242 f). Scene 2 keeps r3's approved centre drifts (shot A drifts to the
door); only its rate changed. H4 fall and H5 thud are unchanged approved actions. Pushes now end at 1.005-1.04 (H1 1.005,
05a 1.009, the long shots 1.04).

## Joins (strips.jpg, each stepped)
Hard cuts (one-frame step, nothing ghosted): H1>H3 17, fall 38, THUD 47, H9f 95, S2 bolt 262, Ungli 343, jump 382,
b1>b2 foot 610, b2>b3 step 635, b3>01a on the honk 668, 01a>02f 750, 02f>feet 810 (#10 by the rule), 02b>02c touch 826,
02c>03a 870, 03a>03c-cu ON the slam 944, 03c-cu>03b "Aaoge" 1020, 03b>04f laugh 1101, 04f>04c 1150, 04c>05a "ungli"
1202, 05a>05b-cu 1232, 1b>2 gust 1554, 02c>02a "Mummy!" 1584, 2>3 her room 1658, 03a>03b 1736.
Dissolves: bloom into scene 2 (hook frames 176-201, as approved), hug>shoes 450 (0.7 s, #22 accepted), 04b>b1 555
(time), S3>S4 1398 (time and place), S4 1>1b 1508 (sky into sky), to black 1870 (1.0 s).
Same-plate: young Mummy fades in 214 (7 f, #2), S2-00a>00b 231 (0.7 s, #3), 05b-cu>05c-cu 1282 (features),
S4-03c>03a 1688 (12 f on the face only; the hand to her chest is a hard swap on "Khaana", 1694).
**Changed from the plan (my call):** S4-02c>02a and S4-03a>03b are hard cuts, not dissolves. The head moves in both
(looks up > front; head tilts), so the plan's dissolves put two faces on screen (tested: four eyes at 1736). This
follows the brief's "no face-over-face dissolve anywhere". 03a>03b is cut at 338, the plan's frame boundary.

## Checks
- Camera: one rate, 3.00e-4 measured on every shot under 134 frames; capped shots and H4/H5 as above.
- Joins: no face-over-face dissolve. Every dissolve is even (max/median 1.0-1.4). The 1688 spike is the hand swap.
- Lip flap: 03b tease 45 open / 36 closed (25 flips); 04f/g 22/27 (14); S4 02a/b 21/27 (13). Hook H1 and the scene 2
  lines are as approved (off-screen speaker or her back).
- Safe zone (safezone.png): no face or contact point under the UI (S4 faces sit in the top half).
- Loudness (MP4 after AAC): -14.1 LUFS, true peak -1.7 dBTP, LRA 6.4. Length: video 63.333 s, audio 63.333 s, 1900
  frames, no frozen frames, black only on the last 3 frames of the fade.
- Whisper (`measure_r6.py`, mono / phone / phone+noise): every line 0.90-1.00, except the hook "aa rahi hoon!" at 0.75
  / 0.75 / 0.67 (old Mummy's approved hook take, unchanged).

## QA r5b items
#1 one rate, #2 #3 scene 2 pops, #4 #5 hard cuts, #6 b3 cut on the honk, #7 trolley (art v2), #9 feet re-plate (art
v2), #10 hard cuts, #11 #12 #14 #17 hard cuts, #13 tease eyes (art v4), #16 eyeline (art v5), #19 breath gone (sound),
#20 close-ups warmed (gamma 1.13 / 1.09 / 1.02 on 03c-cu, 05b-cu, 05c-cu: about +8 % red, +6 % green in the mids).
#15, #21, #22, #8 accepted. Not done: #18 (05c-cu peak face) was not in the brief.

## Scene 4 code
The plane sprite moves 35 % of the width, with its trail drawn out behind it (the trail starts where the plane entered).
The jet in 1b slides 8 %. Snow falls in two depths, drawn in screen space. Breath puffs come from his mouth at 176, 206
and 236 (they rise at 176, when he looks up). No fix round was needed after the full render. The S4 test frames led to
the two hard cuts above.
