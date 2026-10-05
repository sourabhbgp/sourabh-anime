# Part 2, S4 storyboard: the box, in his room (silent, the emotional turn)

Director: 2026-10-06. Script: `../../script-roman.txt` section S4 (LOCKED 2026-10-05: silent, no voice; the soft piano
rises in the same continuous bed). Part 1 paths are relative to `projects/everyday-ai-mummy-birthday-hi/` (P1), part 2
paths to `projects/everyday-ai-mummy-birthday-2-hi/` (P2).

Mode: SAD / quiet, and the first STILLNESS after S3's hurried search: longer shots, slower pushes, one thing at a time.
No stickers, no time stamp (the script gives S4 none), no pops, no bouncy or overshoot easing (sine.inOut / sine.out
only), no comic sound, no voice. Every shot moves (whole-panel push or drift); nothing cut out of a panel ever moves;
pose changes are separately drawn panels or masked edits (body and room pixel-identical) joined by a dissolve or a hard
swap. Grade: S2's room night treatment (cool blue room, the desk lamp's warm pool); the photo and the card are the
warmest things in the scene (a past memory in the cold room).

## Duration: 16.20 s

Script beats, in order: untie the string; the paper boat ("Class 1"); the clay elephant ("Class 3"); the photo; the card
in its sleeve under it; he opens it (HOLD 1.0); his face (HOLD 2.5); the idea and the pile with no chart paper; the
cracked glue stick; the phone to silent. Ten beats at sad-mode length do not fit in 12 to 16 s, so the boat and the
elephant share one insert (two poses), the sleeve sits under the photo in the photo insert, and the last three beats are
short on purpose: purpose is back, the stillness is over. The two script HOLDs are kept whole (1.0 on the open card, 2.5
on his face). If the producer wants 15 s, trim shot 1 and shot 6 at their edges, never the holds.

Join: S4 0.00 = the end of S3. S3's `DUR` in `video-p2/s3/make_s3.py` is computed (`DUR = round(_t, 2)`), so the
regex `s3/music.py` uses on S2 will not work: import it from `make_s3` or take the length of the S3 render. Today it is 11.20 (render `s3-v5.mp4`), not the 10.70 in S3's storyboard. HARD CUT in from S3's last frame (the dark
hall, his door shut, the cool line under it) to his room on the other side of that door. S4 ends on a hard cut to S5
(our own chat screen).

## Shot table

Scale = whole-panel `.kb` push, ease sine.inOut. A panel that shows a 3 to 5 px white gutter sliver starts at 1.03.
HIM = a panel that shows him (at most half the frame, room on both sides). INSERT = hands and objects only (may be close).

