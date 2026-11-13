# S1-37 (V-FACE: "Bees saal ho gaye, Amma."). LIP-SYNC PILOT

Start 2026-11-13 21:53. End 2026-11-13 22:06.
Output `render/cuts/S1-37.mp4` (1920x1080, 24 fps, 86 f, silent). With the mix v3 sound (103.5 s on), for judging the
sync: `render/cuts/S1-37-sound.mp4`. Comp `video/s1-prod/s1-37/`. Gate `cutcheck.txt`: PASS, all 16 rows.
FOCUS: his eyes lifting to her, then his mouth on the line.

## Images: 3 (card 2, the orchestrator's brief "about 3"), Codex quota 13.0% after
| # | Image | Use |
|---|---|---|
| 1 | `VF-base.png` | The ONE head and body, drawn into the soft V-FACE plate (`BG-VFACE-1672.png`), sheet + LOOK-A attached. Head turned to picture right as a new angle (no mirror), gamchha on his LEFT shoulder = picture right, eyes down, mouth closed |
| 2 | `sheet1.png` | NOT used. 2x2 patch sheet from a face crop: good mouths, but the head came back more upright (nose and ear 30 levels off after the fit). Cells in `old-r0/` |
| 3 | `sheet2.png` | USED. The same four cells as an IN-PLACE edit of a pre-filled sheet (`prefill.png` = our own face crop four times, METHOD "pre-fill"): eyes up + closed, slight, aa, o. Fit 1.1 to 1.2 px at 2x, about 200 inliers per cell |

## Method per moving part
| Part | How |
|---|---|
| Background | `BG-VFACE.png` = the whole V-FACE master, blur 4.5 (the face pilot's recipe). The camera is the background's camera: 55% of the push (z 1.00 to 1.06^0.55), fixed on his eyes |
| Head, hair, body | `CHAR-base.png`, one drawing, never swapped (rembg matte, 0 holes). Takes the rest of the push as a whole-layer scale (1 to 1.06^0.45) about his eyes (S1-30's scheme) |
| Eyes, brows | ONE patch (`p-up-UPPER`: forehead lines, brows, eyes), hard swap at f19, held to the cut |
| Mouth | 4 drawings through one fixed LOWER mask (moustache, mouth, chin crease), all from sheet 2, hard swaps only. From f19 the closed mouth is sheet 2's closed cell, so every mouth after that is one family |
| Breath | whole character up 1.8 plate px (1 render px) f19 to f35, then slowly out over the line |

## Lip sync (cut time 103.5 s = f0; `b_spec.py` MOUTH)
Measured on `stems-v3/s1-voice.wav` (level, s-noise and formants per half frame), NOT by ear: I cannot listen.
Whisper's word times were up to 0.2 s off (it has "Bees" from 105.02; the lips part at 105.22).
| Frames | Mouth | Sound |
|---|---|---|
| f19 to f40 | closed | silence, breath, the b held (105.10 to 105.21) |
| f41 to f50 | slight | "ee" 105.22, then the s of bees and the s of saal as one hiss to 105.63 |
| f51 to f54 | aa | "saa" 105.64 |
| f55, f56 | slight | l |
| f57 to f59 | o | "ho" 105.87 |
| f60, f61 | slight | g |
| f62, f63 | aa | "ga" |
| f64 to f66 | slight | "ye", the short a of Amma |
| f67 to f69 | closed | "mm" 106.28 to 106.42 |
| f70 to f79 | aa | "maa" from 106.43, dying away |
| f80 to f85 | slight | tail to 107.08; the cut lands on the half open mouth |
The take says "gaye" (the vowel ends high, an e) and "Am-maa" (short a, lips shut, long aa). Nothing of the second
sentence before the cut: the stem is under -68 dB from 107.04 to 107.38; "Mare" starts 107.39 (f93).

## Against the card
- Mouth names: closed, slight, aa, o (the orchestrator's brief), not closed, half, open, wide.
- "mm" closed f67 to f69; the card had f70 to f72 (3 f later, more than its 2 f allowance). The stem has the lips shut at
  106.28 to 106.42 and the aa from 106.43, so the card's time would show a shut mouth on the open vowel.
- Head is about 58% of the frame height (card: about 35%), head centre at 36% of the width (card 40%), framed from
  the top of the chest. Kept: the lips are the focus of this pilot and read better big. All other card facts hold (sun
  fully behind his head, hut clear at picture right, no hands, no bicycle).
- Push ends at 1.06 x 86/86.4 of the way (linear to f86).

## Eye check (`chk/crops-swaps.jpg` 1:1 at every swap, `chk/strip-talk.jpg` every talking frame f36 to f85, `chk/states-row.jpg`)
1 same man as the sheet, gamchha picture right: yes. 2 left half, turned and looking picture right: yes. 3 no props:
yes. 4 n/a. 5 no sneer, smile, hands, bicycle, flutter, sun disc: yes. 6 framing = the plate: yes. 7 body possible: yes.
8 n/a. 9 no double head or ghost on any frame, every talking frame is one drawing (gate print row 0.1 px at all 11
swaps): yes. 10 plate identical outside the figure (gate 0 px): yes.

## Open issues
- Nobody has heard the sync. Watch `S1-37-sound.mp4`; a swap that feels late or early is one number in `b_spec.py`.
- Eyes up look level to picture right, not "a little up" (his head is tipped down, so they come from under the brows).
- The "aa" is a clear open mouth for a quiet line. If it reads too big, "slight" can stand in on "ga" (f62, f63).
- f41 and f67 (closed to slight and back) are small changes; the gate does not see them in the whole picture.
- Forehead lines shift 1 to 2 px with the brows at f19 (inside the UPPER patch, with the eye lift).
- Eyes at 39% of the frame height at the cut; not compared with her eye height in S1-38.

## Round 1 (2026-11-13, code only, no images; fixes the 2 fails of `prod/cuts/check-S1-37.md`)
Old renders kept as `render/cuts/S1-37-r0.mp4` and `S1-37-sound-r0.mp4` (old gate `cutcheck-r0.txt`, old spec `spec-r0.json`,
old patch `old-r1/p-up-UPPER.png`). Nothing else changed.
1. **Forehead dot at f19.** The eye-lift patch `p-up-UPPER.png` had its own dot (6 px right, 15 px up, 44% smaller).
   Patched the asset in place: the patch's dot is cut out (alpha 0 in a feathered disc r 14, the base drawing shows
   through) and the base drawing's dot is pasted back over the patch (feathered disc r 13, base pixels). The dot is
   now the base's on every frame. The forehead lines still move with the brows (inside the patch); only the dot is held.
2. **Mouth.** f62, f63 "ga": `aa` to `slight` (the line now runs slight f60 to f66). "maa": `aa` to `slight` at f76 instead
   of f80. `b_spec.py` MOUTH rows `[62, 'slight']` and `[76, 'slight']`. If it still reads too big, one more mouth
   drawing (the card's "open", half the height of aa) is the fix, not more timing.
Gate `cutcheck.txt`: PASS, all 16 rows (swap list now 19, 41, 51, 55, 57, 60, 62, 64, 67, 70, 76).
Frame difference r0 to r1 (pixel change over 40 levels): none before f19; from f19 about 125 to 140 px per frame (the dot);
big changes only on f62, f63 and f76 to f79 (the mouth, about 7,000 px). Small noise under 40 levels is the encoder.
No other frame changed. Sound file re-muxed from mix v3 at 103.5 s, same audio.
