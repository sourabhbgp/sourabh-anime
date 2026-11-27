# Betrayal test (ep 02), 2026-11-28: method, what reads, verdict

**Output:** `out/betrayal-test.mp4` (1080x1920, 30 fps, 7.3 s, -19 LUFS, room tone + foley, no music).
Blind checks: `CHECK.md`. Rebuild: `reg.py` (uv + opencv) -> `build.py` -> `mix.py` -> ffmpeg (command in NOTES below).

## What plays (addendum arc, addendum 2 sizes)
| s | shot (plate) | picture | boy |
|---|---|---|---|
| 0.0-1.6 | A: S1-04Wr2 | hand reaches the brush standing on the counter, grips it (grab sound 0.33 s), lifts it up in front of him; push in 1.12 -> 1.45 on him | wide eyes on the brush, then a clear open smile, pink cheeks (from 0.73 s) |
| 1.6-4.0 | B: S1-05r1 (clean plate) | 3 strokes elbow -> past the fingertips (5 drawings, ~370 px travel), brush sound on each contact, hair clumps fly off and fall to the floor, arm hairs fade out stroke by stroke; slow push 1.18 -> 1.26 | happy for 0.43 s, then hard switch to big stunned (white eyes, tiny pupils, mouth dropped open) on stroke one |
| 4.0-5.2 | C: S1-07r1 | brush lowered onto the counter (set-down knock at 4.27 s), hand lets go | watches it, sad brows |
| 5.2-6.1 | D: S1-06r1 close | hard cut, small push | head tilted UP at the barber, stunned, hurt |
| 6.1-7.3 | E: S1-07r1 | brush alone on the counter; push in 1.4 -> 1.62 on him + brush | looks DOWN at the brush, wet eyes, lips pressed |

## Method (hand-action skill)
- Motion guides: 2 Codex 4x4 sheets (`guide/G1-raw.png` lift, `G2-raw.png` strokes), cells in `cells/`.
- Drawings = Codex in-place edits of the locked board frames (fresh job each): lift DA1-3, strokes DB0-3, put-back
  DC1-2; one clean plate P2 (air hair, floor pile and arm hair removed from S1-05r1). 20 Codex images in all.
- Faces = in-place features edits (more hair FA/FB/FC/FD first, then expression edits FA-happy, FB-happy, FB-stun,
  FD-up, FC-down from those, so the hair stays put inside a shot).
