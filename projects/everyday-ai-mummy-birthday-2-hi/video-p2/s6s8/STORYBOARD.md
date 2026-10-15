# Part 2, S6 / S7 new opening / S8: the crash, the door, the kaju katli (STORY v7)

Director: 2026-10-07. Source: the "STORY v7 THE CRASH" block in `../../script-roman.txt` (S6 NEW, S7 changed opening,
S8 SHORT) plus S9 v2. Decided by Sourabh: the crash is in the HALL outside her door. Art looked at: S7 v5 render, S9 v3
render, S5 v2 end, `p2s1-hall-up`, `p2s7-stepback`, `p2s7-door-v4`, `p2s7-palm-v4`, `p2s9-spoon`, `p2s2-switch2`.
P2 = this project, A = `media/art/`.

Rules for every shot: characters about half the frame, room visible; one whole-panel push per shot, sine.inOut, at or
under 1.10; pose changes are separate drawn panels or masked edits joined by a hard swap or a face-only dissolve;
nothing cut out of a panel moves EXCEPT the falling lid, which is a separate object sprite over its own panel (the
hook C spoon rig pattern: an object falling, not a part of a still warped). No tears. No stickers. No lip flap anywhere
in these three beats (her line is off screen through a shut door; S8 is silent): **no mouth sets needed.**

## Continuity facts found (they drive the plan)

