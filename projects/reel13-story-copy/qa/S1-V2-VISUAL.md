# Reel 13 Scene 1, step 2 v2: visual and feeling QA (Reviewer V, 2026-12-02)

Render: `s1anim/out/s1-step2-v2.mp4` (28 s, 1080x1920, 30 fps). Reference: `ref/dl/ref.mp4` 0:00 to 0:28, band crop.
Method: every frame extracted; mouth strips every 2nd frame on all talking lines with the voice stem's loudness laid
against them (frame by frame); full-resolution crops of every hand drawing; per-frame difference scan for pops;
a reference-vs-ours pair sheet at 21 moments: `qa/s1-v2-visual/pair-sheet.png`.

Verdict: **FAIL** (four things a viewer sees on a phone: the floating lid with paste seams in shot 01, the wrong
sleeves in shot 01, the jumpy turn in shot 05, the boy staring into the lens in shots 02 and 05).

## Findings

| Time / shot | Problem | Where in frame | Exact fix |
|---|---|---|---|
| 0.00-1.40, shot 01 | Wrong costume: the boy's arms come in with long grey, torn sleeves. Sheet `S0-boy` and every other shot: short-sleeved beige shirt, bare forearms (shot 06 hand is bare too). | top left and top right, both wrists | Redraw the arms in 01-v00 to 01-v16 with bare forearms and the beige short sleeve cuff just above the frame (or bare forearm only). Child-sized hands (they read adult-sized at this zoom). |
| 0.00-0.93, shot 01 | The two clip sounds (0.00, 0.47) land on no hand movement: hands are still until the lift. | both hands at the lid corners | Two drawings per clip: thumb presses the clip down then releases, 2 frames each, on 0.00 and 0.47. |
| 1.20-1.53, shot 01 | Hands leave the lid while it is still in frame: at 1.20 one hand is gone, at 1.40 only two fingertips, at 1.47-1.53 the lid hangs at the top edge with no hands (floating lid). | top third | Keep both hands gripping the lid until the lid is fully out of frame top; lid and hands exit together. Or end the move with the lid held in one hand, as the reference does. |
| 1.33-1.53, shot 01 | Paste seams: a hard straight horizontal edge where the cloth patch meets the area under the lid, and a rectangular box edge at the right (1.48 is the worst: a dark wood rectangle with a sharp right side, under the lid). | middle band under the lid, right half | Rebuild the cloth and wood under the lid's path as one clean plate (01b), then composite the lid and hands over it. No rectangular patches. |
| 1.20 onward, shot 01 | The tiffin itself changes between 1.13 and 1.20 (back rim and hinges reshape when the lid clears). | tiffin back rim | Tiffin body pixel-locked from 01-v00 to 01-v18; only lid and hands change. |
| 1.70-5.53, shot 02 | Feeling: the boy sits upright with eyes open wide looking straight into the lens (most of 1.8-2.1 and 4.6-5.5). The reference boy keeps his head bowed and his eyes on his food the whole shot. Ours reads as calm, not hurt. | left boy's face | Eyes down to the tiffin in every drawing (lids lowered, pupils at the bottom), head tipped down a little. Keep the gold right eye on picture left. |
| 3.17-6.16, shot 02 | Bully lip sync is mostly in time but weak: the mouth stays in a closed smirk at 3.50-3.57 while the voice is loud ("Abey"), opens at 3.90-3.97 after the voice has dropped, and most open shapes are thin slits that vanish at phone size in this wide shot. | bully mouth, right | Shift the first open shapes 2 frames earlier, put an open shape on 3.47-3.57, close by 3.90. Make the open shapes taller (teeth plus dark inside) on "Abey", "kha-", "ja-", "kyun". |
| 3.18-6.16, shot 02 | Plan asks for the bully's head to tilt toward the tiffin on "jala"; it does not move. Whole shot reads as two still figures with only mouths changing. Reference bully leans in and talks with his whole head. | bully head and shoulders | One small lean toward the boy on "jala" (about 4.7 to 5.1), 3 in-betweens, then hold. |
| 6.10-6.50, shot 03 | Bite is good. After the bite the piece in his hand still has the same outline as before (no bite mark). | piece at mouth, lower left | Take a bite notch out of the piece from 6.5 on. |
| 7.30-11.77, shot 03 | Hand rests still on the tiffin for 4.5 s; only the mouth moves. Reference hand keeps working the chopsticks (lift, hold, set down). Breaks "everything moves". | lower left hand | One slow small move in the silence 9.3-10.3: fingers tear a corner of the paratha and set it down (3 drawings), no other change. |
| 8.07-9.27 and 10.43-11.57, shot 03 | Boy lip sync: timing is right (opens on 8.07, closed in the 9.30-10.40 gap, blink at 9.6-9.87 good), but the biggest open shape is a sliver about 35 x 10 px of 1080; at phone size the mouth barely changes. A viewer will not see him say the line. | boy mouth, centre | Add one larger open shape (lower lip drops, dark inside visible, about 2x current height) for "Mum-", "ba-", "Sach", "ach-"; keep the small shapes for the rest. Hold the last shape closed from 11.60. |
| 5.53-11.77 vs 12-15, shots 03/04/06 | Food state jumps: shot 03 tiffin holds broken burnt scraps, shot 04 a whole folded paratha with one wedge, shot 06 a paratha with bite marks. | tiffin contents | Pick one state per moment: after the bite in 03 the paratha has one torn corner; carry that same paratha into 04 and 06. |
| 3.00-5.53 / 6.5 / 20.0, shots 02, 03, 06 | Lid position changes: slid off the back in 01, lying flat to the left of the tiffin in 03, standing behind the tiffin in 06. | lid | Lid lies flat to the left in all shots (01 ends with it carried left, 06 shows its edge at the left). |
| 11.77-15.47, shot 04 | Foreground boy is sharp, not soft as the plan and reference say; he competes with the bully. A pink nose highlight changes size and place between drawings (12.6, 13.0, 13.4) and reads like a tear drop at phone size. | lower left boy | Blur the boy layer (soft focus, like the reference), lock the nose highlight to one shape across d01-d09. |
| 12.30-15.57, shot 04 | Bully lip sync is good: opens on 12.33, closed in the 12.57-12.60 gap, clear shapes. But the round "O" pucker (12.33-12.47, 13.0-13.1, 14.4-14.53, 15.07-15.2) looks like a surprised kiss face, not smug. Reference: a wide smug grin, most of all on "bekaar hoga". | bully mouth | Replace the "O" drawings on 14.4-15.5 with a wide sneer (teeth, one mouth corner up); keep at most one small O for "Toh". |
| 15.47-15.80, shot 05 | Laugh mouth wide open from 15.53, but the laugh sound starts at 15.83 (0.3 s of silent wide laugh). | bully mouth | Start on the closed grin (d03) to 15.80, open on 15.83. |
| 17.37-18.23, shot 05 | The turn away pops: head jumps lower and smaller at 17.43; at 17.63 the body shrinks, the arms vanish and the shirt turns lavender-grey; at 18.03-18.17 the head is tipped about 30 degrees and larger, then snaps upright and smaller at 18.23. Reads as jumps, not a turn. Reference: one smooth head back then turn. | bully, right of centre | Redraw the in-betweens from one key (the d01 body): same body size, same shirt white, arms kept, head size fixed, head angle stepping evenly (front, 3/4, profile, 3/4 back, back). Check each pair by flipping. |
| 15.47-19.93, shot 05 | Feeling: the boy faces the lens, eyes open and level, during the laugh. Plan and reference: head down, eating, not looking up. He looks unbothered. Hand to mouth once (17.4) is there; blink at 19.3-19.43 is two-eyed and good. | left boy | Eyes down to the food in every drawing; head tipped down; keep the one bite. |
| 20.07-22.03, shot 06 | Three finger strokes but only two scrape sounds (20.11, 21.78); the middle stroke (21.03-21.43) is silent. The scraped lighter patch on the paratha appears, vanishes at 21.44-21.70 and comes back at 21.84. | lower left fingers and paratha | Either cut the middle stroke or add a third soft scrape; make the scraped patch build up and never undo. |
| 22.83-28.0, shot 07 | The boy pops between "hand at mouth" and "hand on tiffin" with each group drawing (23.43, 24.53, 25.13): three bites with no in-betweens. Plan: one hand to mouth. Group redraws also shift faces and kids between drawings (glasses girl at 25.95, the boy at far right appears). | boy far left; group right | Make the boy his own layer: one hand to mouth with 2 in-betweens, otherwise still. Group: lock everyone except the 2 or 3 bobbing heads. |
| all shots | The boy's RIGHT eye is GOLD on picture left in every frame checked (02, 03, 04, 05, 07). Face matches `S0-boy`. No smiles on the boy. Only the speaker's mouth moves on every line. | | pass, keep |

