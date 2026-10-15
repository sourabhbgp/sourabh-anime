# Part 2, S2 storyboard: his room, 11:10 pm, his own face (silent)

Director: 2026-10-05. Script: `../../script-roman.txt` section S2 (LOCKED). No voice in S2. Part 1 paths are relative to
`projects/everyday-ai-mummy-birthday-hi/` (P1), part 2 paths to `projects/everyday-ai-mummy-birthday-2-hi/` (P2).
This file also holds the ONE combined ART LIST for S2 and S3 (end of file); `../s3/STORYBOARD.md` points here.

Mode: SAD / quiet, as S1. No stickers (the only text is the small time stamp the script asks for), no pops, no bouncy or
overshoot easing (sine.inOut / sine.out only), no comic sound, no music baked in. Every shot moves (whole-panel push or
drift); nothing cut out of a panel ever moves; pose changes are separately drawn panels joined by a 0.5 s dissolve.
Grade: S1's night treatment (cool blue multiply, darker copy) on every shot, so S2 sits with S1's hall.

## Duration: 7.60 s

The script asks for "about 6 s" AND a HOLD 4.0 on his ashamed face. Walk in plus switch-off need 2.5 s to read, the face
hold in the black screen is 3.5 s, and his look to the door 1.6 s: 7.60 s. The hold is honoured (3.5 s on the reflection,
then 1.6 s more of him still in the dark room). Joins S1 at S1 30.30 (S2 0.00 = reel S1 30.30) with a HARD CUT from
the hall (S1 shot 13, his hand down) to his room.

## Shot table

Scale = whole-panel `.kb` push, ease sine.inOut. A panel that shows a 3 to 5 px white gutter sliver starts at 1.03.

| # | Start | End | Panel | Size | Expression / action | Move (scale) | Overlays / text | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.50 | NEW `p2s2-walk` | MEDIUM-WIDE, his room from the bed side (part 1 S7 angle: bed left, open door in the back wall, desk and monitor right); he is about 40 percent of the frame | He has just stepped in through his open door, head down, shoulders slumped, arms hanging, headphones round his neck: guilty, slow | 1.00 to 1.04, origin on him (drift 8 px toward the desk) | Monitor composite: a soft, blurred pale blue glow inside the screen mask (no UI, nothing readable), steady | two soft slide steps on tile 0.30, 0.85 |
| 2 | 1.50 | 2.50 | NEW `p2s2-switch` | MEDIUM, same angle closer: he stands at the desk, about half the frame | He bends without sitting and presses the PC's power button at once; face blank and low | 1.02 to 1.05, origin on his hand | Screen mask: the pale blue glow goes BLACK at 1.82 (0.12 s fade, it is a switch, not a dissolve); the soft blue screen-blend glow on his face and hand (our overlay) dies with it; the desk lamp's warm light stays | button click 1.80; PC fan winds down 1.82 to 4.30 |
| 3 | 2.50 | 6.00 | NEW `p2s2-reflect`, then NEW `p2s2-reflect-down` (face-only edit) by a 0.5 s dissolve 3.60 to 4.10 | INSERT-WIDE: over his shoulder onto the black monitor; his dim reflection in the glass is at most half the frame; the desk below with the steel domed cover and his phone FACE DOWN beside it | First he meets his own eyes in the black glass (brows up, lips pressed). Then he cannot hold it: eyes and head go down, ashamed. THE HOLD | ONE continuous push 1.00 to 1.07 across both poses, origin on the reflected face | Phone: from 4.60 a soft warm-white glow leaks out at the face-down phone's edges onto the desk (our overlay, 0.15 s in, steady, 0.4 s out at 5.45 to 5.85: it "lights for a second"). Time stamp "11:10 pm" fades in 4.60 to 5.00 (spec below) | fan tail to 4.30, then only the far hall clock |
| 4 | 6.00 | 7.60 | NEW `p2s2-door-look` | MEDIUM-WIDE, the part 1 S7 angle again: he stands by his desk in the dark (monitor black, lamp low), about 40 percent of the frame; the open door in the back wall, the dark hall beyond | He has turned his head toward the door: brows knit, lips parted, he breathes out; he has to do something and does not know what | 1.00 to 1.04, origin on the doorway (the push goes where he looks) | Time stamp out 7.00 to 7.40 | far hall clock only; HARD CUT to S3 at 7.60 |