1. **The lid.** It is the tall steel DOME with a knob (as in S2's desk, S7 v5 and `p2s9-spoon`), on a steel plate that is
   wider than the dome; the spoon lies on the plate rim OUTSIDE the dome (`p2s9-spoon`). Part 1's lidded pot
   (`s5r-plate`) is NOT the model. Under the dome: a small steel katori of kheer and two diamond kaju katli.
2. **Every approved panel after the opening shows the dome ON** (`door-v4`, `mum-hand-v4`, the door-concern/tease/notice
   heads, the S9 doorway shots, `p2s9-spoon`). So the dome must be back on the plate before S7 v5's 8.90 and before
   S9's first frame. Fix: two short restore beats (he sets it back in the S7 opening; he lowers it again in S8). Cheaper
   and safer than editing the dome out of about 12 approved panels.
3. **The plate is already covered** in S2 (`p2s2-switch2`: domed plate on his desk). So in S6 he only picks it up; no
   "lid back on" beat (it would contradict S2).
4. **`p2s1-hall-up` cannot host the crash:** its hall has no chest of drawers beside the door (the domed chest is only in
   the S7 "camera side" framings, `stepback` / `door-v4`). All S6 hall shots are NEW from the S7 camera side, so the
   geography matches S7: her door in the RIGHT wall, the chest just right of it (near side), his blue room at the far end.
5. **Hands.** S7 has the card behind his back in his RIGHT hand (red edge at his screen-left hip). So he knocks with his
   LEFT hand (the far side). The chest stands between him and the camera, at his RIGHT; as he shifts the card behind
   his back, his RIGHT elbow swings back into the dome (the script's "as he shifts the card"). The dome lands on the tiles
   at his feet on the HALL side, out of `door-v4`'s frame to the left: no dome is drawn in E3/E4/E5, and from O6 on it
   is back on the plate.
6. **The light under her door.** The S1 v13 hook has her room lights OFF (moonlight); S7 v5 opens on a lamp-lit room. So
   in S6 the line under her door is pale blue, and after her line we hear the lamp click and the line turns warm (a code
   colour change of the light only, no geometry). Tell the S1 v13 director: the hook must not show the lamp on.
7. **The card back to her.** S7 ends (`pov-grin`) with the card in HIS hands; S9 `w1` has it in HERS. S8 shot 1 shows her
   hands holding it (red-and-gold back out). The card front is never drawn: back toward camera in every new panel.

## S6 NEW. The crash, from his side (9.40 s; script said about 7, honest total below)

S6 0.00 = end of S5 (`s5/make_s5.py --dur`). Hard cut from the finished-card close-up.

| # | Start | End | Panel | Size | Action / expression | Move | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.00 | NEW A1 `p2s6-room` | WIDE, his room (S2 camera feel) | standing at his desk, finished card held behind his back in his right hand, left hand lifting her domed plate off the desk; quiet, determined, nervous, lips pressed | 1.00 to 1.04, origin his hands | S5 bed continues low; paper rustle 0.20; plate lift (soft steel touch) 0.60 |
| 2 | 1.00 | 2.20 | NEW A2 `p2s6-tiptoe` | WIDE, the hall from the S7 camera side (as `stepback`) | mid-hall, on his toes, heels up, plate held at his chest in the left hand, card behind his back (red corner at his screen-left hip), eyes on her door; pale blue moonlight line under her shut door | 1.00 to 1.03, origin travelling to the door | two very soft slide pads 1.30, 1.85 |
| 3 | 2.20 | 2.90 | NEW A4 `p2s6-set` | INSERT, chest top | his left hand lowers the domed plate onto the dark-wood chest top beside her door frame; spoon on the plate rim | 1.00 to 1.04 | plate on wood, soft 2.55 |
| 4 | 2.90 | 4.10 | NEW A3 `p2s6-knock` | MEDIUM-WIDE, S7 camera side, closer than A2 | standing at her door with the chest between him and us (at his right), LEFT fist raised to knock, card behind his back; a breath; nervous, hopeful, brows up | 1.00 to 1.04, origin between fist and door | breath in 3.10 (his breath from S7 v5 foley, not new) |
| 5 | 4.10 | 4.70 | EDIT E1 `p2s6-knock-mid` (hard swap, same camera) | as 4 | the fist comes down, he hesitates, shifts the card behind his back: his RIGHT elbow swings back into the dome; doubt, eyes down | 1.04 to 1.05 (continues) | silence; music thins |
| 6 | 4.70 | 5.10 | NEW B1 `p2s6-elbow` | INSERT, chest top | his navy sleeve and elbow bump the dome; the dome tilts and slides off the plate edge; plate, kheer, katli stay | 1.00 to 1.02 | small steel scrape 4.80 |
| 7 | 5.10 | 5.50 | NEW B2 `p2s6-plate-open` + dome SPRITE (cut from B1, separate layer) | INSERT, chest top | THE SLOW FALL 0.4 s: the dome sprite drops past the chest edge and out of the bottom of frame, turning up to 25 degrees, ease-in (slow-motion feel); the open plate behind it, untouched | 1.00 to 1.02 | near silence, music fading to nothing by 5.45 |
| 8 | 5.50 | 6.40 | NEW B3 `p2s6-lid-floor` | INSERT, low on the tiles | the dome upside down on the tiles beside his slides (toes in frame edge), cool door line | 1.02 to 1.04; whole-frame jolt 3 frames at 5.50 (plus or minus 6 px, whole panel) | CLANG 5.50 (the hook's file, the loudest sound), spin and settle to 6.6; music STOPS dead at 5.50 |
| 9 | 6.40 | 9.40 | EDIT E2 `p2s6-freeze` (from E1) | as 4 | FROZEN: eyes squeezed shut, shoulders up, arm half up; the dome gone from the plate (kheer and katli visible), the dome upside down on the tiles at his feet | ONE push 1.00 to 1.06 onto his face | silence 6.40 to 6.90; HER LINE through the door 6.90 to 8.70 (muffled); lamp click 8.85 and the line under her door crossfades blue to warm 8.85 to 9.05; two quick footsteps 9.00, 9.18; LATCH 9.35 |

Trim order if S6 must be shorter (never the fall, the clang or her line): shot 3 to 0.4 (-0.3), shot 1 to 0.7 (-0.3),
shot 4 to 0.9 (-0.3), the silence before her line to 0.35 (-0.15). Floor about 8.3 s.

## S7 NEW OPENING (5.40 s, replaces S7 v5 0.00 to 8.90)

Removed from S7 v5: shots `ck` clock, `kc` knock, `pl` pillow, `dp` dupatta, `sb` stepback + dooropen-braid (0.00 to
8.90). **Hand-over: the new opening ends at 5.40 and S7 v5 resumes at v5 time 8.90**, shot `d1` (`door-v4`, the tired
small smile, 0.95 s before "Khaana kha liya, beta?" at v5 9.85). New S7 time = v5 time minus 3.50: LEAD 9.59 becomes
**6.09**, DUR 51.45 becomes **47.95**; every later shot, flap window and foley time shifts by minus 3.50.

| # | Start | End | Panel | Size | Action / expression | Move | Sound |
|---|---|---|---|---|---|---|---|
| O1 | 0.00 | 1.10 | EDIT E4 `p2s7-door-worry` (on E3) | MEDIUM, as `door-v4` (he is off left) | the door has just been flung open: worried, breathless, eyes wide, brows up and together, lips parted; one dupatta end slipped off her shoulder (pulled on in a hurry); hand on the door edge as `door-v4`; her eyes travel over him | 1.00 to 1.03, her face | door thrown open 0.00 (`s7/sfx/door-swing.wav` sped up, plus a soft stopper thud 0.12); her breath 0.30 (reused from S7 v5 foley, the dupatta breath) |
| O2 | 1.10 | 1.70 | EDIT E5 `p2s7-door-down` (face only on E4, hard swap) | as O1 | her eyes drop to the floor at his feet; still worried | continues 1.03 | silence |
| O3 | 1.70 | 2.50 | REUSE B3 `p2s6-lid-floor` as HER POV | INSERT | the dome upside down by his slides | 1.04 to 1.07 (different origin from S6) | silence |
| O4 | 2.50 | 3.40 | REUSE B2 `p2s6-plate-open` as HER POV | INSERT | the full plate: kheer untouched, both katli: he has not eaten | 1.00 to 1.05, onto the katli | sad piano re-enters very low 2.90 (0.6 s fade in), the S7 bed from here |
| O5 | 3.40 | 4.60 | E4 then face-only dissolve 3.70 to 4.20 to EDIT E3 `p2s7-door-v4-open` | as O1 | the worry softens into the tired small smile (E3 keeps `door-v4`'s own face, so it is exactly the face we hand over to); the slipped dupatta end is back on her shoulder in E3 | 1.00 to 1.04, her face | fan; her soft breath out 3.80 (reused) |
| O6 | 4.60 | 5.40 | NEW B4 `p2s7-cover` | INSERT, chest top | his hand quietly sets the dome back on the plate (caught, tidying), her door frame and warm light at the edge | 1.00 to 1.03 | dome seated, soft tink 5.05 |
| -> | 5.40 | | S7 v5 from 8.90 (`d1` `door-v4`, dome ON) | | as approved | | as approved, shifted minus 3.50 |

## S8 SHORT. The kaju katli (4.00 s, silent)

S8 0.00 = end of S7 (`pov-grin`). Hard cut. No lines; foley only; the S7 end bed continues and runs into S9 (S9 v2
fades it out at its own panic beat).

| # | Start | End | Panel | Size | Action / expression | Move | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.10 | NEW C1 `p2s8-take`, hard swap at 0.70 to EDIT E7 `p2s8-take-b` | INSERT, chest top | his right hand lifts the dome a little, tilted; his left fingers pick up one kaju katli; at the frame edge HER two hands hold the card at her chest, red-and-gold back out (the card is back with her). E7: the dome lowered back on, the katli held up | 1.00 to 1.04 | dome lift 0.10, tink as it seats 0.72 |
| 2 | 1.10 | 2.20 | NEW C2 `p2s8-feed` | MEDIUM-WIDE two-shot, axis of `two-step-v4` (him LEFT, her RIGHT in the doorway, both about half the frame height, hall and her lit room visible) | he holds the katli to her mouth, the birthday way; she takes a small bite of one corner, eyes on him; card held to her chest in her left hand | 1.00 to 1.08, origin on the katli at her mouth | none (silent) |
| 3 | 2.20 | 3.10 | NEW C3 `p2s8-return` | as C2, same camera | she puts the rest into HIS mouth with her fingers; his eyes squeeze, cheeks lift, mouth closed (full) | 1.08 to 1.10, origin on her hand at his mouth | none |
| 4 | 3.10 | 4.00 | NEW C4 `p2s8-laugh` | as C2 | he laughs through it silently (shoulders up, eyes shut, hand over his full mouth); she smiles at him, then looks down at the card, eyes starting to shine (no tears) | 1.00 to 1.03 | none -> hard cut to S9 v2 `w1` (`ots2-well`, her eyes filling) |

If C3 or C4 drift from C2's camera, rebuild them as EDITs of C2 (body pose and faces only).

## Length

New here: S6 9.40 + S7 opening 5.40 (minus 8.90 removed) + S8 4.00 = **plus 9.90 s** net. The script's v7 estimate was
plus 11 (S6 7, S8 4, S7 unchanged), so this plan is **1.1 s shorter** than the 3:03 figure (about 3:02); about 2 to 3 s
more must still come out per TRIM-PLAN. S6 and the S7 head change every later music bed position (TRIM-PLAN "M" pass).

## ART LIST (NEW panels only: 3 grids, 12 panels, 3 used later as two; plus 6 single edits)

Run in Sourabh's Chrome, ChatGPT images, one fresh chat per grid. **Grids A, B and C are independent: run all three in
parallel tabs.** Edits: E3 can run in parallel with the grids; E1, E4, E7 wait for their source; E2, E5 chain after.
Crop with `scripts/crop_grid.py`, upscale with `scripts/upscale_art.sh`, record in `A/ART-MAP.md`. Anatomy check (five
fingers, two slides, headphone cups) and framing gate (him or her at most about half the frame) on every panel.

Common uploads for A, B, C: `brand/characters/mummy-beta-sheet.png`, `brand/characters/home-night-sheet.png`.

### Grid A (S6, his side). Also upload `A/p2s7-stepback-hd.png`, `A/p2s2-switch2-hd.png`, `A/p2s9-spoon-hd.png`.

> Make a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin white gutters, no text or numbers anywhere. Same
> cartoon style, same young man and same home as the uploaded images: a slim Indian man in his early twenties with
> curly black hair, navy blue t-shirt, grey track pants with two white side stripes, black slides, black headphones
> resting round his neck (ears bare). Night. He holds a small flat red-and-gold card behind his back in his RIGHT hand;
> only its red-and-gold back ever shows. The plate is a round steel plate covered by a tall shiny steel dome lid with a
> knob, exactly as in the uploaded close-up. In every panel he is at most about half the panel height and the room
> around him is clearly visible. Never a close-up or waist-up framing of him.
> Panel 1 (top left): his bedroom exactly as uploaded (bed with blue sheet left, wooden desk right with monitor and desk
> lamp, rug, window). He stands at the desk, card behind his back, lifting the covered steel plate off the desk with his
> left hand. Quiet, nervous, lips pressed. Full body, wide view.
> Panel 2 (top right): the dark blue hallway seen exactly as in the uploaded hallway image: long red patterned rug on the
> left, framed flower prints, hanging plant, his blue-lit room at the far end, a closed wooden door in the RIGHT wall
> with a low dark-wood chest of drawers just to the right of it (nearer us). A thin PALE BLUE moonlight line under the
> closed door, not orange. He tiptoes toward that door, heels up, the covered plate held at his chest in his left hand,
> card behind his back. Full body, wide view.
> Panel 3 (bottom left): same hallway from the same side, a bit closer: he stands right beside the chest of drawers in
> front of the closed door; the chest of drawers with the covered plate on it stands between him and us, at his right
> side, within reach of his right elbow; his LEFT fist raised near the door to
> knock, card behind his back, eyebrows up, nervous and hopeful. Full body visible to the slides, door and chest fully
> visible, pale blue line under the door.
> Panel 4 (bottom right): insert, close on the dark-wood chest top beside the door frame: a hand in a navy sleeve setting
> the covered steel plate down; a steel spoon lying on the plate rim outside the dome. Cool night light, no warm light yet.

### Grid B (the lid inserts). Also upload `A/p2s9-spoon-hd.png`, `A/p2s7-door-v4-hd.png`.

> Make a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin white gutters, no text or numbers anywhere. Same cartoon
> style and same objects as the uploaded images. The plate is a round steel plate wider than its tall shiny steel dome
> lid with a knob; on the plate a small steel bowl of creamy white kheer and two diamond-shaped silver-topped kaju katli
> sweets; a steel spoon lies on the plate rim. The plate sits on a low dark-wood chest of drawers beside a wooden door in
> a dark blue night hallway with light tiles. Hands and objects only, no faces.
> Panel 1 (top left): close on the chest top: an elbow in a navy blue t-shirt sleeve, coming from the hall side, bumps the steel dome; the dome tilts
> and starts sliding off the plate edge; the plate, bowl and sweets stay in place.
> Panel 2 (top right): the same chest top from the same angle with the dome GONE: the uncovered plate, the full bowl of
> kheer, both kaju katli untouched, the spoon on the rim. Cool night light, a little warm light at the door edge.
> Panel 3 (bottom left): low view on the floor tiles beside the door: the steel dome lying upside down on the tiles,
> knob down; at the left edge the front of a young man's black slides with toes; a thin pale blue light line under the
> door; the tiles reflecting.
> Panel 4 (bottom right): the same chest top as panel 2, warm lamp light now spilling from the open door at the right
> edge: a young man's hand (navy sleeve) setting the steel dome back down over the plate; the spoon stays on the rim.

### Grid C (S8). Also upload `A/p2s7-two-step-v4-hd.png`, `A/p2s9-spoon-hd.png`, `A/p2s7-door-v4-hd.png`.

> Make a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin white gutters, no text or numbers anywhere. Same cartoon
> style, same mother and son, same hallway and open lit doorway as the uploaded images. Him: curly black hair, navy
> t-shirt, grey track pants with white side stripes, black slides, black headphones round his neck. Her: Indian mother in
> a lavender cotton nightie, sage-green dupatta with a red border round both shoulders, one long black braid over her
> left shoulder, a bindi, thin gold bangles. She holds a small flat card whose red-and-gold back faces us. No tears.
> Panels 2 to 4 use the camera of the uploaded side two-shot but WIDER, both seen from the knees up: him on the LEFT in the hall, her on the RIGHT in her
> lamp-lit doorway, each at most about half the panel height, hallway and doorway clearly visible, never a close-up or
> waist-up framing.
> Panel 1 (top left): insert, close on the dark-wood chest top beside the doorway (steel plate, tall steel dome lid with
> a knob, small bowl of kheer, two diamond kaju katli, spoon on the rim): his right hand lifts the dome a little, tilted;
> his left fingers pick up one kaju katli; at the right edge her two hands with bangles hold the red-and-gold card at
> her chest.
> Panel 2 (top right): he holds the piece of kaju katli up to her mouth, the birthday way; she takes a small bite of one
> corner, eyes on him, soft surprised smile; card held to her chest in her left hand.
> Panel 3 (bottom left): same camera: she puts the rest of the piece into HIS mouth with her fingers; his eyes squeeze
> shut, cheeks lifted, mouth closed, laughing.
> Panel 4 (bottom right): same camera: he laughs with his mouth full, shoulders up, eyes shut, one hand over his mouth;
> she smiles at him warmly and her eyes start to shine (no tears), the card at her chest.

### Single edits (each in a fresh edits chat; upload a crop, paste back with `A/edits/fitpaste.py`, mask, record)

| Edit | Source | Change (nothing else moves) | Depends on |
|---|---|---|---|
| E1 `p2s6-knock-mid` | A3 | arm: the left fist lowered; his right arm (card behind his back) shifts, the RIGHT elbow swinging back toward the dome, eyes down, doubtful | grid A |
| E2 `p2s6-freeze` | E1 | eyes squeezed shut, shoulders up; dome removed from the plate (kheer and katli visible, as B2); the dome upside down on the tiles at his feet, hall side (as B3) | E1, grid B |
| E3 `p2s7-door-v4-open` | `door-v4` | the chest-top dome removed: the uncovered plate as in B2 (bowl, two katli, spoon on rim). Her face, body, door untouched | none (B2 as reference if ready) |
| E4 `p2s7-door-worry` | E3 | face only: worried, breathless (eyes wide, brows up and together, lips parted); the near dupatta end slipped down off her shoulder | E3 |
| E5 `p2s7-door-down` | E4 | eyes only: looking down to the floor at his feet | E4 |
| E7 `p2s8-take-b` | C1 | the dome lowered back onto the plate; the katli lifted in his left fingers | grid C |

The dome sprite for S6 shot 7: cut the tilted dome out of B1 in code (alpha mask), laid over B2.
Light-line colour for S6: A2, A3 and E1/E2 are drawn pale blue; the warm version at 8.85 is a code recolour of the
door-line region only (hue to the `stepback` orange), crossfaded.

## SOUND LIST

| Sound | Where | Source |
|---|---|---|
| CLANG: steel dome on tiles, ring, spin, settle, about 1.5 s | S6 5.50 | the ONE file the S1 v13 hook uses (its `sfx/`), same gain; nobody makes a second. If not made yet: synthesized or Commons/Kenney steel lid drop, never BigSoundBank |
| Her line "Beta? Kya hua? Theek ho?" | S6 6.90 to 8.70 | the s1x take the hook uses (`media/voice/s1x/tight-*`, about 1.8 s; pick not made yet, Sourabh's ear), through the door: low-pass about 1.2 kHz, -7 dB against the hook, a short small-room reverb |
| Steel scrape (dome sliding), dome lift, dome seated tink | S6 4.80; S7 O6 5.05; S8 0.10, 0.72 | `s9/sfx/spoon-clink.wav` family or synthesized soft steel; quiet |
| Plate on wood, plate lift, paper rustle | S6 0.20, 0.60, 2.55 | S7/S5 foley sources (Commons/Kenney already credited) |
| Slide pads (tiptoe) | S6 1.30, 1.85 | S7/S9 step foley, very low |
| His breath in | S6 3.10 | reused from approved foley, no recording |
| Lamp switch click (through the door) | S6 8.85 | Commons/Kenney switch click, low-passed like her line |
| Footsteps inside (2, quick, chappals) and LATCH | S6 9.00, 9.18, 9.35 | Commons/Kenney; latch from the S7 v5 foley latch |
| Door flung open + stopper thud | S7 O1 0.00, 0.12 | `s7/sfx/door-swing.wav` sped up 1.6x, short wooden thud |
| Her breath, breath out | S7 O1 0.30, O5 3.80 | the dupatta breath in S7 v5 foley (reused) |
| Music | S6: S5's sad bed continues low, thins from 4.10, STOPS dead at 5.50 (as the hook). Silence to S7 O4 2.90, then S7's bed re-enters (0.6 s fade) and runs on as approved; S8 under the S7 end bed into S9 | no new music |
| No hum, no room tone loop, no comic sound, no whoosh | all three | rule |

## Decisions Sourabh might disagree with

1. He puts the dome back on in the S7 opening (and lowers it again in S8) so about 12 approved S7/S9 panels stay valid.
2. No "lid back on at his desk" beat: S2 already shows the plate covered on his desk.
3. S6 is 9.4 s, not 7 (honest count of the beats asked for); trim floor about 8.3.
4. The lamp clicks on through the door after her line (the hook is moonlit, S7 is lamp-lit); the S1 v13 hook must not
   show the lamp on.
5. The card goes back to her in the cut between the grin and S8 (seen in her hands in S8 shot 1).
6. `p2s1-hall-up` (offered for the knock pose) is NOT used: its hall has no chest beside the door. The knock is NEW art
   from the S7 camera side so it matches `door-v4`.
7. Clang-to-line gap: S6 has 1.4 s (clang 5.50, line 6.90). The hook and S6 are one moment from two sides: S6 adopts
   whatever gap the S1 v13 director sets (script says about 0.5 s silence), moving shot 9's times only.
8. Optional trim: her 0.95 s "reads him" hold in `d1` is now redundant (she read him in O1): hand over at v5 9.35
   instead of 8.90 (minus 0.45 s).
