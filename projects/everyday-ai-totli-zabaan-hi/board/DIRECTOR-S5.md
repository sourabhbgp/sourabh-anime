# Scene 5, he comes home: director's plan, revision 3 (2026-11-05, planning only, nothing drawn)

Text source: `concepts/scene5-locked.md`, including his decisions after QA. Revised against `reviews/director-qa/S5-opus.md`, `S5-codex.md` and round 2 `S5-r2-opus.md`, `S5-r2-codex.md`. Art agents: work from section 13.
**New rule from Sourabh:** no keyframes unless the story depends on the action; many places can just go faster.
**13.9 s, 8 shots, 10 new images.** The trim option is withdrawn: both reviewers kept the door hold and the torch discovery, and nothing here is trimmed for its own sake.
Times are seconds from the start of the scene, after the 0.8 s dip out of Scene 4's last wide. Film time is set once Scene 4 is final. `DIRECTOR-S4.md` is being rewritten, so this plan relies on `scene4-locked.md` only. Old S5-01 to S5-07 in `cuts.json` are superseded.

## 1. What the scene is about

Her light is still on at 2 AM and he walks past it smiling at his phone, then the house puts him on the floor in front of the thing that remembers him.
It turns on the fall: before it he looks at his phone, after it he looks at his own name.

## 2. What the viewer must catch, in order

1. It is very late and he is only now coming home, a club track leaking from his phone.
2. He has been out: dressed up, goggles at the collar, pleased with his phone.
3. He walks into her lamp light and past it without a look.
4. Her door, alone. He kept walking.
5. He is down, his foot in the handle of an old blue bag.
6. Torch: a dusty bag, a pocket pulled open, a camera lens showing.
7. The back of his hand: club stamp, watch, taking hold of something old.
8. An old camcorder with a tape in it and a child's name: "Sourabh, 2 saal".
9. The smile is gone. He takes it into his room.

## 3. Floor plan and setups

The hall keeps the order of `DIRECTOR-S2-S8.md` (front door, her door, cupboard, his door). Only the doorway, tiles, TV unit and cabinet are established by drawn frames (S1-03a, S3-07a, S3-08a). The rest is new design, set here. Distances in metres from the west wall.

```
                                    N
  x=0     x=2                x=5          x=7                 x=9.5
   +------------------------------------------------------------+
   | shoes  [ TV UNIT + CABINET ]                               |
   |        opposite her door                                   |
   |        C (north wall, looks S)                             |
 [FRONT                                   A (x=6.5, 0.9 m high, looks WSW)
  DOOR]    --> he walks WEST to EAST -->                        |
   |                                    D (floor, looks S)      |   hall 3.5 m wide
   |     (soft pool)    B2 (x=4.3)  bag + handle       B8 (x=9) |   his path 1 m off the south wall; B 0.8 m off it
   +------[ HER DOOR ]-------[ CUPBOARD ]----[ HIS DOOR ]-------+
          lit doorway        lower door       ajar, dark
                             does not shut
                                    S
```

Fixed positions. Only he, the phone and the bag move.
- **Her door (x=2):** Scene 4 keeps the door as drawn (S3-07b), so the leaf stands nearly fully open, about 80 degrees into the room, hinge on the east jamb (picture-right from inside, picture-LEFT from the hall). From the hall the doorway is lit, and the leaf's wood face with its lever shows foreshortened over the left quarter of the opening: the door viewers know. **"Half-open" in the locked text is superseded** (coordinator ruling: Scene 4 keeps the door as drawn, Scene 5 matches it: an open lit doorway with a warm pool). Tell Sourabh in one line when he sees #4. It throws a soft pool of warm light onto the hall tiles, with spill on the door frame and on the ceiling above.
- **Cupboard (x=5, 3 m past her door):** he walks that in about 2.7 s, which is the door hold. Old lower door that no longer shuts. A corner of the bag and its frayed handle lie out on the tiles, a clear shape against the floor.
- **Bag:** side pocket faces NORTH, into the hall, in every frame.
- **His door (x=7):** south wall, ajar, dark, cool window light in the room beyond, his Scene 1 backpack on the floor just inside.
- **Shoes:** rack beside the front door, far end. **No clock.** Dark house, clothes and a quiet latch say late. 2 AM stays production context.

Wall views to establish in words before drawing (the master will not serve as a crop): C sees her door, plain wall either side, TV behind camera. D sees the cupboard's lower half, tile floor, plain wall.

**Screen direction, once:** he travels toward picture-left in every shot (with A and B, also toward us). He falls that way, head picture-left. He faces picture-right only when he sits up to look back at the bag.

