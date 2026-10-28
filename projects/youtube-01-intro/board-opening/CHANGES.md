# Opening board changes ("Public demand", script `../script-opening/MERGED-v2.md`)

## Round 1 (2026-10-26)
- 20 cuts (O01 to O20, 52.2 s) from MERGED-v2. Door, side table and comments as in the script.
- First pass was drawn in the hook A ChatGPT room. Sourabh: the room must be the SAME room as the posted part 1 video.
  That pass is kept locally in `frames/old-room/` only for comparison.
- So the anchors are now ChatGPT pencil redraws of the real S5 panels (`refs/room-real-grid.png`, cut into
  `room-empty`, `room-old-shout`, `room-old-space`, `room-reverse`). The old Sourabh now has his real part 1 look (curly
  hair, navy tee, grey striped track pants, headphones half on, keyboard and mouse, not a game controller). The table he
  lifts is the real bedside table by the bed; Mummy's shadow comes through the door in the back wall.
- Every cut redrawn locally (klein 4B + lead LoRA) as an edit of those anchors. The sheet fills in live
  (`sheet.py --watch`); verdicts in `checks.json`.

## Round 2 (2026-10-26/27)
- Real-room pass checked frame by frame; failures (tender pat, plank instead of the bedside table, Mummy drawn in full,
  roles swapped, third hand, tears twice on O11) redrawn on ChatGPT key moments (`refs/keys-grid.png`), still local frames.
- Sourabh: no sticker info until he says so. PAUSED bar, view/follower counters and the slap counter removed.
- Sourabh: the pause is the key action. New beats from ChatGPT staging (`refs/pause-grid.png`): O01b he appears in the
  doorway, O02 finger up to camera, O02b fingertip taps the lens (ripples; the film freeze lands here: dark yellow tint,
  see-through pause icon, stopped player bar), O02c the frozen room (pen, water, cable in mid-air) as he strolls in.
  The pause holds through O03 and O04 and lifts in O08. 23 cuts, 55.2 s, all passing.

## Round 3 (2026-10-27): every frame ChatGPT
- Sourabh: ChatGPT only, the board included; the local model is parked (its quality and faces do not match).
- 24 cuts, 56.0 s, all ChatGPT: the pause grid (O01b to O02c), the key-moment grid (O09, O12, O13, O14) and four new
  grids `chatgpt/grid-A..D.png` (O01, O03 to O08, O10, O11, O15 to O20). All passed first time; O11 finally dry-eyed.
- New cut O20b: his hand closes over the lens, straight into the comment section.
- The sheet labels every frame with its model (`sources.json`); the earlier local frames sit beside them as small
  "Local" versions for comparison.

## Round 4 (2026-10-27): the comment-pile beat
- Sourabh: nobody hates him, they hate the character; "Gaali bhi di... aur follow bhi kar liya?" is out. His beat:
  buried in the comments, he sees the numbers climb, mischievous smile: "Ab toh... viral ho jaunga."
- Sourabh: the old Sourabh must stay in frame while paused (he had vanished from O05 to O07). New ChatGPT grid
  `chatgpt/grid-E.png` keeps him frozen mid-shout behind every shot.
- Stats as motion design in the pause's glass style (not stickers): the paused player shows 4.7M views; in O06 a panel
  builds followers 46K and every reel's views, Nani's Agli Diwali last at 23.8M, 30.1M total in a month. Live from the
  API on 2026-10-27; pull again on the day of the render.

