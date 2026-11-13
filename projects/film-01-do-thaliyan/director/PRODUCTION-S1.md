# Do Thaliyan, Scene 1: production plan (final colour, real motion)

Source: the approved animatic `render/s1-ek-animatic-v2-sound.mp4` (42 cuts, 134.5 s, `board/konte.json`), the taste
review (`board/reviews/taste-v1.md`: section 1 and section 2 items 1 to 6 applied; "show the man first" rejected),
`board/STAGE-SHEET.md`, `board/LEDGER-S1.md`. 1920x1080, 24 fps.

**Result: 41 shots, 132.2 s.** S1-07 removed (a held repeat of the S1-04 angle), S1-23 and S1-24 merged into one
continuous shot, S1-18 split in two by a hard cut, S1-42 is one cut and one pull. No beat added or lost.

**The look (decided 2026-11-13) and the references every image job attaches:**

| What is drawn | Style | Attach |
|---|---|---|
| Any character or part of one (Amma, her hands, the milkman, the stranger's hand, animals): key edits, base heads, patch sheets, in-between sheets, GIF edits | Flat TV-anime cel | `prod/look/LOOK-A-face.png` (style) |
| Any image with Amma or a part of her | Same | `prod/look/AMMA-colour-sheet.png` as well, every time (the approved colour master; replaces the board's grey face sheet) |
| Night set masters, their edits, night kit pieces | Painted cinematic | `prod/look/LOOK-B-night.png` |
| Morning set masters, their edits, morning kit pieces, CU-M, END-M | Painted cinematic | `prod/look/LOOK-B-morning.png` |
| An edit on a master (states, in-betweens) | Cel figure on the painted plate | The master itself + the character refs above. The plate must come back unchanged |

**The lota is BRASS in every frame** (the board and stage sheet say steel: brass wins). It is in the masters TOP-N, TOP-M,
P2-N, P2-M, SIDE-N, WIDE-N, HIGH-N, HAND-M, WHEEL, OTS, END-M and in every S1-03, S1-04, S1-05, S1-16 key edit. The
plates stay steel. The milkman's colour master is `prod/look/MILKMAN-colour-sheet.png` (approved by Sourabh 2026-11-13), attached to EVERY image with any part of him. Gamchha on his LEFT shoulder.

## 0. Rules for every cut

| Rule | Value |
|---|---|
| Cut to cut | HARD cut. Exceptions: 12 f dissolve into S1-14, S1-15, S1-21 (time passes); 12 f fade to black out of S1-23/24; 12 f fade up into S1-26; fade to black under the title |
| Inside a cut | No blanket dissolve. Eye move = 1 to 2 f swap. Muscle change = 10 to 12 f through one drawn in-between. Blink = 4 f (half, shut, shut, half). Action = drawn frames on twos, eased |
| Holds | Uneven, never stairs. Every hold has the camera creep and a 1% breath (whole character layer up 1 to 2 px over 4 s) |
| Head | One base drawing per face camera. Only eyes, brows, mouth pasted, registered on the features (`scripts/align_patch.py`) |
| Plate | The set master never changes inside a cut. Only the moving region is pasted, one fixed feathered mask per cut |
| Never | Warp, rotate or skew part of a still; optical-flow in-betweens; whole-head swaps; ground mist at night; flicker on the bulb; the stranger's body or face |
| Painted FX | Masters carry NO painted steam, moths, mist or dust. Those are the overlay kit only |
| Night gentle guard | Night moves only: leaves, moths, steam, the dog, Amma, the hand. The hand moves at a tired man's natural speed, in warm light, never a creep or a hover |

Method codes: **CAM** (still + camera + kit), **LAYERS** (BG, CHAR, FG split, parallax, drawn loops), **FACE** (locked
head, features only), **KEY** (keys + drawn in-betweens on the fixed plate), **GIF** (ChatGPT GIF as motion guide,
our plate edited per frame).

## 1. Locked timeline

Old = the approved animatic. Holds are in seconds, in order; "f" = frames.

| Cut | Cam | Old start, len | New start | New len | Holds and changes |
|---|---|---|---|---|---|
| S1-01 | DOOR | 0.0, 2.5 | 0.0 | 3.0 | Closed 0.9. Door swings in 0.6 (7 drawings on twos). Amma on the threshold with both plates 1.5 |
| S1-02 | LOW | 2.5, 3.0 | 3.0 | 3.5 | Eyes on the plates 1.3. Eyes lift (2 f), hold 1.0. Sink to the mats 1.2 through 2 in-betweens |
| S1-03 | TOP | 5.5, 4.0 | 6.5 | 4.0 | Plate 1 down 1.0. Let go 0.7. Lean and carry 1.2. Plate 2 set, fingertips stay 1.1 |
| S1-04 | P2 | 9.5, 3.5 | 10.5 | 3.5 | Hands on the rim 0.6. Quarter turn 1.4 (benchmark pace). Lota straightened 0.7. Hands gone, his plate alone and steaming 0.8 (this tail does the job of old S1-07) |
| S1-05 | TOP | 13.0, 2.5 | 14.0 | 2.5 | Hands withdraw 0.6. Two plates, one empty seat 1.9 (the hook image) |
| S1-06 | SIDE | 15.5, 5.5 | 16.5 | 4.5 | Pallu pulled over 1.0. Eyes to his seat (2 f), hold 1.6. Blink 4 f. Hold 1.7 |
| S1-07 | P2 | 21.0, 1.5 | CUT | 0 | Removed |
| S1-08 | BULB | 22.5, 2.0 | 21.0 | 2.0 | Two moths 1.1. One lands 0.9 |
| S1-09 | LAP | 24.5, 3.0 | 23.0 | 2.6 | Hands still 0.5. Thumb strokes the knuckles 1.4. Still 0.7. (The pallu pinch, a second idle gesture, is dropped) |
| S1-10 | FACE-N | 27.5, 5.5 | 25.6 | 5.5 | Rest 1.6. Bark: eyes snap (2 f), eyes only 0.5. Hope arrives 12 f, hold 1.9. Eyes dart further left (2 f), hold 1.0 |
| S1-11 | POV | 33.0, 2.5 | 31.1 | 2.5 | One hold. Leaves stir at 1.3. No mist |
| S1-12 | DOG | 35.5, 3.5 | 33.6 | 3.0 | Awake 0.6. Bark 0.5. Listens 0.9. Settles 1.0 |
| S1-13 | FACE-N | 39.0, 4.0 | 36.6 | 4.0 | Lips close, hold 0.8. Eyes come down, hold 1.2. Breath out: last change 10 f, hold 2.0 |
| S1-14 | SIDE | 43.0, 2.0 | 40.6 | 2.5 | 12 f dissolve in. Head bowed, moths gone from the bulb, one thread of steam. One hold |
| S1-15 | P2 | 45.0, 2.5 | 43.1 | 2.5 | 12 f dissolve in. Thin steam 0.8. 24 f dissolve to cold. Cold 0.7 |
| S1-16 | TOP | 47.5, 2.5 | 45.6 | 2.5 | Both plates cold 1.0. Her hands take her plate and lift it 1.5 (benchmark pace) |
| S1-17 | WIDE | 50.0, 4.0 | 48.1 | 4.5 | Seated 0.6. The rise 2.4 (uneven: slow push off, quick middle, slow straighten). Turn and two steps to the threshold 1.5 |
| S1-18a | LOW | 54.0, 2.0 | 52.6 | 2.0 | Her back 0.8. Quarter turn 0.8 (4 drawings). Profile 0.4 |
| S1-18b | LOW close | 56.0, 1.5 | 54.6 | 1.6 | HARD cut in. The look back at his plate, one hold, one blink at 0.9 |
| S1-19 | WIDE | 57.5, 3.5 | 56.2 | 3.2 | Hand on the door edge 0.4. Door closes 1.6 (8 drawings, the wedge narrows). Shut, hair of light 1.2 |
| S1-20 | LATCH | 61.0, 1.5 | 59.4 | 1.5 | Shut 0.7. Bolt: crack goes dark (2 f), chain swings and settles 0.8 |
| S1-21 | HIGH | 62.5, 2.5 | 60.9 | 3.0 | 12 f dissolve in. One hold, pull back. No mist |
| S1-22 | P2 | 65.0, 2.5 | 63.9 | 2.0 | His cold plate, nobody. One hold |
| S1-23/24 | HAND | 67.5, 5.5 | 65.9 | 4.6 | ONE shot, camera travels right with the wrist. Forearm in from behind the post 0.9. Reaches the rim, stops 0.8 (asking leave: a small dip of the hand, no hover, no tremor). Two fingertips rest on the rim 0.7. Fingers pinch the edge of the roti 1.0. Picture fades to black over the last 12 f, starting on the pinch (1.2 incl. fade) |
| S1-25 | BLACK | 73.0, 3.0 | 70.5 | 3.0 | Black. Crickets carry through |
| S1-26 | P2 | 76.0, 3.5 | 73.5 | 3.5 | 12 f fade up. Empty plate 1.5. Sparrow lands, pecks 1.2. Flies off left 0.8 |
| S1-27 | ROOSTER | 79.5, 1.5 | 77.0 | 1.5 | Neck up 0.4, crow 0.7, settles 0.4 |
| S1-28 | PUMP | 81.0, 2.0 | 78.5 | 2.0 | Two full strokes, 1.0 each |
| S1-29 | DOOR | 83.0, 3.5 | 80.5 | 3.5 | Closed 0.6. Opens 0.7 (the ajar state passes in 6 f, never held). Squints at the morning 1.0. Steps to the edge, stops, head starts down 1.2 |
| S1-30 | FACE-LOW | 86.5, 2.5 | 84.0 | 2.8 | Rest 0.8. Blink 4 f. Eyes drop (2 f), hold 0.6. Seen: 10 f change, hold 1.0 |
| S1-31 | TOP | 89.0, 2.5 | 86.8 | 2.2 | One hold |
| S1-32 | HAND | 91.5, 1.5 | 89.0 | 1.5 | One hold, the drop falls at 0.9 |
| S1-33 | FACE-LOW | 93.0, 5.5 | 90.5 | 5.5 | Cheeks lift 12 f, hold 1.2. Mouth corners rise 10 f through an in-between, hold 1.6. Slow blink with the smile on (8 f), breath in, hold 1.4 |
| S1-34 | ARRIVE | 98.5, 3.0 | 96.0 | 3.0 | He walks the whole cut. Eyes go to the verandah at 1.4 |
| S1-35 | WHEEL | 101.5, 2.0 | 99.0 | 2.0 | Wheel crosses right to left, camera pans with it |
| S1-36 | OTS | 103.5, 2.5 | 101.0 | 2.5 | His back 1.0. His head turns back 0.5 (3 in-betweens), her head lifts (2 states). Hold 1.0. No far walker |
| S1-37 | V-FACE | 106.0, 4.5 | 103.5 | 3.6 | Eyes down 0.8. Eyes lift (2 f), hold 0.8. The line 2.0 with lip sync. HARD cut on his last word. (Old P4, the turn away, is dropped: S1-39 shows him going) |
| S1-38 | FACE-FRONT | 110.5, 4.5 | 107.1 | 4.5 | Smile on, his line off screen 0.3 to 2.6. Blink 4 f at 2.7. Smile stiffens 10 f, hold 1.4 |
| S1-39 | POV | 115.0, 3.0 | 111.6 | 3.0 | He walks away, shrinking, the whole cut |
| S1-40 | FACE-FRONT | 118.0, 6.5 | 114.6 | 6.6 | Stiff smile 1.2. Mouth sinks 12 f through an in-between, hold 1.4. Cheeks drop, brows pull 12 f, hold 0.4. At 4.0 the eyes lower (6 f) on the note, lips press 10 f. Hold to the end (about 2.0). Push stops at 5.1 |
| S1-41 | P2 | 124.5, 2.0 | 121.2 | 2.0 | One hold. No sparrow |
| S1-42 | END | 126.5, 8.0 | 123.2 | 9.0 | HARD cut in on Amma in the doorway. ONE eased pull 3.0 to 1.0 over 7.5 s. Bird crosses at 5.5. Title veil from 4.8, title resolves 5.8 to 7.3, picture to black under the title over the last 1.2 |

Total 132.2 s (3173 frames). The hand arrives at 65.9 s (was 67.5).

Not done, Sourabh's call: the taste review asked for 8 to 10 s out of 9.5 to 27.5. This plan takes 2.9 s there (S1-07,
the blink, the pallu pinch). More would mean cutting S1-05 or S1-08, and both pay off later (hook image, moths gone).

## 2. Per cut: method, motion, layers, images

Key frame = the approved board panel that fixes composition and pose (`board/frames-ek/`). Images = Codex images beyond
the set master. "Sheet" = one image holding 4 to 8 in-between drawings of the moving region, drawn over the master.
Kit = glow, moths, steam, dust, leaves, mist (morning only), birds (section 3B).

| Cut | Method | What moves, how | Layers | Images to draw | Key frame |
|---|---|---|---|---|---|
| S1-01 | KEY + CAM | Push 1.00 to 1.06. Door leaf swings inward: 7 drawings on twos, ease out. Light wedge widens with it. Kit: glow, 2 moths, dust, neem spray top left | DOOR-N, door region, Amma | Amma on the threshold (edit on master); door sheet (leaf states + her shape and plate rim arriving) = 2 | P3 |
| S1-02 | FACE + KEY | Push 1.00 to 1.08. Eyes lift by 2 f swap. Sink: P2, 2 in-betweens, P3, on twos, ease in. Steam on both plates, hair strand loop | LOW-N, Amma | Base (eyes down); eyes-lift patch; sink sheet = 3 | P1 |
| S1-03 | KEY | Locked, 2 degree whole-picture turn. Each plate move 6 to 8 drawings on twos, paced like the plate push. Steam starts when each plate lands. Moth shadow, pool glow | TOP-N, hands and plates region | 4 key edits (P1 to P4); 2 sheets (lower and let go; lean and set) = 6 | P4 |
| S1-04 | KEY + LAYERS | Push 1.00 to 1.08, post parallax 1.5x. Plate turn: 6 drawings in 1.4 s. One finger straightens the lota: 3 drawings. Steam bends with the turn. Bamboo spray, dust | P2-N no-post, post FG, hands region | 3 key edits; turn sheet = 4 | P2 |
| S1-05 | KEY + CAM | Push 1.00 to 1.10 with a 2 degree turn. Hands withdraw: 3 drawings. Steam on both, moth shadow crosses his mat | TOP-N, hands region | Withdraw sheet; hands-gone state = 2 | P2 |
| S1-06 | LAYERS + KEY + FACE | Track right 4% with push 1.00 to 1.10; post 1.6x, neem and gap 0.5x. Pallu pull: 4 drawings. Eye turn 2 f, blink 4 f. Breath, pallu hem loop (3 drawings on fours). Steam, glow, moth shadow | SIDE-N no-post, post FG, Amma, far BG | 2 key edits (pallu, settled); pallu sheet; eyes and blink patch sheet = 4 | P2 |
| S1-08 | CAM | Push 1.00 to 1.06. Moth sprites on loops, one lands (sprite stops, wings fold: 2 sprite drawings). Glow, dust, a bamboo leaf crosses the far light | BULB-N | Kit only = 0 | P2 |
| S1-09 | KEY | Push 1.00 to 1.08. Thumb stroke out and back: 6 drawings, 1.4 s. Bangles slide 2 states. Thin steam at the top | LAP-N, hands region | Stroke key; stroke sheet = 2 | P2 |
| S1-10 | FACE | Push 1.00 to 1.12. Snap = 2 f eyes swap. Hope = 12 f through an in-between (brows, lips). Dart = 2 f. Hair strand loop on the lane cheek. Breath stops on the bark. No other FX | FACE-N BG, base head, feature patches | Shared FACE-N set: base head; 3 patch sheets (10 states: snap, hope in-between, hope, listening, lips closed, eyes down, in-between, heavy, blink half, blink shut) = 4 for S1-10 and S1-13 | P1 (base), P3 |
| S1-11 | CAM + LAYERS | Push 1.00 to 1.08. Neem and bamboo sprays sway, steam on his plate, far light halo steady | POV-N, sprays | 0 | P1 |
| S1-12 | KEY | Push 1.00 to 1.05. Bark: 4 drawings (rise, open, close, drop). Ear turn 2 drawings. Settle 3 drawings. Flank breath. Straw ends, bamboo | DOG-N, dog region | Awake key; 2 sheets = 3 | P2 |
| S1-13 | FACE | Continues the push 1.12 to 1.18 from S1-10's last window. Lips close 10 f. Eyes down as a 3 f lid move. Last change 10 f with the shoulders sinking 2 px | as S1-10 | In the FACE-N set | P3 |
| S1-14 | LAYERS | Pull 1.10 to 1.00, parallax as S1-06 reversed. Breath only. One thin steam thread per plate. No moths anywhere (the sure sign of time) | as S1-06 | Amma bowed (edit) = 1 | P1 |
| S1-15 | CAM | Creep 1.00 to 1.03. 24 f dissolve hot plate to cold plate. Steam thread dies inside the dissolve. Bamboo spray | P2-N | Cold plate state (dull dal skin, curled roti) = 1 | P2 |
| S1-16 | KEY | Pull 1.10 to 1.00. Hands enter and lift her plate: 7 drawings, 1.4 s. No steam | TOP-N, hands region | 2 key edits; lift sheet = 3 | P2 |
| S1-17 | GIF | Push 1.00 to 1.06. ChatGPT GIF of the rise from board P1 to P4 as guide; 10 drawings picked, each an in-place edit of WIDE-N; saree fall settles 2 f after each pose. Glow, moths | WIDE-N, Amma region | GIF guide (ChatGPT, no Codex) + 10 edits = 10 | P2 |
| S1-18a | KEY | Push 1.00 to 1.05. Head and shoulders quarter turn: P1, 4 in-betweens, P2. Plate stays level | LOW-N, Amma | 2 key edits; turn sheet = 3 | P2 |
| S1-18b | FACE | Push 1.05 to 1.10. One blink, hair strand, breath. Background = LOW-N blurred | LOW-N blur, base head | Close-up base (from P3c); blink patches = 2 | P3c |
| S1-19 | KEY + CAM | Creep 1.00 to 1.02. Door closes: 8 drawings on twos, ease in then slow last hand's width. Wedge narrows with it; her shadow leaves the floor. Glow, moths | WIDE-N, door region | Amma shape key; door sheet (2 images if 8 states do not fit) = 3 | P1 |
| S1-20 | KEY | Locked, creep 1.02. Crack goes dark in 2 f. Chain: its own whole layer, 3 drawn swing states, settling | LATCH-N, chain layer | Bolted state; chain sheet = 2 | P2 |
| S1-21 | CAM + LAYERS | Pull 1.15 to 1.00. Pool glow, moth specks, bamboo spray FG sways, far light steady. No mist, no cloud | HIGH-N, spray FG | 0 | P1 |
| S1-22 | CAM + LAYERS | Push 1.00 to 1.05, post parallax. Bamboo spray, dust in the bulb light, glow | P2-N cold, post FG | 0 (cold state from S1-15) | P1 |
| S1-23/24 | KEY | Camera travels right 6% with the wrist, zoom 1.04 to 1.10. Forearm = one drawn layer sliding in from behind the post, fingers in 3 drawings. Dip, touch, pinch: 6 to 8 frame holds, benchmark pace. Warm light on the hand from its first frame. His shadow does NOT lead the hand. Dust, glow | HAND-N, post edge FG, hand region | 4 key edits (enter, at rim, touch, pinch); 2 sheets = 6 | S1-24 P4 |
| S1-25 | none | Black | | 0 | |
| S1-26 | KEY + LAYERS | Push 1.00 to 1.08, post parallax. Sparrow: land 3, peck 2, hop 1, take off 3 drawings, on twos. Morning mist, dust in the sun, grade warms | P2-M no-post, post FG, sparrow | Sparrow sheet x2 = 2 | P2 |
| S1-27 | KEY | Push 1.00 to 1.03. Neck and beak: 3 drawings up, hold, 2 down. Tail feathers 2 states. Straw ends, mist, 2 far birds | ROOSTER, bird region | Rooster key; neck sheet = 2 | P1 |
| S1-28 | KEY | Creep 1.02. Arm and handle: 4 drawings per stroke, looped twice. Water = 3 drawn states. Smoke thread, mist, soft bamboo FG | PUMP, woman region | Woman key; stroke sheet = 2 | P2 |
| S1-29 | KEY + CAM | Push 1.00 to 1.06. Door as S1-01 in sun. Step to the edge: 3 drawings. Head tips down: 2. Dust in the sun, leaf shadows on the wall, pale bulb steady | DOOR-M, door region, Amma | 2 key edits (squint, stopped); door and step sheet = 3 | P4 |
| S1-30 | FACE | Push 1.00 to 1.06. As timeline. Hair strand loop, leaf shadow on the shoulder | CU-M, base head, patches | Shared FACE-LOW set: base; 3 patch sheets (10 states) = 4 for S1-30 and S1-33 | P1 (base), P3 |
| S1-31 | CAM | Push 1.00 to 1.10. Leaf shadows cross the floor, glint slides on the steel | TOP-M | 0 | P1 |
| S1-32 | CAM + KEY | Push 1.00 to 1.06. Drop swells and falls: 4 small drawings. Glint, leaf shadows | HAND-M, drop | Drop sheet = 1 | P1 |
| S1-33 | FACE | Continues 1.06 to 1.18. Cheeks first, then mouth, each through one in-between. Blink with the smile held. Head registered: no slide | as S1-30 | In the FACE-LOW set | P2 |
| S1-34 | GIF + LAYERS | Locked, creep 1.02. GIF guide of one walk cycle with the bicycle; 8 drawings redrawn in the shot at mid position (not on white), cut out, layer slides right to left and grows; stride length set from the slide speed so feet do not skate. Can swings 2 states. Mist parts, dust at his feet, one bird | ARRIVE, milkman layer | GIF guide + 8 cycle drawings + 2 scale keys (far, near) = 10 | P2 |
| S1-35 | LAYERS + KEY | Pan left 5% with the wheel, zoom 1.10. Wheel = its own drawn layer, the WHOLE layer turns and slides (a separate drawing, not part of a still). Feet: 4 drawing walk cycle. Tyre dust | WHEEL, wheel layer, feet | Wheel layer; feet sheet; frame key = 3 | P1 |
| S1-36 | LAYERS + KEY | Push 1.00 to 1.06, his shoulder layer drifts left 1.5x. His head turn: 3 in-betweens. Her head up: 2 states, smile on. Leaf shadows | OTS (no people), shoulder FG, Amma | 2 key edits; head turn sheet = 3 | P2 |
| S1-37 | FACE | Push 1.00 to 1.06. Eyes lift 2 f. Lip sync: 4 mouths (closed, half, open, wide) placed on the syllables of the line. Gamchha end loop, mist behind | V-FACE BG, base head, patches | Base (from P1); patch sheet (eyes up + 3 mouths) = 2 | P3 |
| S1-38 | FACE | Push 1.00 to 1.08. Real 4 f blink just after his line ends, then the stiffen. Hair strand only | CU-M, base head, patches | Shared FACE-FRONT set: base (smile); 3 patch sheets (10 states: blink half, blink shut, stiff in-between, stiff, sink in-between, level, drop in-between, dropped, eyes-low in-between, lowered and pressed) = 4 for S1-38 and S1-40 | P1 (base) |
| S1-39 | LAYERS + KEY | Push 1.00 to 1.05. His back: far walk cycle of 4 drawings, layer slides and shrinks. Mist closes, sprays, smoke, birds | POV-M, milkman layer | Back key; far cycle sheet = 2 | P1 |
| S1-40 | FACE | Continues 1.08 to 1.20, stops at 5.1 into a 0.5% creep. Same CU-M background on every state. Swallow at the throat = 2 patch states. Leaf shadows slow | as S1-38 | In the FACE-FRONT set | P4 |
| S1-41 | CAM + LAYERS | Push 1.00 to 1.05, post parallax. Leaf shadows cross the empty plate, mist thins | P2-M no-post, post FG | 0 | S1-26 P1 |
| S1-42 | LAYERS | Three truly nested plates (medium wide inside mid inside wide), one pull 3.0 to 1.0, inner plates feathered into the outer so no dissolve between angles. Saree hem loop, mist over the gap, smoke thread, sun edge grows on the tin, one bird, pump woman's arm 2 states | END-M wide, mid, medium wide | 2 nested redraws of END-M crops (same composition, more detail) = 2 | P3 (wide), P1 (start) |

## 3. Set masters

### 3A. One clean, character-free plate per camera setup (27)

Each master: no people, no hands, no animals, no painted steam, moths, mist or dust. Fixed props in place per the
stage sheet. Drawn single, 16:9, then upscaled 2x. Morning versions of the six shared cameras are EDITS of the night
master (same drawing, morning light, plate and lota per the ledger), never fresh pictures.

| Master | Used by | Props state in the plate | Note |
|---|---|---|---|
| DOOR-N | 01 | Door closed, bulb on, her mat end bare | |
| DOOR-M | 29 | Same, sun on the wood, bulb pale | Edit of DOOR-N |
| LOW-N | 02, 18a, 18b | Open doorway, dim warm room beyond | 18b uses a blurred crop |
| TOP-N | 03, 05, 16 | Both mats empty, lota on his mat | Plates arrive as key edits |
| TOP-M | 31 | His plate empty and straight, lota on the lane side, wet ring | Edit of TOP-N |
| P2-N | 04, 15, 22 | His plate full and hot, lota wall side | + a no-post edit for parallax |
| P2-M | 26, 41 | Plate empty, lota moved, mist beyond the post | Edit of P2-N, + no-post edit |
| SIDE-N | 06, 14 | Both plates on their mats, doorway open | The film's key frame. + no-post edit |
| LAP-N | 09 | Her folded legs, her plate at the top | Her lap is part of the plate (it never moves) |
| FACE-N | 10, 13 | Soft dark leaves, out of focus | Background only |
| POV-N | 11 | Corner of his mat with the full plate, bottom right | |
| POV-M | 39 | Same corner, plate empty | Edit of POV-N |
| WIDE-N | 17, 19 | Door open, his plate cold, her mat bare | Master approved first: the floor plan in one picture |
| HIGH-N | 21 | Door shut, his plate on its mat | |
| HAND-N | 23/24 | Plate rim full and cold, post foot at the left | Wide enough for the 6% travel |
| HAND-M | 32 | Empty rim, lota in front, NO wet ring, drop on the lip | Edit of HAND-N |
| BULB-N | 08 | Bulb, wire, roof edge, far light | |
| DOG-N | 12 | Lane, straw stack, bamboo | |
| LATCH-N | 20 | Door edge shut, hair of light, no chain (the chain is a layer) | |
| ROOSTER | 27 | Straw stack, bamboo, first sun | |
| PUMP | 28 | Pump, bucket, house corner, padlocked wall soft at the left | |
| ARRIVE | 34 | Lane, crop edge, palmyra, her step corner at the left | |
| V-FACE | 37 | Misty lane, bamboo, padlocked house, soft | Background only |
| WHEEL | 35 | Step, his mat with the empty plate, wall, post | |
| OTS | 36 | Post, both mats, empty plate, open doorway. No walker | |
| CU-M | 30, 33, 38, 40 | ONE shared background for all morning close-ups: the door frame edge and the dim room behind her, daylight side at picture left. No bulb, no black void | Drawn wide; FACE-LOW and FACE-FRONT take two crops of it |
| END-M | 42 | SIDE in morning light, full wide: whole house, lane, gap, pump far off, clean pale sky for the title | Largest plate; 2 nested redraws sit inside it |

### 3B. Shared kit (drawn once, used everywhere)

| Piece | Form | Images |
|---|---|---|
| Neem spray and bamboo spray | Whole cut-out clusters on a flat key colour, 2 sway states, graded night or morning in the comp. Each sways 2 to 4 px, 3 to 5 s, out of phase | 2 |
| Steam | 4 drawn steam shapes on black, looped on fours, drifting up and a little left. Full = 3, thin = 1 | 1 |
| Moths | 2 wing states + 1 folded, sprite on a slow loop; soft shadow in code | 1 |
| Hair strand and hem loops | 3 states per Amma camera, pasted as patches: LOW-N, SIDE-N, FACE-N, FACE-LOW, FACE-FRONT | 5 |
| Glow, dust, mist (morning), birds, leaf shadows, grade | Code, as in `video/s1-ek/build_ek.py` | 0 |

## 4. Image budget (Codex, about 0.1% of the weekly limit each)

| Group | Images |
|---|---|
| Set masters (3A) | 27 |
| LAYERS: 3 no-post edits, kit 4, hair and hem 5, wheel layer 1, END nested 2 | 15 |
| FACE: FACE-N 4, FACE-LOW 4, FACE-FRONT 4, V-FACE 2, S1-02 2, S1-18b 2, S1-06 1 | 19 |
| KEY: key edits and in-between sheets (23 cuts) | 59 |
| GIF: S1-17 10, S1-34 10 (the two GIF guides are ChatGPT, not Codex) | 20 |
| **First pass** | **140** |
| Redo allowance (50% on masters, 40% on the rest) | about 60 |
| **Planned total** | **about 200, about 20% of the weekly limit** |

CAM costs nothing beyond its master.

## 5. Build order

| Step | What | Gate |
|---|---|---|
| 0 | PILOTS, whole pipeline each (master, states, in-betweens, comp, render): **S1-06** (night wide: LAYERS, parallax, steam, pallu KEY, blink), **S1-42** (morning title wide: nested pull, title), **S1-38 + S1-40** (hard face cut: locked head, patch sheets, CU-M) | Sourabh sees the 3 pilots, one at a time, before anything else is drawn |
| 1 | WIDE-N master, then the other 13 night masters from it (positions in words, checked against the stage sheet) | He approves images |
| 2 | Morning masters: 6 edits of night masters, 7 new | |
| 3 | No-post edits, kit, CU-M crops | |
| 4 | Character states as in-place edits on the masters (key edits, base heads) | Each checked against the ledger row |
| 5 | In-between sheets and face patch sheets; register, grade to the keys, mask | Strip-check frame by frame |
| 6 | GIF moves: S1-17, then S1-34 | |
| 6b | `continuity-check` (questions 1 to 10) on every batch before compositing: masters, key edits, sheets, then each render | Fails fixed before anything is shown |
| 7 | Comp per cut on the `video/s1-ek` build (camera, layers, kit), full render, one QA at the end | |

Fallbacks, decided now (second failure on a drawing = change method, no third edit):

| If | Then |
|---|---|
| A 2x2 face patch sheet is too soft or drifts from the base | Single in-place edits per state ("change ONLY eyes, brows, mouth"), about 20 more images |
| S1-34 walk skates or flickers | 3 held mid-step poses, mist dissolves, layer slide (the board's solution) |
| S1-17 GIF rise drifts | KEY: the 4 board poses + 2 sheets, holds on each pose |
| S1-42 nested plates do not match | One 1.6 to 1.0 pull on the wide alone, hard cut in from a separate medium wide |
| A KEY sheet will not hold the plate | GIF approach for that move |

## 6. Sound changes for the locked timeline

Use the New start column of section 1 to move every cue; only the changes are listed here.

| At (new) | Change |
|---|---|
| Whole night | Both owl hoots removed (were 17.6 and 41.5). Crickets never stop or thin for an event |
| 10.5 to 14.0 | S1-07's cue is gone with the cut |
| 27.2 | Far bark (S1-10 at 1.6). Crickets dip a little, no silence |
| 34.2 | Near bark (S1-12): 6 dB lower than v2, no startle |
| 40.6 | Held note enters with the S1-14 dissolve: at the level of the bed (was 8 dB above), a 2 s fade in, warmer (less high end) |
| 54.6 | S1-18b look back: crickets STAY under it (v2 took them out) |
| 60.1 to 60.9 | Bolt. The note ends here, fading out by 60.9. Nothing musical from here to 118.6 |
| 60.9 to 73.5 | Crickets and the far cough only. No drone |
| 65.9 | The hand: the near cricket does NOT stop. Soft sleeve cloth, then one tired breath out through the nose (an ordinary man) |
| 68.4 | Fingertips on the rim: a tiny steel tick. No note, no sting |
| 70.0 to 70.5 | Picture fades; sound does not cut |
| 70.5 to 73.5 | Black: crickets carry on under a small plate-on-cement turn at about 71.2, with a quiet swallow or sip if it reads kind; crickets cross-fade to morning birds from 72.0; far rooster at 73.0. No second of silence |
| 77.385 | Near rooster on S1-27 (mix v3), on the frame the beak opens (f9) |
| 95.0 | Bicycle tick starts, far (last 1 s of S1-33) |
| 105.1 to 107.1 | "Bees saal ho gaye, Amma." Picture cuts on the last word |
| 107.4 to 109.7 | "Mare hue laut ke nahi aate." off screen over her face. Then only the tick going left |
| 118.6 | The night note returns with the second note under it, exactly on her eyes lowering (S1-40 at 4.0) |
| 123.2 | Theme opens on the hard cut to S1-42, 4 dB lower than v2 (about 3 dB above the scene, not 7). Birds under. Rings out over the black to 132.2 |

## Notes from the pilots (Sourabh, 2026-11-13)
- No saree or hem flutter unless the scene has wind; the drawn hem loop was not smooth and is dropped everywhere
  (S1-42 pilot, and the hem loops in section 3B). Hair strand loops stay only where wind is planned.
- Lock the floor plan in one approved master before any camera master is drawn (S1-06 drew the mats side by side).
- Every pose edit of a character is drawn from ONE base drawing so cloth print never changes between states.
- S1-42 pilot APPROVED by Sourabh 2026-11-13 ("good enough"): render/pilot-s1-42.mp4, method in prod/pilots/s1-42/NOTES.md.
- S1-38+40 face pilot APPROVED by Sourabh 2026-11-13 ("ok"): render/pilot-s1-38-40.mp4, method in prod/pilots/s1-38-40/NOTES.md.
- Parallax only where a real foreground object stands between the lens and the subject (post, bamboo spray, leaves in
  front). Never slide the background behind a whole building: in S1-06 the side track plus a half-rate far layer made
  the house read as moving forward (Sourabh). Wides with no foreground object = one flat picture + a slow centred push.
- S1-06 pilot APPROVED by Sourabh 2026-11-13 ("ok") after the flat-camera change: render/pilot-s1-06.mp4, method in
  prod/pilots/s1-06/NOTES.md. S1-14 (same camera) is flat too, with a slow pull instead of the push.
- All three pilots approved. Batch next.
- WIDE-N floor-plan master APPROVED by Sourabh 2026-11-13: prod/masters/WIDE-N.png (every camera master attaches it).
- All 27 set masters APPROVED by Sourabh 2026-11-13: prod/masters/ (+ SIDE-N, END-M, CU-M in the pilot folders); sheet prod/masters/MASTERS-sheet.jpg.