| # | Start | End | Panel | Size | Expression / action | Move (scale) | Overlays / text | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.80 | NEW `p2s4-untie` (HIM) | MEDIUM-WIDE, his room from the bed side (S2's angle): bed left, his door in the back wall now SHUT with a thin cool line under it, desk right with the lamp low; he sits cross-legged on the rug in the lamp's warm pool, about 40 percent of the frame | The box in front of him; the S3 pile on the rug at his right (wedding cards in the rubber band, gift paper, red ribbon roll, the round steel pen tin, his phone face down); his fingers pull one end of the string bow. Face quiet, careful | 1.00 to 1.04, origin on the box | none | string slides through the knot 0.45; lid lifted 1.40 |
| 2 | 1.80 | 4.20 | NEW `p2s4-ins-box` (INSERT), then NEW edit `p2s4-ins-elephant` by a 0.4 s dissolve 2.95 to 3.35 | INSERT, looking down into the open box in the lamp light | First: his hand lifts a small paper boat (folded ruled notebook paper, a little yellowed), its blank slip lying where it sat; the clay elephant waits beside, its own blank slip next to it. Then: the boat set down on its slip, his hand holds the clay elephant, the trunk's glued-back seam visible | ONE continuous push 1.00 to 1.05 across both poses, origin between the two slips | Her slips, Latin, Gaegu (spec below): "Class 1" (boat slip), "Class 3" (elephant slip). Both ON from the cut, written on the paper, riding the push | paper boat lifted 1.95 (dry paper); elephant lifted 3.10 (a soft clay tick on cardboard) |
| 3 | 4.20 | 7.00 | NEW `p2s4-ins-photo` (INSERT) | INSERT, his two hands hold a printed photo with a white border over the open box; below it, in the box, the card in a clear plastic sleeve with her slip on the sleeve | He holds the photo still. The photo IS S1's lock screen picture (composited, spec below): little Sourabh, gap-tooth grin, the crayon card "Happy Birthday Mummy". The viewer knows it; he does not | 1.00 to 1.05, origin on the photo's face; in the last 1.0 s the origin eases 40 px down toward the sleeve slip (the same single push, its origin travels: the eye is led to the card) | Photo composite (spec below). Sleeve slip "Sourabh ka pehla card, Class 2" ON from the cut | stiff print lifted 4.25; plastic sleeve crinkle 6.55 (he touches it). MUSIC: the piano rises from 4.20 (sound list) |
| 4 | 7.00 | 8.80 | NEW `p2s4-ins-card` (INSERT) | INSERT, the card out of its sleeve, OPEN in both his hands, the empty sleeve on the box edge | The inside: a seven-year-old's pencil. This is the script's HOLD 1.0: he only reads | 1.00 to 1.03, origin on the words | Inside text "MUMY I LUV YOU." / "SOURABH 2-B" (spec below), ON from the cut | card opened 7.05 (soft paper open, as if the fold is old) |
| 5 | 8.80 | 12.40 | NEW `p2s4-face` (HIM), then NEW edit `p2s4-face-blink` (4 frames, 10.10 to 10.23), then NEW edit `p2s4-face-mouth` by a 0.5 s dissolve 10.70 to 11.20 | MEDIUM, closer, the same seated spot: head to waist, about 45 percent of the frame tall, the bed and the desk lamp both visible; the open card and the photo together in his hands at chest height, the card's crayon front toward us | Pose A: eyes down on the photo and the card, eyes shining (highlights, no tears), brows up and together, lips pressed, chin tight. A slow blink. Pose B: the back of his right hand pressed to his mouth, the card and photo in his left hand: she kept all of it, and he never made another. THE HOLD (the script's 2.5 plus the shot's own reading time) | ONE continuous push 1.00 to 1.05 across all three poses, origin on his face | none | nothing but the bed; at 11.00 a cloth whisper as his hand comes up |
| 6 | 12.40 | 14.00 | NEW `p2s4-idea` (HIM), then NEW face-only edit `p2s4-idea-set` by a hard swap at 13.30 | MEDIUM-WIDE, the shot 1 angle a little closer: him sitting, the photo and the open card in his lap, the pile on the rug at his right in full view, about 40 percent of the frame | His head has turned from the card to the pile: eyes travel the wedding cards, the gift paper, the ribbon. No chart paper anywhere (the pile has none: that is the beat, no search). Then the idea arrives: brows lift a little and settle, lips part then set. He will make that same card again | 1.00 to 1.04, origin drifting 30 px toward the pile (the push goes where he looks) | none | the bed dips (sound list); a soft breath in as cloth, 13.25 |
| 7 | 14.00 | 15.20 | NEW `p2s4-ins-glue` (INSERT), then NEW edit `p2s4-ins-glue-crack` by a hard swap at 14.65 | INSERT, his hands over the open pen tin (sketch pens, a pencil, the glue stick) in the lamp light | He twists up the glue stick: the stick is dry, pale and cracked; on the swap a piece snaps off and falls into his palm | 1.00 to 1.03, origin on the glue stick | none | cap pulled 14.10; twist 14.35; dry snap 14.65 |
| 8 | 15.20 | 16.20 | NEW `p2s4-phone` (HIM) | MEDIUM, same seated spot and angle as shot 5, head to waist: his phone in his right hand, the screen toward HIM (we see its dark back), his thumb on the side switch; the screen's cool glow on his face and hand | Face set, practical now. Phone to silent, brightness down | 1.00 to 1.03, origin on the phone | Screen glow overlay (spec below): on from the cut, dims 60 percent from 15.55 to 15.85 (brightness down) | side switch click 15.45; HARD CUT to S5 at 16.20 |