## Round 5 (2026-10-27): from "viral ho jaunga" to the pick
- Sourabh: after the line he picks the most-liked comment from the flood, then the next scene starts. Chosen
  transition (Claude's recommendation): O07b he swipes like sorting a phone list, the falling cards snap into a stack
  sorted by likes; O07c the top card flips out and slaps onto his face (the ego puncture); O07d he peels it off and
  reads it ("Main to pehle Saurabh ko 2 rapte maarti", 5.4K likes), smile gone; O07e he turns to the frozen old one,
  sly. The pause lifts on O08. ChatGPT grid `chatgpt/grid-F.png`. 28 cuts, 60.4 s.
- The yellow stats panel is a board placeholder; the final motion design gets its own style frames.
- Sourabh: no "most liked" claim (the real #1 is a different comment, 12.5K). The swipe tidies the flood; one random stray card sticks to his face.

## 2026-10-27: scene tabs and S1/S2 ids
Sourabh: one tab per scene on the sheet, ids named S1, S2, S3. O01 to O20b became S1-01 to S1-20b (frames, checks,
sources and ChatGPT crops renamed with them). Scene 1 ends at S1-15 ("Ji Mummy."); S1-16 to S1-20b sit last in an
"Old ending (to cut)" tab. Scene 2 (script MERGED-v4) added as S2-01 to S2-15 with no frames yet.

## 2026-10-27: the part 1 hook, the mystery tap, the hero reveal
Sourabh: copy the part 1 hook as it was (her excited call, her pose turning under his shout); the pause comes from a
screen tap; the new Sourabh enters like a hero, many camera angles. S1-00 and S1-01a are part 1's own frames (his shout
off screen, as in part 1). S1-01c to S1-01f: the spoon slips in 4 drawn moments (one arm). S1-02: the mystery tap and
freeze. S1-02b to S1-02h: frozen spoon, foot, backlit doorway, walk past the frozen Mummy, from behind, golden eye,
face. Frames are ChatGPT references; the local model draws the film frames after the board is approved.
Replaced: S1-01 (his room shout on screen), S1-01b, the old S1-02 to S1-02d (frames in frames/rejected/).
Open: S1-03 onward is set in his room with the old Sourabh frozen; after the reveal he must walk from the kitchen to it.

## 2026-10-27: director review applied (reviews/director-hero-board.md, 6/10)
Frozen world desaturated, the hero alone in full colour with a cool rim light; hallway glow is the pause light, not a
sunset. Spoon frozen in one place (just past the rim). S1-02d mirrored (fridge right). S1-02e: hip-height walk, face
hidden until S1-02h. S1-02f: over his shoulder onto her frozen hurt face. S1-02g: her reflection in his gold (right)
eye. New bridge cuts S1-02i (hallway, he glances back) and S1-02j (room, old self frozen big in front). S1-03 redrawn
in the frozen room with the locked outfit (shorts). Frames: three new ChatGPT reference grids (final/art/refs/).

## 2026-10-27: pause look locked
Sourabh compared 5 looks (final/art/pause-looks/): grey world with the hero in colour wins ("hero was focus more ...
all focus comes to him"). Every frozen cut (S1-02 to S1-03 and on, while paused): the frozen world desaturated, the
hero alone in full colour with a cool rim light. Rejected: yellow paused-video tint, cool blue, VHS glitch, particles.

## 2026-10-28: the freeze happens by itself (after watching opening-v1)
Sourabh: the spoon falls and, a few feet above the floor, everything pauses by itself; the "Pause." word does not sound
good; cuts were not smooth; footsteps while he stood still; the walk-and-reveal must flow; "Haan main hi hoon" is said
TO THE AUDIENCE, shy and guilty. New flow: part 1's own grip, slip and floor shot, frozen with the spoon at knee
height beside her feet (S1-01g); his flip-flop steps into that same frozen frame (S1-02k); from behind him at hip height
onto frozen Mummy (S1-02l); over his shoulder onto her face (S1-02f); face reveal (S1-02h); hallway walk with real
strides (S1-02i); room (S1-02j); S1-03 eyes down, guilty, then S1-03b eyes up into the camera, shy smile. Dropped to the
"Cut 2026-10-28" tab: the drawn spoon slip S1-01c to S1-01f, the tap S1-02, the spoon macro S1-02b, the foot S1-02c, the
doorway S1-02d, the walk past S1-02e, the gold eye S1-02g. Hero voice: Chinku for now. New panels: chatgpt/grid-G.png.
Update (same day): Sourabh: no face reveal in the kitchen (S1-02h cut); the gold-eye close-up S1-02g stays. The face is first seen in S1-03 when he turns to the audience. S1-02i: walks away, no glance back. S1-02j: his head hidden behind OLDBOY's head. New panels: chatgpt/grid-H.png.
Update 2: Sourabh: no face in the hallway either (S1-02i walks away, S1-02ib follows behind). The face reveal is S1-02j: tight on his face in the doorway, a slow zoom out to the wide with the frozen old self (S1-02jb). S1-03 and S1-03b: he talks to the audience.
Update 3: Sourabh: keep the foot (S1-02c), the doorway past the spoon (S1-02d) and the walk past Mummy (S1-02e): back in, after the freeze. S1-02k (a second foot shot) moved to the Cut tab. Film note: in S1-02d and S1-02e the frozen spoon must sit at knee height by her feet, as frozen in S1-01g.
Update 4: Sourabh: S1-02l before S1-02e (he looks at her from behind first, then walks past her).
Update 5: Sourabh: Mummy's pose and the spoon must match across the frozen cuts, and she looks extremely sad (it shows in the eye reflection too). Locked pose written into S1-02d, S1-02l, S1-02e, S1-02f, S1-02g; redrawn together in chatgpt/grid-I.png (3x2, panel 6 = her face reference).
Update 6: Sourabh on S1-03b: shy fidgeting 'looks weak', the arms-crossed smirk 'looks cocky'; target 'normal and little shy'. Redrawn (chatgpt/grid-K.png) with straight hair locked: S1-03 hand at the back of the head glancing down, S1-03b same pose eyes to camera; options beside S1-03b: hands in pockets, small wave.
Update 7: Sourabh picked the small wave for S1-03b.

## LOCKED 2026-10-28 (Sourabh): opening S1-00 to S1-03b
S1-00, S1-01a, S1-01g, S1-02c, S1-02d, S1-02l, S1-02e, S1-02f, S1-02g, S1-02i, S1-02ib, S1-02j, S1-02jb, S1-03, S1-03b. Next: film frames (ChatGPT colour references, local klein-v3 frames, grey-world grade) and render v2.

## Update 2026-10-28 after v3 (Sourabh)
- Walk parked again ("walk is very complex"): S1-02i is a standing beat from behind, no footsteps, slow push in.
- Face reveal redesigned: the close-up with zoom out (S1-02j, S1-02jb) rejected and moved to the Cut tab. Four options
  drawn in ../board-reveal/ (look back, monitor reflection, tilt up, side by side; research in
  docs/research/walk-and-face-reveal.md). Sourabh picked the look back: S1-02m (behind him in the room, the frozen old
  self shouting beyond) and S1-02n (he turns his head back over his shoulder to us, shy, 5 to 6 drawn in-betweens, hold).
- Fluidity: wherever the hero moves, drawn in-betweens on twos (region-limited local redraws), not pose swaps.

## End of session 2026-10-28
- After v5 (Sourabh): he must not read as stopping each shot (mid-step poses in S1-02d and S1-02i, camera travels
  with him, cut on motion, steady footsteps); the turn rotates the whole upper body (3 keys, ChatGPT panels).
- Opening v7 accepted as an okay version (about 50 percent). Fluid motion is the next session's research, same branch.