Pacing: four shots. The 1.0 s switch is short on purpose: the script says he switches it off "at once", without
sitting or pausing. The 1.5 s walk is the shortest slow entry that still reads (one slow step and a half at sad-mode
push speed). The 3.5 s reflection carries the scene. No cut lands on a sound but the switch click.

Continuity: navy t-shirt, grey track pants with two white side stripes, black slides with white stripes, messy curly
hair, black over-ear headphones round his NECK (both cups on the neck, both ears bare and normal) as in P1 `s7a-freeze`
and S1's hall. His room at night as P1 `s7a-game-b` / `s7b-guilt2`: bed with blue sheet left under the window, open door
in the back wall, desk right with the monitor, desk lamp ON but LOW (S4 continues "the desk lamp low"), pen cup, posters,
patterned rug. The steel domed cover is CLOSED on the plate (script: "the covered plate"). If the art shows her door
through his doorway (as P1 `s8a-door` does from his doorway), it keeps the thin warm line under it; it must not be
missing in one shot and present in the next.

## Overlays and text (Latin only, no em-dashes)

**Time stamp "11:10 pm"** (the script's "11:10", read when the phone lights). Small corner card, not S1's big card:
Baloo 2 800, 64 px, warm amber #FFC46B, on a soft dark card rgba(20,14,30,.55), radius 22, padding 14 x 24, at left 80,
top 260 (inside the safe zone, clear of the reflected face; move it to the bottom-left at top 1340 if the face sits
high). Text shadow 0 3px 14px rgba(0,0,0,.5). In 4.60 to 5.00 (opacity only), a 4 px upward drift over its life, out
7.00 to 7.40. Rides inside the shot, not the push.

**The phone stays face down** (script: "the phone face down on the desk"). We never see a screen; the time is read from
the stamp. No lock screen is built.

**Monitor.** Shots 1 and 2: builder makes `screens/p2s2-walk-screen-mask.png` and `p2s2-switch-screen-mask.png`
(white = screen, feathered, as P1 `screens/`). Fill: pale blue #9DB8E8 with a heavy blur and slight noise, nothing
readable. Shot 2 cuts it to #05070C at 1.82. Shots 3 and 4: the screen is drawn black in the art (no composite).

**Grade.** S1 night treatment. In shot 2 after 1.82 the frame drops about 8 percent in exposure (the blue light is gone);
shots 3 and 4 keep that darker level.

No other text in S2.

## SOUND LIST (no music baked in; the reel-wide sad bed is added after the join)

Nothing here needs dead silence: under the bed the fan wind-down and the clock simply sink. The mix must keep the button
click and the start of the fan wind-down audible above the bed (raise 3 dB if they sink). Synth files go in
`video-p2/s2/sfx/` with a `make_sfx.py` like S1's; all ours, no credit. Final loudnorm with the reel.

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 0.95, 1.95, ... 6.95 (every 1.00 s) | Far hall clock through his open door, tick and tock alternating, on S1's tick grid (S1 ticks on x.25; S2 0.00 = S1 30.30) | P1 `media/sfx/clock-tick.mp3`, the same 0.30 s tick and tock trims as S1, low-passed 2.5 kHz (another room) | gain 0.025 | felt, not heard |
| 0.30, 0.85 | His slides on the tile, two slow steps | NEW synth `step-slide.wav`: 90 ms brown-noise scuff low-passed 600 Hz plus a 30 ms soft heel tap (low-passed 300 Hz), the second step 2 dB softer | peak about -40 dBFS | heavy, tired steps, not footfalls of a chase |
| 1.80 | PC power button | NEW synth `pc-button.wav`: 12 ms plastic click (band-passed noise 2 to 6 kHz) plus a 25 ms low thock (180 Hz sine, fast decay) | peak about -34 dBFS | one press, no beep |
| 1.82 to 4.30 | PC fan winding down to nothing | NEW synth `fan-winddown.wav` 2.5 s: pink noise band-passed 400 Hz to 2.5 kHz with a faint blade tone starting at 140 Hz, both gliding down (pitch to 40 percent, exponential) while the level falls 30 dB, last 0.6 s a soft tick-tick of the slowing blades | starts about -36 dBFS | a one-shot event that ends in quiet, not a bed or a hum |
| 6.40 | He breathes out (no voice): a cloth whisper as his shoulders drop | P1 `media/sfx/swish-soft.mp3` low-passed 2 kHz | gain 0.04 | barely there |

Not used, by decision: no phone buzz or notification sound (the phone "lights", the script gives it no beat), no ceiling
fan bed, no room tone, no hum, no breath voice.

## ART LIST, S2 and S3 together (new panels only)

Three grids (12 panels, all used) plus three single edits. Reused: nothing from part 1 fits S2 or S3 as is (every part 1
his-room panel has him seated with the monitor lit or the dome lifted; there is no almirah anywhere in part 1). The
style, his look and the rooms come from the uploads below.

**New art chat (fresh), Sourabh's Chrome**, after S1's art agent has finished (one Chrome user). First message uploads:
`brand/characters/mummy-beta-sheet.png` (his look), `brand/characters/home-night-sheet.png`, P1 `media/art/s7a-freeze-hd.png`
(his room at night, headphones round his neck), P1 `s7a-game-b.png` (his room, desk, monitor, domed cover, phone), P1
`s7b-guilt2-hd.png` (the same room from the bed side), P2 `media/art/p2-gridB.png` (the dark hall corridor at 11:06 pm and
his look there: use its top-right panel for the corridor). Grid E also uploads the chosen Grid D image so the almirah and
its contents match. Record every panel and edit in `P2 media/art/ART-MAP.md`. Time cap 3 tries per image. Send with the
Send button; download only after the new image's alt appears.

**Style wrapper (prefix every grid, verbatim; then the grid's own wrapper line, then the four panel lines):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character sheet and the uploaded night panels (modern 2D Indian animated short, bold clean outlines, soft cel
> shading). Keep Beta exactly as on his sheet and in the uploaded night panels: navy t-shirt, grey track pants with two
> white side stripes, black slides with white stripes, messy curly black hair, black over-ear headphones resting round
> his NECK (both cups on his neck, both ears bare and normal, never on his ears). It is NIGHT, about 11:10 pm, the whole
> house is dark and quiet; cool dark blue light. Absolutely no text, letters, numbers or logos anywhere (no brand on the
> PC, the monitor, the phone, the almirah or any box; every label and paper slip is BLANK). Every phone screen faces the
> person holding it or lies face down (we only see the plain dark back of the phone, no logo). No tears, no wet streaks,
> no shine dots on the cheeks: sadness only in the eyes, brows, pressed lips and chin. Characters take at most about HALF
> the frame; MEDIUM-WIDE or wider (head to knees at the closest), the room always shows above his head and on both
> sides; his face in the middle band, at least 15 percent in from both edges. Close inserts of hands and objects are the
> one exception.

### Grid C, `p2-gridC.png` (S2: his room)

Grid wrapper: "His bedroom from the uploaded night panels: bed with a plain blue sheet on the left under the dark window,
the open door to the dark hall in the back wall, wooden desk on the right with one PC monitor, a dark PC tower under the
desk, keyboard, pen cup, the steel domed cover CLOSED on a plate, his phone lying FACE DOWN beside it, two abstract
posters, a hanging plant, patterned rug. The ceiling light is OFF; the desk lamp is ON but turned LOW, a small warm pool
on the desk; the rest of the room cool dark blue."

1. `p2s2-walk`: "Medium-wide from the bed side, the same angle as the uploaded room panels: Sourabh has just stepped in
   through his open door in the back wall, walking slowly toward the desk, head hanging down, shoulders slumped, arms
   loose at his sides, eyes on the floor, guilty. The monitor on the right still glows a plain pale blue, blank, no
   picture. He is small in the room, about 40 percent of the panel height, full body, head to feet."
2. `p2s2-switch`: "Medium shot, same angle, a little closer: he stands at the desk WITHOUT sitting, the chair pushed back,
   bending down with his right arm reaching under the desk, one finger pressing the round power button on the front of
   the dark PC tower. Face blank and low, eyes down on the button. The monitor still glows plain pale blue, blank, a faint
   blue light on his face. He is about half the panel height."
3. `p2s2-reflect`: "Over his right shoulder (his curly hair and the navy shoulder dark and soft at the left edge of the
   panel): the PC monitor is switched OFF, its screen glossy BLACK, and in the black glass a dim reflection of his own
   face and upper body looks back, lit only faintly by the low desk lamp from the side and the cool light from the open
   door behind him, the door and the room faintly reflected too. The reflected face looks straight back at us: eyes
   meeting his own eyes, brows up, lips pressed, ashamed. The reflection is dim but the face is clearly readable and at
   most about half the panel. Below the monitor, the desk: the steel domed cover closed on its plate and his phone lying
   face down beside it, the keyboard, the low lamp's warm pool." (Keep the reflected face large enough to read its eyes:
   it is the base of the face edit.)
