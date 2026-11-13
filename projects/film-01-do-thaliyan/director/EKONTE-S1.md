# Do Thaliyan, Scene 1: e-konte (re-cut 2)

Director pass, 2026-11-12, after Sourabh's notes on `render/s1-v1.mp4`. Text only, nothing drawn. Beats, place, floor
plan and face arc are unchanged (`story/opening-scene-sourabh.md`, `PLACE-ISOLATION.md`, `board/reviews/expressions-s1.md`).
This file replaces the shot list in `OPENING-DIRECTOR.md` section 4. The page data is `board/konte.json`
(`python3 .claude/skills/rough-board/scripts/ekonte.py projects/film-01-do-thaliyan/board`).

## 1. What changed and why

| Problem in cut 1 | Change |
|---|---|
| 18 drawings over 131 s, about 7 s each: slow, few frames | **42 cuts, 106 panels, 2:14.5 (134.5 s).** A new picture about every 1.3 s, a new cut every 3.2 s |
| Old S1-08: the plate sat out in the yard, away from the house | That camera (yard foreground) is gone. The night exit is now the WIDE frame: the whole verandah front, both mats on the verandah floor by the door. No frame in this board has a plate on the ground |
| The hand already touched the plate in its first frame | Empty frame, fingertips from the dark, wrist, reach, hover, draw back, touch: 7 panels over 3 cuts (1:05.0 to 1:13.0) |
| The key frame barely moved (square drawing) | Drawn 16:9 with headroom, 4 states (settles, looks at his mat, blink, hold), and the wait returns to it once more with her head bowed |
| Face changes inside shots had no drawings | Dog bark 4 states, hope fading 3, sees the plate 3, smile arriving 3, line landing 3, smile going 3: all on a locked head, eyes, brows and mouth only |
| The door never moved | Night: closed, ajar, open. Night exit: pulling, half, wedge, shut, then the latch. Morning: closed, ajar, open, she stops |
| Steam never thinned | Full, thin, none, as three drawings of his plate on one background |
| The ending was a dissolve between two angles | Medium wide, mid and wide drawn from ONE angle (the key frame's), nested, so it is one real pull back |
| 14 s of bulb and door before the plates | The plates are in her hands at 1.6 s and both on the mats by 8.4 s. The hook image (two plates, one seat empty) holds from 13.0 s. No black at the start |
| Small things were only heard, or not there (Sourabh's later note: show them) | Each gets its own short cut: moths at the bulb (S1-08), her hands (S1-09), the stray dog that barked (S1-12), the latch (S1-20), the sparrow (S1-26), the rooster (S1-27), the hand pump woman (S1-28), the drunk lota (S1-32) |
| The milkman was a shoulder and an ear | He has his own shots: arriving with bicycle and milk can (S1-34), the wheel passing the plate (S1-35), over his shoulder (S1-36), his FACE as he says it (S1-37: tired, a little pity, no sneer), going away (S1-39) |
| Shots felt like still pictures (Sourabh's later note: nothing still) | Every cut has a Motion line naming what moves on which layer; section 9 is the motion plan |

**Assumptions I took (routine calls):**
- The beats are not reordered. The hook research (`docs/research/youtube-film-hooks.md`) offers a morning-first
  flash-forward (option C); this board is option A, plates first, because the brief says keep the beats. C can be
  cut later from these same drawings (S1-26, S1-37, S1-38 are its teaser). I would test it on the animatic.
- The milkman's line is split: the first sentence on his face, the second off screen over her face. Words unchanged.
- He crosses in front of the house from the fields (screen right) to the village (screen left), on the lane
  `PLACE-ISOLATION.md` drew in front of the verandah. The hand still comes from the dark on the left.
- Each mat holds its plate (his mat also his lota), as in the current board frame of the key shot. She sits on hers.
- The far cough is heard, not shown: a lit or coughing window would break 'her bulb is the only warm light awake',
  and a dark window is a picture of nothing. It sits in the sound of S1-21.
- The dog is shown AFTER her hope and the empty lane, so the picture itself takes the hope away: it was only a dog.

**Density reference (my own knowledge of published Ghibli, Shinkai and Hosoda e-konte, not checked today):** a cut
gets one panel only when nothing changes in it. Any action gets a panel per key pose (start, each change, end), a
camera move gets its start and end frames marked on the drawing, and long acting cuts run to 4 to 8 panels. Feature
cuts average roughly 4 to 5 s. This board follows that: 1 panel for a held insert, 3 to 4 for anything that acts.

## 2. Pacing math

| | Cut 1 | This board |
|---|---|---|
| Length | 131 s | 134.5 s (2:14.5) |
| Cuts | 15 + black | 41 + black |
| Pictures | 18 | 106 panels (104 new drawings, 2 reused) |
| Average cut | 8.5 s | 3.2 s |
| Average time per picture | 7.3 s | 1.3 s |
| Night, black, morning | 82, 3, 46 s | 73.0, 3, 58.5 s |
| Plates on screen | 0:07 | 0:01.6 (in her hands), 8.4 s (both on the mats) |
| First big face | 0:07 | 0:02.5 |
| The hand | 1:15 | 1:06.2 (first fingertips), touch and black at 1:13.0 |
| The line | 1:41 | 1:47.6 |
| Title | 2:06 | 2:12.0 |

Cuts over 4.5 s, and why they earn it: S1-06 5.5 s; S1-10 5.5 s; S1-33 5.5 s; S1-40 6.5 s; S1-42 8.0 s (the key frame, the dog bark on her face, the smile arriving, the smile going, the pull back). Everything else is 4.5 s or less.

## 3. Fixed rules for every panel

- **Floor plan:** house and door screen RIGHT, lane and dark screen LEFT. Her mat is just left of the door, his mat
  further left by the post, at the edge of the bulb light. Amma looks LEFT at everything she hopes for.
- **Plates:** always on the mats, on the raised cement verandah floor, wall behind, door to the right. Never on the
  ground, never in the yard. Every panel brief that shows a plate says so again on purpose.
- **Amma:** as `amma-face-master.png`: about 70, weathered, realistic eye size, dry eyes always. Rest face = inner
  brow ends slightly up, mouth corners slightly down.
- **Face cuts:** one head drawing per background code; states change eyes, brows and mouth only.
- **The hand:** a working man's hand, warm lit, slow, asks before it touches. No figure, no eyes, no silhouette.
- **The milkman:** about 50, kurta, gamchha, stubble, tired. Pity, never a sneer. He slows, he never stops for long.
- **Transitions:** soft cuts of 4 to 6 frames inside a location, 12 frame dissolves where time passes (into S1-14, S1-15, S1-21),
  one hard cut (S1-24 to black). States inside a cut change by 8 to 12 frame crossfades.

## 4. Backgrounds (draw once, change only the character or the prop)

| Code | Camera | The background | Used by | Panels |
|---|---|---|---|---|
| **DOOR** | Close on the door from outside, chest height, long lens | Old wooden door filling the right two thirds, house wall, bare bulb on the wall top left of the door, tin roof edge above. Night: warm bulb, blue wall. Morning: pale gold, the bulb still on and weak | 01, 29 (night and morning) | 7 |
| **LOW** | Knee height just outside the threshold, looking up at her, normal lens (old C2) | Door frame dark at the right, the bulb soft at the top, blue night soft on the left | 02, 18 (night) | 6 |
| **TOP** | Straight overhead on the verandah floor (old C3) | Cement floor. Left half: HIS worn mat with a steel lota at its top corner. Right half: HER mat. Warm oval of bulb light, fading across his mat. Bottom edge: the verandah step, so the floor reads as verandah. Same layout night and morning | 03, 05, 16, 31 (night and morning) | 9 |
| **P2** | Floor height at the verandah front edge, looking across HIS mat toward the lane end, long lens (old C7, C10, C11 merged) | HIS mat on the cement verandah floor on the right third, house wall base behind it at the right edge, the wooden post at centre left, and left of the post the open gap: night = blue dark, bamboo shapes; morning = pale gold mist and the lane | 04, 07, 15, 22, 26, 41 (night and morning) | 12 |
| **SIDE** | Floor height, three quarter side on, drawn 16:9 with headroom (old C4, the key frame). Three nested sizes: medium wide, mid, wide | Right third: HER mat by the door, the door frame and house wall edge behind it. Left third: HIS mat, lota, the post. Between and behind: open air past the verandah, the neem, the gap. Night = blue dark with the far cold street light; morning = mist | 06, 14, 42 (night and morning) | 9 |
| **LAP** | Close, looking down at her lap from her own chest height | Her folded legs in the cream saree, her plate on its woven mat on the raised cement verandah floor in the top of the frame, warm bulb light | 09 (night) | 3 |
| **FACE-N** | Close up at her seated eye height, three quarter from her lane side (old C5) | Her face on the right third, 45% of frame width, looking left into two thirds of empty blue night. Warm light on the door-side cheek, blue on the lane side. ONE head drawing, only eyes, brows and mouth change | 10, 13 (night) | 7 |
| **POV** | Her eye height, looking west down the lane (old C6); night, and again in the morning for the villager leaving | The lane runs 10 to 15 m and is swallowed by the neem shadow and the bamboo. Past it shapes only: straw stack, the locked house's wall corner, the pole. Far and small: the cold street light. Bottom right, sharp: the corner of HIS mat and plate on the verandah floor (night: in the last warm light) | 11, 39 (night and morning) | 4 |
| **WIDE** | Across the lane, 1.2 m high, looking straight at the front of the verandah, normal lens (replaces the wrong yard frame of the old S1-08) | The whole verandah front: one step up, cement floor, the door at the right with the bulb beside it, HER mat just left of the door, HIS mat further left by the post, wall behind both, tin roof above. Left quarter of frame: past the post, the dark gap. Nothing on the ground in front of the step | 17, 19 (night) | 8 |
| **HIGH** | Neighbour's roof height, three quarter, with a horizon (never a top or map view) | Upper right: her small pool of warm light on the verandah, the plate on its mat, two mats. Left two thirds: lane, straw stack, the locked door with a small glint on the padlock, pole, the far cold light. A dark bamboo spray in the near corner | 21 (night) | 1 |
| **HAND** | Very close on the floor at HIS mat, long lens, side on (night and morning) | The plate rim sharp on the right half (night: full, roti and rice; morning: empty and clean), the lota at its side, the mat's weave under them, the wall base behind. Left half: night = the edge of the bulb light, then dark; morning = sunlit floor | 23, 24, 32 (night and morning) | 6 |
| **BULB** | Close on the bare bulb, level with it, long lens (old C1) | The bulb on the wall, its wire, the tin roof edge. Soft behind it, far and small: the cold street light, the only other light | 08 (night) | 2 |
| **DOG** | Low in the lane, long lens, about 20 m from the house | The dirt lane in the dark near the straw stack, the bamboo behind, a little cold light from the far street light. No house in frame | 12 (night) | 4 |
| **LATCH** | Very close on the door's edge from outside | The edge of the old door and the frame, an iron chain latch hanging on the outside, warm bulb light from the left | 20 (night) | 2 |
| **ROOSTER** | Medium, eye height, from the verandah looking into the gap | The round rice-straw stack on the empty plot, bamboo behind, pale gold mist, first sun on the top of the stack | 27 (morning) | 1 |
| **PUMP** | Long lens from her verandah, across the gap | Past the locked house: a hand pump at the corner of a lived-in house, cut by the frame edge, a thread of cooking smoke, mist | 28 (morning) | 2 |
| **ARRIVE** | Across the lane from her house, 1.2 m, looking up the lane toward the fields. He comes from deep screen RIGHT and walks LEFT; her house is ahead of him at the LEFT edge | The dirt lane coming out of the mist from the fields on the right, crop edge and a palmyra far behind; at the LEFT edge of frame, near us, the corner of her verandah step and wall | 34 (morning) | 2 |
| **V-FACE** | Medium close up of the villager, three quarter, from her side of the lane | Him on the left half, turned back toward screen right (toward her). Behind him the misty lane, bamboo, the locked house soft | 37 (morning) | 4 |
| **FACE-LOW** | Close up from low, looking up at her standing in the doorway (old C12) | Her face on the right third, 45% of frame width, looking down left. Morning sun on the face, dark door behind. ONE head drawing, only eyes, brows and mouth change | 30, 33 (morning) | 6 |
| **WHEEL** | Lane level, 20 cm high, side on to the passing bicycle, looking at the house | Dirt lane in the foreground. Behind, in focus: the verandah step, HIS mat and the empty plate on the verandah floor, the wall, the door edge at the right. Morning mist | 35 (morning) | 2 |
| **OTS** | In the lane behind the villager, over his shoulder, looking back at the house (old C13) | Left third, dark and soft: his shoulder, ear, gamchha, a milk can on the bicycle handle. Right third: Amma in her doorway, a hand on the door frame. Between them on the verandah floor: the two mats and the empty plate. Far behind, a person walking to the fields, back to us | 36 (morning) | 2 |
| **FACE-FRONT** | Tightest close up of the scene, nearly front on, a little above her eye line (old C14) | Her face centre right, 50% of frame width, plain wall and door edge behind, soft morning light. ONE head drawing, only eyes, brows and mouth change | 38, 40 (morning) | 7 |

22 backgrounds carry 106 panels. 6 of them (DOOR, TOP, P2, SIDE, POV, HAND) are used both at night and in the morning:
the morning rhymes the night frame for frame, and the background is drawn once and regraded.

## 5. The cuts

Times inside a cut are seconds from the start of that cut. `BG` is the background code from section 4. In Motion lines:
FG = foreground layer, MID = the layer the action is on, BG = background layer, CHAR = on the character.

### Night: she sets two plates (0:00.0)

**S1-01** · 2.5 s · 0:00.0 to 0:02.5 · Close detail
- Camera: DOOR. Slow push 1.00 to 1.06. Picture at frame one, no black
- Action: The door opens and the two plates are the first thing through it.
- Sound: Crickets, a far night bird, no hum. Latch at 0.8 s, creak.
- Motion: FX: two moths circle the bulb, the glow breathes 2%. MID: the door (drawn states), the light wedge widening on the floor. BG: neem leaves just in frame top left.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.8 | DOOR | Door CLOSED. A warm line of light under it, one moth at the bulb, blue night wall. |
| P2 | 0.8 to 1.6 | DOOR | Door AJAR a hand's width: a wedge of warm light, the rim of a steel thali and her fingers show in the gap. |
| P3 | 1.6 to 2.5 | DOOR | Door OPEN: AMMA stands in the doorway, a full steel thali held level in EACH hand, face in shadow, head a little bowed. |

**S1-02** · 3.0 s · 0:02.5 to 0:05.5 · Medium close, low angle
- Camera: LOW. Push 1.00 to 1.08
- Action: Habit: she looks at the food, then at his place, then goes down to set it. Face: brows inner ends slightly up, lids heavy, mouth closed with corners slightly down.
- Sound: Bangles, a small ring of steel. Crickets.
- Motion: CHAR: steam rising from both plates past her face, saree edge and loose hair strands in a light breeze, a blink. FX: bulb glow breathing. BG: soft dark leaves, left.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | LOW | Two full thalis big and soft along the bottom, one in each hand. Her face upper left, 40% of frame width: eyes DOWN on the plates, lids heavy, mouth closed. |
| P2 | 1.2 to 2.0 | LOW | Same pose, head locked: eyes LIFT LEFT to his place, inner brow ends up a little more. Steam rises past her chin. |
| P3 | 2.0 to 3.0 | LOW | She starts to lower herself: knees bending, shoulders dropping out of the bottom of frame, both plates kept level, eyes on the floor ahead. |

**S1-03** · 4.0 s · 0:05.5 to 0:09.5 · Insert, top shot
- Camera: TOP. Locked for the action (hands need a still frame), 2 degree slow turn
- Action: Both plates go down on the two mats: hers first, then his. One layout for all four states.
- Sound: Steel on cement at 0.8 s, again at 2.9 s, the second softer.
- Motion: CHAR: hands and plates (drawn states), bangles sliding. FX: steam from each plate as it lands, one moth shadow crossing the floor. MID: the warm oval breathes 2%.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.8 | TOP | Two EMPTY mats. Her knees at the right edge. Her two hands bring plate 1 down, a hand's height above HER mat. |
| P2 | 0.8 to 1.7 | TOP | Plate 1 SET on HER mat (right half). Her right hand lets go, her left already holds plate 2 at her knee. |
| P3 | 1.7 to 2.9 | TOP | Both hands carry plate 2 ACROSS to the left, low over the floor, half way between the two mats. |
| P4 | 2.9 to 4.0 | TOP | Plate 2 SET on HIS mat (left half), beside his lota, her fingertips still on its rim. Both plates steam. |

**S1-04** · 3.5 s · 0:09.5 to 0:13.0 · Close, floor level
- Camera: P2. Push 1.00 to 1.08 toward her hands
- Action: She turns his plate to face his seat and straightens his lota. Hands only, coming in from the right.
- Sound: Steel scraping a quarter turn on the mat. Bangles.
- Motion: CHAR: hands, bangles. FX: steam bending with the turn, dust in the bulb light. BG: bamboo leaves stirring in the dark gap. FG: the post, parallax.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | P2 | HIS plate on its woven mat on the raised cement verandah floor, a little askew. Her two hands on its rim, forearms and bangles entering from the right. |
| P2 | 1.0 to 2.2 | P2 | Her hands TURN the plate a quarter: roti and dal now on the side of his empty seat. Steam bends with the turn. |
| P3 | 2.2 to 3.5 | P2 | One fingertip straightens the steel lota beside the plate; the other hand is already leaving frame right. |

**S1-05** · 2.5 s · 0:13.0 to 0:15.5 · Insert, top shot
- Camera: TOP. Push 1.00 to 1.10 with the 2 degree turn. THE HOOK IMAGE
- Action: Hands leave. Two plates, one seat empty.
- Sound: Crickets. Nothing else.
- Motion: FX: steam from both plates drifting a little left with the breeze, a moth shadow crossing his mat. MID: the oval of light breathes 2%. CHAR: her knees shift a hair as she sits back.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.8 | TOP | Her hands WITHDRAW to the right edge. Two full plates on two mats, steam from both. |
| P2 | 0.8 to 2.5 | TOP | Hands GONE, only her knees at the right edge. Two plates in the warm oval, HIS at the edge of the light, his mat empty of anyone. |

### Night: the wait (0:15.5)

**S1-06** · 5.5 s · 0:15.5 to 0:21.0 · Medium wide, floor camera (KEY FRAME)
- Camera: SIDE, medium wide. Drawn 16:9 with headroom so the real move fits: track right 4% plus push 1.00 to 1.10
- Action: She settles and waits. Face (profile): inner brow ends up, eyes soft and fixed on his empty mat, lips slightly pressed, shoulders rounded, head tilted a little toward his place.
- Sound: Crickets thin. A far night bird.
- Motion: FG: the post, parallax under the track. CHAR: breathing, pallu edge and hair strands, the blink. FX: steam from both plates, a moth shadow on the wall, bulb glow. BG: neem leaves, thin mist low in the gap, the far street light steady.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | SIDE | AMMA seated cross-legged on HER mat, right third, facing left. She pulls her pallu over her shoulder with one hand, eyes down on her own plate. Both plates on its woven mat on the raised cement verandah floor, steaming. |
| P2 | 1.2 to 3.0 | SIDE | Hands now loosely holding each other in her lap. Head turned a little left: eyes on HIS empty mat. She is small against the dark behind the post. |
| P3 | 3.0 to 3.8 | SIDE | Same pose: a slow BLINK, eyes closed, chin sinks a hair. |
| P4 | 3.8 to 5.5 | SIDE | Eyes open again on his mat, lips pressed a little. HOLD. Steam from both plates, a moth shadow on the wall. |

**S1-07** · 1.5 s · 0:21.0 to 0:22.5 · Close, floor level
- Camera: P2. Push 1.00 to 1.06. Her eyeline: what she is looking at
- Action: His place. Nobody. The food is hot.
- Sound: Crickets.
- Motion: FX: steam full and rising, dust in the light. BG: bamboo leaves, mist. FG: the post, parallax.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | P2 | No hands. HIS plate turned to his empty seat, on its woven mat on the raised cement verandah floor, lota beside it. STEAM FULL: two thick threads. Dark gap on the left. |

**S1-08** · 2.0 s · 0:22.5 to 0:24.5 · Close detail
- Camera: BULB. Slow push 1.00 to 1.06
- Action: Two moths at the only warm light awake in the village.
- Sound: Moth wings ticking on glass. Crickets.
- Motion: FX: the moths (sprites) and their moving shadows, glow breathing 2 to 3%, a few dust specks. BG: the tin roof edge still; a bamboo leaf crosses the far street light.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | BULB | The bare bulb, two MOTHS circling it, one close, one wide. Far behind, small and cold: the street light. |
| P2 | 1.0 to 2.0 | BULB | One moth has LANDED on the wall beside the bulb, its shadow thrown big across the plaster; the other still circles. |

**S1-09** · 3.0 s · 0:24.5 to 0:27.5 · Close on hands
- Camera: LAP. Push 1.00 to 1.08
- Action: She does not eat. Her hands have nothing to do.
- Sound: Bangles, very small. Cloth.
- Motion: CHAR: the thumb, the bangles, saree cloth lifting a little with her breath. FX: a last thread of steam from her plate at the top of frame.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | LAP | Her two old hands resting in her lap, right over left, still. Her own full plate untouched at the top of frame, on its woven mat on the raised cement verandah floor. |
| P2 | 1.0 to 2.0 | LAP | The right thumb STROKES the left knuckles once. Bangles slide a little down the wrist. |
| P3 | 2.0 to 3.0 | LAP | The fingers PINCH and smooth the edge of her pallu, then stop. The plate still untouched. |

**S1-10** · 5.5 s · 0:27.5 to 0:33.0 · Close up, three quarter
- Camera: FACE-N. Push 1.00 to 1.12
- Action: A dog barks far left. Hope rises: 'Woh aaya?' Head locked, features only.
- Sound: A dog barks, far left, at 1.5 s (we see it two cuts later). Then quieter than before: the crickets hold their breath.
- Motion: CHAR: loose hair strands moving on the lane-side cheek, her breath stopping on the bark (shoulders still). BG: soft leaves, out of focus. FX: bulb glow on the door-side cheek.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | FACE-N | REST: inner brow ends slightly up, eyes lowered on his plate, lids heavy, mouth closed with corners slightly down. Dry eyes. |
| P2 | 1.5 to 2.3 | FACE-N | EYES SNAP up and left to the lane: lids high, the top of the iris showing. Brows and mouth not yet changed. |
| P3 | 2.3 to 4.0 | FACE-N | HOPE: inner brow ends lift higher, lips part a hair. Eyes wide on the lane. |
| P4 | 4.0 to 5.5 | FACE-N | LISTENING: eyes slide a little further left, searching; lips still parted, breath held. |

**S1-11** · 2.5 s · 0:33.0 to 0:35.5 · Wide, her view, one point
- Camera: POV. Push 1.00 to 1.08 toward the dark
- Action: Nothing comes.
- Sound: Leaves. No steps.
- Motion: BG: neem and bamboo leaves, ground mist crossing the lane right to left, a faint halo on the street light, slow cloud drift. MID: steam from his plate, bottom right. FX: one moth passes close to the lens.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.3 | POV | The dark lane under the neem and bamboo, shapes only, the far cold street light. Bottom right: the corner of HIS plate on its mat on the verandah floor in the last warm light. |
| P2 | 1.3 to 2.5 | POV | Same view, later: the bamboo leaves have stirred, a thin ground mist crosses the lane. Still nobody. |

**S1-12** · 3.5 s · 0:35.5 to 0:39.0 · Medium, low, long lens
- Camera: DOG. Locked, slow push 1.00 to 1.05. What the sound was
- Action: Only a stray dog. An ordinary thin village dog, not a threat. It has just barked at nothing; it barks once more and lies down again.
- Sound: The same bark, near now, once. A low huff. Crickets.
- Motion: CHAR: the dog's ears, flank breathing, tail. BG: bamboo leaves, straw ends lifting on the stack. FX: thin mist low on the lane, a little dust where it shifts.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.8 | DOG | A thin stray village DOG lying on the dirt lane by the straw stack, already AWAKE: head up, ears pricked, looking away from us down the lane. A little cold light on its back. |
| P2 | 0.8 to 1.6 | DOG | It BARKS once more, mouth open, front legs half up. Nothing is there. |
| P3 | 1.6 to 2.6 | DOG | It LISTENS, mouth shut, one ear turning. Still nothing. It loses interest. |
| P4 | 2.6 to 3.5 | DOG | It SETTLES: head back down on its paws, eyes half shut, tail curled in. |

**S1-13** · 4.0 s · 0:39.0 to 0:43.0 · Close up, three quarter
- Camera: FACE-N. Continues the push, 1.12 to 1.18
- Action: Hope is taken away the first time. Same head as the dog bark cut.
- Sound: Crickets come back. The far bird.
- Motion: CHAR: hair strands, the long breath out (shoulders sink 2 px). BG: soft leaves. FX: bulb glow.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.3 | FACE-N | Lips CLOSE. Inner brows settle back down to rest. Eyes still on the lane. |
| P2 | 1.3 to 2.6 | FACE-N | Eyes come DOWN from the lane to his plate. Lids half lowered. |
| P3 | 2.6 to 4.0 | FACE-N | Lids heavy, lips pressed together, mouth corners lower than at rest. A long breath out. Dry eyes. |

**S1-14** · 2.0 s · 0:43.0 to 0:45.0 · Medium wide, floor camera
- Camera: SIDE, medium wide. Pull back 1.10 to 1.00 (the reverse of the key frame push)
- Action: The wait, later. Same frame as the key frame, a different pose.
- Sound: One low held note enters (esraj or bansuri, no melody).
- Motion: CHAR: slow breathing, pallu edge. FX: the last thread of steam, moth shadow in a new place, bulb glow. BG: leaves, mist a little thicker than before. FG: the post, parallax.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 2.0 | SIDE | Same frame as the key frame: AMMA's head now BOWED, shoulders lower, hands slack in her lap. Both plates on its woven mat on the raised cement verandah floor, only a thin thread of steam left. |

**S1-15** · 2.5 s · 0:45.0 to 0:47.5 · Close, floor level
- Camera: P2. Locked; the two states dissolve over 1 s
- Action: Time passes in two drawings: the food goes cold.
- Sound: The held note. Crickets.
- Motion: FX: steam thinning to nothing across the dissolve, the moth shadow moved, dust. BG: bamboo, mist. Time is told by what stops moving.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | P2 | HIS plate on its woven mat on the raised cement verandah floor. STEAM THIN: one faint thread. The moth shadow on the wall has moved. |
| P2 | 1.2 to 2.5 | P2 | STEAM NONE. The dal has a dull skin, the roti edge has curled. Cold. |

### Night: she goes in (0:47.5)

**S1-16** · 2.5 s · 0:47.5 to 0:50.0 · Insert, top shot
- Camera: TOP. Slow pull 1.10 to 1.00
- Action: She gives up for tonight and takes her own plate.
- Sound: Bangles. Steel lifting off the mat.
- Motion: CHAR: her hands, bangles. FX: no steam now (its absence is the point), a moth shadow, the light oval breathing.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | TOP | Both plates COLD on the two mats, no steam, both untouched. Her knees at the right edge. |
| P2 | 1.2 to 2.5 | TOP | Her two hands take hold of HER plate (right half) and lift it a finger's width. HIS plate stays. |

**S1-17** · 4.0 s · 0:50.0 to 0:54.0 · Wide, whole verandah
- Camera: WIDE. Locked wide, slow push 1.00 to 1.06. Full figure, so the rising is seen
- Action: An old woman gets up from the floor with a plate in her hands. Slow, practised.
- Sound: Cloth, a small breath of effort, bangles.
- Motion: CHAR: the whole rising (drawn states), saree fall settling after each state. FX: moths at the bulb, glow. BG: tin roof still, neem leaves at the top left, mist in the gap on the left.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | WIDE | AMMA seated on HER mat by the door, her plate now in both hands at her chest. HIS plate on its mat to the left, by the post, on the verandah floor. |
| P2 | 1.0 to 2.0 | WIDE | HALF RISEN: one knee up, her left hand pressing on the wall for support, the plate held level in her right. |
| P3 | 2.0 to 3.0 | WIDE | STANDING, back a little bent, plate at her waist, turned right toward the door. Her mat is bare now. |
| P4 | 3.0 to 4.0 | WIDE | One step: she is ON THE THRESHOLD, back to us, a hand on the door frame. Behind her on the verandah: her bare mat, HIS mat with the full cold plate. |

**S1-18** · 3.5 s · 0:54.0 to 0:57.5 · Medium close, low angle
- Camera: LOW. Push 1.00 to 1.10 onto her face
- Action: The long look back at his plate. The end of her night.
- Sound: The held note. No crickets under the look.
- Motion: CHAR: the head turn (drawn), hair strands, pallu edge. BG: warm room light steady behind her. FX: one moth near the bulb at the top of frame, glow.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | LOW | AMMA on the threshold seen from behind and below: her back, the bun, her own plate held at her side, the lit room beyond. |
| P2 | 1.0 to 2.0 | LOW | Her head TURNS back over her left shoulder: profile, eyes not yet down. |
| P3 | 2.0 to 3.5 | LOW | LOOK BACK, face three quarter in the warm bulb light, 40% of frame width: eyes down left on his plate, inner brows up, lips pressed, chin a little low. Dry eyes. |

**S1-19** · 3.5 s · 0:57.5 to 1:01.0 · Wide, whole verandah
- Camera: WIDE. Locked. The door is the only thing that moves
- Action: The door closes in four states. The bulb stays on. His plate stays out.
- Sound: Hinge, wood on wood. The note holds.
- Motion: MID: the door, the wedge of light narrowing on the floor. FX: moths, glow breathing. BG: leaves, mist entering from the left. CHAR: her shadow leaving the floor.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.9 | WIDE | AMMA inside the doorway, a dark shape against the room light, pulling the door toward her. HIS plate on its mat on the verandah, left. |
| P2 | 0.9 to 1.7 | WIDE | Door HALF closed: her hand on its edge, a sliver of her saree. The wedge of room light on the floor narrows. |
| P3 | 1.7 to 2.6 | WIDE | Door a hand's width from shut: a THIN WEDGE of light. The bulb, two mats, one plate. |
| P4 | 2.6 to 3.5 | WIDE | Door SHUT, a hair of light at its edge. Only the bulb's pool now: her bare mat, HIS mat and plate by the post on the verandah, the dark gap on the left. |

**S1-20** · 1.5 s · 1:01.0 to 1:02.5 · Very close
- Camera: LATCH. Locked
- Action: She bolts the door from inside. Her night is over.
- Sound: An iron bolt sliding home. The chain ticks against the wood.
- Motion: MID: the chain latch swinging and settling (the chain is its own whole layer, 2 drawn states and a small swing). FX: the hair of light going out, a moth shadow passing.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.7 | LATCH | The door's edge, a hair of warm room light in the gap, the iron chain latch hanging on the outside. |
| P2 | 0.7 to 1.5 | LATCH | The gap goes DARK as the bolt slides across inside. The chain outside trembles from the knock. |

**S1-21** · 2.5 s · 1:02.5 to 1:05.0 · High three quarter
- Camera: HIGH. Pull back 1.15 to 1.00
- Action: Nothing. One warm light awake in a sleeping village.
- Sound: Crickets carry on. One far cough from a dark house: they are near enough to hear. No drop to silence, no sting.
- Motion: FX: the pool of light breathing, moths as two specks, ground mist drifting across the lane. BG: leaves on neem and bamboo, straw ends, slow cloud drift, the street light steady. FG: the bamboo spray swaying.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 2.5 | HIGH | Her small pool of warm light upper right: the plate on its mat on the verandah, two mats, the shut door. Left two thirds: the lane, straw stack, locked house, pole, the far cold light. With a horizon. |

### Night: the hand (1:05.0)

**S1-22** · 2.5 s · 1:05.0 to 1:07.5 · Close, floor level
- Camera: P2. Push 1.00 to 1.08
- Action: The frame is empty first. Then someone is there. Unhurried.
- Sound: One near cricket stops. Cloth.
- Motion: BG: bamboo leaves, mist in the gap. FG: the post, parallax. FX: bulb glow, dust. CHAR: the fingers come no faster than the mist drifts.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | P2 | HIS cold plate on its mat, nobody. The post, the dark gap on the left. EMPTY of any hand. |
| P2 | 1.2 to 2.5 | P2 | From behind the post, low, at the LEFT edge: fingertips and the edge of a sleeve come out of the dark, still in shadow. |

**S1-23** · 1.5 s · 1:07.5 to 1:09.0 · Very close
- Camera: HAND. Tracks right with the wrist, 3%
- Action: A working man's hand. Ordinary, not a ghost, not a thief.
- Sound: Cloth on wood.
- Motion: CHAR: the wrist travelling, the frayed cuff threads trembling. FX: dust in the first warm light. FG: the post edge, parallax.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | HAND | Close on the wrist and forearm passing the post into the first warm light: a frayed cotton cuff, dust on the knuckles, short clean nails. No plate in frame yet. |

**S1-24** · 4.0 s · 1:09.0 to 1:13.0 · Very close
- Camera: HAND. Push 1.00 to 1.10. HARD CUT TO BLACK on the touch
- Action: The pause, like asking leave. Then the touch.
- Sound: The note ends on the touch.
- Motion: CHAR: the hand (drawn states), a small tremor in the hover. FX: dust in the light, glow breathing, his shadow sliding onto the mat ahead of the hand. Nothing else moves.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | HAND | The hand, palm down, enters from the left and reaches the edge of HIS plate on its mat. Warm light on the fingers. |
| P2 | 1.0 to 2.2 | HAND | HOVER: the hand stops a finger's height above the roti, fingers a little curled. It does not take. |
| P3 | 2.2 to 3.2 | HAND | The fingers draw BACK a hair, the hand lowers and turns a little, like a man asking leave. |
| P4 | 3.2 to 4.0 | HAND | TOUCH: two fingertips come to rest on the steel rim. |

**S1-25** · 3.0 s · 1:13.0 to 1:16.0 · BLACK
- Camera: Black. Do not shorten. Fade up 12 frames into the next cut
- Action: Black.
- Sound: A steel plate turned on cement, small. 1 s silence. A far rooster, morning birds fade in.
- Motion: None. Black, sound only.

### Morning: the empty plate (1:16.0)

**S1-26** · 3.5 s · 1:16.0 to 1:19.5 · Close, floor level
- Camera: P2, the same frame as the hand cut, in daylight. Push 1.00 to 1.08
- Action: The plate is empty. Someone kind ate here: it is wiped clean and set straight.
- Sound: Morning birds. A sparrow chirps close.
- Motion: CHAR: the sparrow (hops, pecks, flies). FX: gold mist drifting where the dark was, dust in the first sun, morning light warming across the cut. BG: bamboo leaves. FG: the post, parallax.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | P2 | Same frame, MORNING: HIS plate EMPTY, wiped clean, set straight on its woven mat on the raised cement verandah floor, the lota moved and drunk. Pale gold mist where the dark was. |
| P2 | 1.5 to 2.6 | P2 | A SPARROW has landed on the mat beside the plate and pecks one grain of rice. |
| P3 | 2.6 to 3.5 | P2 | The sparrow FLIES off left, wings open, startled by the rooster. |

**S1-27** · 1.5 s · 1:19.5 to 1:21.0 · Medium
- Camera: ROOSTER. Locked, tiny push
- Action: Morning, said by an animal.
- Sound: The rooster, near. Birds.
- Motion: CHAR: the rooster's neck and wattles on the crow, tail feathers. BG: bamboo leaves, straw ends. FX: mist drifting, the sun edge growing on the stack, two small birds crossing the sky.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | ROOSTER | A ROOSTER on top of the rice-straw stack, neck stretched, beak open, crowing. Pale gold mist, bamboo behind. |

**S1-28** · 2.0 s · 1:21.0 to 1:23.0 · Long lens, far
- Camera: PUMP. Locked
- Action: The village is awake thirty metres away, with its back to her.
- Sound: Hand pump: iron squeak, water into a steel bucket. A pressure cooker somewhere.
- Motion: CHAR: her arm and the pump handle (2 states), her saree end. FX: water falling and splashing in the bucket, the cooking smoke thread leaning, mist. FG: soft bamboo leaves crossing the lens.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | PUMP | A village WOMAN at the hand pump, BACK TO US, the handle up at the top of its stroke, a steel bucket under the spout. |
| P2 | 1.0 to 2.0 | PUMP | Handle DOWN, water falling into the bucket. She does not turn round. |

**S1-29** · 3.5 s · 1:23.0 to 1:26.5 · Close detail
- Camera: DOOR, the same frame as the opening cut, in daylight. Push 1.00 to 1.06
- Action: The same door, the other end of the night.
- Sound: Latch, the same creak. Birds.
- Motion: MID: the door (drawn states), sunlight sliding across the wood as it opens. CHAR: hair loose from sleep, saree edge. FX: dust in the sun, the pale bulb steady. BG: neem leaf shadows moving on the wall.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.7 | DOOR | MORNING. Door CLOSED, sun on the wood, the bulb still on and pale. |
| P2 | 0.7 to 1.4 | DOOR | Door AJAR: her hand on its edge. |
| P3 | 1.4 to 2.4 | DOOR | Door OPEN: AMMA in the doorway, hair a little loose from sleep, squinting out at the morning, not looking down yet. |
| P4 | 2.4 to 3.5 | DOOR | She steps to the threshold edge and STOPS, one hand on the door frame, head starting to tip down. |

**S1-30** · 2.5 s · 1:26.5 to 1:29.0 · Close up, low angle
- Camera: FACE-LOW. Push 1.00 to 1.06
- Action: She sees it. Head locked, features only.
- Sound: Birds. No music.
- Motion: CHAR: hair strands in the morning breeze, a blink before the eyes drop. BG: the dark doorway, still. FX: leaf shadows moving on her shoulder, light rising.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.8 | FACE-LOW | REST, morning: inner brow ends slightly up, eyes ahead at the lane, lids heavy, mouth closed with corners slightly down. |
| P2 | 0.8 to 1.6 | FACE-LOW | Eyes DROP down left, to the floor by the post. |
| P3 | 1.6 to 2.5 | FACE-LOW | SEEN: lids lift, brows rise a little, lips part a hair. A small stillness. |

**S1-31** · 2.5 s · 1:29.0 to 1:31.5 · Insert, top shot
- Camera: TOP, the same layout as the night overhead. Push 1.00 to 1.10
- Action: Her view. The rhyme of the hook image: last night two full plates, now one empty.
- Sound: Birds.
- Motion: FX: leaf shadows moving across the floor and the empty plate, a glint sliding on the steel as the light rises. CHAR: her toes, saree hem at the right edge.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 2.5 | TOP | MORNING overhead: HER mat bare (right half). On HIS mat (left half) the plate EMPTY, clean, set straight, the lota beside it. Her toes at the right edge. |

**S1-32** · 1.5 s · 1:31.5 to 1:33.0 · Very close
- Camera: HAND, the night hand frame in daylight. Push 1.00 to 1.06
- Action: He drank the water too.
- Sound: Birds.
- Motion: FX: the drop on the lip swelling and falling, the glint on the steel, leaf shadows. MID: the wet ring drying at its edge.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | HAND | HIS steel LOTA on the mat beside the clean plate rim: empty, one drop on its lip, a wet ring on the weave where it stood before. |

**S1-33** · 5.5 s · 1:33.0 to 1:38.5 · Close up, low angle
- Camera: FACE-LOW. Continues the push, 1.06 to 1.18
- Action: 'Usne khaya.' The smile arrives in order: cheeks, then mouth. Real and small, the old sadness still under it. No tears.
- Sound: Birds. In the last 1 s a bicycle tick starts, far off.
- Motion: CHAR: hair strands, saree edge, the breath in. FX: leaf shadows on her shoulder, sunlight a little stronger by the end. BG: still.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.8 | FACE-LOW | Lips close. LOWER LIDS push up, cheeks lift. No smile on the mouth yet. Eyes on the plate. |
| P2 | 1.8 to 3.6 | FACE-LOW | MOUTH CORNERS RISE: a small closed smile, crinkle at the eye corners, inner brows still slightly up. |
| P3 | 3.6 to 5.5 | FACE-LOW | The smile held through a slow BLINK: eyes closed, smiling, a breath in through the nose. |

### Morning: the milkman (1:38.5)

**S1-34** · 3.0 s · 1:38.5 to 1:41.5 · Medium wide, full figure
- Camera: ARRIVE. Locked; he walks from deep right toward frame left, where her verandah is
- Action: The MILKMAN comes up the lane from the fields, walking his bicycle. About 50, kurta, gamchha, a milk can on the handle. On his own business.
- Sound: Bicycle tick, the milk can knocking, chappals on dirt.
- Motion: CHAR: his walk (2 mid-step poses, his layer sliding), the milk can swinging, gamchha end. FX: mist parting round him, dust at his feet. BG: crop tops and palmyra leaves, a bird crossing. MID: wheel spokes turning.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.4 | ARRIVE | The MILKMAN small in the mist on the right, walking his bicycle LEFT along the lane, milk can hanging from the handle, eyes on the road. |
| P2 | 1.4 to 3.0 | ARRIVE | Nearer and further left, mid step, full figure: his eyes have gone LEFT to the verandah corner at the frame edge. His step slows, it does not stop. |

**S1-35** · 2.0 s · 1:41.5 to 1:43.5 · Low, lane level
- Camera: WHEEL. Pans left 5% with the wheel
- Action: He does not stop. He has seen the plate.
- Sound: Tick, tick. Chappals on dirt.
- Motion: FG: the wheel turning, spokes flashing, his feet. MID: the plate and verandah holding still behind (the camera pans with the wheel). FX: dust from the tyre, mist. BG: leaf shadows on the wall.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.0 | WHEEL | The bicycle wheel and his chappal feet walking it, right of centre, moving left. Behind, sharp: the empty plate on its mat on the verandah floor. |
| P2 | 1.0 to 2.0 | WHEEL | Wheel now left of centre, a foot mid step. The empty plate sits exactly between the spokes and the frame edge. |

**S1-36** · 2.5 s · 1:43.5 to 1:46.0 · Medium wide, over the shoulder
- Camera: OTS. Push 1.00 to 1.06 past his shoulder toward her. The geography: him, the plate, her
- Action: He has passed her door. He looks back.
- Sound: The tick slows.
- Motion: FG: his shoulder layer drifting left with parallax, the milk can swinging. CHAR: her head lifting (2 states), saree edge. BG: the far walker's back moving away, mist, a bird. FX: leaf shadows on the verandah.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | OTS | His BACK on the left third: shoulder, ear, gamchha, milk can. AMMA small in her doorway on the right third, smiling at the floor. The empty plate on its mat on the verandah between them. |
| P2 | 1.2 to 2.5 | OTS | His head TURNS back to the right, profile. Amma's head has come up to him, the smile still on. |

**S1-37** · 4.5 s · 1:46.0 to 1:50.5 · Medium close up
- Camera: V-FACE. Slow push 1.00 to 1.06. He looks screen right, she looks screen left
- Action: His face: tired, ordinary, a little pity. Not cruel, not a villain. He says it the way you tell someone the bus has gone. P1 to P3 are one head, features only; P4 is a new head drawing (the turn away).
- Dialogue: **VILLAGER (tired, a little pity): Bees saal ho gaye, Amma.**
- Sound: Line from 1.6 to 3.6 s. The bicycle tick slows almost to nothing; he never fully stops.
- Motion: CHAR: mouth shapes on the line, gamchha end and hair in the breeze, a swallow. BG: mist drifting behind him, bamboo leaves, soft. FX: morning light on one side of his face.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 0.9 | V-FACE | The MILKMAN's face, three quarter, about 50, stubble, gamchha on the shoulder: eyes DOWN on the empty plate, brows drawn a little together, mouth closed. |
| P2 | 0.9 to 1.6 | V-FACE | Eyes LIFT to her. Brows ease, the inner ends up a little: he is sorry for her. A breath in. |
| P3 | 1.6 to 3.6 | V-FACE | He SPEAKS, mouth open on 'Amma', chin tipped toward her, eyes soft and tired. |
| P4 | 3.6 to 4.5 | V-FACE | NEW HEAD: turned a little away from her, toward screen left, mouth closed, eyes down. He is already going. |

**S1-38** · 4.5 s · 1:50.5 to 1:55.0 · Tightest close up
- Camera: FACE-FRONT. Push 1.00 to 1.08. His second sentence plays OFF SCREEN over her face
- Action: The line lands on her. Head locked, features only.
- Dialogue: **VILLAGER (off screen): Mare hue laut ke nahi aate.**
- Sound: Line from 0.3 to 2.6 s. Then only the bicycle tick, moving away left.
- Motion: CHAR: hair strands only, breath held. FX: leaf shadows slow on the wall behind. Keep everything else quiet: the eyes own the frame.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | FACE-FRONT | The small smile STILL THERE, eyes turned left on him, inner brows slightly up. |
| P2 | 1.5 to 2.8 | FACE-FRONT | A BLINK of not understanding: brows up a hair, the smile unchanged but no longer alive. |
| P3 | 2.8 to 4.5 | FACE-FRONT | The smile STIFF: mouth corners still up, lips tight, the light gone out of the eyes (lids a hair lower). |

**S1-39** · 3.0 s · 1:55.0 to 1:58.0 · Wide, her view
- Camera: POV, the night lane frame in morning light. Slow push 1.00 to 1.05
- Action: He goes on toward the village. He does not look back again.
- Sound: Bicycle tick fading left. Birds go on, uncaring.
- Motion: CHAR: his back getting smaller (layer sliding and shrinking), the wheel. FX: mist closing behind him. BG: bamboo and neem leaves, cooking smoke far off, birds crossing. MID: leaf shadows on the plate corner.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.5 | POV | MORNING, her view down the lane: the MILKMAN's back, walking his bicycle away past the bamboo. Bottom right: the corner of HIS mat and the empty plate on the verandah floor. |
| P2 | 1.5 to 3.0 | POV | He is SMALL now, passing the locked house, half lost in the mist. The lane empty behind him. |

**S1-40** · 6.5 s · 1:58.0 to 2:04.5 · Tightest close up
- Camera: FACE-FRONT. Continues the push, 1.08 to 1.20, stops 1.5 s before the cut. THE HOLD
- Action: The smile goes, in the order it came, reversed. Hope is taken away the second time. She does not answer. Dry eyes.
- Sound: At 4.5 s the night note returns, a second note under it.
- Motion: CHAR: hair strands, one slow breath out as the eyes lower, a swallow at the throat. FX: leaf shadows, the light steady now. Nothing else: this is the hold.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.2 | FACE-FRONT | REUSE of S1-38 P3 (no new drawing): the stiff smile, eyes left where he was. |
| P2 | 1.2 to 3.0 | FACE-FRONT | Mouth corners SINK to level. Eyes still left. |
| P3 | 3.0 to 4.8 | FACE-FRONT | CHEEKS DROP, inner brows pull up and together. The folds beside the mouth deepen. |
| P4 | 4.8 to 6.5 | FACE-FRONT | Eyes LOWER to the plate on the floor, lips press together, chin pushed up. Holding it in. Dry eyes, no wet shine. |

**S1-41** · 2.0 s · 2:04.5 to 2:06.5 · Close, floor level
- Camera: P2. Slow push 1.00 to 1.05
- Action: The same empty plate. A minute ago it was an answer.
- Sound: The two notes. Birds.
- Motion: FX: leaf shadows crossing the empty plate, mist thinning. BG: bamboo leaves. FG: the post, parallax. The sparrow does not come back.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 2.0 | P2 | REUSE of S1-26 P1 (no new drawing): the empty plate, clean, set straight on its mat on the verandah floor. |

### Title (2:06.5)

**S1-42** · 8.0 s · 2:06.5 to 2:14.5 · Medium wide pulling to wide
- Camera: SIDE, the key frame's angle in morning light. ONE straight pull back 3.0 to 1.0 through three nested drawings (medium wide inside mid inside wide), no dissolve between angles. Title from 5.5 s
- Action: She stands where she is. The village wakes thirty metres away and nobody looks. TITLE: DO THALIYAN.
- Sound: The theme opens in full for the first time. Birds under.
- Motion: FG, MID, BG: the three nested plates pull back at different rates (true parallax). CHAR: saree edge, her stillness. FX: mist over the gap, cooking smoke thread, the sun edge growing on the tin roof. BG: birds crossing, slow cloud drift, the milkman tiny and going, the pump woman's arm.

| Panel | Time | BG | Draw |
|---|---|---|---|
| P1 | 0.0 to 1.8 | SIDE | MEDIUM WIDE, the exact key frame in morning light: two empty mats, HIS empty plate on its mat, the post. AMMA standing in the door at the right edge, head a little bowed, shoulders dropped. |
| P2 | 1.8 to 3.8 | SIDE | MID, same angle, wider: the whole verandah, the tin roof, the bulb still on, the neem. Amma full figure in the doorway, 35% of frame height. |
| P3 | 3.8 to 5.5 | SIDE | WIDE, same angle: house on the right third, Amma 15% of frame height. The lane runs left and OUT of frame through the gap: bamboo, straw stack, locked house, pole, roof corners, cooking smoke, a woman at a hand pump with her back turned, the villager tiny, going away. |
| P4 | 5.5 to 8.0 | SIDE | Same WIDE with the TITLE: 'DO THALIYAN' in wide spaced Latin capitals in the pale sky above the gap. A bird crosses. Hold. |

## 6. Check against the known failures

| Failure | Where it is fixed |
|---|---|
| Plate in the yard (old S1-08) | S1-17, S1-19 (WIDE: verandah front), S1-18 (look back), S1-21 (plate on its mat on the verandah) |
| Hand touching from frame one | S1-22 P1 empty, P2 fingertips; S1-23 wrist; S1-24 reach, hover, draw back, touch |
| Key frame barely moves | S1-06 four states on a 16:9 drawing, S1-14 returns to it |
| Eyes to the lane | S1-10 P1 to P4, answered by S1-11 and S1-12, undone in S1-13 |
| Smile arriving | S1-30 P1 to P3 (sees), S1-33 P1 to P3 (cheeks, mouth, blink) |
| Smile going | S1-38 P1 to P3 (still, blink, stiff), S1-40 P2 to P4 (corners, cheeks and brows, eyes down) |
| Door never moves | S1-01 (3 states), S1-19 (4 states) and S1-20, S1-29 (4 states) |
| Steam never thins | S1-07 full, S1-15 thin and none; S1-14 a last thread on the wide |
| Ending a dissolve | S1-42: three nested sizes from one angle, one pull back |
| Milkman faceless, dog only heard, details missing | S1-34, S1-35, S1-36, S1-37, S1-39; S1-12; S1-08, S1-09, S1-20, S1-27, S1-28, S1-32 |

## 7. For Sourabh to decide

1. **Length.** 2:14.5 with the hand at 1:06.2. If it feels long on the animatic, the first cuts to drop are
   S1-08 (moths), S1-09 (hands), S1-28 (hand pump) and S1-35 (wheel): 9 s, no beat lost.
2. **Opening order.** Plates first (this board) or morning first (option C in the hook research). My call: cut this
   board first, then try C from the same drawings before any final art.
3. **The line split** across two cuts (second sentence over her face). If the voice take reads better unbroken,
   S1-37 takes the whole line and S1-38 starts on the silence.
4. **The milkman's face.** Showing it risks making him the villain of the scene; the brief in S1-37 is written against
   that (pity first, then the words). If the drawing comes out hard or mocking, redraw it; do not hide him again.

## 8. Grid plan

- **4x2 grid** (8 panels): 4 columns by 2 rows on the 3:1 canvas we already use (2172 x 724). Each cell is 3:2;
  compose inside the middle 16:9 band of the cell and crop to it. Used for action, props and wide frames.
- **2x2 grid** (4 panels): on the 16:9 canvas (1672 x 941). Each cell is exactly 16:9, about twice the size of a
  4x2 cell. Used only for big faces, where the expression must read.
- Every grid shares one light (night or morning) and one kind of place. Inside a grid, panels with the same BG code
  are the same camera: say 'same background, only the character or prop changes' in the prompt, and for face grids
  'same head, same size, same place in all cells, only eyes, brows and mouth change'.
- Attach `amma-face-master.png` to every grid with Amma and `anchor-lane.png` to every grid with the place.
- Cell order is reading order: top row left to right, then the bottom row.
- **Heads that span two grids** (night face G08 then G09; morning low face G14 then G15; morning front face G15 then
  G16): generate in that order and attach the earlier grid as the head reference, with 'same head as the attached'.
- **Backgrounds used night and morning** (DOOR, TOP, P2, SIDE, POV, HAND): draw the night grid first (G01 to G06),
  then attach it to the morning grid (G10, G11, G12) with 'same camera and layout, morning light'. Otherwise
  'drawn once' will not hold and the rhymes will not line up.

| Grid | Layout | Look (shared location and light) | Cells in order |
|---|---|---|---|
| **G01** | 4x2 | Night, door and threshold: closed, ajar, open; her with the two plates; the look back | 01-P1, 01-P2, 01-P3, 02-P1, 02-P2, 02-P3, 18-P1, 18-P2 |
| **G02** | 4x2 | Night, overhead: the two mats and plates, hands setting them, later cold | 03-P1, 03-P2, 03-P3, 03-P4, 05-P1, 05-P2, 16-P1, 16-P2 |
| **G03** | 4x2 | Night, floor at his mat: the turn, steam full, thin, none, the hand arriving | 04-P1, 04-P2, 04-P3, 07-P1, 15-P1, 15-P2, 22-P1, 22-P2 |
| **G04** | 4x2 | Night, the key frame and the dark: side-on master, her view of the lane, the high three quarter | 06-P1, 06-P2, 06-P3, 06-P4, 11-P1, 11-P2, 14-P1, 21-P1 |
| **G05** | 4x2 | Night, whole verandah front: she rises, the door closes | 17-P1, 17-P2, 17-P3, 17-P4, 19-P1, 19-P2, 19-P3, 19-P4 |
| **G06** | 4x2 | Night, hands close: her hands in her lap, the stranger's wrist and hand at the plate | 09-P1, 09-P2, 09-P3, 23-P1, 24-P1, 24-P2, 24-P3, 24-P4 |
| **G07** | 4x2 | Night, the small things: moths at the bulb, the stray dog in the lane, the door latch | 08-P1, 08-P2, 12-P1, 12-P2, 12-P3, 12-P4, 20-P1, 20-P2 |
| **G08** | 2x2 | Night, big face: the dog bark, hope rising (4 states of one head) | 10-P1, 10-P2, 10-P3, 10-P4 |
| **G09** | 2x2 | Night, big face: hope fading (3 states of the same head) and the look back at the door | 13-P1, 13-P2, 13-P3, 18-P3 |
| **G10** | 4x2 | Morning, close on the verandah: the empty plate and the sparrow, the door opening, the overhead | 26-P1, 26-P2, 26-P3, 29-P1, 29-P2, 29-P3, 29-P4, 31-P1 |
| **G11** | 4x2 | Morning, the village wakes: rooster, the drunk lota, the bicycle wheel, the pull back in three sizes and the title frame | 27-P1, 32-P1, 35-P1, 35-P2, 42-P1, 42-P2, 42-P3, 42-P4 |
| **G12** | 4x2 | Morning, the milkman and the lane: he arrives, over his shoulder, he goes away; the woman at the hand pump | 28-P1, 28-P2, 34-P1, 34-P2, 36-P1, 36-P2, 39-P1, 39-P2 |
| **G13** | 2x2 | Morning, the milkman's face: sees the plate, looks at her, speaks (3 states of one head), then the turn away | 37-P1, 37-P2, 37-P3, 37-P4 |
| **G14** | 2x2 | Morning, big face from low: she sees the plate, the smile starts (one head) | 30-P1, 30-P2, 30-P3, 33-P1 |
| **G15** | 2x2 | Morning, big face: the smile complete (low head, 2 states), then the line lands (front head, 2 states) | 33-P2, 33-P3, 38-P1, 38-P2 |
| **G16** | 2x2 | Morning, tightest face: the smile goes (4 states of one head) | 38-P3, 40-P2, 40-P3, 40-P4 |

**Total: 16 images** (10 grids of 4x2 = 80 panels, 6 grids of 2x2 = 24 panels) for 104 new drawings. 2 panels reuse a drawing (S1-40 P1, S1-41). No cell is empty.

Suggested order: G02 and G03 first (the two plates, his plate, the hand: they answer Sourabh's first two notes), then
G04 (key frame), then the face grids (G08, G09, G13 to G16), then the rest.

## 9. Motion plan (nothing is a still picture)

Every cut carries its camera move, its drawn states, and at least two ambient motions on different layers (its Motion
line). All of it is gentle: slow, small, believable. Nothing here may read as horror.

**Layers to draw final art in** (so each can move on its own; a background is never baked together with what moves):

| Layer | What is on it | How it moves |
|---|---|---|
| FG | The post, a bamboo spray, the milkman's shoulder or wheel, a plate rim in front | Parallax against MID under every push or track (moves 1.5 to 2x the camera) |
| MID | The verandah, mats, plates, lota, door, wall: the stage | Carries the camera move. Door, plates and props change by drawn states |
| CHAR | Amma, the milkman, the hand, dog, sparrow, rooster | Drawn states, plus the small life below |
| BG | Neem, bamboo, straw stack, locked house, pole and wire, far roofs, sky | Slower parallax (0.5x), leaves and mist |
| FX | Steam, mist, dust, moths and their shadows, light | Separate transparent layers over the art, never painted into it |

**The ambient kit** (each is one small reusable piece, built once):

| Motion | Layer | Where | How much |
|---|---|---|---|
| Neem and bamboo leaves in a light breeze | BG, FG spray | Every exterior frame with trees | Leaf clusters cut out as whole separate layers over a clean plate, each swaying 2 to 4 px at 1080p, 3 to 5 s cycles, out of phase; never a bend or skew of part of the painting |
| Saree edge, pallu and loose hair strands | CHAR | Every Amma frame | Drawn as 2 to 3 hair and hem states per head, crossfaded slowly. No part warps of the still (house rule) |
| Breathing, blinks | CHAR | Every held face and figure | Breathing = the whole character layer rising 1 to 2 px over 4 s (or 2 drawn states), never a stretch of the chest; a blink every 4 to 6 s, drawn |
| Steam | FX | Both plates while hot | 3 to 4 drawn steam shapes looped and drifting up; full, then thin, then none (the particle version read as bars of light: do not reuse it) |
| Ground mist | FX | Night lane, all morning wides | One wide soft plate drifting 6 to 10 px per second; stronger than cut 1, where nobody saw it |
| Moths and their shadows | FX | Bulb frames and any frame with the bulb | 2 sprites on slow loops; a soft shadow crossing the wall or floor now and then |
| Bulb glow breathing | FX | All night frames with the bulb pool | Brightness 2 to 3% over 5 to 7 s, smooth sine. Never a flicker, never a dropout |
| Dust in the light | FX | Bulb pool at night, sun shafts in the morning | A few slow specks, only inside the light |
| Far street light | BG | Lane frames at night | Steady, a faint halo; bamboo leaves cross it |
| Cloud and sky drift | BG | High view, title wide | Very slow slide, 1 to 2 px per second |
| Morning light rising | FX | Across the whole morning | Each morning cut a little warmer and brighter than the one before; inside the pull back, the sun edge grows on the roof |
| Birds crossing, smoke thread | BG | Morning wides, the title frame | One or two birds per wide; the cooking smoke leans with the breeze |

**Guards (gentle mystery, never horror):** the bulb never flickers; nothing moves in the dark except leaves, mist and
the dog; no wind gusts, no banging door, no sudden shadow; the hand moves slower than anything else in the scene; moth
shadows stay small and soft. On the faces, ambient motion stops mattering: hair and breath only, so the eyes own the frame.