Pacing: 1.8 s to settle, then the slow middle (2.4, 2.8, 1.8, 3.6 s) where nothing is hurried and no panel holds over
3.6 s without a change (shot 5 changes at 1.3 s, 1.9 s and 2.4 s in), then three short shots (1.6, 1.2, 1.0 s) as he
gets to work. No cut lands on a music beat (the bed is free time); cuts sit on small real sounds or none.

Continuity: his look exactly as S2 and S3: navy t-shirt, grey track pants with two white side stripes, black slides with
white stripes (slipped off beside him on the rug, the SAME in every HIM panel), messy curly hair, black
over-ear headphones round his NECK (both cups on the neck, both ears bare), sitting too. His room at night as S2: bed with
the blue sheet left under the dark window, desk right with the monitor BLACK, desk lamp ON and LOW, the steel domed cover
CLOSED on its plate, posters, hanging plant, patterned rug. His door SHUT (S2's grids drew it open; S3 ended on it shut),
a thin cool line under it. What lies on the rug is exactly what he carried out in S3: his box, the rubber-banded wedding
cards, the folded gift paper, the red ribbon roll, the round steel pen tin; the glue stick and the sketch pens are inside
the tin. His phone lies face down on the pile until shot 8. No chart paper, no white sheet, no notebook anywhere in view.

## Overlays and text (Latin only, no em-dashes)

**Her slips** ("Class 1", "Class 3", "Sourabh ka pehla card, Class 2"). Her handwriting, the SAME spec as S3's box labels
so her hand matches the "Sourabh" label: Gaegu 700 (`video/assets/fonts/gaegu-700.ttf`), ink blue ball-pen #23367A at
92 percent, multiply onto the drawn BLANK slip, fitted to each slip's quad (perspective plus a slight natural tilt), each
word about 75 percent of its slip's width, at least 40 px cap height on the 1080 frame. The long slip is two lines
("Sourabh ka pehla card," / "Class 2") if one line falls under 40 px. They ride the push as part of the picture. The
builder measures each slip's corners on the hd panels and records them in `media/art/ART-MAP.md` as S3 did; every slip
inside x 60 to 940, y 230 to 1500 of the frame (move the push origin or the crop, never the words).

**The photo** (shot 3, and small in shots 5 and 6). A COMPOSITE, not a redraw: the art draws a blank white-bordered
print (inside plain light grey) and the builder warps P1 `video/assets/img/v8/s6-photo.png` (the class 2 photo with
part 1's crayon "Happy Birthday Mummy" lettering, made by P1 `video-v8/s6/make_photo.py`) onto the print's inner quad.
Crop it to a 2:3 print (1440 x 2160 from y 100 of the hd photo: the grin, the card and its lettering all kept). Treat it
as an old print: saturation down 15 percent, a faint warm paper tint, a soft matte sheen, multiplied by the lamp's warm
light so it sits in the room. This is the only way the viewer recognises the lock screen from S1. In shots 5 and 6 the
print is small: composite it there too if its quad is over about 120 px; under that, leave the art's drawing.

**The card front** (shots 3 under the sleeve, 5 and 6). The art draws the SAME crayon drawing as the photo's card (sun,
heart, the boy in uniform and his mother in a pink saree holding hands, grass), with the lettering band BLANK. The
builder bakes "Happy Birthday Mummy" onto the band with the `make_photo.py` crayon recipe (red #DE2424, child's jitter,
fixed seed), only where the band is over about 30 px tall; under the sleeve add a faint plastic sheen over it.

**The card inside** (shot 4). "MUMY I LUV YOU." on the first line, "SOURABH 2-B" under it: a seven-year-old's PENCIL,
the `make_photo.py` letter jitter (each letter rotated and off the baseline, fixed seed, letters a little uneven in
size) in graphite grey #55575E at 85 percent with a grainy pencil texture, multiply onto the drawn blank inside page.
The misspellings stay exactly as written. Fitted to the inside page's quad, filling about 70 percent of its width, at
least 56 px cap height on the frame, inside the safe box. Font: Gaegu 700 as the front (the same child wrote both); the
jitter, the grey and the grain make it a child's pencil, not Mummy's pen.

**Screen glow** (shot 8). The phone screen faces him, so no screen is shown. A soft cool-white screen-blend glow on his
face, chin and thumb (feathered mask, builder), steady, then down 60 percent over 0.3 s from 15.55 (brightness down).

**Light lines.** His door's cool line under it in shots 1 and 6 (where the door shows): a faint pale blue screen-blend
glow, steady, as S3's shut pose. No other text, no stickers in S4.

## SOUND LIST (no voice; the music bed continues)

Every sound is small and real, at the edge of hearing: the house is asleep but she is awake. The mix keeps the glue snap
(14.65) and the switch click (15.45) just audible over the bed. Synth files go in `video-p2/s4/sfx/` with a
`make_sfx.py` like S3's; all ours, no credit.

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| on S3's tick grid, every 1.00 s | The hall clock through his SHUT door | P1 `media/sfx/clock-tick.mp3`, S3's 0.30 s tick and tock trims, low-passed 1.2 kHz | about half S3's `CLOCK_G` (about 0.005) | continue S3's grid unbroken (read S3's last tick and `DUR` from `make_s3.py`); felt, not heard; the door is between us and the clock |
| 0.45 | Cotton string pulled through its knot | NEW synth `string-slide.wav`: 0.35 s of soft brown noise band-passed 800 Hz to 3 kHz, a gentle level swell then fall | peak about -42 dBFS | |
| 1.40 | Box lid lifted off | S3 `sfx/box-slide.wav`, first 0.25 s, low-passed 1.5 kHz | about -44 dBFS | |
| 1.95 | Paper boat lifted (dry, light paper) | P1 `media/sfx/paper-rustle.mp3`, 0.20 s, high-passed 800 Hz | gain 0.05 | |
| 3.10 | Clay elephant lifted off cardboard | NEW synth `clay-tick.wav`: 20 ms dull tick (band-passed noise 400 Hz to 2 kHz) plus a 60 ms low body (220 Hz sine, fast decay) | peak about -44 dBFS | |
| 4.25 | Stiff photo print lifted | P1 `media/sfx/paper-fold-crease.mp3`, first 0.15 s | gain 0.05 | |
| 6.55 | Plastic sleeve touched | S3 `sfx/poly-crinkle.wav`, softer | peak about -46 dBFS | |
| 7.05 | The card opened (an old fold) | P1 `media/sfx/paper-open.mp3` | gain 0.06 | |
| 11.00 | Cloth whisper as his hand comes up to his mouth | P1 `media/sfx/swish-soft.mp3`, low-passed 2 kHz | gain 0.03 | barely there |
| 13.25 | A breath in (no voice): cloth only | P1 `media/sfx/swish-soft.mp3`, low-passed 1.5 kHz | gain 0.03 | |
| 14.10 | Glue stick cap pulled | NEW synth `cap-pull.wav`: 25 ms small plastic pop (band-passed noise 1.5 to 5 kHz, no tone) | peak about -42 dBFS | not a comic pop: dry and tiny |
| 14.35 | Twist | NEW synth `glue-twist.wav`: 0.2 s fine plastic ratchet (eight 2 ms clicks, 3 to 8 kHz) | peak about -44 dBFS | |
| 14.65 | The dried stick snaps | NEW synth `glue-snap.wav`: a 15 ms dry crack (band-passed noise 2 to 7 kHz, very fast decay) plus a 40 ms crumbly tail of sparse impulses | peak about -36 dBFS | NOT P1 `glue-squelch.mp3` (that is wet glue) |
| 15.45 | Phone side switch to silent | NEW synth `switch-click.wav`: 8 ms tiny mechanical click, band-passed 3 to 7 kHz, plus a 4 ms second click 30 ms later | peak about -42 dBFS | no haptic buzz, no tone |

Not used, by decision: no room tone or hum, no footsteps, no phone vibration, no true silence (part 2 keeps its one
drop-out for S7's reveal).

**Music** (`video-p2/s4/music.py`, written like `s3/music.py`): the SAME bed, strings "Unraveling" (Scott Buckley, CC BY
4.0) and piano "Sad Trio" (Kevin MacLeod, CC BY 4.0), each file continued at S3's end point (S3's file positions plus S3's
`DUR`, read from `make_s3.py`), S1's own gains, starting at S3's end level (-3 dB), no fade in, no step. Per-layer EASE,
sine-shaped between points:

| Time | Piano | Strings | Why |
|---|---|---|---|
| 0.00 to 4.20 | -3 dB | -3 dB | flat, S3's level: the box opens in the same quiet |
| 4.20 to 6.20 | rises to +1 dB | rises to -1 dB | the photo: the piano rises gently (script "soft piano rises") |
| 6.20 to 12.40 | holds +1 dB | holds -1 dB | the card, his face, the hold |
| 12.40 to 14.40 | eases to -3 dB | eases to -3 dB | the idea arrives: the bed dips back so the practical beats are clear |
| 14.40 to 16.20 | -3 dB | -3 dB | S5 starts at this level (its typing beat needs the room) |

Check by ear that the rise reads as warmth, not a swell: if the piano phrase at 4.20 to 6.20 lands on a strong note,
keep it; if it lands in a gap, start the rise 0.5 s earlier rather than shifting the cut.

## ART LIST (new art only)

Two grids (8 new whole panels, all used) plus five single edits. Reused, not redrawn: P1 `video/assets/img/v8/s6-photo.png`
(the photo composite), `brand/characters/beta-class2-photo.png` (the card drawing reference). Nothing from S2 fits as is:
every S2 room panel has him standing and the door open.

**Art chat (fresh), Sourabh's Chrome.** First message uploads: `brand/characters/mummy-beta-sheet.png` (his look),
P2 `media/art/p2-gridC.png` (his room at night, the lamp low, his clothes and headphones), P2 `media/art/p2-gridD2.png`
(his box and the pile as he carried them), `brand/characters/beta-class2-photo.png` (the card's crayon drawing). Record
every panel and edit in `media/art/ART-MAP.md`, with every slip, print and card quad. Time cap 3 tries per image.

**Style wrapper (prefix both grids, verbatim; then the grid's own line, then the four panel lines):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character sheet and night panels (modern 2D Indian animated short, bold clean outlines, soft cel shading).
> Keep Beta exactly as on his sheet and in the uploaded night panels: navy t-shirt, grey track pants with two white side
> stripes, black slides with white stripes, messy curly black hair, black over-ear headphones resting round his NECK
> (both cups on his neck, both ears bare and normal, never on his ears). It is NIGHT, about 11:15 pm, in HIS bedroom from
> the uploaded room grid: bed with a plain blue sheet on the left under the dark window, wooden desk on the right with the
> monitor switched OFF and black, the steel domed cover closed on its plate, the desk lamp ON but LOW making a small warm
> pool, the rest of the room cool dark blue; his bedroom door in the back wall is SHUT, a thin cool line of light under
> it. He sits cross-legged on the patterned rug in the lamp's warm pool, his black slides slipped off beside him on the
> rug (bare feet). On the rug at his right lies a small pile he carried from the hall: a stack of red and gold wedding
> cards in a rubber band, a folded sheet of flower-pattern gift paper, a roll of red satin ribbon, a small round steel
> tin of sketch pens, his phone face down on top. The old faded maroon saree box from the uploads is on the rug in front
> of him (its state is given in each panel). There is NO chart paper, no white sheet and no notebook anywhere. Absolutely no text, letters,
> numbers or logos anywhere: every paper slip is BLANK, the card's lettering band is BLANK, the phone has no logo. Every
> phone screen faces him (we see only its plain dark back). No tears, no wet streaks, no shine dots on the cheeks:
> sadness only in the eyes, brows, pressed lips and chin. In panels that show him he takes at most about HALF the frame,
> the room visible above his head and on both sides, his face at least 15 percent in from both edges. Close inserts of
> hands and objects are the one exception.

### Grid H, `p2-gridH.png` (S4: him, in his room)

Grid line: "All four panels: the same room, the same lamp light, the same spot on the rug, the same clothes."

1. `p2s4-untie` (HIM): "Medium-wide from the bed side, the same angle as the uploaded room grid: he sits cross-legged on
   the rug, the maroon saree box on the floor in front of him, lid ON and still TIED with its white string, his fingers
   pulling one end of the bow loose. The pile on the rug at his right. Face quiet and careful, eyes on the knot. He is about 40 percent of the panel height; the shut
   door in the back wall and the low lamp on the desk both visible."
2. `p2s4-face` (HIM): "Medium shot, closer, the same spot, the box in front of him now OPEN (lid off beside it, the
   string loose): head to waist, he holds an OPEN handmade card and a small
   printed photo with a white border together in both hands at chest height, the card's front toward us (a child's
   crayon drawing exactly as the uploaded photo's card: yellow sun, red heart, a boy in school uniform holding hands with
   his mother in a pink saree, green grass, the lettering band at the top left blank). The photo's picture side faces
   him. Eyes down on them, eyes shining with catch-lights but no tears, brows up and pulled together, lips pressed, chin
   tight: deep guilt and love. He is about 45 percent of the panel height; the bed and the low desk lamp visible on both
   sides."
3. `p2s4-idea` (HIM): "Medium-wide, the angle of panel 1 a little closer, the box in front of him OPEN (lid off, string
   loose, a small paper boat and a clay elephant set on the rug beside it): he sits with the open card and the small photo
   in his lap, and has turned his head toward the pile on the rug at his right, eyes on the wedding cards, the gift paper
   and the red ribbon, brows a little up, lips parted: thinking. The whole pile in clear view. He is about 40 percent of
   the panel height."
4. `p2s4-phone` (HIM): "Medium shot, the same angle as panel 2: head to waist, he holds his phone in his right hand at
   chest height, the screen toward HIM (we see the plain dark back), his thumb on the phone's side switch; the screen's
   faint cool light on his face and thumb. Face set and practical, eyes on the screen. The card and the photo in his lap,
   the box open in front of him (lid off, string loose).
   He is about 45 percent of the panel height."

### Grid I, `p2-gridI.png` (S4: the four inserts, hands and objects only)

Grid line: "All four panels are close inserts of his hands and the things from the box, in the same low warm desk-lamp
light on the rug; hands and objects only, no face."

1. `p2s4-ins-box` (INSERT): "Looking down into the open old maroon saree box: inside, kept neatly, a small clay elephant
   (a child's clay model, grey-brown, its trunk glued back on with a visible seam) with a small blank white paper slip
   beside it, and an empty spot with another blank slip where his hand has just lifted a small paper boat folded from
   ruled notebook paper, a little yellowed. Both slips flat, fully visible, not covered by his hand."
2. `p2s4-ins-photo` (INSERT): "The SAME open maroon box as panel 1 (the paper boat and the clay elephant now set aside on
   the rug at the box's edge, partly in view). His two hands hold a small printed photo with a white border over it (the
   inside of the photo plain light grey, blank, it will be filled later); below it, in the box, a handmade card inside a
   clear plastic sleeve, the card's crayon front showing through the plastic (the same drawing as the uploaded photo's
   card, lettering band blank), and on the sleeve a small LONGER blank white paper slip taped flat. Photo in the upper
   middle, the sleeve and its slip lower middle, both fully visible."