- Every drawing registered to its plate (ORB + similarity, all within 1 px, scale 1.000). Composite = plate pixels
  except a tight per-drawing matte (difference inside the arm zone, boy's head excluded); faces through their own
  face-zone matte. `checks.json`: max difference outside the mattes < 0.6/765 (feather rounding) = no set wobble.
- Hair flying off = drawn particles (clumps of 2-4 bits, drag, gravity, flutter, they settle on the floor).
- Push-ins are crops of the 941x1672 plates, so the tight ones (E at 1.62x) are soft.

## What reads (my phone-size look at 360 px + Codex)
- The joke reads: Codex, no context: "watches eagerly as the stern barber picks up a fluffy brush, then looks shocked
  when the barber uses it to dust hair off his own arm ... sets the brush back, the boy looks up at him before
  slumping in disappointment." All 5 face states read as intended.
- The happy -> stunned switch on the first stroke is the laugh point and it lands; the three strokes are big enough.
- Kada on the LEFT wrist throughout B, one brush, the brush never touches the boy, no doubled hands seen.

## What does not (yet)
1. **Brush size pop in A:** the brush grows between the mid-lift drawing (DA3) and the held Wr2 pose (Wr2's brush is
   drawn bigger). Fix: one more drawing between, or redraw DA3 with the Wr2 brush size.
2. **"Same spot" is not literal:** A and C are different camera set-ups, so the brush's counter spot cannot be
   compared shot to shot. To prove "the same place", C should be the A camera (Wr2/Wr1 wide) with the brush landing
   where it stood at frame 0.
3. **Set-down is small:** only one in-between above the counter (DC1, a hand's width). A 2-3 drawing descent with a
   tiny bounce would read stronger.
4. **Lift is 3 drawings** (on 10/6/4 frames): steppy but anime-acceptable; the strokes (2-4 frame holds) are smoother.
5. **Hair particles are code-drawn bits**, read as hair at phone size but are thinner than the drawn clumps in DB3.
6. Faces switch by hard swap (no blink in between); the stunned swap works as a take, the others are on cuts.
7. Loudness -19 LUFS (no music, room bed only); fine for a test.

## Verdict (honest)
The test does what step 1 could not: a stranger understands the beat without help, and the turn (smile -> he
dusts his own arm -> stunned) is a real gag. It is a strong rough, not final: fix 1-3 (about 4 more Codex drawings,
~30 min) before this method is used for the whole reel. I would not park the project on this evidence.

## Encode
`ffmpeg -framerate 30 -i frames/f%04d.png -i out/mix.wav -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p
-c:a aac -b:a 192k -shortest -movflags +faststart out/betrayal-test.mp4`

# v2 (fix brief, 2026-11-28): clustered face hair, no brush pop, set-down on the wide camera

**Output:** `out/betrayal-test-v2.mp4` (1080x1920, 30 fps, 7.3 s, same timing as v1). Rebuild: `v2/regfaces.py`,
`v2/regarms.py` (uv + opencv) -> `build2.py` -> `mix2.py` -> ffmpeg (v1 command, `v2/frames`, `v2/mix.wav`).
Blind checks: `CHECK.md` (v2 section). 17 Codex images (about 1% of the weekly limit, now 24%).

## Face hair (his note: "too arranged")
- Master first: `v2/draw2/H-FA-happy.png` (1:1 in-place edit of a face crop, hair only): thick clump on the picture-left
  cheek, small bunch beside the nose (picture-right), cluster under the fringe, small chin cluster, a few single
  strands, picture-right cheek mostly bare, nothing on the upper lip. Round 1 came out as cross-hatched (# / X) clumps
  and the blind check said "arranged"; round 2 redrew them as loose strands lying mostly one way, ragged edges, strays.
- Then the master's map copied into every face used (FA, FB-happy, FB-stun, FC-down, FD-up, new FA-sad) as in-place
  edits of 1:1 crops with the master as image 2; registered back (scale 0.815-0.82 = the 1254/1024 crop, 535-1412
  inliers) and pasted with a feathered ellipse, then the usual face mattes. No seams at full size.
- Blind check now: no longer "an even pattern"; the map stays put across shots. It still says "arranged" because it
  expects scattered hairs, not the clusters his note asks for. His call.

## Motion fixes
1. **Brush pop in the lift:** the held Wr2 pose is gone (its brush is drawn about 40% bigger). The lift is now
   DR (hand open above the brush) -> DA2 grip -> DA3 held; one brush size all through the wide. A redraw of Wr2 with a
   smaller brush (DA4) came out too small and was dropped.
2. **Set-down on the wide camera (Wr2), the frame-0 spot:** shot C is now the A camera: DA3 -> DS1 (base a finger above
   the counter) -> DA2 knock (4.30 s) -> DS1 2 frames (bounce) -> DA2 settle (soft second tap 4.47 s) -> DR release.
   Frame 0 and the release are the same drawing (DR, an edit of DA2 opening the hand), so the brush stands on the
   exact pixel spot it started on. Blind check: "ends upright on the counter in front of the boy, roughly where it
   started" (v1's check placed it elsewhere because C was another camera).
3. New face FA-sad for C on the wide (watches the brush go down, sad brows). Mask audit: max diff outside the mattes
   0.55/765.

## Still open
- The brown right eye in shot A is in board frame S1-04Wr2 itself (left amber, right brown); not touched here.
- E stays on S1-07r1 (closer camera, brush alone); the "same spot" is proved on the wide in C.
- The bounce is a held brush lifting a finger's height for 2 frames: reads as a small settle, not a drop.
