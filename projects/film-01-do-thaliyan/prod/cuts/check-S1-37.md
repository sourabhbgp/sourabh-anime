# Check S1-37 (lip-sync pilot), 2026-11-13

Read-only check. Item: `render/cuts/S1-37.mp4` and `render/cuts/S1-37-sound.mp4` (the two have identical pictures,
0 px apart on all 86 frames; the sound file's audio starts at mix v3 103.500 s exactly).
I cannot listen. "With sound" here = the voice stem measured per frame (level, hiss, first formant band) against every
talking frame's mouth, and the word file.

**FAILS: 2** (1 on the 10 questions, 1 on FOCUS). Frame numbers are cut-local, f0 to f85.

## Failed items
| Cut | Q | What I see | Fix |
|---|---|---|---|
| S1-37 f19 | Q9 (head locked, features only) | At the eye lift the red forehead dot jumps 6 px right and 15 px UP (centre 809, 379 to 815, 364 at 1920 wide) and shrinks by 44% (1550 px to 870 px). It then stays there to the cut. A mark on the skin cannot hop with the brows; it sits between the brows, right where the eye is looking at f19. The three forehead lines also re-draw across the full forehead width (NOTES says 1 to 2 px; the dot is far more) | Cut the UPPER patch down to brows + eyes: its top edge below the dot, or paste the base drawing's dot and forehead back over the patch. Lines just above the brows may move a little with the brow lift; the dot must not |
| S1-37 f62, f63 | FOCUS (mouth on the syllable) | The big "aa" mouth on "ga". The stem has no open vowel there: f62 to f65 the energy sits low (200 to 600 Hz share 0.37 to 0.50, the open-vowel band 600 to 1200 Hz only 0.10 to 0.15). A true aa in this take looks like "saa" (f52 to f54: 0.43 to 0.78) and "maa" (f70 on: 0.41 to 0.66). So the widest mouth opens on a short closed vowel, and it is the third big open mouth inside 20 frames | Use "slight" on f62, f63 (the builder's own option): the line then runs slight from f60 to f66 |

## FOCUS, point by point
- **Mouths against the sound: pass, apart from f62, f63.** My per-frame measure agrees with the builder's schedule,
  not with the word file: lips shut through the low voiced b (f38 to f40), first full voice at f41 ("ee", slight),
  hiss of both s f46 to f50 (slight, teeth: right), aa f51 to f54 (open band jumps at f51), l f55, f56, "ho" f57 to
  f59 (round o, no teeth: right), g f61 (level dips 8 dB), lips shut on "mm" f67 to f69 (open band gone, low hum
  only), "maa" from f70. No swap is more than 1 f from the sound (f60 slight is 1 f before the o ends: fine, mouth
  leads). The word file `_line_words-v3.json` is loose here: it has "Bees" from 105.02 (first voice is 105.21) and
  the next sentence "Mare" from 106.92, while the stem is silent (under -65 dB) from f86 to f92 and "Mare" starts at
  107.375 (f93). So nothing of the second sentence is in this cut, and the card's times (taken from that file) were
  rightly moved.
- **Pity, never a sneer or smile: pass.** f0 to f18 sad, eyes down. From f19 the inner brow ends go up, eyes on her:
  reads as pity and worry. No smile or sneer on any of the 86 frames. The "aa" mouth alone (wide, flat top, upper
  teeth) is close to a laughing shape, but under these brows it reads as a pained plea, not a smile.
- **Eye lift: pass, reads clearly.** One hard swap at f19: lids open, irises twice as tall, the look goes from down
  right to picture right. Note: the mouth also changes at f19 (base mouth to the sheet 2 closed mouth, lower lip
  flatter, moustache redrawn a little). Small, at the same frame as the eyes, not a fail.
- **Same man, gamchha: pass.** Hair with the grey temple and fringe, grey moustache, stubble, forehead dot, thin face,
  grey-blue kurta with band collar and placket, red and white check gamchha on his LEFT shoulder (picture right) on
  every frame. Eyes after f19 are rounder and more open than the sheet's tired half-shut eyes; still him.
- **Head locked: pass for the outline, fail for the dot (above).** Outside the two patches only the push and the
  1 px breath move; no head, chin or hair change at any of the 11 swaps.

## The builder's open points
1. **"aa" too big for a quiet line: yes, partly.** Keep it on "saa" (f51 to f54) and on "maa". Remove it from "ga"
   (fail above). Advice, not a fail: on "maa" the full open mouth is held 10 frames (f70 to f79) while the voice
   falls from -25 dB to -43 dB; go to "slight" at f76 (-35 dB) instead of f80. The real gap is that there is no
   middle mouth: "slight" is nearly shut and "aa" is very wide, so every open vowel is a big jump. If the creator
   still finds it loud after these two changes, one more drawing (the card's "open", half the height of aa) is the
   fix, not more timing.
2. **Eyes level, not up: accept.** S1-36's card has Amma standing at the threshold with her eyes level to him, and
   S1-38's approved pilot has her look level to picture left. His level look to picture right answers hers. "A little
   up" would point over her head.
3. **Head 58% of the frame, card 35%: accept, better than the card.** I measure about 61% (hair top y 45, chin y 705
   at f85). The approved S1-38 frame it cuts against has her head at about 80% of the frame height, so a 35% head
   would be a much bigger size jump. His eyes sit at y 415 (38%) at the cut, hers at y 400 (37%) on S1-38 f0: the
   eye heights match, he looks picture right, she looks picture left. Head centre at 36% of the width instead of
   40%: the padlocked house stays fully clear at his picture right. The creator's call, since it departs from the
   card.

## All 10 questions
| Q | Result | Note |
|---|---|---|
| 1 | pass | Same man as the sheet in every visible part (see FOCUS) |
| 2 | pass | Left half, three quarter, turned and looking picture right |
| 3 | pass | No props in picture, as the ledger row (his face, misty lane) |
| 4 | n/a | No door of the house in picture |
| 5 | pass | No hands, bicycle, can, sun disc, sneer, smile, turn away; no cloth or hair flutter; the cut ends on the half open mouth |
| 6 | pass | V-FACE plate, soft; tree, lamp post, padlocked house, haystack, bamboo hold their places through the push |
| 7 | pass | Head turn under profile on a front-on body, neck joins |
| 8 | n/a | No feet or floor in picture |
| 9 | **FAIL 1** | No double head or ghost at any swap, but the forehead dot jumps and shrinks at f19 |
| 10 | pass | Background changes only by the smooth push (about 2,500 edge px per frame, the same on swap and non-swap frames); no seam or mask edge at the patches at 1:1; hair and gamchha edges clean at 3x |

Length: 86 frames at 24 fps = 3.583 s, plan 86. Rim light on the picture-left edge of hair and shoulder, face in
open shade: as the card.

Counts: Q1 0, Q2 0, Q3 0, Q4 n/a, Q5 0, Q6 0, Q7 0, Q8 n/a, Q9 1, Q10 0, FOCUS 1. Total 2.

## Files opened
`prod/cuts/BRIEF-check-wave.md`, `prod/cuts/S1-37/NOTES.md`, `b_spec.py`, `cutcheck.txt`, `patches.json`,
`prod/cards/S1-37.md`, `prod/cards/S1-36.md` (her eyeline), `board/LEDGER-S1.md` rows S1-36 to S1-38,
`board/STAGE-SHEET.md` and `director/PRODUCTION-S1.md` (milkman and S1-38 lines), `prod/look/MILKMAN-colour-sheet.png`,
`media/sound/s1/_line_words-v3.json`, `media/sound/s1/stems-v3/s1-voice.wav` and `s1-mix-v3.wav` (measured),
`render/cuts/S1-37.mp4` and `S1-37-sound.mp4` (all 86 frames of each dumped; full frames f0, f20, f52, f85 at full
size; every frame f36 to f85 as 1:1 mouth crops; eyes f17 to f20, f35, f40 at 1:1; face f18, f19, f53 at 1:1;
difference maps at f19, f41, f51, f57, f67, f70; hair and gamchha edges at 3x), `render/pilot-s1-38-40.mp4` f0.
Scratch: `/private/tmp/chk-s1-37/`.