3. `p2s4-ins-card` (INSERT): "His two hands hold the handmade card OPEN, the inside toward us: a plain white inside page,
   blank, slightly yellowed, a soft old fold down the middle; the empty clear plastic sleeve on the box edge below. The
   inside page fills the middle of the panel, nothing covering it."
4. `p2s4-ins-glue` (INSERT): "His hands over the open round steel pen tin (sketch pens, a pencil): one hand holds an old
   glue stick, its cap off, twisted up: the glue is dried out, pale yellow and cracked across, still whole. The pen tin
   and the edge of the maroon box below."

### Single edits (Version B method: square crop, edit, fit back, feathered paste; outside the mask pixel-identical)

- `p2s4-ins-elephant` (hands and objects, base `p2s4-ins-box`): "the same picture, only his hand and the boat change: the
  paper boat now sits on its slip, and his hand lifts the clay elephant a little out of the box, its glued trunk seam
  toward us; the elephant's slip stays where it was, fully visible." Paste the boat, the elephant and the hand region
  only; both slips pixel-identical (the "Class" words keep one quad each).
- `p2s4-face-blink` (face only, base `p2s4-face`): "the same picture, only his eyes close (soft curved lid lines); brows,
  nose, lips the same." Ellipse over the eyes only.
- `p2s4-face-mouth` (face, right arm and hand, base `p2s4-face`): "the same picture, but he has lifted his right hand and
  presses the BACK of it to his mouth; the open card and the photo now held in his left hand alone; eyes still shining on
  the card, brows up and together, no tears." Paste the head, the right arm and both hands; room, bed, lamp, legs and rug
  pixel-identical.
