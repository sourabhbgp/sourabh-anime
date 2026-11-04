# Director QA, Scene 5 plan (independent, 2026-11-05)

**Verdict: PASS WITH FIXES. Score 7.5 / 10.**

The story shape is right and the door hold is the best idea in the plan. The hand, screen direction and compass logic is almost all correct: I re-derived it and only the far-side arms in N5-04 and N5-05 cause trouble (S6). But four fixes must go in before image #1 or #3, because both feed every later frame. Three are geometry the drawing cannot deliver as written. One is a shot order that runs backward in space.

Checked and correct, do not rework: door hinge side from the hall, lamp side, walking east = his right side to her door, left profile in N5-03, N5-06 thumb on the far side, N5-07 thumb on picture-right, watch on the RIGHT (S3-08a and sheet cell 4 agree, S3-11a is the odd one), phone in the LEFT (sheet cells 3 and 4 agree), no clock, no Mummy in the gap, RIGHT hand works for Scene 7 from the chair side of the bed. The west wall in S3-07a really does hold a door frame, so "front door in the west wall" has a drawn basis.

## BLOCKERS

**B1. N5-02 runs backward in space.** The table says "Her door behind him", section 12 says "her light behind him", then N5-03 shows him crossing that same door. If the door is behind him in N5-02, he is already past it. N5-03 then puts him back at it. The floor plan makes this worse: the front door is only about 2 m from her door, so at 1.8 to 3.6 s he has not reached it. This breaks storyboard check 7 (each frame is the next instant of the last). N5-02 is image #3 and sets the look for everything, so fix it first.
Change: N5-02 = he is **stepping into the glow**. Her jamb and the warm spill are level with him at picture-left, slightly ahead. Behind him is the dim front door. Warm light falls on his right arm and the side of his face from picture-left, not from behind. Bonus: this is the one frame where his downcast eyes and her light share the picture for 1.6 s, which proves "he does not look" better than any profile. N5-08 keeps her wedge far behind him, so the comparison changes from "her light behind him twice" to "walking into it, smiling" against "far past it, not smiling". That is stronger.

**B2. N5-03: he never crosses her door, and the key beat lasts 0.7 s.** Section 7 starts him in the left third with the gap centre-right. The leaf is picture-left of the gap, so he starts already past the opening. Section 1 says he "walks through it". The viewer gets 0.7 s of a figure leaving, not a son passing. A single sliding still is also what Sourabh rejected ("one still sliding under footsteps", real-walk-new-reveal). "Fast enough not to read as gliding" is a hope, not a fix. The fallback (10 frame crossfade) makes him fade out like a ghost.
Change: start N5-03b with him **in front of the gap**, his body cutting into the warm light. The camera is north of him and the glow is behind him, so he is backlit. His head profile against the 170 to 190 glow is the clearest "not turning" read at phone size, and the light comes back as he clears it. A longer slide would only be the same rejected device, so do not slide him across. Use **two drawn stride keys**: key 1 in front of the gap (contact pose), key 2 past the leaf at the left edge (opposite stride), on the one plate, 6 frame crossfade under the pan, one footstep on each key. Only key 2 leaves frame, by a short slide of about 15% of frame width. Any blur goes on the figure only, never the plate. Pass 1.0 s in all, then the empty door 2.7 s (door on screen 3.7 s, shot length unchanged). Keep a soft phone fill on his face so it is not a shadowed blank. Image cost: #5 becomes one image of the same crop holding both keys (`reel-art` in-between method, allowed for grids), or +1 if the cells lose quality. Two poses are not a walk cycle. Delete the crossfade fallback.

**B3. The hall master cannot show the wedge as planned.** Setup A is knee height at the east end, and "her wedge mid-frame". But the plan places her door about 2 m from the far wall and the cupboard 4 m past her door, with the camera beyond that: the wedge is 7 to 8.5 m away. Rough pinhole check (knee 0.5 m, 60 degree vertical field, 1920 px): the wedge is about 20 px tall, about 3 px at 1/8, and sits next to the front door, not mid-frame. ChatGPT will either draw a line or quietly invent a different hall, and this master gates every other frame.
Change: cupboard **3 m** past her door (he walks it in 3 s on his phone, fine). Camera 1.5 m past the cupboard at **hip height, 0.9 m**. The wedge is then 4 to 5.5 m away and about 100 px tall. Also ask for spill on the door frame and the far ceiling so the warmth reads as more than a floor shape. Say "soft pool of warm light", never "wedge": the word draws a hard beam, and section 4 says it is bounce. Update the ASCII plan and setup A. The bag stays a foreground item at the near-left edge.

