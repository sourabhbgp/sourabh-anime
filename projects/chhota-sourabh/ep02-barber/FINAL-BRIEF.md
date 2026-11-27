# Builder brief: ep 02 final video (short), picture + SFX

Do not call the advisor. Sourabh liked `betrayal-test/out/betrayal-test-v2.mp4` ("definitely much better") and wants
the final reel SHORT: "we don't need a lot of things here": a few irritation shots at the start, the betrayal test,
a short ending. Do not stretch it. Target about 14 to 18 s.
Load skills `reel` (step 1 parts), `reel-art`, `continuity-check`, `sound-sfx-comedy`.

## The cut
1. Irritation (about 3.5 s): board frames S1-01a (tuft falling), S1-01b (cross-eyed), S1-01c (blow), S1-01d (lips
   sealed), S1-01e (eyes slide to the brush), hard cuts, slow push. Then S1-02 (the brush) about 0.8 s.
2. The betrayal: the frames/timeline of betrayal test v2 as they are (`betrayal-test/`, its build and frames).
3. Ending (about 2.5 to 3 s): S1-08r1 (eyes filled with water) and S1-08r2 (hurt look at the barber), held with a
   slow push; end on a clean frame that can loop to S1-01a.

## Consistency (must)
The test's faces use the new CLUSTERED hair map (the one master face in `betrayal-test/`). Re-do the cut hair on the
boy's face in S1-01a..01e, S1-08r1, S1-08r2 to that same map (in-place edits, hair only, expressions kept, nothing on
the upper lip as a moustache). Same brush, same barber, kada on his LEFT wrist. Save edited frames under `final/frames/`
(do not overwrite `board/frames/`).

## Sound
Room tone + the snips (opening), the blow, the brush pickup, 3 strokes, the set-down, all synced on contact frames
(reuse the test's mix). No music: the audio agent adds it. Write `final/timing.json` with every shot and SFX time,
and mark `"music_in"` = the frame of the first brush stroke on the barber's arm.

## Output
`final/out/final-v1-nomusic.mp4` (1080x1920, 30 fps), `final/out/final-v1-sheet.jpg`. Check every cut at full size;
blind-check the sheet ("describe what happens, as a viewer would"). Reply with one line.