- `p2s4-idea-set` (face only, base `p2s4-idea`): "the same picture, only his face changes: brows lift a little and
  settle, lips close and set, a small decided look: he knows what he will make." Ellipse over the face.
- `p2s4-ins-glue-crack` (objects only, base `p2s4-ins-glue`): "the same picture, only the glue stick changes: the dried
  top has snapped off and a crumbly piece lies in his palm." Paste the stick and palm region only.
Note: `p2s4-face` and `p2s4-phone` share the spot and angle by design (two cuts apart, no swap between them, so no
pixel match is needed).

No mouth grids (nobody speaks in S4).

**Gate before scenes** (reel SKILL steps 6 and 9): a separate checker agent judges framing on the four HIM panels (at most
about half the frame, room both sides; the four inserts are exempt). Full-size crops of every face and hand: two
headphone cups on the neck, both ears bare, the slides off beside him on the rug in all four HIM panels, five fingers on every hand, the phone back toward us, no logos, every slip,
the print and the card's lettering band and inside BLANK, the door SHUT with a cool line, no chart paper or white sheet
anywhere, the monitor black, the dome closed, no tears or cheek dots, the box and pile the same as S3's `p2s3-take`, and
the card front the same drawing as `beta-class2-photo.png` in every panel.

## Decisions for the producer

1. S4 runs 16.20 s (asked: about 12 to 16): ten script beats at sad-mode length; both script HOLDs kept whole.
2. The boat and the elephant share one insert (two poses), and the sleeve shows under the photo in the photo insert:
   that keeps "one thing at a time" with two fewer panels.
3. The photo on screen is the exact lock-screen image (S1's `s6-photo.png` composited onto a blank drawn print), so the
   viewer recognises it; a redraw would not match.
4. Her slips use S3's label spec (Gaegu, ball-pen blue), so her hand matches the "Sourabh" box label. The child's card
   uses the same Gaegu as part 1's crayon front with the child's jitter, in pencil grey inside.
5. "No chart paper anywhere" is shown by the pile itself (it has none) and his eyes on it, not by a search, so the
   stillness is not broken by a second hurried hunt.
6. The phone to silent is seen from the back (screen toward him): a side-switch click and his face glow dimming. S5's
   chat screen then shows the phone's face.
7. No time stamp in S4 (the script gives none); the hall clock goes on, fainter, through his shut door.
