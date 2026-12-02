# Reel 13 S1 step 2: visual and feeling QA (Reviewer V, 2026-12-02)

Render: `s1anim/out/s1-step2-v1.mp4` (28.0 s, 1080x1920, 30 fps) against `ref/dl/ref.mp4` 0:00 to 0:28 (band crop).
How it was checked: pair sheets of ref vs ours every 0.5 s; every drawing in `s1anim/shots/*/` cropped at full size
(hands, eyes, mouths, seams); mouth strips from the render every 2nd frame for all four lines and the laugh; frame by
frame strips (30 fps) of the lid lift and the bully's turn; the voice stem's loudness per frame set beside the drawing
on screen for shots 02, 03, 04; the upscaled `hd/` drawings checked for shimmer in still areas (02, 03, 07: 0 px
change, 06: tiny).

## What passes
- **Gold eye:** the boy's gold eye is on the picture LEFT in 02, 03, 04, 05 and 07 (07 is faint at that size, but right).
- **No added smiles on the boy.** He is neutral or sad in every drawing (the smiling 05b plate is not used). Same face
  and clothes as `S0-boy.png`; the bully matches `S0-bully.png`.
- **Lip sync timing is good.** Mouths open on the voice and close in every real silence (03: 9.37 to 10.37 closed,
  blink inside the pause; 04: closed in the "khaana..." gap). Only the speaker's mouth moves on each line.
- **The room never shimmers** on face and mouth drawings: outside the edit zones the drawings are pixel-identical,
  also after the upscale.
- **Hands:** five fingers or a plausible hidden thumb in every drawing; right hand is his right; no fused or extra
  fingers found.
- The bully's head-back laugh (05, 15.47 to 16.90) and the shot 07 laugh burst on 25.15 read well and match the reference.

## Problems