4. `p2s2-door-look`: "Medium-wide from the bed side again: he stands beside the desk in the dark, the monitor black, the
   lamp low, the domed cover and the face-down phone on the desk. He has turned his head and shoulders toward the open
   door in the back wall, looking out into the dark hall: brows drawn together, lips parted, breathing out, lost: he must
   do something and does not know what. He is about 40 percent of the panel height, full body; the dark doorway and the
   hall beyond clearly visible."

### Grid D, `p2-gridD.png` (S3: the almirah, wide set)

Grid wrapper: "The dark hall corridor from the uploaded hall panel (lights off, cool dark blue, a long patterned runner,
framed pictures, a potted plant). Against one wall stands a tall old grey STEEL almirah (the classic Indian two-door
steel cupboard with a locker and a chrome handle, a few small dents, no brand). Her bedroom door is shut a few steps away
on the facing wall, a thin warm line of light under it. His own room's door is further down the hall. Inside the almirah,
the same contents in every panel: top shelves of neatly folded sarees in many colours; a middle shelf of the things every
Indian mother saves: a stack of old wedding cards held with a rubber band, sheets of gift paper folded flat, a pile of
polythene bags folded into small neat triangles, a roll of red satin ribbon, a small round steel tin of pens; on the
bottom shelf, behind a stack of folded sarees, two identical old cardboard saree boxes side by side, faded maroon, each
tied with a white cotton string, each with a small BLANK white paper slip taped on the lid."