**Hands, fixed for Scenes 5 to 7:** phone LEFT. Watch and club stamp RIGHT.

| Setup | Camera | Used |
|---|---|---|
| A MASTER | x=6.5, mid-hall, hip height 0.9 m, about 5 degrees down, looks WSW. Pool 4 to 5.5 m away, about 100 px tall at 1920. Bag corner a dark shape at the near-left edge, 75 to 80% from the top | N5-01 |
| B AHEAD | South side, 0.8 m off the wall, chest height, looks straight down the hall (west), 3 m ahead of him. He is a full figure. Same framing both times | N5-02: camera x 4.3, he is at x 1.3. N5-08: camera x 9.0, he is at x 6.0 |
| C DOOR | North wall, chest height, looks straight south at her door, 3.5 m away | N5-03 |
| D FLOOR | North side, floor level, looks south at the cupboard | N5-04; N5-05 about 1 m closer |
| E TORCH | Same side, 40 cm above the bag, tilted down | N5-06 |
| F POV | His eyes, looking down at his palm | N5-07 |

Scene's one reasoned move: N5-03, the camera lets him go and settles on her door. Button angle: N5-07 POV, used nowhere else.

## 4. Light

Numbers are for checking frames. They do not go in prompts.
- Hall frames: p5 at least 30, median 75 to 100, luma at 1x. Never near black.
- Her doorway 170 to 190. Pool on the tiles 120 to 150, soft edge. It must still read at 1/8 in N5-01: gate on image 1.
- His face median at least 125.
- Torch pool on the bag 190 to 210.

Prompt wording stays simple: "Dark house at night, everything still visible, cool violet-blue walls. His face is softly and evenly lit." The phone glow and the torch pool are separate visible effects. Do not describe light direction on his face. Check #3 first for ChatGPT's default blue under-lit phone face; it fails.

## 5. The glow

Her lamp was on in Scene 4 and nobody came, so her doorway glows. The old "dark door" and "All lights off" are out. He walks past a lit room at 2 AM with a sick mother inside, and he does not look: that is the beat.
The hold shows the door frame, the leaf's edge, the warm room beyond and the pool on the tiles. Through the doorway only a plain warm wall, and a band of pink blanket at the picture-right edge of the opening if the view gives it (marginal sightline; the leaf and lever carry "her door" if it does not). **No tray, no glass, no Mummy** (dropped by Sourabh; from straight opposite they fall outside the opening anyway). Do not move the bed to change this.
From A and B the doorway is seen at a steep angle: a warm slit and frame edge, no room detail, no person.

## 6. Shot table

"df" = dissolve. One hard cut, on the fall.