| Time / shot | Problem | Where in frame | Exact fix |
|---|---|---|---|
| 3.27 to 5.53, shot 02 (BULLY line 1) | The "aa" mouth is a huge open laugh with tongue (about 40% of face width) and "ee" is a full row of teeth. At phone size he looks like he is **laughing through the whole line**, not asking a sneering question. The reference bully talks with a small mouth and a smirk (teeth only at the end). | Bully's mouth, centre right | Redraw `m-aa` at about half the opening (no tongue, at most a sliver of upper teeth) and `m-ee` as a narrow teeth smirk on one side. Keep `m-slight`. Rebuild d07, d08 and re-run the same seq. |
| 12.27 to 15.47, shot 04 (BULLY line 2) | The same problem, worse: "aa" (d08) is a giant laughing mouth held on most of "mummy ka khaana" (13.43 to 14.03 almost unbroken), and "ee" (d05) is a gritted grimace. It reads as loud laughing and snarling. The reference here is a quiet, smug side-eye with small mouths. It also takes the punch away from the laugh in 05. | Bully's mouth, upper centre | Halve "aa" (no tongue) and make "ee" a small closed-teeth smirk. Use "slight" on unstressed syllables (ka, na) so "aa" appears only on khaa, kaar, ga. The real laugh should be saved for 05. |
| 8.63 to 11.53, shot 03 (SON lines) | The boy's "aa" is a big round shout with tongue, flipping aa/slight every 2 frames (8.67 to 9.17, 10.93 to 11.43). At phone size it looks like a loud, fast jaw-flap. The quiet hurt boy in the reference barely opens his mouth. | Boy's mouth, centre | Redraw `03-aa` at about 50% of its height (no tongue) and use it only on the 3 loudest vowels per line (the stem peaks at 8.07, 8.67, 10.93). Elsewhere use slight/ee. Hold each shape at least 3 frames. |
| 6.30 to 11.77, shot 03 | The hand holding the bitten piece stays frozen in front of his lips for 5.5 s, through both lines. He talks into the food and the hand never moves, so it reads as a held still. In the reference the hand is down at the box, he takes one bite at 9.2 and then chews while he talks. | Boy's right hand, centre left | After the chew (about 7.0), lower the hand to the tin in 2 or 3 drawings (GIF method), so both lines are spoken with the hand down and the mouth clear. Optionally lift it again after "Sach mein achha hai". |
| 0.93 to 1.30, shot 01 | The lid lift is a snap: almost nothing moves from 0.0 to 1.0 (the latch gaps cannot be seen at phone size), then the lid flies up and off in 0.37 s and **vanishes in one frame at 1.30** from the top quarter of the frame. The box rim also jumps up at 1.10 (l1 to l2: the drawing swaps to the clean open box). The reference lifts slowly over about 1 s and the lid is still in frame at 1.25. | Lid and hands, top half; box rim | Start the lift at about 0.6 and spread it over 0.9 to 1.0 s with 2 more in-betweens (l0.5 and l3.5). Let the lid leave the frame across 2 or 3 drawings (lid half out, a sliver), not in one cut. Make the latch pop visible: the lid edge should rise 6 to 8 px on each click. Match the box rim height in l0 and l1 to the open box so it does not hop at 1.10. |
| 16.90 / 17.13 / 17.47, shot 05 | The turn away is 3 whole-body swaps in 0.55 s. Front laugh, then 3/4 profile (body narrower, arms gone), then profile, then the back view, which is **bigger and wider** (the shoulder reaches past the tiffin stack). It plays as stop-motion pops. The reference holds the head-back laugh to about 17.7 and then turns smoothly over about 1 s (17.75 to 18.75). | Bully, right half | Hold the head-back laugh until about 17.4 (the end of the laugh audio). Then turn over 0.8 to 1.0 s with 4 in-betweens (the plan asked for 4 to 6), keeping the body's width and size. Scale the back-view pose (t4/d06) down to the bully's width in d01 so he does not grow. |
| 17.47 to 19.93, shot 05 | After the turn the bully's back is a dead freeze for 2.5 s, and the back view shows a sliver of grinning teeth at the side of the head, which reads as odd at phone size. | Bully's head, right | Remove the teeth sliver (cheek only). Add a small laugh-off shoulder settle: 2 drawings, shoulders down 4 to 6 px, at about 17.6 and 18.0, then hold. |
| 20.07 to 22.83, shot 06 | The scrape is 2 poses per push, so the fingers teleport (s1 to s2 jumps about 150 px; s2 to s3 jumps back with no lift). The **whole top roti's crust re-renders** on every drawing: 25 to 57% of the roti pixels change, so cracks appear and vanish (texture boiling) on the object the shot is about. In s3 the box's left wall also shifts. The reference drags the chopsticks continuously. | Hand and top roti, left half | Lock the roti to the plate outside a narrow scraped strip (paste plate pixels back everywhere except the strip and the crumb heap). Add 2 in-betweens per push (fingertips at 1/3 and 2/3 of the path) and one lift drawing between s2 and s3. Fix the box wall in s3 to the plate's. |
| 2.10 to 2.70, shot 02 | Paste seams during the bite: a lighter rectangle of shirt to the right of the tin (d02, d03), and at 2.53 (d04) the tin's left rim goes soft and ghosted. The food pile in the tin also changes shape between d01, d02 to d04 and d05. | Boy's chest and tin, lower left | Tighten the h1 to h3 mattes to the arm and hand only and paste the plate's shirt, tin and food back everywhere else (feather 4 px). |
| 1.70 to 5.53 and 15.47 to 18.2, shots 02 and 05 | The boy does too little. One bite in 02 and then his hand rests on the tin; in 05 the piece is held still at his chin for 2.7 s. The reference boy keeps eating with small hand moves all the time, which is what makes him look small and getting on with it. | Boy, left | Add one more small hand move in each shot: in 02, a pick at the tin (2 drawings) at about 4.6; in 05, start the chin-to-mouth move at about 17.4 instead of 18.2. |
| 25.90 to 26.70, shot 07 | After the laugh, every child in the group turns to face the camera with the same wide toothy grin (g-after). It reads as if they are all grinning at the viewer, which is a creepy beat that is not in the reference. At 26.70 all six heads snap back to the plate in one frame, a visible pop even at this size. | Group, right half | Drop g-after. Go from g-laugh (25.13) back to the plate through g-bob (about 25.9, heads dipping in) so the heads settle in two steps, not one. |
| 5.40 to 5.53, shot 02 | The cut lands on the open "aa" mouth. Minor. | Bully's mouth | Fine as it is once "aa" is smaller. |
| 23.30 to 24.53, shot 07 | The lonely boy's food pile changes tone while his hand is down. Minor, and not seen at phone size. | Boy's plate, far left | Paste the plate's food outside the hand matte. |

## Top fixes, in order
1. **Shrink the bully's talking mouths (shots 02 and 04):** half-size "aa" with no tongue, a narrow smirk "ee", and
   "aa" only on stressed vowels. Right now he looks like he laughs through both lines. That kills the sneer and spends
   the laugh before shot 05.
2. **Quiet the boy's mouth in shot 03** (half-size "aa", fewer and longer shapes), and **lower his hand** after the chew
   so he is not talking into a frozen piece of food for 5.5 s.
3. **Shot 05 turn:** hold the laugh to 17.4, then turn smoothly with 4 in-betweens at a constant body size. Remove the
   teeth sliver on the back view and add a small shoulder settle.
4. **Shot 06:** lock the roti texture to the plate outside the scraped strip, and add in-betweens so the fingers drag
   instead of jumping.
5. **Shot 01 lid:** a slower lift (0.9 to 1.0 s), the lid leaving the frame over 2 or 3 drawings, and visible latch pops.
6. **Shot 07:** drop the grin-at-camera drawing and settle the group in two steps.
7. **Shot 02:** clean the bite seams; add small eating moves for the boy in 02 and 05.

## Feel vs the reference
The plates, colour, rain and sound already carry a sad, quiet classroom, and the boy's face is right: sad, eyes down,
never smiling. What breaks the mood is motion and mouth size. The bully looks jolly and loud instead of coldly smug,
the boy shouts his quiet lines with a frozen hand, and the big moments (lid, turn, group) jump instead of flowing. The
reference's feeling comes from a still, small boy who keeps eating while a smug kid talks down to him, and our
version is louder than that in every talking shot.

**Score: 5.5 / 10.** With fixes 1 to 3 done it should reach about 7.5. With all seven, about 8.
