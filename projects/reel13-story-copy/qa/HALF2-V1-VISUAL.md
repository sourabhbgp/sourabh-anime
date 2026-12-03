# Second half v1: visual QA (independent VISUAL reviewer, 2026-12-02)

Render: `s456anim/out/s456-step2-v1.mp4` (48.5 s, 1080x1920, 30 fps, 1455 frames) and its join in
`media/full/FULL-v1.mp4` at 80.0. All times are SECOND-HALF time (add 80.0 for FULL time). Shots: 41 0.0-8.2,
42 8.2-10.3, 43 10.3-15.37, 44 15.37-21.43, 51 21.43-23.77, 52 23.77-26.47, 53 26.47-30.5, 61 30.5-42.57,
62 42.57-44.7, 63 44.7-48.5.

Method: every frame extracted at full size; contact sheets every 1 s (whole piece) and every frame or every 2nd frame
for each moving beat (41 bully mouth, 41 fingers and lid, 42 lid lift, 43 sit-back, 44 bite and line, 51 arms, 53 flip,
61 all three lines, 62/63 dissolve and dolly), each cell marked with the voice-guide level; full-size crops of every
face, eye, tear and hand beat; registration grids for props (43 box, 42 box and lid, 53 tawa); hair-region and
whole-frame change scans per shot (head lock, jumps, frozen frames); frame-difference heat maps (boil); phone-size
frames at 270 px wide; side by side with the reference sheets `s456anim/refsheets/ref-61.jpg` and the first half.

## Issues, ranked