**B4. N5-02 and N5-08 framing numbers contradict each other.** "Head to mid-thigh", "head to mid-thigh at or under half the frame height" and "faces 30 to 40% from the top" cannot all be true. A figure cut by the bottom edge fills from his hair to the frame bottom. With hair at about 25%, he fills 75% of the height. At head height 10 to 11% that is about 7 heads, so a full figure, not a medium. The art agent will pick one at random. And the head is 24 to 26 px at 1/8, where a closed-lip smile is 1 or 2 px of mouth corner, yet the scene's whole turn is smile against no smile.
Change, his approval needed because it stretches half-frame: **head 13 to 14% of frame height, hair at about 24%, cut at the knees, about 30% of frame width,** room on both sides. Area stays well under half; the height does not. If he refuses, go full figure at head 10% and accept that the smile reads through body and sound only. Decide before image #3. Gate: at 1/8, #3 must be named "happy" by someone who has not read the plan.

## SHOULD FIX

**S1. N5-04 to N5-05: a 12 frame crossfade between a prone body and a seated body facing the other way.** Biggest pose change in the scene, plus a relight, plus the phone jumping into his hand, in 0.4 s. It will ghost, and "same frame" will not survive ChatGPT. Test two versions, since his 2026-11-03 rule is crossfades under a continuing move: (a) the plan's crossfade, (b) a dip through dark, 14 frames, down to about 40% level, camera still moving, torch click at the lowest point, N5-05 rising with the beam. I expect (b) to win: it hides the ghost and the time he needs to reach the phone. Show him the one that does not ghost. For the beam swing, reveal lit #7 with a moving soft mask over a graded-down copy of itself. No extra image.

**S2. #7 and #10 are labelled EDIT but are new drawings.** #7 changes pose, facing, light and bag state. #10 changes the background, both hands, the prop and the face. Budget them as NEW, draw the room from #6 and #1, paste nothing but what must register. **#10 attached to #3 will bring the smile back** (the "never upload the mistake" rule): attach #3 with the head painted out, or use #3's body crop only, plus the sheet.

**S3. Party read is thin before the door, and the door's sting depends on it.** With old Scene 3 gone the viewer gets only N5-02 until the stamp at 9.8 s, after the door. Three specific weaknesses:
- **Goggles:** dark glasses on a navy shirt in a dark hall disappear. Change: thin bright metal frame, one lens catching a hard lamp or phone glint, hung in the open V of the collar so they sit against skin, not navy.
- **Hair:** the sheet's party hair is the same messy curl as Scene 1. "Hair done" needs words: "pushed up and back off the forehead, glossy, set". Attaching the sheet alone returns the old hair.
- **Figure:** navy and near-black against a cool violet wall. Give shoulders and arm a thin warm edge from her door. Sheet trousers are near-black, the plan says dark jeans: state blue-black denim once.

**S4. Stamp: "faded", "no letters", 1.1 s with 6 frame dissolves on both ends.** That is about 0.9 s clear of a soft blue mark that can read as a bruise or a pen smudge, and it has to pay off in Scene 7. It was stamped tonight, so it is not faded. Change: fresh saturated violet ink, a simple star or crown inside a ring, no letters, at least 10% of frame width. N5-06 to 1.3 s.

**S5. N5-02 eye wording will close his eyes.** "Upper lids lowered" plus "lower lids pushed up" plus a head-on camera looking down: at this size that is shut eyes and a smile, the proven "cheerful" wrong reading (S1-11b). The sheet's heavy lids push the same way. Change: move the phone to collarbone height and out to his left, so the look is down and to the side with iris clearly visible. Keep the crinkle light. Corners clearly up: "small" must not mean invisible. The both-corners reading of "half smile" is right, keep it, and tell him you made it.