| Id | t | Dur | What we see | Camera | Move, zoom | Pause | Join out | Sound | Frames |
|---|---|---|---|---|---|---|---|---|---|
| N5-01 | 0.00 to 1.80 | 1.8 | Dark hall, soft warm pool on the tiles, bag corner dark at the near-left edge. The far front door opens: streetlight, a small figure stepping in, a small glow at his chest. | A | Push 1.00 to 1.06, steady, still moving at the cut | None | 4 frame df on motion | Room bed from Scene 4, heard from the hall (no dog). Key, soft latch. Faint tinny club track starts with the open door | NEW #1; EDIT #2 (10 frame crossfade at 0.50) |
| N5-02 | 1.80 to 3.40 | 1.6 | Full figure mid-step toward us, about 60% across, **about to step into her light:** her door frame near his own scale at the left edge (about 8%), a step ahead of him; the pool about 38% across. Dim front door behind him. Eyes on the phone, small soft smile, goggles at the collar, warm edge on his right arm, watch glint. | B | Push 1.00 to 1.07, the picture drifting left into the cut, still moving at the cut | None | 4 frame df on motion | Very soft steps on an even gait. Track a little nearer | NEW #3 |
| N5-03 | 3.40 to 7.10 | 3.7 | Side on: he is already past the doorway, at the left of frame, head in profile, down at the phone, trailing foot still in the warm pool. The camera lets him go: he leaves frame left as the door comes to centre. Door alone. | C | Pan right, door 68% to 50% across (18% of frame width in 1.0 s, on purpose; if it feels fast go to 13% and accept more fade), eases out by 4.40; then push 1.00 to 1.05 toward the doorway until the cut | **2.77 s of empty door** (4.33 to 7.10) | **HARD CUT on the impact** | Steps and track carry on, receding left, very soft, same gait. Scene 4's room bed heard through the open door (no fan: Scene 4 names only room). No score by default (test one low line by ear only if the hold needs it). At 6.85 a tug of cloth, off left | NEW #4 plate; EDIT #5 him (10 frame crossfade 4.00 to 4.33) |
| N5-04 | 7.10 to 8.10 | 1.0 | Floor level. He lies on his chest, head at picture-left in his near arm, right sneaker snagged in the frayed bag handle. Bag dragged two thirds out, zip seam of the side pocket pulled apart. Phone stopped on the tiles near his left hand, face down. | D | Push 1.00 to 1.02 | None | 14 frame dip to about 40%, camera still moving | Dull, short body impact and a small phone clatter on frame 1. Track gone with it. Small cloth and zip tear inside the drag. His breath comes back | NEW #6 |
| N5-05 | 8.10 to 9.20 | 1.1 | He sits on the floor facing back at picture-right, phone torch in his LEFT hand. The beam swings to the bag: faded blue, dusty, the pocket's open mouth, a camera lens showing. | D, closer | Push 1.00 to 1.05 | None | 6 frame df along the beam | Torch click at the lowest point of the dip. A breath in through the teeth | NEW #7; beam reveal by a moving soft mask over a darkened copy of #7 |
| N5-06 | 9.20 to 10.50 | 1.3 | Close in the beam: his RIGHT hand from picture-left, back of the hand to us, violet stamp, steel watch. Fingers take hold of the lens end sticking out of the pocket. | E | Push 1.00 to 1.06 | None | 6 frame df | Cloth, then plastic. No zip | NEW #9 |
| N5-07 | 10.50 to 12.40 | 1.9 | What he sees: the camcorder on his palm, small, scratched, tape in its window, yellowed sticker: "Sourabh, 2 saal". Tile and bag edge behind. | F | Tiny push 1.00 to 1.03, 10.50 to 11.80, then settled 0.6 s | Name legible throughout, still for the last 0.6 s | 8 frame df | Plastic in the hand, then only the house | NEW #8; lettering overlay |
| N5-08 | 12.40 to 13.90 | 1.5 | Same framing as N5-02: full figure mid-step toward us, about 60% across, no smile, eyes on the camcorder in his RIGHT hand, torch low in his LEFT. **His own door is ajar at the left edge (about 3%), a step ahead,** dark, backpack just inside. The bag a clear shape on the floor about one metre behind him, about 36% across. Her warm pool small and far, about 46% across, left of him. | B | Push 1.00 to 1.05 | None | 0.6 s dip into Scene 6 inside the shot | Very soft steps, same gait. Room | NEW #10 |

Total 13.9 s. N5-02 against N5-08 is the comparison: walking into her light smiling; past it, not smiling, at his own door.