| # | Time | Problem | Where in frame | Exact fix | Who |
|---|---|---|---|---|---|
| 1 | 30.5-42.57 (61, the payoff) | **The crying close is a medium shot, so the tears do not read on a phone.** His face is about 20% of the frame width (hair included about 30%); the reference holds his head at about 40% of the width. At 270 px wide the tear lines are 2-3 px of faint shine: the face reads "sad boy eating", not "boy crying". The sad brows and the squeeze at 36.9 read; the water does not. The same width keeps the room's fan fully in frame and STILL for 12 s (builder's weak spot 3), while it turns in 41, 43 and 62 either side. | whole frame | Reframe 61: push 1.30 to 1.45 (not 1.00 to 1.08), centred on his face (eyes about 38% from the top), so the face is 35 to 40% of the width, the piece in his fingers and the dabba rim stay at the bottom, and the fan leaves the frame (it sits in the top 250 px). The HD plates are 1440 wide, so 1.45 is only about a 1.1x upscale. Then check at 270 px: if the tear lines still vanish, brighten their highlight (a thin white specular line down each wet track and a brighter catch light on the lower lids), no red. | build (reframe); drawing (tear highlight, only if still faint) |
| 2 | 42.57-48.5 (62 and 63) | **The last image contradicts the shot before it.** In 61 he is eating from the OPEN dabba, lid flat on the left. In 62 the box is CLOSED with his hands resting on the lid: the exact pose of S4-01 at 0.5, so it reads as time running backwards. In the 02b plate (from 44.7, the deep wide that ends the reel) the faces change too: the bully turns from a sulky side glance to a frontal angry stare at the camera, and the boy's wet eyes (Sourabh's item 8: "eyes still wet") become dry, wide and brighter with a bigger smile. | the pair, centre | Drawing: in-place edit of S6-02a and S6-02b: dabba open with the parathas half eaten, lid flat to its left, his hands either side of the box (plan wording). In 02b keep 02a's faces: bully eyes down and away (sulk), boy wet eyes with the small calm smile. Rest of each plate untouched. | drawing |
| 3 | 44.3-44.9 (62 to 63 dissolve) | **Double heads.** The 24-frame dissolve from 02a into the zoomed 02b is not registered: the two boys and the two bullies sit about 60-70 px apart, so for about 0.4 s there are four heads (clear at 44.6 and 44.8). The room also swaps under it (02b has no window wall at the zoom, a bigger, higher blackboard, different classmates). | the pair | Build: fit 02b (scale + offset) so its pair lands on 02a's pair at the dissolve zoom (match the two heads and the desk edge within about 10 px); if the plates cannot match that closely, cut the dissolve to 6 frames and hide it inside the bully's blink at 43.9. Re-check every frame 44.3-44.9 at full size. | build |
| 4 | 12.97-13.33 (43 sit-back) | **The bully's sit-back pops in three hard steps and his box slides.** 12.97 to 13.00 his head rises about 145 px in one frame; 13.13 to 13.17 the whole body jumps to frontal; 13.30 to 13.33 it turns again. Across these steps the red/yellow/blue box moves about 50-65 px left and a little down and stays there: a locked prop moving. At phone size it reads as a jerk with a jumping box. (Builder's weak spot 6, the bigger head in ib1, is minor next to the box.) | bully, right half | Build: lock the box: paste 03a's box region (registered) over ib1, ib2 and 03b, or register those drawings on the box and desk edge. Drawing: one more in-between before ib1 (torso half risen off the arms) and time them on twos: 12.93, 13.00, 13.07, 13.17, 13.33. If the body still pops, use the plan's fallback: a 6-frame dissolve 03a to 03b. | build + drawing |
| 5 | 8.2-10.3 (42 top view) | **Wrong sleeves.** The hands come in from the top in long grey sleeves with frayed cuffs. He wears a short-sleeved beige shirt in 41, 43, 44, 61, 62, and the two earlier top-view lid shots (S1-01, S2-01 in the first half) show bare forearms. | top edge, both arms | Drawing: in-place edit of S4-02a, its in-betweens and S4-02b: bare forearms to the top edge as in S2-01 (same skin tone, no cuff), hands unchanged. | drawing |
| 6 | 8.60-8.63 (42 lid lift) | The lid jumps about 250 px in one frame, from tilted under both hands to held up at the top by one hand; the picture-right hand vanishes on that frame (builder's weak spot 2: an in-between was dropped). The lift has no middle. | lid, both hands | Drawing: the dropped in-between (lid two thirds up and tilting, both hands on it) at 8.63, 02b at 8.8 as the plan says. Lid kept at its plate size. | drawing + build |
| 7 | 47.93-48.5 (63 end) | **The last image does not get time to land.** The dolly back settles at 47.9 and the piece ends 0.57 s later; those frames are nearly frozen (whole-frame change 0.01-0.04 grey levels: the fan is STILL in 63 although it turns in 62, and the dust barely moves). Sourabh's ending is "left hanging on the wide": as built, the wide is mostly seen moving, then cut. | whole frame | Hold the settled wide 1.5 to 2 s more (or ease the dolly to finish by about 47.0), with the 62 fan turning (`_hubcut` fan fitted on the 02b ceiling), dust and window light alive; let the music tail run over it. Not an added ending: the same last picture, held. | build + sound |
| 8 | 28.97-29.70 (53 flip) | The flip has two hops: 28.97 to 29.03 (edge lifted to fully up, about 0.07 s) and 29.17 to 29.20 (hand and paratha jump about 60 px up). At 29.47-29.67 the past-vertical paratha's lower half is cut flat at the tawa rim, so it looks sunk into the pan. Dark and fast, so a careful eye catches it, a casual one may not. | paratha, chimta | Drawing: one in-between at 29.10 (half raised, golden side starting to show), and redraw the past-vertical drawing with the whole disc above the rim. | drawing |
| 9 | 79.90-80.00 FULL (the join) | From the dark door close (luma 28) to full white (luma 246) in 3 frames: on a phone it is a strobe right after the tenderest moment. The way back (0.35 s) is fine. | whole frame | Build: ramp to white over 9-10 frames (79.7 to 80.0) and peak at about 225 instead of 246. | build |
| 10 | 7.47-7.50 (41 lid crack) | Builder's weak spot 1: one hard step, hands up about 60 px, box a touch wider in 01c. On the lid click it reads as the lid popping, so it is acceptable. | boy hands, lid | Optional: one in-between at 7.43 (fingers tightened, lid a hair up). | drawing (optional) |
| 11 | 21.43-30.5 (Scene 5 clock) | The alarm clock reads 10:10 (the catalogue pose) in a before-dawn scene. Anyone who looks reads "ten o'clock". | clock | Optional, cheap: set the hands to about 4:40 on S5-01a/b and S5-03 (registered, nothing else changes). It also tells the story: she gets up in the dark to practise. | drawing (optional) |
| 12 | 15.37-21.43 (44 end) | Builder's weak spot 4: his line runs to 21.33 and the dissolve starts at 21.37, so there is no closed smile after "banaya hai". The puzzled small smile already shows during the line, so it reads. Hand swap h0 to h1 at 17.6 is about 10% bigger but hidden in the blink. | boy face | Accept. If 61 gets the reframe and time is available, a 0.3 s closed-smile hold before the dissolve. | build (optional) |
| 13 | 42.57-48.5 (background) | Nit: in 41 and 43 the classmates behind the pair face the blackboard (backs to us); in 61, 62, 63 they face us, and in 62 one boy smiles straight at the camera between the two leads' heads. | background centre | Optional with fix 2: that classmate's face neutral, eyes down. | drawing (optional) |
| 14 | 36.17-36.37 (61 "Mummy") | Nit: the "u" of "Mummy" is a dark dot; at phone size the word reads closed. Small and held back is the direction, so it passes. | boy mouth | Optional: the small open shape of 35.67 on 36.20-36.30. | drawing (optional) |
| 15 | 22.0-22.3 (51 knob) | Builder's weak spot 5 (fingers do not roll with the knob, faint arc on the wall): not visible at real brightness. | knob | Accept. | none |

## Builder's weak spots (V1-REPORT "Open"), ranked by what a viewer sees
1. **61 still fan** (their 3): visible, a 12 s still blade in a room whose fan turns in the next shot. Solved by the reframe in issue 1.
2. **42 lid lift step** (their 2): visible pop, issue 6.
3. **43 bigger head in ib1** (their 6): minor; the real problem there is the box slide and the three steps, issue 4.
4. **41 lid crack** (their 1): acceptable on the click, issue 10.
5. **44 smile, hand swap, chew** (their 4): reads; issue 12.
6. **51 fingers and wall arc** (their 5): invisible at real brightness; accept.

They missed: the 62/63 closed box and changed faces (2), the double heads in the 62 to 63 dissolve (3), the 43 box slide
(4), the 42 sleeves (5), the frozen last 0.6 s (7), the flip hops (8), the white strobe at the join (9).

## Checks that passed
- **Lip sync.** 41 bully "Chal, dekhte hain aaj ka...": wide opens on Chal (0.87-1.10), "hain" (2.03-2.23), "aaaj"
  (2.87-3.17, 3.43-3.60); closed in the 1.23-1.53 and 2.43-2.83 gaps and from 3.83; "dekh-" is a thin toothy slit (reads
  as talking through a smirk, OK). 44 boy: opens on the vowels, closed in the 18.60-18.95 gap and on both m's. 61: all
  three lines small, breathy, open on the loud syllables, closed between lines, a lip tremble 36.6-36.7, a wet blink
  39.77-40.0 in the line 3 gap. No mouth moves in a silence; no ghost mouths.
- **Faces.** Gold eye on the picture left in 41, 44, 61, 62 and 02b. Head locked in 61 (hair-region change flat at
  1.1-1.7 grey levels for 12 s, only the dissolve spikes). Face changes inside closed eyes: 41 bully 4.23, 44 boy
  17.53, 61 boy 36.9-37.6. The bully's smirk to flat to pressed (43) and his sulk read at phone size. 44's puzzled
  small smile reads. Maa in 52: eyes closed, calm, concentrating; same woman as Scene 3 (sindoor, bindi, braid,
  pink saree) in the before-dawn look.
- **Tears.** Only in 61 and 62; no red under the eyes, no red rims, no blush anywhere (full size, every 61 beat).
  The fill is in order: dry 31.0, welling 33-34, brows up 35.0, squeeze 36.9, streams from 37.6 (only the size is the problem, issue 1).
- **Hands.** 41 fingers to the lid edge (right hand right, thumbs inward, five fingers); 44 bite (piece shrinks after
  the bite); 51 burns up the right forearm, bangles, both arms leave as one cut-out; 53 chimta grip; 61 next bite.
- **No boil, no paste boxes.** Frame-difference heat maps show only the camera move's edges; no seams at any drawing change.
- **Day three.** Dry everywhere, Scene 5 window dry (no rain streaks), gold sun and bar shadows consistent across 41-63.
- **Props.** Lid flat left of the dabba in 43, 44, 61; parathas golden with brown spots, no butter; the bully's box closed
  in Scene 4, open in Scene 6 as planned.
- **No end card, no black hold** (Sourabh): the piece ends on the deep wide.

## Story read (first-time viewer)
Day three in sun, the bully waits for another "koyla" tiffin; the lid comes off on golden parathas; his smirk dies and
he sulks; the boy is puzzled ("Mummy ne kuch alag banaya"). Dark kitchen: a clock, a banded knob, a burnt forearm, her
closed eyes, the flip by feel: she taught herself. Back in class he says it does not taste burnt and thanks her, and
cries. It is clear without subtitles, and the flashback lands. What weakens it: the crying close is too wide to feel the
tears (issue 1), and the last image shows a closed tiffin and an angry bully staring at us (issue 2), which muddies the
quiet "she did it" ending.

## Top fixes in order
1. 61 reframe tighter (tears read, fan out of frame) (issue 1).
2. 62 and 02b: open dabba, lid left, 02a's faces kept; register the 02a to 02b dissolve (issues 2, 3).
3. 43 sit-back: lock the box, one more in-between (issue 4).
4. 42: bare forearms and the missing lid in-between (issues 5, 6).
5. Hold the final wide 1.5-2 s with the fan turning (issue 7).
6. Flip in-between and the white-flash ramp (issues 8, 9).

## Score
**6.5 / 10.** The second half is complete and the story reads: good mouths, a locked head through the 12 s cry, clean
tears with no red, a flashback that explains the perfect tiffin. A first-time viewer stays. But the payoff shot is too
wide for the tears to hit on a phone, and the ending image contradicts the shot before it (closed box, dry eyes, angry
stare, double heads in the dissolve). Sourabh would send it back for those, and for the sit-back pop and the sleeves.
Issues 1 to 4 are mostly build and in-place edits. With those done and the last wide held, I expect 8.