## Shot by shot vs the reference (pair sheet `qa/s1-v2-visual/pair-sheet.png`)

- 01: same idea (lid lift, burnt food reveal). Ours slides the lid up the frame with two hands, then hands vanish; reference lifts it with one hand toward the camera. Fix the hands and seams; the move itself can stay.
- 02: framing much wider than the reference (half the frame is legs under desks), so the faces are small and the lip sync weak. The reference bully leans in; ours lies still on his arms. The boy should look down.
- 03: closest to the reference and the best shot. Bite, chew, blink, eyes down all good. Needs bigger mouth shapes and one hand move.
- 04: good bully performance and timing; swap the O mouths for a sneer, soften the foreground boy.
- 05: timing matches the reference well (laugh, head back, turned away by 18.2). The turn drawings jump. The boy should be eating head down.
- 06: fingers in place of chopsticks, fine. Strokes small but read. Scraped patch must not undo.
- 07: staging matches (boy alone left, group laughing right, burst at 25.15 lands). The boy's hand pops.

## Top fixes in order

1. Shot 01: hands hold the lid until it leaves frame; clean plate under the lid (no seams); bare forearms, short sleeves, child-sized hands.
2. Shot 05 turn: redraw 17.4-18.3 in-betweens from one body key (same size, white shirt, arms, even head angles).
3. Boy's eyes down to the food in shots 02 and 05 (this is most of the sadness).
4. Shot 03: bigger open mouth shapes on the stressed syllables so the line reads on a phone.
5. Shot 07: boy on his own layer, one hand to mouth with in-betweens; lock the group except 2 or 3 heads.
6. Shot 04: sneer instead of O mouths on "bekaar hoga"; blur the foreground boy; lock the nose highlight.
7. Shot 02: bully lip shapes 2 frames earlier and taller; one lean on "jala".
8. Small: laugh mouth from 15.83, shot 06 scraped patch never undoes, bite notch on the piece in 03, food and lid state carried across shots.

## Does it feel like the reference?

Partly. The rainy, cold, grey classroom and shot 03 (eyes down, slow blink before "Sach mein") carry the quiet
sadness well, and the shot 07 ending of him alone while the group laughs lands. What breaks it: in the two wide shots
(02, 05) the boy looks straight at the viewer, calm, so he reads as unbothered rather than small and hurt; and the
pops (lid, sleeves, turn, hand in 07) pull a viewer out of the mood.

**Score: 6/10** (would be about 8 after fixes 1 to 4).