**N5-03, the choice.** No departure keys (Codex 1 rejected under his new rule). He is drawn in a full registered panel; the pan right takes his head out of frame moving picture-left, so he leaves rather than fades, and the crossfade 4.00 to 4.33 only clears his trailing side. The crossing falls in the cut on motion from N5-02. Nothing slides, nothing is cut out. **If the ghost still shows:** simply start the shot with him already leaving the frame edge (redraw #5 with less of him in frame), no new key.

**The fall.** Not drawn. Door holds, cloth tugs off screen, hard cut on the impact. The sneaker in the handle says what caught him; the master planted the corner. Fallback if a test viewer does not read the trip: floor insert before N5-04 (+2 images, +0.9 s). No suspense pause after it: he just gets his breath back. The cut to him sitting is a soft dip with the time he needs to reach the phone inside it.

## 7. Final crops and camera endpoints

All frames drawn 1024x1536. Delivery is 9:16: crop x, y, w, h in image pixels. Keep story objects inside the END crop, and everything important out of the bottom 20% of the frame.

| Image | Start crop | End crop | Must stay inside |
|---|---|---|---|
| #1, #2 | 80, 0, 864, 1536 | 105, 30, 815, 1449 | Pool, front door, bag corner (left edge at 12 to 22% of frame width in the end crop) |
| #3 | 90, 0, 864, 1536 | 140, 40, 807, 1435 | Whole figure, pool, goggles. Her jamb right of image x 145. A point at image x 500 goes 47.5% to 44.6% across: the picture drifts left into the cut |
| #4, #5 | 0, 0, 864, 1536 | 160, 0, 864, 1536 at 4.40, then 181, 29, 823, 1463 at 7.10 | Door frame about 43% of frame height, doorway centre at image x about 592: 68% across at the start, 50% at the end. In #5 he is about 50% tall (near = bigger: 2.5 m from camera, the door 3.5 m), image x 30 to 360, head near x 190, trailing foot in the pool. ChatGPT will centre the door: **measure #4 and reset these crops before drawing #5** |
| #6 | 80, 0, 864, 1536 | 89, 15, 847, 1506 | Body about 60% of frame width, 50 to 65% from the top; handle contact and phone above 80% |
| #7 | 80, 0, 864, 1536 | 100, 40, 823, 1463 | Him, bag, pocket mouth, lens |
| #9 | 80, 0, 864, 1536 | 105, 45, 815, 1449 | Stamp, watch, lens end |
| #8 | 80, 0, 864, 1536 | 92, 22, 839, 1491 | Sticker centre 40 to 45% from the top, clear of the right-side Reels rail |
| #10 | 90, 0, 864, 1536 | 115, 40, 823, 1463 | His jamb right of image x 120, so it sits at the left edge of the end crop (about 3% across), whole figure about 60%, bag about 36%, her pool about 46% |

**Half frame (N5-02, N5-08), rule kept.** Full figure, not a medium: head to toe about 47% of frame height at the start, 50% at the end of the push. **Head 6.7 to 7.1% of frame height, measured crown to chin without the hair volume** (about 1/7, the reel-art proportion, and it agrees with the sheet: crown to chin 13 to 14% of his height; with hair the head is about 16%, which is Opus's 7.5 to 8%). Hair at about 27% from the top, feet at about 77%, floor in the bottom quarter. His head is not enlarged.
**Smile gate (image #3), real phone size only.** At delivery the head is about 130 to 150 px and the mouth shape survives; at 1/8 no mouth exists, smile or not, so 1/8 is for posture and silhouette only and must never trigger the enlarge question.
1. #3 on a real phone or at 1080 wide, shown cold to someone who has not read the plan: "pleased with his phone"? The track and posture cannot stand in for the smile here.
2. Is the face still a good drawing? The sheet's lids are heavy: smudged corners read bored, not pleased.
3. Sunglasses against the skin at believable size.
4. When #10 exists: #3 and #10 in sequence must read differently.
If 1 or 4 fails, **stop and ask Sourabh** whether to enlarge him (his rule). Do not enlarge or redraw on our own.

## 8. Props and look

- **Party look (first seen on film here):** sheet `COLOUR-beta-sheet-v2.png` cells 3 and 4: navy full-sleeve shirt, sleeves rolled, top button open, blue-black denim jeans, white sneakers. No earbuds, no backpack. Hair in words: "pushed up and back off the forehead, glossy, set" (the sheet's hair is the Scene 1 curl). Thin warm edge from her door on his right shoulder and arm in N5-02.
- **Goggles = sunglasses,** thin bright metal frame, hooked by one arm in the open V of the collar so they sit against skin, one lens with a small bright glint. Never on his eyes. At least 7% of frame width in N5-02 (his full-figure size); seen again, larger, in N5-05. Still on the collar in N5-05 and N5-08.
- **Watch:** steel bracelet, RIGHT wrist.
- **Club stamp:** back of the RIGHT hand, stamped tonight: fresh saturated violet ink, a simple star inside a ring, no letters, no real club mark, at least 10% of frame width in N5-06.
- **Bag:** reel six and seven's dusty faded BLUE ZIP BAG, frayed handles, scuffed patch, plus one side zip pocket. Fetch two refs only, do not pull the reel: `everyday-ai-diwali-safai-hi/media/art/v5/v3/bag-prop.png`, `.../video/assets/img/v5/hook-a4.png` (both in that reel's `MEDIA.json`).
- **Pocket and zip, one state chain.** Same north-facing side pocket in every frame. N5-01: bag mostly inside, handle and corner out, pocket closed and not visible. N5-04: dragged two thirds out by the handle on his sneaker; the old zip has pulled apart along the seam, a visible gap of separated teeth, the camcorder's lens end dark inside the gap. N5-05: torch shows the open mouth and the lens end sticking out. N5-06: he takes hold of that same lens end. He never rummages. No "burst": an old weak zip that gave way as the bag dragged.
- **Camcorder (design set by N5-07, image #8; every other frame uses its crop as reference, Scene 6 too).** Small palm-size tape camcorder of about 2008, dark grey, scuffed and scratched, no brand, no logo. Seen from its left side:
  - **Lens:** round, at the end pointing picture-left.
  - **Flip screen:** large flat closed panel on this side. **Hinge at the lens end, opening edge at the rear** (picture-right). Sticker on the panel's OUTSIDE. Scene 6 opens it by the rear edge; the display is on the inner face, and the name swings away as it opens.
  - **Cassette window:** small clear window in the body under the panel, a cassette with two hubs visible.
  - **Strap side:** hand strap on the far (right) side, against his palm in N5-07.
  - In the pocket the lens end comes out first; the panel and sticker stay hidden until N5-07.
- **Sticker:** yellowed cream paper, worn corners, blank in the plate, drawn almost front on, no scratch across it. Overlay in the SAME transform wrapper as the plate. Two lines, "Sourabh," then "2 saal". Hand-lettered shapes, never a font: irregular ballpoint, clear separate letters, not cursive, slight tilt, uneven pressure, faded blue ink, contrast about 5:1. Cap height at least 60 px on line 1 and 48 px on line 2 at 1080x1920; sticker at least 40% of frame width.
- **Phone:** no sprite, no overlay. Drawn stopped on the tiles in N5-04 about 30 cm from his near left hand, face down, only a thin line of light at its edge. In N5-05 it exists only in his LEFT hand: check no second phone on the floor.
- **Club track:** faint phone-speaker sound, very low, new to this reel, instrumental, free CC BY (credit in the caption) or Lyria. Thin, band-limited. Starts with the door, recedes left under the hold, gone at the impact.

## 9. Image plan: 10 images, in drawing order

All single full images (Sourabh's rule; Codex 4 and 5 batching rejected, it overrides the packing lines in `reel-art`). No grids, no keys, no mouths, no blinks. Order is Opus's: all character-free images and the prop first, then the one gate that can reopen things. #8 stays third, so N5-07 is the camcorder's design source: it needs only #1's tile. Budget 14 to 15 with retries. Scene 4 plans 27 to 30 on the same Plus cap near 25, so about 43 together is 2 to 3 days: do not plan both for one day.

| Order | # | Image | Kind | Plays |
|---|---|---|---|---|
| 1 | #1 | N5-01a master, front door shut (Sourabh approves) | NEW | 0.7 s |
| 2 | #2 | N5-01b door open, small figure | EDIT of #1 | 1.1 s |
| 3 | #8 | N5-07 camcorder on his palm, blank sticker: sets the prop | NEW | 1.9 s |
| 4 | #4 | N5-03a her door, empty plate: measure crops, Sourabh sees the door | NEW | 2.8 s |
| 5 | #3 | N5-02 full figure, smile: sets the look | NEW | 1.6 s |
| | | **STOP. Nothing that attaches #3 (#5, #6, #7, #9, #10) is drawn until #3 passes the section 7 gate or Sourabh has ruled.** | | |
| 6 | #5 | N5-03b same door, him leaving | EDIT of #4 | 0.9 s |
| 7 | #6 | N5-04 on the floor, bag out, phone on tiles | NEW | 1.0 s |
| 8 | #7 | N5-05 sits, torch, bag lit | NEW | 1.1 s |
| 9 | #9 | N5-06 hand, stamp, watch, lens end. Gate together: fresh ring-and-star stamp, watch, unobstructed grasp | NEW | 1.3 s |
| 10 | #10 | N5-08 full figure, no smile, his door | NEW | 1.5 s |

Reused: none; the hall has never been drawn. Not attached: S3-08a (he said the son looked off in Scene 3), S3-07b (wet patch, phone), sheet cell 4 (leather strap watch).

## 10. State list for Scenes 6 and 7

Handoff at the end of N5-08:
- Phone and torch in his LEFT hand. Camcorder in his RIGHT. Watch and violet stamp on the RIGHT. Sunglasses still on the collar. No smile.
- He enters his room, the door past the cupboard, and it stays ajar on the dark hall. Her glow does not reach his room.
- **Scene 6:** before working the camcorder he visibly puts the phone down (torch face up on the bed works as the room's light). He opens the flip panel by its rear edge with his LEFT hand; display inside, sticker swings out of view. Same prop as #8.
- The bag stays where it fell, two thirds out of the cupboard, pocket open, through the night. Not shown in Scenes 7 and 8 unless someone chooses to.
- **Scene 7:** she is asleep, the lamp is still on, her door as drawn. His charger is in the socket until he restores the bell's plug. His stamped RIGHT hand holds her good LEFT hand.
- Old S7 "streetlight only" is out of date.

## 11. Conflicts and what stays open

1. **Door:** ruled. "Half-open" in the locked text is superseded; Codex 3 rejected. An open lit doorway suits the beat: there is less excuse for not looking.
2. **The smile may not read at the full-figure size.** Section 7. That is his decision after image #3, by his own rule.
3. **N5-03** may still show a ghost trail. The fix is in section 6: start with him leaving the edge, no key.
4. **Watch and stamp are only clear in N5-06;** at full figure N5-02 carries a glint at most. Goggles are small in N5-02 and clearer in N5-05. The party is told first by the track.
5. **Why the bag sticks out tonight** is the film's one coincidence: old door that does not shut, dark hall, eyes on phone. Accepted.
6. **She does not stir.** Impact kept small and dull, several metres from her door, no listening pause, no wake-up insert. Scene 4 ends with her awake, Scene 7 finds her asleep; the gap allows it.
7. **Nani and "his name".** Nothing before Scene 6 names Nani, and nobody has said "Sourabh" in Scenes 1 to 4. "2 saal" plus the POV and his stare carry it as far as they can; Scene 6 pays the rest.
8. **Length, for him to hear:** both reviewers show Scene 4 at its old length leaves about 20 s of a 2:15 film for Scenes 6 to 8 and the narrator. Scene 4's new text is about 48 s. Scene 5 is not where the time is.
9. **Club track source** is not chosen. It blocks his audio approval, not the images.
10. **Sound fixes from round 2:** the far dog is cut (Scene 4 has none); "fan air" is replaced by Scene 4's room bed heard from the hall.

## 12. Storyboard check (reel-direction, run on this plan)

1. Point, floor plan, setups: yes.
2. New character by hard cut: none. Mummy is not shown; the bag is planted in N5-01.
3. Sides: he travels toward picture-left throughout, and in space he runs forward: front door, her door (N5-02, ahead of him), past it (N5-03, the pan moves him picture-left, never right), cupboard (N5-04), his door (N5-08). His one turn back (N5-05) is motivated by the bag. Eyelines: phone, phone, bag, lens, camcorder, camcorder.
4. Foreground: bag corner in N5-01 only, dark, at a side edge. His door jamb at the edge in N5-08 is a story object. No strips. N5-02 and N5-08 repeat a framing on purpose.
5. Cuts: on motion (N5-01, N5-02), the impact (N5-03), a dip for time (N5-04), along the beam (N5-05), hand to what it holds (N5-06), name to his face (N5-07). N5-01 and N5-02 do not ease out because the movement grammar wants the camera moving at both ends of a cut; N5-03's push is interrupted by the impact.
6. Button: N5-07 POV, unused elsewhere.
7. Continuity: section 8 chain for bag, pocket, phone, camcorder; hands fixed; sleeves rolled, so N5-06 shows bare wrist with a cuff at the edge. Her pool visible in A, B, C and small in N5-08. Bag in N5-08 as in N5-05: two thirds out, pocket open.

Rule check: main frames single; no walk cycle, no slide, no cut-out, no sprite; no video models; no part warps; hard cut only on the fall; no stickers or labels (the name is on an object in the story); no tears; never near black; half frame kept; son careless, not a villain; no real address, club or brand; steps and track as he decided; no em-dashes.

## 13. ART BRIEF ORDER

For an art agent working from this file alone. Load `reel-art` and `reel-expression` first. One ChatGPT chat for the scene, each image one single full image at 1024x1536, URLs in `CHANGES.md`, close your tabs. Sourabh approves frames himself, and each frame is described to him before it is drawn. Reference crops are in `board/refs/s5/` (local only, gitignored). `#n` = the approved output, saved as `board/ekonte/N5-*.png`. Never upload a file that holds a mistake.

**Paste in every prompt:** STYLE = "Same cartoon style as the attached references: ink outline, flat cel colour. One single vertical image, not a grid. No text, no letters, no logos, no watermark."
**Paste in every hall prompt:** NIGHT = "Dark house at night, everything still visible, never near black, cool violet-blue walls."
**Character guards** (AGE, HAIR, LOOK, DRY, LIGHT, SMILE-GUARD, NO-SMILE) are written out at the end of this section.

**Reference files, and why each is mistake-free**
| File | What it is | Why safe |
|---|---|---|
| `refs/s5/door-from-room.png` | S3-07a crop, door, frame, tiles, TV unit | No people, tray, wet patch or phone. It is warm evening colour seen from inside: use it for shapes and materials only |
| `refs/s5/bag-prop.png` | Reel six bag on its own | No Nani, no hands. It has no side pocket: add one in words |
| `refs/s5/beta-party-front.png` | Sheet cell 3 | Party shirt, no watch, no earbuds. Sheet cell 4 is not used: leather strap. Its messy hair and black trousers are corrected by HAIR and LOOK |
| `refs/s5/beta-head.png` | Head crop of cell 3 | The face without earbuds. Every Scene 1 head has earbuds, so this replaces the Scene 1 crop planned earlier. Heavy lids: the prompt opens them |
| `refs/s5/beta-right-hand.png` | His RIGHT arm, cell 3 | Rolled cuff, skin, hand drawing, no strap watch. There is no steel watch reference until #8: use words |

**1. #1 N5-01a master.** Upload: `door-from-room.png`, `bag-prop.png`.
"Interior of an Indian home hall, empty, no people. Camera at hip height in the middle of the hall, tilted very slightly down, looking along the hall toward the far end wall, turned a little toward the left wall. Far wall, right of centre: a plain wooden front door, shut, a small ventilator grille above it letting in a little cool street light, a small shoe rack beside it, far away. Right wall, far: the low wooden cabinet and dark TV of the attached picture. Cream tiles as attached. Left wall, in the middle distance: a door opening seen at a steep angle, only a thin bright warm slit and the edge of its wooden frame, no room detail, no person. Warm lamp light from it makes a soft pool of warm light on the tiles, clearly visible even at small size, with a little warm spill on the door frame and on the ceiling above. Nearest on the left wall, a wooden storage cupboard whose lower door does not quite shut. Out of it, on the floor, sticks one corner of the attached old blue zip bag with one frayed handle lying on the tiles: a dark clear shape 12 to 22% across the picture and 75 to 80% from the top. Half the picture is hall, nothing crowded." + NIGHT + STYLE
Check: pool reads at 1/8; luma numbers in section 4. Sourabh approves.

**2. #2 N5-01b.** Upload: #1, `beta-party-front.png`.
"Edit this exact picture. Change only the far front door: it now stands open inward, cool street light falls in on the tiles, and in the opening a small figure in the attached navy shirt is stepping in, mid-step, a small glow from the phone at his chest. Everything else stays exactly the same." + STYLE

**3. #8 N5-07 camcorder (design source).** Upload: `beta-right-hand.png`, `bag-prop.png`, a character-free tile crop of #1.
"Seen through his own eyes, looking down. His RIGHT hand comes up from the bottom-right corner, palm up, an old camcorder lying across the palm. Fingers curled under its far edge, thumb on the picture-right end, not touching the sticker. Hand drawn natural, not twisted, skin and line as attached. On the wrist, seen naturally from the palm side, the underside of a steel bracelet watch. The camcorder: small palm-size tape camcorder of about 2008, dark grey, scuffed and scratched, no brand, no logo, about 60% of the picture width, seen from its left side, nearly front on. Round lens at the end pointing picture-left. A large flat closed flip screen panel on this side, hinged at the lens end, opening edge at the rear end at picture-right. On the outside of the panel a BLANK yellowed cream paper sticker with worn corners, at least 40% of picture width, centre 40 to 45% from the top, no writing, no scratch across it. Under the panel a small clear window showing a cassette with two hubs. Behind: dark cream tiles and the edge of the attached blue bag, in the white light of a phone torch from picture-left, no glare on the sticker." + STYLE
Check every hand at full size. Save a clean camcorder crop as `refs/s5/camcorder.png` and a lens-end crop as `refs/s5/camcorder-lens.png`.

**4. #4 N5-03a plate.** Upload: `door-from-room.png`, #1.
"Same hall as the attached night picture, now seen straight on from across the hall: a plain wall facing us, no people. A door opening well RIGHT of centre: its centre at 58% across the picture, door frame 43% of the picture height, its base about 70% from the top. Same wood and frame as the attached door. The door stands open into a lit room: its wood face with its lever handle shows foreshortened over the left quarter of the opening. Through the opening a plain warm lamp-lit wall, and only if the view allows, a low band of dusty pink blanket at the right edge of the opening. No tray, no glass, no bed head, no person. A soft pool of warm light spreads out of the door over the cream tiles toward us and to the left, reaching about a quarter of the way across the picture, with a little warm spill on the frame. The wall left of the door is plain and empty. Floor fills the bottom 30%." + NIGHT + STYLE
Measure the doorway centre, reset the section 7 crops. One line to Sourabh on half-open.

**5. #3 N5-02.** Upload: `beta-party-front.png`, `beta-head.png`, #1, door-frame crop of #4 (no room view needed).
"Same hall at night. Camera at chest height close to the left wall, looking straight down the hall. The far front door dim behind him. On the left, a door frame like the attached one, near his own scale, its nearest edge 16 to 20% across the picture, warm light from it, a soft pool of warm light on the tiles about 40% across. He is at about 59% across, full figure head to toe, 47% of the picture height, hair top about 27% from the top, feet about 75 to 77% from the top, floor in the bottom quarter. Head about one seventh of his height, same proportions as the attached sheet." + N5-02 wording from `reviews/expressions-s5.md` (repeated below) + NIGHT + STYLE
"Mid-step toward us, an easy walk. Phone in his LEFT hand at collarbone height, held out a little to his left, so his eyes look down and to the side at it, iris clearly visible, eyes open. Head tipped a little toward the phone. Eyebrows relaxed and level. A light crinkle under the eyes. Lips closed, both corners clearly lifted a small even amount. Shoulders loose, RIGHT arm swinging forward at his side, a thin warm edge of light on that arm, a small bright glint on the steel watch." + SMILE-GUARD, LIGHT, HAIR, LOOK, AGE, DRY
**STOP. Section 7 gate.**

**6. #5 N5-03b.** Upload: #4, #3.
"Edit this exact picture of the door: same door, same wall, same light, same size, change nothing. Add him from the second picture, on the left, between image x 3% and 35%, head at about 19% across, standing 50% of the picture height, nearer the camera than the door, feet about 80% from the top." + N5-03b wording from `reviews/expressions-s5.md` + HAIR, LOOK, AGE, DRY

**7. #6 N5-04.** Upload: #1 cupboard crop (no pool needed), #3, `bag-prop.png`, `camcorder-lens.png`.
"Floor-level camera in the same dark hall, looking at the wall with the wooden storage cupboard, its lower door open a little. Bottom 20% plain floor." + N5-04 wording from `reviews/expressions-s5.md` + "Body about 60% of the picture width, 50 to 65% from the top. The attached blue bag is dragged two thirds out of the cupboard. On the side of the bag facing us, a side zip pocket: the old zip has pulled apart along the seam, a visible gap of separated teeth, the camera's dark lens end inside the gap. His phone lies stopped on the tiles about 30 cm from his near left hand, face down, only a thin line of light at its edge. One phone only." + NIGHT + STYLE

**8. #7 N5-05.** Upload: #6 crop of bag and cupboard only (his body outside the crop), #3, `camcorder-lens.png`.
"Same place, camera about one metre closer, floor level. Head about 9% of the picture height." + N5-05 wording from `reviews/expressions-s5.md` + "The phone torch makes a clear soft cone onto the bag. The bag is faded blue, dusty, two thirds out, the same side pocket facing us, its mouth open, the round lens end of the attached camcorder sticking out. No phone on the floor. Sunglasses still on his collar." + NIGHT + STYLE

**9. #9 N5-06.** Upload: #7 crop of the pocket, `camcorder-lens.png`, `beta-right-hand.png`.
"Close view from about 40 cm above the bag, tilted down, in white torch light. The same open side pocket, the camcorder's lens end sticking out." + N5-06 hand wording from `reviews/expressions-s5.md` + "Stamp at least 10% of the picture width, watch and grasp unobstructed." + STYLE
Zoom the hand at full size.

**10. #10 N5-08.** Upload: #3 with the head painted out, `beta-head.png`, #7 crop of the bag, `camcorder.png`.
"Same framing and size as the attached body, same hall further along, camera at chest height close to the left wall, looking straight down the hall. On the left, its nearest edge 12 to 18% across the picture, a door standing ajar, dark, cool window light in the room beyond, a dark backpack on the floor just inside. The attached bag, two thirds out of the cupboard, pocket open, a clear shape on the floor about 39% across, one metre behind him; he stands about 59% across. Far away, about 47% across, her small soft pool of warm light." + N5-08 wording from `reviews/expressions-s5.md` + NIGHT + STYLE
If the smile comes back once, use a fresh chat with the painted-out body only.

**Guards, in full.**
AGE = "About 19 to 20, round soft cheeks, defined jaw, smooth face with no lines, same character and drawing as the attached Beta sheet, ink outline, flat cel colour."
HAIR = "Hair pushed up and back off the forehead, glossy, set."
LOOK = "Navy shirt with sleeves rolled, top button open, blue-black denim jeans, white sneakers. Steel bracelet watch on the RIGHT wrist, not the strap on the sheet. Dark sunglasses with a thin bright metal frame hooked by one arm in the open collar, against the skin, believable size, never on his eyes."
DRY = "Eyes dry, no tears, no wet streaks or shine on the cheeks."
LIGHT = "His face is softly and evenly lit."
SMILE-GUARD = "Both mouth corners lift the same small amount. No one-sided smile, no smirk, no teeth, no raised eyebrow, chin not lifted, eyes open."
NO-SMILE = "No smile at all, mouth corners level."