**S6. N5-05 torch is in the far arm, and N5-04's RIGHT hand is hidden.** Camera D is on his north side. Sitting and facing west, his LEFT arm is the far arm, so word it "torso turned a quarter toward camera, left arm crossing in front of his chest". In N5-04 lying head east, his right side is far from a floor-level camera, so "RIGHT hand flat on the tiles, fingers spread" is behind his body. Drop that line, and use the near LEFT arm for the face-hide, as already written. Also keep the near left knee drawn up so the far right leg and foot are clear at the bag.

**S7. The toe physics in N5-04.** He walks toward picture-left and strikes the bag from its picture-right side, then falls past it. A "toe under the corner" with feet at picture-right of the body reads wrong, and a corner cannot drag a bag or burst a zip. Change: **his right sneaker is snagged in the bag's frayed handle at the corner.** Same frame, clearer at 1/8, and it explains the drag and the sprung pocket. The bag must be about two thirds out in N5-04 and N5-05, or the "faded blue" body cannot be seen. "Dragged a little" is not enough. State side pocket facing north, toward camera.

**S8. N5-04 layout.** Width must hold a 1.75 m body, the bag and the phone's run past his head. Write it down: body about 60% of frame width, placed 50 to 65% from the top, floor foreground below, out of the bottom 20%. Cut the phone's travel to about 15%.

**S9. N5-06 sound "zip teeth" contradicts the burst zip.** If the pocket is already sprung, zip sound reads as him unzipping. Move a short rip inside the thud or the drag, and keep N5-06 to cloth and plastic.

**S10. Phone sprite.** "Crop the phone from N5-05" fails: the phone there is in his fingers. Better: draw it at rest in plate #6 with its floor glow, and let only a soft light streak travel to it over 0.45 s. Light overlay, no pasted prop.

**S11. "Sourabh" overlay.** A 7:1 crisp ballpoint overlay looks new and pasted, and it must read as old. Use hand-lettered shapes, never a font. Slight tilt, uneven pressure, ink a little faded at about 5:1 on a yellowed sticker with worn corners; cap height and sticker size stay. Keep it clear of the right-side Reels rail.

**S12. Image order and count.**
- Draw **#9 before #8.** The camcorder hero view should set the design, not a partial view in a pocket.
- Attachments: drop `S3-08a` (Sourabh said the son in Scene 3 looks off, 2026-11-04). Use sheet cells plus a head-only crop from an approved Scene 1 frame.
- `S3-07b` has a wet patch and a phone in it: no need for it once the tray goes.
- "Worst case 13" is low. The master alone will take 2 or 3 tries. Plan 14 to 15. If Scenes 4 and 5 run in parallel, they share one cap: S4's worst case is 24, and the plan itself calls about 25 the Plus limit.
- Bag refs: fetch the two files only. Both are listed in the Diwali `MEDIA.json`. Do not pull the reel.

**S13. Conflict item 12 is not "my call".** `no-footsteps.md` says do not add step sounds back without asking. It was about the intro, but it must go to him as a question. See the Director's additions section.

**S14. Transit holds.** Movement grammar says 1 to 1.5 s. N5-02 and N5-08 at 1.8 s risk the "he stops each shot" note. See the timing table.

## Length: neither, take 13.9 s

Reject trim step 1: "the front door opens" is locked, it saves 0.4 s and no image, and that door opening is a beat of false hope right after "nobody heard". Step 2 (drop N5-05) saves more, but N5-06 then becomes the first view of the bag, no whole bag is ever seen, and returning viewers lose the recognition. Keep it only as the fallback if #7 fails twice.

