# Builder brief: ep 02 step 1 video (frames, camera, transitions, merge)

Do not call the advisor. You are the builder. Sourabh: "Start creating the video now, use these frames. Step 1 only:
no lip sync, no in-betweens; the frames, merging and everything." Load skills `reel` (step 1 parts), `reel-qa`
(know what QA will check), `sound-sfx-comedy` and `sound-ambience` (light foley only).

## Inputs
- The approved board: `projects/chhota-sourabh/ep02-barber/board/konte.json` and its `frames/S1-*.png` (941x1672
  each; 19 panels in story order). Read `STORY.md`, `SHOTS.md` (the "Changes" notes at the end override older rows),
  `FEELING.md` for intent and holds.
- The proven pattern: `projects/chhota-sourabh/ep01-boss/step1/build.py` (Pillow frames piped to ffmpeg, per-shot
  slow push/pull, crossfades, pose changes as short dissolves). Copy it to `ep02-barber/step1/build.py` and adapt.

## The timeline (about 26 to 28 s; adjust by feel, write your final timing in `step1/timing.json`)
1. Irritation, fast and funny: S1-01a (tuft falling) 0.8 s, 01b (cross-eyed) 0.8, 01c (blow) 0.7, 01d (lips sealed)
   0.8, 01e (eyes slide to the side) 0.8. Same camera: 4-frame dissolves between them.
2. S1-02 the brush insert 1.4 s (slow push in on it).
3. Hope, slow and quiet: S1-03r1 2.0 s, S1-03Wr1 1.5, S1-03Wr2 (looks up at the barber) 1.5, S1-03g1 (barber's
   face) 1.6, S1-04Wr1 (eyes back on the brush) 1.2.
4. Betrayal: S1-04Wr2 (barber takes the brush) 1.6, S1-05r1 (dusts his OWN arm) 2.8 (the song will start on this
   frame later), S1-06r1 (stunned) 1.4, S1-06r2 (brush leaves) 1.4, S1-07r1 (brush back) 1.6.
5. Ending, long holds (emotion = held frames, small slow push): S1-08r1 (brimming eyes) 2.2, S1-08r2 (hurt side look)
   1.8, S1-08r3 (down) 1.8, S1-08d (loop frame = S1-01a) 0.6, no fade to black (the reel loops).
- Everything moves: every shot has a slow push or pull (2 to 6 %), focus on the face or the action. Soft transitions:
  dissolves of 6 to 10 frames between shots (hard cuts only where a snap helps the joke: into S1-05r1 and S1-06r1).
- No text, no stickers, no captions.

## Sound (light, so the rough is watchable; no music: Sourabh picks a Bollywood song later)
- Room tone of a small shop with a ceiling fan, low and varied (never a short loop that is audible as a loop).
- Scissor snips during cutting (opening, S1-03Wr1/Wr2, S1-03g1, ending), a soft blow (S1-01c), the brush dusting the
  arm (3 soft strokes, S1-05r1), the brush set down (S1-07r1). Free/CC0 sources only (the `sound-*` skills say where);
  no ElevenLabs. Note every source and licence in `step1/SOUNDS.md`. Mix quiet, -16 LUFS integrated, peaks below -1 dB.
- Also write `step1/out/step1-v1-silent.mp4` (no audio) for the Edits music test.

## Output
`step1/out/step1-v1.mp4` (1080x1920, 30 fps, H.264, AAC), plus a contact sheet `step1/out/step1-v1-sheet.jpg`
(one frame every 0.5 s). Before you report, watch it yourself: extract frames at every cut and at the middle of every
shot, check no black, frozen or flashing frames, no jump at a dissolve, the push never shows an edge. Then stop and
report with one line. Time box about 45 minutes. Do not touch `board/`.
