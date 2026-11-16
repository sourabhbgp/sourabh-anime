# Scene 3: frames per section (for the sequence images)

Goes with `konte-S3-full.json` (cuts `S3-01` to `S3-10`: use each panel's note nearly word for word), `S3-PLAN.md`
(shot list, faces, joins), `S3-CAMERAS.md` (what each camera sees) and `DETAILS.md` "Scene 3" (light, clothes and
props per beat). Same method as Scenes 1 and 2: ONE sequence image per section, its panels side by side in order,
each section in its OWN fresh chat; Sourabh approves the sequences, then every frame is drawn full size from its
cell plus the approved refs; matched pairs are EDITS of the first frame. Batches of 1 to 2 full frames with his OK.

**Gate:** nothing before `S0-lead-days`, `S0-friends`, `S0-stall`, `S0-stall-view`, `S0-bedroom-afternoon`,
`S0-bedroom-night` and `S0-props-s3` are approved in Studio (`codex_image.py --board` refuses Scene 3 jobs until then).

## Fixed rules for every panel

- Style: Scene 1 and 2's frames (reel 8 style: rich illustrated anime, ink outline, natural colours), one style for
  people and places. Nothing photo-real. No text, letters or numbers anywhere (no signboard, no labels, no screen text).
- Him: ONE master: `refs/lead-s2-master.png` (face) + `brand/characters/lead/body.png` (build) + `S0-lead-days` (the
  look of that beat, `DETAILS.md` wardrobe table). About 20, adult, average build, head the right size for the body;
  gold eye = his RIGHT eye = picture LEFT when he faces us; never mirror a drawing. Hair DRY in Scene 3.
- Strong: he holds it in. No hunched-child poses, no fidgeting, no smirk. No symmetric passport poses: weight on one
  side, head a little turned, natural crops.
- Friends: `S0-friends`, the outfit of that beat (3C and 3F outfit 1, 3D outfit 2). Owner: as on `S0-stall`, small.
- Mother: `S0-mother`, hands only (S3-02).
- Places: bedroom = `S0-bedroom` (the MAP) + the beat's variant (`S0-bedroom-afternoon`, `S0-bedroom-night`); stall =
  `S0-stall` (the MAP) + `S0-stall-view`. Background per camera: `S3-CAMERAS.md`, written into every prompt ("directly
  behind his head: ...").
- Tears only where the panel says (S3-03 glossy lower lids; S3-08b full lower lids; S3-09 one tear). Every other
  panel: "eyes dry, no tears, no wet streaks or shine on the cheeks".
- No rain drawn on people; drops on the window glass only in S3-08/09.
- Panels that are a pose swap (S3-01b, S3-06b, S3-07b, S3-08b): the SAME drawing as the panel before, only the
  eyes, brows and mouth change (head locked). Draw them as such in the sequence too.

## Sections

| Section | Script blocks | Panels, in order | Image |
|---|---|---|---|
| H1 | 3A food (afternoon) + 3B voice message (night) | S3-01a, S3-01b, S3-02a, S3-02b, S3-03, S3-04a, S3-04b | 7 tall panels side by side, 16:9 (or 4 + 3 in two rows) |
| ST | 3C first tea + 3D small smile + 3F back again | S3-05, S3-06a, S3-06b, S3-06c, S3-07a, S3-07b, S3-10 | 7 tall panels, 16:9 (or 4 + 3) |
| H2 | 3E another difficult night | S3-08a, S3-08b, S3-09a, S3-09b | 4 tall panels side by side, 16:9 |

Grouped by PLACE (the sequence sheet holds a set together, Sourabh 2026-11-14); within a section the panels stay in
film order. 18 pictures, 3 sequence images.

### H1 panel list (attach: `S2-16c.png` (camera and spot), `refs/lead-s2-master.png`, `body.png`, `S0-lead-days`, `S0-bedroom`, `S0-bedroom-afternoon`, `S0-bedroom-night`, `S0-mother`, `S0-props-s3`)

1. **S3-01a** Afternoon, days later. Exactly S2-16's camera and framing (front, level at chest height, mid-thigh up):
   him alone at picture LEFT on the bed's door-side edge, HOME look, sitting a little slumped, weight on his left
   hip, hands loose on his thighs, eyes down on the floor ahead; the place at picture RIGHT where Mother sat is
   empty sheet. Behind: the west wall window with warm afternoon sun coming through, the tied curtain, shelf and
   plant, pin board; sun patches on the rumpled sheet.
2. **S3-01b** The same drawing: only his eyes lift a little toward picture right (toward the camera's right side,
   where she stands), inner brow ends a touch up, lips just parted on a word. No smile.
3. **S3-02a** Top view right above the empty place: Mother's two hands (rose saree edge, maroon sleeve at the top
   right, two thin gold bangles on each wrist) lowering a steel thali onto the sheet; his left knee and hand at the
   left; his head and shoulder at the top left, looking down. Sun patch on the sheet.
4. **S3-02b** The same drawing, her hands gone; the plate on the sheet with a little steam; his eyes on the plate,
   flat.
5. **S3-03** Night, lamp only. Camera E (from beside the door, his eye height): him chest up, three-quarter, HOME
   look, the phone in both hands at his chest, cool screen light on his face from below; heartbroken but held:
   inner brows up and together, eyes open on the screen, lower lids glossy, lips pressed. Behind: the black-blue
   window at picture right of his head, the curtain at left, the lamp's warm glow far left.
6. **S3-04a** Over his right shoulder from above: his shoulder and fringe tips dark at the top left; the phone in
   both hands over his thighs, screen up: OUR voice-message screen (as `S0-props-s3`, stopped midway, play icon,
   dot at about 40%), his right thumb resting on the button.
7. **S3-04b** The same camera: the phone lowered onto his right thigh, FACE DOWN, his hand flat on its back; his
   fringe has dropped further into the top of the frame.

### ST panel list (attach: `S0-stall`, `S0-stall-view`, `S0-friends`, `S0-lead-days`, `refs/lead-s2-master.png`, `body.png`)

1. **S3-05** 5 pm, warm low sun from picture left. Camera W (exactly `S0-stall-view`): the owner pouring tea at the
   counter (small, right); A (brick-red tee) on the bench and B (pale blue shirt) on the stool, talking, B's hand up
   mid-story, A laughing; at the bench's LEFT end, about 60 cm apart from A, him in the OUT look, forearms on his
   thighs, hands loose between his knees, looking at the ground. Nobody holds his glass: it stands on the plank by A.
2. **S3-06a** Camera O (past A's right shoulder, along the bench): A's shoulder and the back of his head dark at the
   right; A's right hand pushing the glass of tea along the plank toward him; him mid-left, waist up, eyes down on
   his hands.
3. **S3-06b** The same drawing: the glass now on the plank beside his right hand, A's hand gone back; his eyes up to
   A (lids high, inner brows a little up), mouth closed, no smile.
4. **S3-06c** The same drawing: his right hand's fingers closed round the glass on the plank; his eyes down to it.
5. **S3-07a** Another day, 8 am, cool light from picture RIGHT, thick steam. Camera F (straight on, waist up): him
   LEFT in the OUT + SHIRT look holding his glass in both hands, A in the middle (olive shirt) laughing, B at right on
   the stool (grey hoodie) telling something with both hands. The gap him to A about 25 cm. He listens, face flat.
6. **S3-07b** The same drawing: only his face: a small closed-mouth smile, both corners up softly, a slight eye crinkle.
7. **S3-10** Another day, 7 pm dusk after a drizzle: camera W again (the same framing as S3-05), the bulb on under
   the tarp, the road wet with the bulb's reflection, the sky deep blue. The friends in outfit 1; him in the LOW DAY
   look right beside A (shoulders nearly touching), turned a little toward B, listening, a glass in his hand, no
   smile. The owner at the kettle.

### H2 panel list (attach: `S0-bedroom`, `S0-bedroom-night`, `S0-lead-days`, `refs/lead-s2-master.png`, `refs/quiet-cry-master.png` (the cry face), `body.png`)

1. **S3-08a** 1 am, lamp off, cool blue streetlight through the rain-streaked window at picture LEFT. Camera from the
   bed's foot side, low: him ON the bed, back against the headboard, knees up, forearms on his knees, OUT look (ringer
   tee), barefoot; the checked shirt crumpled on the bed beside him; the phone face down on the sheet. His head
   turned toward the window, eyes open on it, face still. Behind him: the headboard, the two framed prints above;
   the shut door dark at the far right edge.
2. **S3-08b** The same drawing: only the face: inner brows up and together, lower lids full and shining, lips
   pressed, chin pushed up a little. No tear on the cheek.
3. **S3-09a** Closer and lower on the same axis: his head bowed onto his crossed forearms on his knees, the fringe
   over both eyes; lips pressed, corners down, chin quivering; ONE tear line from under the fringe; a cool rim of
   window light on his hair and forearm from the left.
4. **S3-09b** The same drawing: only the mouth: lips parted once, small (the catch). Same one tear.

## Pairs and runs that must match (draw the first, then EDIT it)

| Plate | Edits of it | What changes, and nothing else |
|---|---|---|
| S2-16c (camera, framing, his spot) | S3-01a (drawn new with S2-16c attached as the layout) | Mother removed, light to afternoon, his look to HOME, his pose upright-slumped; hips and knees on the same spot |
| S3-01a | S3-01b; also its lids half-closed and closed (blink plates) | eyes, brows, mouth only |
| S3-02a | S3-02b | her hands removed; his eyes; steam |
| S3-04a | S3-04b | the phone and his hands; the fringe; nothing else |
| S3-05 | S3-10 (drawn with S3-05 attached as the layout) | light to dusk (bulb on, wet road), clothes, him moved right next to A, the glasses; the stall, tree, scooter, wall, framing unchanged |
| S3-06a | S3-06b, S3-06c | the glass and A's hand (b); his eyes (b); his right hand (c); eyes (c) |
| S3-07a | S3-07b; blink plates | his face only |
| S3-08a | S3-08b; blink plates | his face only |
| S3-09a | S3-09b | his mouth only |

Suggested output: `lead-options/frames/S3SEQ-H1.png`, `S3SEQ-ST.png`, `S3SEQ-H2.png` in a new row "Scene 3
sequences" on the options board (as Scenes 1 and 2), full-size frames into `board/frames/S3-xx.png`.