All 10 images (11 if B2's keys need their own image), no story beat lost:
| N5-01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | Total |
|---|---|---|---|---|---|---|---|---|
| 1.8 | 1.6 | 3.7 (1.0 pass + 2.7 door) | 1.0 | 1.1 | 1.3 | 1.9 | 1.5 | **13.9** |

Bluntly: Scene 5 is not where the length is. With Scene 4 at 51.3 s, Scene 5 ends at about 1:55. With the 42.8 s trim, about 1:47. That leaves 20 to 28 s for Scenes 6, 7, 8 and the narrator against 2:15, and Scene 6 alone has three spoken lines and a reaction. 2:15 is already gone unless Scene 4 is cut much harder. He should hear this now.

## Director's additions

- **Tray and empty glass: DROP.** The director's own Scene 4 logic kills it: a steel glass is opaque, so from the side empty and full are the same drawing. At this distance it is a few pixels at 1/8. Rough sightline check from the S3-07a layout: from straight opposite the door, the glass falls just outside the gap. It only comes in if the camera sits about 1 m east of the door axis. Treat as an estimate, but it is a fragile target and invites ChatGPT to add a giant tray. Keep the warm gap and a band of pink blanket. Item 14 closes.
- **Footsteps: KEEP in N5-03, ask him.** They do real work there, telling us he walks on while the camera stays. Keep them soft in N5-02 and N5-08 only if he agrees. D1 below can replace them.
- **Zip bursting: KEEP,** with S7 and S9. Good logic fix, costs no image. Add a strap or edge of the camcorder showing from the pocket in N5-05, so the reach has a reason.

## Answers to the brief's other checks

- **Viewer read, no words:** late night yes. Party, weak until S3 is done. Passes her door, yes after B1 and B2. Fall yes: the hard cut plus his body on the floor reads, and I do not think anyone will believe she fell. Bag yes. Camera yes. **His name: no.** See D3.
- **Logic:** bag sticking out is an acceptable coincidence, and "why would this be here" passes for a storage cupboard. She does not wake: fine, held silence covers it.
- **Door sting:** yes, it is the strongest beat in the scene. It mirrors N4-07's empty door from the other side. Do not add anything to it.
- **Half smile:** careless, not villain, if S5 and the no under-chin light hold. ChatGPT's default for "phone lit face" is under-lit blue, so check #3 for this first.
- **Hard frames in ChatGPT, worst first:** #1 master, #6 prone with foot in handle, #7, #9 hand and sticker face, #5 profile with phone.
- **Can images drop:** only #7, as the fallback. Nothing else is covered by another shot.
- **Into Scene 6:** the dip hands over camcorder in the RIGHT hand, torch in the LEFT, no smile, goggles on the collar. The sticker is on the outer face of the flip screen, so Scene 6 inherits a constraint like the Scene 7 hand note: he opens the panel with his LEFT hand, which means the phone torch must be put down first (the old plan's torch face up on the bed does this), and the name swings out of view as the screen opens. His door stays ajar on the dark hall. Her glow must not reach his room.
- **Continuity out:** lamp on for Scene 7 noted. Goggles after a chest-down fall: fine, he landed on his forearms. Leaf angle mismatch with N4-09: accept. Bag stays on the floor for Scene 7 and 8: state whether anyone sees it next morning.
- **Rule check correction:** section 12 says clean, but moving a cut-out figure and pasting a moving prop sit against `reel-art` "never cut out a character or visible prop and paste". The figure is justified because it is his own plate. Tell him. S10 removes the prop case.

## BETTER IDEAS (his decision)

**D1. Party through the phone.** A very low, tinny club track leaking from the phone speaker as he walks, plus a pink and blue flicker on his face as a light overlay: he is rewatching tonight's clips. No image, tells the party in the first second, makes passing a sick mother's door more careless. It recedes left through the door hold in place of footsteps, and the thud kills it dead. Risk: playing sound at 2 AM may feel too rude; keep it barely there. Needs a clean CC BY track. I would do this.

**D2. Neon paper club wristband** beside the watch on the RIGHT wrist, with or instead of the stamp. Far more readable at 1/8 and well known, and it returns in Scene 7 the same way. It changes the locked text.

**D3. The name.** "Sourabh" is never spoken in Scenes 1 to 4: Mummy says Beta, nobody says his name. A first-time viewer reads a name, not his name. N5-07 as his POV into N5-08's stare gets most of them there, and Scene 6 settles it, so this is not a blocker. Stronger: the sticker reads "Sourabh, 2 saal". It says old, says child, and sets up the tape. Locked text, one overlay change.
