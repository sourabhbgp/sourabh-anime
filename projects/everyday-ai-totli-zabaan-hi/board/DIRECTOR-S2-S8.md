# Scenes 2 to 8: director's plan (2026-11-03, planning only, nothing drawn)

Cuts are in `cuts.json` and `konte.json` (ids S2-01 to S8-05, each with its `scene`). Scene 1 is untouched. No audio
exists yet. Times come from the rough-board rules (about 2.5 Hindi words per second plus 0.5 s, emotional holds of 3 s
or more, process beats short), and the audio will be built to this board. Scenes 2 to 8 run **139.1 s over 56 cuts**.
The reel so far is **162.9 s** (2:43) before Scene 9's narrator. Cutting is Sourabh's call; the trim candidates are listed at the end.
Art: **33 ChatGPT images** for 96 drawings (plan in `cuts.json` `art_plan_s2_s8`).

## The spine: Scene 1's frames come back, answered

Scene 1 set up a handful of framings. Scenes 2 to 8 reuse them so the viewer feels each change without being told
(callback, payoff shot, structural echo: [wolfcrow on visual callbacks](https://wolfcrow.com/?p=68251),
[beverlyboy: payoff shot](https://beverlyboy.com/filmmaking/what-is-payoff-shot-as-visual-metaphor),
[melies.co: repetition pattern](https://melies.co/cinematic-techniques/composition/repetition-pattern)).

| Frame (Scene 1) | Comes back as | What changed |
|---|---|---|
| S1-07F floor, his still sneakers | S2-01 and S2-06: the same tiles, nobody's feet | he is gone; only the tablets are left |
| S1-04/07/12 the spot | S3-02 the spill, S4-06 the empty glass, **S7-03 he sits on the spot** | the spot she patted all day is filled |
| S1-10 hands, his finger slides out | S4-02 the dead bell in her palm; **S6-07 the same framing, roles reversed** (toddler's fist on her finger); S7-04 her sleeping fingers close on his finger and he stays; S8-03 her thumb strokes his hand | taking turns: she held on, he left; he held on, she held on |
| S1-09 her POV, he stands above her talking to his friend | S4-05 the empty doorway; S8-02 he is asleep below her, turned to her | from turned away to turned toward |
| S1-11 the door frame from behind her head | S3-06 and S3-11 he leaves again, light off; S7-01 he comes back in through the same door | the exit reversed |
| S1-13 the top shot, the empty far edge | S8-05: the same top shot with him asleep at that edge, then the camera rises away | empty edge filled |
| (new) S3-05 socket: his RIGHT hand pulls her plug for his charger | S3-09, S4-03, then **S7-02 pulls his charger out to plug her bell back in** | the act undone, plug for plug |

## One line per scene

- **Scene 2 (13.2 s, silent):** Alone, she tries to undo the mess herself and cannot. A few cm decide it.
- **Scene 3 (17.2 s, fast):** In a hurry he takes three things from her without noticing any of them: the water, the bell and the light. Careless, never cruel.
- **Scene 4 (38.6 s, the peak):** Nobody comes. At the bottom she finds the word she has been trying to say, and nobody hears it.
- **Scene 5 (12.0 s):** Still on his phone, he walks past her door, and the house trips him on the thing he forgot.
- **Scene 6 (24.6 s):** The tape shows that "bai" was his first word and the pat was his gesture. She kept his word; he forgot hers.
- **Scene 7 (16.0 s, silent):** He undoes his own act and sits on the spot she patted.
- **Scene 8 (17.5 s, silent):** She wakes to her son beside her. This time her smile does not apologise.

## Floor plans of the new places

**Her room** is Scene 1's room, unchanged (`room_state_s2_s8` in cuts.json). Four things are added:
- **The bell's socket:** low on the head (left) wall above the skirting, between the bed head and the bedside table
  leg, on her LEFT (far) side, so he reaches it from his own side. The bell's unplugged plug has ONE fixed floor spot directly below it.
- **The jug:** a steel water jug on a small table against the back wall beside the plastic chair, out of her reach.
- **The lamp switch:** the bedside lamp's point is switched from the board just inside the door (an Indian wiring
  habit). That is how "light off" happens at the door.
- **Light states:** evening lamp (S2 to S3-07a), night with the lamp on (S3-07b to S3-11a), streetlight only (S4, S7) through the street
  window behind the master camera (the grille shadow across the bed), and warm morning sun through the same window (S8).

**The hall (first floor, 2 AM):**
```
 WEST                                                            EAST
 [front door]  shoe rack     (TV unit, clock above: hands at 2)
 ====================================================================  north wall
        walkway  --->  he walks west to east, toward camera in S5-01/02
 ====================================================================  south wall
                 [HER DOOR, half open, dark]  [STORAGE CUPBOARD, lower   [HIS DOOR]
                                               door ajar, bag corner
                                               sticking out at the floor]
```
The cupboard holds old blankets, suitcases and boxes, with Nani's faded cloth bag at the bottom. It is nowhere near the shoes
(those sit at the front door), so the trip cannot read as "tripped on shoes". His path passes her door first, then the
cupboard. S5-01 sees the whole hall from the east end. S5-02 travels with him past her door.

**His room (2 AM):**
```
 [window + streetlight]   back wall: [ his bed ]  <- he sits on its near edge
 right wall: study table, closed laptop, desk lamp off;  chair with clothes
 left wall: [door, ajar on the dark hall]          floor: the Scene 1 backpack
 camera: the window corner, slightly high (S6-01)
```
The light sources are the phone torch lying face up on the bed (bouncing off the ceiling) and the flip screen's glow.

**The footage (18 years ago):** Nani's courtyard on a summer afternoon (reel six's courtyard sheet for the layout), with a charpai
in the shade. Nani holds the handycam: her voice is the camera's point of view. The toddler sits at picture-LEFT and
pats the seat; young Mummy stands at picture-right. That is Scene 1's master geography with the roles reversed.

## Setups and moves

New setups: EDGE_LOW (S2-02, S2-04), GAP (S2-03), PHONE (S3-04), SOCKET (S3-05, S3-09, S4-03, S7-02), POV_DOOR (S4-05),
PROFILE (S4-07), CLOSE (S4-08, S8-04), CLOSER (S4-09, S4-10), POV_DOWN (S8-02), and in the hall, his room and the footage, all
of their setups. Every other cut reuses a Scene 1 framing. Every camera in her room stays on the window side or on the
line's extension at the foot end, so she is always picture-left. S6-07 keeps S1-10's framing and sides exactly: the toddler sits picture-left in the footage, so his fist is where her palm was and young Mummy's finger comes from where his did (mirrored = roles reversed; a left-right flip would swap sides on the cut from S6-06).

One move per scene, each with a motive:
- **S4-08 slow push-in** (1.00 to 1.12 over 8 s): she fights to speak and we lean in to hear. A held face carries
  real-time vulnerability ([Bilgi on the held crying close-up in *Call Me by Your Name*](https://ftvstudio.bilgi.edu.tr/en/filmcritique/article/call-me-by-your-name/);
  [Gibbs and Pye, *The Long Take*](https://palgrave.com/us/book/9781137585721)). The push stops before "Be...ta. Bai...tho."
  and the size steps up a cut (S4-09), so the breakthrough gets its own picture.
- **S5-02 the camera travels with him** past her door: mid-step keys, cut on motion (continuous movement grammar).
- **S6-02 the dive into the flip screen:** the footage plate is nested in the screen and scales in one wrapper (the S1-02
  mechanism). It mirrors Scene 1's dive into her window.
- **S8-05 the top shot rises away** (1.25 to 1.00): the film's goodbye, as planned for S1-13
  ([filmdaft: overhead](https://filmdaft.com/what-is-an-overhead-shot-in-film-definition-examples/); mono no aware, `docs/research/sad-emotion-visuals.md`).
- **Small motions:** the time cut in S3-07 is a light-only match dissolve inside one fixed master. Her pose does not change, so it
  is not a face-over-face dissolve ([Wikipedia: match dissolve](https://en.wikipedia.org/wiki/Dissolve_(filmmaking)),
  [MasterClass on dissolves for time](https://www.masterclass.com/articles/what-is-a-dissolve-in-filmmaking-how-to-know-when-to-use-a-dissolve-transition)).
  S7-05's sleep is a hard jump cut because the pose changes. The S1-10 few-percent drift returns only on touch (S6-07, S7-04, S8-03),
  never on the dead bell (S4-02).

Other film language, with Scene 1's sources from `DIRECTOR-ANGLES.md`:
- **Empty frames:** S2-01, S2-06, S4-05 and S4-12 are empty shots ([BFI on Ozu](https://www.bfi.org.uk/features/enigmatic-pillow-shots-yasujiro-ozu)).
- **Hands and objects instead of faces:** the socket, the gap, the glass and the hands ([Yamada](https://otakira.com/en/blog/naoko-yamada-silent-voice-director/)).
- **Patient POV with the 4 degree head tilt:** S4-05 and S8-02 ([Essex on POV](https://repository.essex.ac.uk/38351/1/o%27brien%20conversation%2012-4-24.html)).
- **The doorway as a frame he walks out of and back into** ([filmdaft](https://filmdaft.com/what-is-a-frame-within-a-frame/)).
- **S4-12 the night house front:** the dive in, reversed, as a held exterior. It says "nobody heard" without a face.

## The four strongest shots

1. **S4-08 to S4-10: the word comes out.** One held close-up under a slow push: chin trembling, one tear, the broken
   "Ba.. ba.. be.. be..", then her whole face straining. Then a step closer for "Be...ta. Bai...tho." and the silence
   after it, with surprised joy on a wet face. This is the only place in the reel where tears are allowed.
2. **S6-07: the mirror.** S1-10's exact framing with the roles reversed. The toddler's fist closes around young Mummy's finger exactly the way her
   fingers closed around his. It comes straight after he patted the seat beside him: the gesture was his first.
3. **S7-02: plug for plug.** In the S3-05 socket framing, in a shaded torch beam, his own RIGHT hand pulls out his charger and
   puts her bell back. The bell's small light comes on. The turn happens in his hands, with no face and no word.
4. **S8-05: the top shot, filled.** The S1-13 frame with the empty far edge, now with him asleep there and their hands joined. The
   camera rises away. She was alone in this frame at the end of Scene 1.

## Calls made (assumptions stated; Sourabh may overrule)

- **The glass in Scene 4:** the brief's "empty glass" is used. He stands it back on the tray empty in S3-03, and the jug is on the far
  table. The script line "No glass on the tray" is set aside.
- **Her tablet in S4:** she presses one out of the flat strip on the tray. The tablets on the floor are unreachable (Scene 2 showed that).
- **The light off:** the lamp's point is switched at the door (S3-11). No extra lamp beat.
- **Tears:** Mummy cries in Scene 4 only. In S6-10 Beta's eyes fill and brim, but no tear runs (memory and script: tears in
  Scene 4 only). Whether one may run is Sourabh's call.
- **The mirror (S6-07):** read as roles reversed in the same framing, not a left-right flip (a flip would swap sides against S6-03 to S6-08). Sourabh's call if he meant a flip.
- **Readable text:** only the "Sourabh" sticker (S5-06) and the camcorder date stamp (S6). The phone at 2% and 50% shows as a
  battery-icon sliver plus a chirp, never digits. Devanagari on Nani's sticker would be more authentic; Latin is used so it can be read.
- **The footage is greyscale on the board.** Faded colour is a build grade (the board stays pencil, per the rough-board skill).
- **Mummy's look:** every Scene 2 to 8 Mummy is the r8 look (`characters.MUMMY_R8`). No panel with the old face is ever
  uploaded: Scene 1 refs go up face-masked. Her room's chats wait for the r8 test to pass.
- **The tablets stay on the floor** through Scene 8 (nobody in the script picks them up). In S8-05 they lie by his sneakers at the fixed spot.
  Option (his call): he gathers them in Scene 7. It is not in the locked script, so it is not boarded.
- **Party look:** a dark full-sleeve shirt with the sleeves rolled, dark jeans and white sneakers, unchanged from S3-08 to S8. The earbuds are out
  and the phone is in his pocket from S7 on, so nothing is in his hands but hers.

## Art: 33 images (detail in `cuts.json` `art_plan_s2_s8`)

| Chat | Images | Contents |
|---|---|---|
| C: his room and the footage | 6 | C1 new cast sheet (Beta party, Beta asleep, young Mummy 26, toddler 2), 2 grids (his room, footage), 3 edit images |
| B: the hall | 5 | 1 empty-hall anchor 2x2, 2 cast grids, 2 edit images |
| A-day: her room, evening and morning (S2, S3, S8) | 12 | 1 MUMMY_R8 face sheet (8 faces), 2 new-setup grids, 9 edit images |
| A-night: her room at night (S4, S7) | 10 | 1 new-setup grid (the emotional faces), 9 edit images |

- **Packing:** new setups go 4 to a 2x2 grid. Same-framing keys are edits of their approved master, each image returning 2 to 4 cells
  with at most two framing attachments. About 7 more images are budgeted for fixes (about 40 in all: one Plus day, or two days split C+B+A-day / A-night).
- **Order:** C1 first (the party look is needed everywhere). B and C can run in parallel because they need no Mummy face. A-day
  waits for the r8 test, and A-night follows A-day (it chains from S3-09a and S3-11c).
- **Uploads:** approved Scene 1 panels without her face (S1-07Fb, S1-10e, S1-09b, frames/S1-02) go up as they are. Masked copies
  (`refs/masked/`, her head painted flat grey) carry the room and camera. `refs/mummy-r8.png` and the face sheet carry her
  identity. brand `mummy-saree-sheet`, `beta19-kurta-costume-sheet`, `mummy-young-sheet` (direction only) and the nani
  courtyard sheet are used for the new cast and the footage.
- **Guardrail risk** (the r8 refusal): the tablet panels (S4-06, S4-07) and the crying panels (S4-08) go in separate
  images, with trigger-safe words. Stop on a refusal.

## Trim candidates (not cut; Sourabh decides)

S2-05 or S2-06 (2.5 s or 1.2 s), S3-07 as a straight cut (1.0 s), S4-01 to 2.0 s, S4-12 (2.5 s), S6-04 folded into S6-03
(about 1 s), S6-09 (1.2 s). Taking them all saves about 9 s.
