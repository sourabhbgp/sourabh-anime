# Reel 14 Darwaza r14: the sneaker shot redrawn (Sourabh's r13 note, 0:16), then STOP

Never call the advisor. Time box 90 min. Load `reel-art`, `continuity-check`, `hand-action` (feet in shoes are the same
"contact" problem). Method and rules as `ART-R12B-BRIEF.md` (read its first paragraph): Codex image via
`scripts/codex_image.py`, locked plate, faces/props unchanged outside what this brief names, no review agents, no build.
Each new drawing: `board/frames/<id>.png` (needs_approval, a new version of the same id) AND `video/r14/art/<id>.png`.
`board/konte.json`: re-read, your ids only, tmp + rename.

## His note (screenshot of r13 at 0:16: `~/Desktop/darwaza-r13.mp4`, frame ~480)
"Everything looks a little off, like how he wears the shoes." What is wrong in that frame (my read, confirm on the frame):
- the sneaker ON his foot has TWO soles stacked (a doubled, ghosted midsole), so it looks like a shoe on a shoe;
- its lace hangs from the top eyelet as one long loose loop down to the floor, not laced through the eyelets;
- his foot does not sit IN the shoe (jeans hem and sock float above a shoe collar that is too wide);
- the trolley at the top is cut by the frame and its wheels read oddly.

## The sequence (r8 build, `video/r8/build_r8.py` ~line 215-230, used unchanged up to r13)
S2-04b (small school shoes) dissolves to S2S3-b1 (his white sneakers) > S2S3-b2 (foot in) > S2S3-b3r (step) > S2S3-b4
(foot planted, the other sneaker lying), then the hard cut to S3-01a (he pulls the trolley out of the door, 0:19).
First: find in `video/r13/darwaza-r13-cam.json` which ids show in r13 frames ~400-560 and which one his frame is.

## Do
1. Fix every frame of that sequence that shows the bad sneaker (likely b2, b3r, b4; b1 only if it has the same faults),
   as ONE consistent set drawn from ONE key (fix the worst one first as the key, then the others from the key on the
   same locked plate: `switch-approach-key-frame-sequence`). Each sneaker: one clean sole, laces criss-crossed through
   the eyelets and tied (a bow or tucked), the foot clearly INSIDE (collar hugs the ankle, sock just above, jeans hem
   resting on the collar). Same sneaker design as in S3-01a (white, dark grey laces) so the cut to 0:19 matches.
2. The trolley: whole and correct (two wheel pairs on the floor, straight body). Show more of it only if the framing
   allows without shrinking the shoes; otherwise keep the crop and say so.
3. Keep the camera, floor tiles, doormat, door and light IDENTICAL to the approved plates, so the S2-04b > b1 dissolve
   (same spot, years pass) and the b-steps still register (ECC < 1 px outside the shoes/foot).
4. True scale and the safe zones as HANDOFF.md line 143-146 (push centred on the shoes, nothing in the right buttons).
Make `board/reviews/r14-shoes.png`: before | after for each changed id, in sequence order, 360 px wide, labelled, plus
one full-size crop of the worst one after. Reply: sheet path, ids changed, anything that failed. STOP (no build).