1. `p2s3-alm-open`: "Medium-wide in the dark hall: Sourabh stands at the steel almirah, its right door open toward us; his
   left hand under the door's edge LIFTING it slightly on its hinge so it will not creak, his right hand still on the
   chrome handle. His head is turned toward her shut door with the warm line under it (visible on the other side of the
   frame): eyes wide, frozen, listening, holding his breath. He is about half the panel height, full body; the open
   almirah's shelves visible in the dim light, the hall around him."
2. `p2s3-boxes`: "Close insert, the almirah's bottom shelf lit by a round phone-torch beam from above: his hand holds a
   stack of folded sarees pushed to one side, and behind them the two identical old maroon saree boxes sit side by side,
   tied with white cotton string, each with a small blank white paper slip taped flat on the lid, both slips facing us,
   fully visible and not covered by his hand. His fingers have stopped just above them. Boxes in the middle of the
   panel."
3. `p2s3-take`: "Medium-wide in the dark hall: he has risen from the open almirah, holding ONE of the maroon saree boxes
   flat against his chest with both arms, on its lid a small loose pile: the rubber-banded wedding cards, a folded sheet of
   gift paper, the roll of red ribbon, the round steel pen tin, and his phone lying on top with its torch on, lighting the
   floor ahead. The OTHER identical box is still on the bottom shelf of the open almirah. Face still blank and careful,
   eyes on her shut door with the warm line. He is about half the panel height, full body."
4. `p2s3-door-ajar`: "Wide, the dark hall corridor seen from beside her bedroom door (the edge of her shut door and the
   thin warm line of light under it in the near right of the panel): far down the hall, his own room's door is ALMOST
   shut, a narrow gap of faint cool light, his hand on the door's edge and a sliver of his face looking out toward her
   door one last time. The steel almirah stands closed against the hall wall in between. He is tiny in the frame; the
   empty dark hall is the picture."

### Grid E, `p2-gridE.png` (S3: torch and the three inserts)

Grid wrapper: the Grid D wrapper above, plus "Upload: the Grid D image; the almirah and its contents must match it
exactly. In every panel the only light is his phone torch, a round cool-white beam with soft edges; the rest is dark blue."

