# Ep 02 final v1 (no music), 2026-11-28

**Output:** `out/final-v1-nomusic.mp4` (1080x1920, 30 fps, 14.47 s, -21 LUFS room + foley, no music), sheet
`out/final-v1-sheet.jpg`, timing `timing.json` (every shot, every SFX, `music_in` = frame 187 = 6.233 s, the first
brush stroke landing on the barber's arm). Loops: the last frame (S1-08r2) hard-cuts to S1-01a.
Rebuild: `regfaces.py` (uv + opencv) -> `build.py` -> `mix.py` (.venv-parler python) -> ffmpeg (betrayal-test command,
`render/f%04d.png` + `out/mix-nomusic.wav`).

| s | shot |
|---|---|
| 0.00-3.50 | S1-01a tuft falls / 01b cross-eyed at the nose bunch / 01c blow / 01d lips sealed / 01e eyes slide; hard cuts, one push 1.10 -> 1.30 across them |
| 3.50-4.30 | S1-02 the brush, push |
| 4.30-11.60 | betrayal test v2 frames unchanged (pickup, 3 strokes, set-down on the frame-0 spot, look up, look back) |
| 11.60-12.93 | S1-08r1 eyes filled with water, push |
| 12.93-14.47 | S1-08r2 hurt look at the barber, push; the barber snips on |

**Face hair:** all 7 boy frames redone to the test's clustered master (`../betrayal-test/v2/draw2/H-FA-happy.png`):
1:1 face crops (`crops.json`) -> Codex in-place edits with the master as image 2 (`jobs-hair.json`) -> registered back
(scale 0.80-0.82, 640-1190 inliers) with a feathered ellipse. 01d's sealed lips were drawn with a fan of lines above
the lip that read as a moustache: one more edit (`jobs-01d.json`) made them a pressed line. 8 Codex images (quota 24%).
Edited frames in `frames/`; `board/frames/` untouched. No seams at full size.

**Sound:** room + fan beds (loop-crossfaded), snips on 01a/01b/01d/01e, the blow on 01c, then the test's pickup, 3
strokes + hair ticks, set-down + bounce at their contact frames, one soft snip in 08r2. Same sources and levels as
`../betrayal-test/mix2.py` and `../step1/mix.py` (CC0, `../step1/SOUNDS.md`).

**Blind check** (Codex, sheet, no context):
> A little boy squirms and makes worried faces as a stern-looking barber trims his messy hair. He spots a fluffy brush
> and looks excited, but watches in shock as the barber uses it to dust his own arm. The barber puts the now
> hair-covered brush back, and the disappointed boy looks up at him before the haircut resumes.
> The main ambiguity is the boy's expectation: was he hoping the brush was for him? The brush's resemblance to an ice
> cream also briefly suggests a different joke.

**Open:** "the brush was for his face" is implied, not shown (the face hair irritation sets it up; a viewer who knows
barber shops gets it). The brush reads a bit like an ice cream at sheet size. Kada: on the hand that holds his head
(01a-e) and the hand at his ear (08r1/r2), same hand as the test's left wrist. S1-01a/b/c/e and 08 keep the board's
amber/brown eye pair (in the board frames themselves).