1. `p2s3-torch`: "Medium shot in the dark hall: he crouches at the open steel almirah, his phone in his right hand with
   the torch on (we see the phone's plain dark back, the screen toward him), the beam on the middle shelf; his left hand
   pushes a stack of things aside without a plan. Face blank, lit from the side by the torch spill, searching for any
   idea at all. He is about half the panel height; the hall around him, her door's warm line at the edge of the frame."
2. `p2s3-ins-cards`: "Close insert in the torch beam: the stack of old Indian wedding cards (red, gold and cream envelopes,
   ornate borders, NO writing) held tight with a rubber band on the almirah shelf; his fingers lift its corner. Hands and
   objects only."
3. `p2s3-ins-paper`: "Close insert in the torch beam: sheets of used gift paper (small pattern of flowers and stars, no
   writing) folded perfectly flat and pressed as if ironed, stacked neatly on the shelf; his fingertips slide the top
   sheet aside. Hands and objects only."
4. `p2s3-ins-bags`: "Close insert in the torch beam: a pile of plastic polythene shopping bags, each folded into a small
   neat triangle, packed tightly in a row on the shelf, a little shiny in the light, no printing on them; his hand
   pushes past them. Hands and objects only."

### Single edits (Version B method from P1 ART-MAP: square crop, edit, fit back, feathered paste; room pixel-identical)

- `p2s2-reflect-down`: face-only edit of `p2s2-reflect`: "the same picture, only the reflected face changes: he cannot hold
  his own gaze; eyes go down, head a little lower, lips pressed, chin tight. No tears, no cheek shine." Paste only the
  reflected face and neck ellipse; the monitor frame, desk, dome and phone stay pixel-identical (the phone-edge glow
  overlay must still fit).
- `p2s3-alm-palm`: edit of `p2s3-alm-open`: "the same picture, but the almirah's right door is still CLOSED: his left palm
  flat on the door, his right hand on the chrome handle about to turn it, head turned toward her door, eyes on it." Paste
  the almirah door region and both arms only; the hall, her door and the light line stay pixel-identical. (Closing a door
  in an edit is cleaner than opening one, so the open pose is the grid panel.)
- `p2s3-door-shut`: edit of `p2s3-door-ajar`: "the same picture, only his door changes: now fully shut, no hand, no face,
  a thin cool line of light under it." Paste the far door region only; her door's warm line in the foreground stays
  pixel-identical.

No mouth grids (nobody speaks in S2 or S3).

**Fallback for `p2s2-reflect`** (if two tries give no readable reflected face): redraw it with the screen plain glossy
black and composite the reflection ourselves inside a screen mask: a mirrored, blue-tinted copy of a separate frontal
face crop (ask for it as a single image: "his face and shoulders, frontal, ashamed, lit dimly from one side"), at 30 to 40
percent opacity, screen blend. That is a screen composite, not a warp.

**Gate before scenes** (reel SKILL steps 6 and 9): a separate checker agent judges framing on every panel (him at most
about half the frame, room visible both sides; the inserts are exempt). Full-size crops of every face and hand: two
headphone cups on the neck, on `p2s2-reflect` the reflected face plus his real shoulder together at most half the frame, both ears bare and normal, fingers (five, on the button, the door, the box), phone back
toward us or face down, no logos, every label slip blank, the dome CLOSED, no tears or cheek dots, the almirah and its
contents the same across Grid D and Grid E, the two saree boxes identical.

## Decisions for the producer

1. S2 runs 7.60 s, not "about 6": the script's HOLD 4.0 on his face plus the walk and the switch need it.
2. The phone stays face down, as the script says; "11:10" is read from a small corner time stamp while its edges glow
   for a second. No lock screen is built (the producer summary's lock screen conflicts with "face down").
3. "His face lit only by the hall light": the hall is dark (S1), so his face is lit by the low desk lamp (S4 says "the
   desk lamp low", so it is on) plus the faint cool spill from the open door. The monitor's blue light is gone after the
   switch, so the room visibly drops darker.
4. The fan in "the fan winds down" is the PC's fan: a one-shot wind-down sound, not a ceiling-fan bed.
5. Part 1's last image of his desk had the dome lifted (`s7b-cover-lifted`); S2 shows it closed again because the script
   says "the covered plate". He covered it back off screen.
