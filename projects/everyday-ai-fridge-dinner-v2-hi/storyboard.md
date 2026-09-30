# Storyboard: Kuch bhi ki saza (reel three, fridge dinner v2)

> **Superseded opening (2026-09-30):** sections A and the narrator opener below describe the first
> cut. The posted reel opens on Mummy asking, Beta's "kuch bhi", the rule, her writing the note and a
> next-day time jump: see `script-hi.txt` (v3/v4) and compositions `01-sawaal` to `02-aaj`, with the
> grid 5 panels (q01 to q04). The ending order is now table (16) then kitchen (17). Total 79.7 s.

Director's plan, 2026-09-30. Audio is final (17 beats, 71.46 s, `media/voice/timing.json`). Cast:
Mummy, Beta, off-screen narrator. No Papa anywhere. Research behind the choices:
`docs/research/filmmaking-shorts.md`. Script: `script-roman.txt` (SEE notes in `script-hi.txt`).
Run: `media/runs/2026-09-28-fridge-hindi.md`. Model: `projects/everyday-ai-ac-16-hi/storyboard.md`.

## Decisions (stated, not asked)

- **The audio is not touched.** The LEAD 0.4 and every HOLD are already inside the beats (01's first
  word is at 0.55; 03 speech ends 11.90, beat ends 13.43; 10 speech ends 42.50, beat ends 44.85; 13
  speech ends 52.57, beat ends 54.53). The reel is exactly **71.46 s**. Negative word offsets in
  timing.json are transcription slop: those words start at their beat's start.
- **Lip flap (new).** Every shot in which Mummy or Beta speaks is a **TALKING shot**: the speaker's
  face front or three-quarter, mouth unobstructed (no hand, phone, apron, plate or spoon over or
  just under it), **face about a third of the frame width (340 to 380 px of 1080 at scale 1.0; never
  under 300 px on screen at any moment of the line)**, waist-up medium shot: top of the head at about
  y 450 to 500, eyes about y 700, mouth about y 800 to 900, the room visible above the head and on
  both sides. This matches the approved lip-flap test (face about 380 px, mouth about 100 px) and
  still keeps the character under half the frame area in a 9:16 panel (head about 350 x 420 plus a
  waist-up torso is roughly 45 percent), so it is a medium shot, not a face-filling close-up. Pushes on
  talking shots are anchored on the face, so the mouth never drifts into the bottom sticker band
  (y 1160 and below). **Every talking panel is drawn with the mouth CLOSED** in the shape that fits the
  expression; the panel is mouth state 0 and the mouth grid adds states 1 to 3. So a talking panel
  also works in a silent reaction (mouth stays at 0). One speaker per talking panel; the one
  two-shot (p15) moves only Mummy's mouth (her face about 300 px, nearer the camera, pushed to 1.10
  during her line; Beta's face smaller, inside x 160 to 900).
- **Same-panel continuations are moves, not cuts.** Where the same panel carries on (S03 into S04,
  S22b into S23) there is no cut: the scale carries over and any punch-in is a fast camera move. A 5
  percent scale jump on one still reads as a glitch. No listener cutaways while a character speaks: the
  speaker is on screen for all of their line.
- **Line 07 departs from the SEE note.** The SEE note puts the chat under Beta's prompt line; the lip
  flap rule needs his face. So Beta talks on screen for all of 07 (22.31 to 25.10), the photo is a
  shutter flash just before it (21.80), and the chat opens in the 1.0 s tail after "hai": photo
  bubble, the full real prompt fills in, send, loading dots. The prompt stays visible at the top of
  the chat while the narrator reads the cards, so it is read.
- **Two further SEE departures.** Mummy "drops the apron over Beta's head" is a cut on action (she
  holds it out in p06, it lands in p07). "Mummy's nose appears round the door" is its own panel
  (p11), because a still cannot slide a nose in.
- **Geography, fixed for every shot.** Living room as on `home-location-sheet.png` (a): camera faces
  the sofa wall, front door left, **kitchen doorway right**, olive sofa centre. The **fridge stands
  against the kitchen's left wall, in the sightline of the doorway**, so its door and note read at an
  angle through the doorway in the living-room wide and from the dining table. **Kitchen** (camera
  inside, facing the counter): fridge on the LEFT (this also keeps the note overlay far from the
  right-side button zone), two-burner
  stove centre with a black iron kadhai, steel utensil rack, cream tiles, window over the sink on the
  right, doorway at the right edge. **Dining**: a small wooden four-seat table in the living room's
  right corner, just outside the kitchen doorway; camera at the table looking toward the doorway, so
  the fridge and its note sit in the background, screen-right. Mummy sits screen-left at the table;
  Beta stands screen-right. Look right = toward Beta and the fridge.
- **The fridge.** Silver two-door, freezer on top, a couple of plain fruit magnets. Inside it matches
  `media/art/01-fridge.png` shelf for shelf (upload that image with every grid that shows the inside).
  01-fridge.png itself is the photo Beta takes and sends: it is not redrawn.
- **The note.** A blank white paper sheet taped at eye level on the fridge's lower door in EVERY
  panel where the closed fridge shows (p01, p02, p09, p12, p14, p16). Its text is ours: "KUCH BHI" in
  black marker with a red cross, an overlay placed on the drawn sheet in every such shot. With the
  door open (p08) the note faces away and is not seen.
- **The apron is the prop, and it travels** (no belan, no ladle in this reel). Mustard-yellow cotton
  apron, thin red border, one front pocket, white neck strap and waist ties. Mummy wears it p01 to
  p03; holds it out p06; it lands on Beta's head p07; Beta wears it tied p08 to p13; it is round
  Mummy's neck p15 and tied on her p16. Beta pulls it off and holds it bunched in p13b. Mummy has
  no apron in p11, p12, p14 (Beta has it).
- **Clothes and light, every panel.** Mummy: cream kurta with small pink-green flower print, green
  dupatta over one shoulder, green salwar, bindi, bun, gold bangles. Beta: navy t-shirt, grey track
  pants with a side stripe, black phone. **Evening**: warm lamp light in the living room, dusk blue
  and orange in the windows, warm tube light in the kitchen. Ceiling fan off (it is evening; the
  fan-blade overlay is not needed). No clocks with hands, no text anywhere in the art.
- **Crop and scale.** Panels are upscaled to 1440 wide; no shot crops tighter than 1.3x, and **push-ins
  on character shots stay at or under 1.10x**. Any shift or shake of N px needs scale 1 + 2N/1080 or
  more for the whole move (12 px shake: 1.03; 40 px drop: 1.08).
- **A still cannot move a part of itself.** Motion is the whole panel (push, pan, drop, bob, shake,
  tilt), cuts between panels, our overlays (note text, steam, glow, doodles, stickers, chat UI) and
  the mouth states. Nothing asks a drawn arm or apron to move.
- **Sync rule.** A sticker or pop lands 0.1 to 0.2 s BEFORE the word it names; a comic sting lands
  with or just after the visual; a twist sticker lands after the punch word.
- **Sticker exits.** A sticker exits with its shot unless an exit is given. Exceptions, stated in the
  shots: "Aaj ka rule" spans S01 and S02 (repeated at the same spot) and exits 3.90; the equation
  exits 42.55; the question sticker spans S26 and S27 (repeated) to the end.
- **Mouth timing.** A talking shot's mouth grid is driven only from its beat's start; before that
  (S07 from 12.90 to 13.43) and after the speech ends, the mouth sits at state 0.
- **Scale matches across freeze cuts.** Where two panels share a framing and cut directly (p12 to p14
  at the second freeze), the second opens at the scale the first ended on, so the cut reads as a
  freeze, not a jump. p04 and p05 do not need this: p06 sits between them.
- **Music: two moods, one file** of exactly 71.46 s. A, lively comic (0 to 44.80); 0.6 s
  `acrossfade` centred on 44.80 (Mummy's "Waah"); B, lighter and warm, to the end. Drops below.

## Timeline and word anchors

| Beat | Speaker | Start | End | Speech | Silence inside the beat |
|---|---|---|---|---|---|
| 01-mana | NARRATOR | 0.00 | 3.90 | 0.55 to 3.86 | LEAD 0.4 |
| 02-rule | MUMMY | 3.90 | 10.21 | 4.49 to 9.81 (sigh from 3.95) | |
| 03-kuch-bhi | BETA | 10.21 | 13.43 | 10.21 to 11.90 | **freeze 11.90 to 13.43** |
| 04-nahi | BETA | 13.43 | 16.18 | 13.43 to 15.81 (gulp at the start) | |
| 05-kitchen | MUMMY | 16.18 | 19.67 | 16.26 to 18.68 (soft laugh 16.8 to 17.6) | 0.99 (apron drop) |
| 06-bachao | BETA | 19.67 | 22.31 | 19.76 to 21.76 | |
| 07-prompt | BETA | 22.31 | 26.12 | 22.35 to 25.08 | 1.04 (chat send) |
| 08-options | NARRATOR | 26.12 | 30.49 | 26.12 to 30.12 | |
| 09-best | NARRATOR | 30.49 | 38.01 | 30.49 to 37.55 | |
| 10-takeaway | NARRATOR | 38.01 | 44.85 | 38.01 to 42.50 | **cooking montage 42.50 to 44.85** |
| 11-hotel | MUMMY | 44.85 | 49.29 | 44.85 to 48.25 (gasp at the start) | 1.04 (Beta proud) |
| 12-kal | BETA | 49.29 | 51.80 | 49.29 to 51.41 | |
| 13-mummy-kuch | MUMMY | 51.80 | 54.53 | 51.80 to 52.57 | **freeze 52.57 to 54.53** |
| 14-aapka | BETA | 54.53 | 57.34 | 54.56 to 56.86 (laugh 55.1 to 56.0) | |
| 15-mummy-bachao | MUMMY | 57.34 | 60.21 | 57.34 to 58.95 | 1.26 |
| 16-share | NARRATOR | 60.21 | 64.42 | 60.21 to 63.90 | |
| 17-comment | NARRATOR | 64.42 | 71.46 | 64.42 to 70.43 | 1.03 end |

Word anchors (absolute seconds): Aaj 0.55, kuch 1.69, bhi 2.19, bolna 2.36, mana 2.89, hai 3.27;
Raat 4.49, banaun 5.65, Aur 5.84, suno 6.68, jo 7.20, kuch 7.62, bolega 8.02, khana 8.63, wahi 8.98,
banayega 9.24; Hmm 10.21, kuch 11.18, bhi 11.56; Matlab 13.43, kuch 14.17, bhi 15.31, nahi 15.47;
Kitchen 16.26, tumhara 17.70, beta 18.25; ChatGPT 19.76, bachao 21.12; Isse 22.35, aadhe 23.10,
ghante 23.40, kya 23.97, ban 24.45, hai 24.93; Photo 26.12, dekh 26.94, teen 27.38, option 28.03,
teeno 28.56, aadhe 29.08, andar 29.80; Sabse 30.49, best 32.23, spicy 33.63, egg 34.34, rice 34.86,
Fridge 34.95, pake 35.21, chawal 35.48, bees 36.32, minute 36.70, andar 37.27; Fridge 38.01, photo
38.99, time 39.68, batao 39.87, ghar 40.86, usi 41.49, dinner 42.32; Waah 44.85, Hotel 46.15, jaisa
46.63, Ek 47.27, plate 47.81, aur 48.05; To 49.29, Mummy 49.79, kal 50.47, banaun 51.27; Kuch 51.80,
bhi 52.35; Kitchen 54.56, aapka 56.14, Mummy 56.47; ChatGPT 57.34, bachao 58.47; ghar 60.21, kuch
61.06, wale 61.63, video 63.04, share 63.32, karo 63.60; Aapke 64.42, zyada 66.08, kuch 66.33, kaun
66.78, hai 67.60, Comment 68.11, karo 68.97, follow 69.88, karo 70.12.

## Shots

Sizes: WS wide, MS medium, MCU medium close-up, ECU extreme close-up, INS insert. Panel ids (p01 to
p16, plus p13b) refer to the ART LIST. **TALKING: yes (SPEAKER)** means the mouth grid of that panel is driven
by that speaker's beat WAV; **no** means mouth state 0 (closed). 31 shots.

### A. The rule (0.00 to 10.21): music A from frame one

**S01 | LEAD + 01 | 0.00 to 2.98 (2.98 s) | TALKING: no (narrator)** Kitchen, MS, p01: Mummy (apron
on) seen three-quarter from behind, face in profile, firm satisfied smile, palm pressing the blank
note onto the closed fridge door. Our note overlay reads "KUCH BHI" from frame one (the hook). Move:
10 px slap shake at 0.10 (panel at 1.02), then push toward the note 1.02 to 1.08 by 2.90. The red
cross draws in two strokes at 2.70 and 2.80 (lands before "mana" 2.89). Sticker chip "Aaj ka rule"
(red pill, x 90 to 520, y 260 to 370) pops at 0.25, repeats in S02 and exits 3.90. SFX: paper-slap 0.10, pop
0.25, marker-squeak 2.70 and 2.80. Music: track A in at 0.00, ramp to bed level by 0.5.

**S02 | 01 | 2.98 to 3.90 (0.92 s) | TALKING: no** Living room WS, p02, geography shot: Beta sprawled
on the olive sofa scrolling his phone; the kitchen doorway on the right, the fridge with the note
just visible inside it, Mummy small in the doorway (apron on). Lamp on, dusk in the window. Move:
slow push 1.00 to 1.04 toward the sofa; lamp-glow flicker overlay. Our small note overlay on the
fridge door. SFX: amb-evening bed starts 2.98 (room tone, faint street, a distant pressure-cooker
whistle at 3.4), phone-scroll tick 3.2 (low).

**S03 | 02 | 3.90 to 7.45 (3.55 s) | TALKING: yes (MUMMY)** Living room MS, p03: Mummy by the
kitchen doorway, apron on, one hand on hip, other hand raised at shoulder height with the index
finger up (clear of the face). Expression: exasperated, tired eyes, brows knitted (matches the sigh
and "Raat ko kya banaun?"). Move: on the sigh the panel sinks 10 px and rises (3.95 to 4.45, scale
1.02), then slow push 1.02 to 1.05, anchored on her face. Doodle: a wobbly "?" pops over her head at
5.50 (before "banaun" 5.65). SFX: pop-soft 5.50.

**S04 | 02 | 7.45 to 10.21 (2.76 s) | TALKING: yes (MUMMY)** Same p03, **same shot continues, no
cut**: a fast punch-in 1.05 to 1.10 over 7.40 to 7.62 (lands on "kuch"), ease-out, re-centred on her
face and raised finger: the rule. Holds 1.10 (plus a 1 px per second drift). Shake 6 px at 9.20 (before
"banayega" 9.24). Sticker "Saza: khana banao!" (white card, red text, x 110 to 900, y 1180 to 1330)
lands at 8.45 (before "khana" 8.63). SFX: pop 8.45, impact-bass-2 at low gain 9.24.

### B. Caught (10.21 to 19.67)

**S05 | 03 | 10.21 to 11.95 (1.74 s) | TALKING: yes (BETA)** Sofa MS, p04: Beta reclined, head upright, phone
held low at belly height in both hands, face three-quarter to camera, eyes on the phone, bored half-lidded
(distracted, fast "Hmm... kuch bhi"). Phone-glow flicker overlay on his face. Move: slow drift 1.00
to 1.04. SFX: phone-scroll ticks 10.4 and 11.0 (low).

**S06 | SILENT FREEZE (in 03) | 11.95 to 12.90 (0.95 s)**
- S06a 11.95 to 12.40, p04 held, **TALKING: no**: all drift stops dead, one snap to 1.07 on his face
  at 11.97. Sticker "Rule toda!" (red, x 200 to 880, y 270 to 420, tilt -5) slams at 12.00. SFX:
  record-scratch 11.95. Music: drop at 11.92, d 3.95 (returns 15.87).
- S06b 12.40 to 12.90, p06, **TALKING: no**: Mummy is already smiling (mischievous, apron dangling
  from her hand). Micro push 1.00 to 1.03; sparkle doodle on her smile at 12.45. SFX: sparkle 12.45
  (low). "Rule toda!" does not repeat here.

**S07 | 04 | 12.90 to 16.18 (3.28 s) | TALKING: yes (BETA)** Sofa MS, p05 (same framing as p04):
Beta sat up, phone lowered to his lap, eyes wide and looking up screen-right at Mummy, sweat drop,
mouth drawn closed tight (nervous, gulps). Our sweat drop slides down his temple 13.0 to 13.6. Move:
slow push 1.00 to 1.05; at 15.30 (before "nahi" 15.47) a head-shake wobble, x plus and minus 8 px,
two cycles in 0.3 s. SFX: gulp is in the voice; water-drop plink 13.55 (low). Music back at 15.87
with its next phrase.

**S08 | 05 | 16.18 to 18.72 (2.54 s) | TALKING: yes (MUMMY)** Living room MS, p06: Mummy by the
kitchen doorway, apron off and dangling from one hand held out to the side at shoulder height (clear
of the face), other hand on hip, sweet mischievous smile, eyes narrowed (laughs softly, slow). Move:
slow push 1.00 to 1.06; at 17.55 (before "tumhara" 17.70) a 12 px nudge screen-left, the offer toward
Beta (scale 1.06 covers). Sparkle doodles twinkle round the apron. SFX: chime (low) 17.58.

**S09 | SILENT (in 05) | 18.72 to 19.67 (0.95 s) | TALKING: no** Sofa two-shot MS, p07: the apron
has flopped over Beta's head, his eyes peeking out from under it; Mummy beside him letting go, sweet
smile. Cut on action from S08's offer. Move: the panel drops in 40 px from above and settles with a
small bounce (scale 1.08), then holds at 1.06. Sticker "Saza mil gayi!" (x 150 to 880, y 1180 to
1330) pops 18.90. SFX: swish-soft 18.70, cushion-puff 18.82, pop 18.90.

### C. The kitchen and the chat (19.67 to 26.12)

**S10 | 06 | 19.67 to 21.80 (2.13 s) | TALKING: yes (BETA)** Kitchen MS, p08: Beta, apron tied on,
beside the open fridge (door open to the left, the inside exactly as 01-fridge.png), phone in one hand
at chest height pointed toward the fridge, face three-quarter to camera, eyes wide, brows up
(panicked). Entry: whip pan from the right (0.15 s slide plus blur streak). Fridge-light glow overlay
pulses cold white on him. Move: slow push 1.02 to 1.05 anchored on his face (so S12 picks up at
1.05). Shake 10 px at 21.05 (before "bachao" 21.12). Sticker "SOS!" (red, x 130
to 470, y 270 to 420) pops 21.05. SFX: whoosh-short 19.64, fridge-open 19.72, amb-kitchen bed on
(fridge hum) 19.72, pop 21.05.

**S11 | gap between 06 and 07 | 21.80 to 22.31 (0.51 s) | TALKING: no** INS, the real photo:
01-fridge.png full frame inside our camera viewfinder (four white corner brackets, a round white
shutter button at x 480 to 600, y 1360 to 1480). Shutter flash (white, 0.1 s) at 22.00. Move: push
1.01 to 1.04 (the photo scales to 1080 x 1919, so 1.01 covers the last pixel row). SFX:
camera-shutter 22.00. Under the 0.6 s floor on purpose: an insert flash of one prop and a shutter.

**S12 | 07 | 22.31 to 25.10 (2.79 s) | TALKING: yes (BETA)** Same p08, recut at 1.05 pushing to
1.10, nervous now. Sticker chip "30 min" with a stopwatch icon (x 90 to 420, y 270 to 400) pops at
22.95 (before "aadhe" 23.10). SFX: pop 22.95, typing (low) 24.3 to 25.0 (he is typing as he asks).

**S13 | 07 tail (silent) | 25.10 to 26.12 (1.02 s) | TALKING: no** CHAT C1 (see THE CHAT): photo
bubble, prompt fills, send, dots. SFX: typing 25.22 to 25.70, click 25.74, whoosh-short 25.76, riser
25.85 to 26.30 (low). Music: drop at 25.10, d 2.1 (returns 27.20 with the cards).

### D. The answer (26.12 to 38.01): narrator over our chat and the real photo

**S14 | 08 | 26.12 to 30.49 (4.37 s) | TALKING: no (narrator)** CHAT C2 and C3: answer line, three cards, times. Move: the
whole chat pushes 1.00 to 1.03. SFX: pop x3 at 27.22, 27.42, 27.62; tick x3 (soft click) at 28.95,
29.15, 29.35.

**S15 | 09 | 30.49 to 34.95 (4.46 s) | TALKING: no (narrator)** CHAT C4: drumroll, Best badge, card 1 up front, its
ingredients. SFX: drumroll 30.90 to 32.05, stamp-thud (low) plus chime 32.05, whoosh-short 32.30
(cards 2 and 3 slide), pop-soft x6 34.00 to 34.75. Music: drop 30.90, d 1.25 (only the drumroll).

**S16 | 09 | 34.95 to 38.01 (3.06 s) | TALKING: no (narrator)** INS, the real photo again (01-fridge.png, no viewfinder):
match cut from the "cooked rice" chip. Our warm glow ring pulses round the steel bowl of cooked rice
(the bowl sits at about x 650 to 990, y 630 to 860 at 1080 wide) from 35.10 (before "pake chawal"
35.21). Move: push toward the bowl 1.01 to 1.10 (anchor on the bowl, which comes inward as it grows).
Sticker "20 min" timer (stopwatch icon, gold, x 120 to 520, y 1180 to 1330) pops
at 36.18 (before "bees" 36.32; at this scale the band covers the shelf edge and the crisper drawer,
the tomatoes end near y 1180); its hand sweeps once to 37.27 ("andar"). SFX: sparkle 35.10, pop
36.18, clock-tick 36.3 to 37.2 (low), ding (chime) 37.27.

### E. Cooking (38.01 to 44.85)

**S17 | 10 | 38.01 to 42.55 (4.54 s) | TALKING: no (narrator)** Kitchen WS, p09: Beta in the apron at
the stove tossing rice in the kadhai, focused and a little proud; on the counter the things from the
fridge (eggs, red onions, tomatoes, green chillies, a carrot, the steel bowl of cooked rice, half a
lemon); his phone propped against the tiles; the fridge closed on the left with the note (our text
overlay). Overlays: blue gas-flame flicker, rising steam. Move: slow push 1.00 to 1.06 toward Beta.
Equation sticker at the top, built word by word (white chips, x 90 to 930, y 260 to 470, two rows if
needed): "Fridge photo" 38.85 (before "photo" 38.99), "+ time" 39.52 (before "time" 39.68), "=
Dinner" 42.15 (before "dinner" 42.32). SFX: gas-lighter 38.10, sizzle-bed (low) 38.30, pop x3.

**S18 | SILENT COOKING MONTAGE (in 10) | 42.55 to 44.85 (2.30 s) | TALKING: no** The equation exits
42.55.
- S18a 42.55 to 43.35, INS ECU p10: the kadhai, spicy egg fried rice mid-toss, grains and egg bits in
  the air, steam, Beta's hand with the spatula. Move: two toss bobs, 14 px up at 42.60 and 43.00
  (scale 1.04), push 1.04 to 1.08; our steam overlay. SFX: sizzle loud 42.55, spatula-clank 42.62 and
  43.02, egg-crack 42.58 (it reads as the egg going in).
- S18b 43.35 to 44.05, p09 recut at 1.08: Beta tossing; one bob 8 px at 43.55; steam thickens. SFX:
  whoosh-short (toss) 43.52.
- S18c 44.05 to 44.85, p11: Mummy's head and shoulders leaning round the kitchen doorframe (screen
  right), no apron, eyes closed, nose up, blissful sniff. Our aroma-swirl lines drift in from the
  left to her nose. Move: slow push 1.00 to 1.05, a 6 px lean-in nudge at 44.35. SFX: sniff 44.20 and
  44.50.
Music: track A runs through the montage; crossfade to B centred on 44.80.

### F. The dining table (44.85 to 60.21): music B

**S19 | 11 | 44.85 to 48.30 (3.45 s) | TALKING: yes (MUMMY)** Dining MS, p12: Mummy seated at the
table, no apron, plate of egg fried rice held out toward screen-right at chest height (well below the
chin), spoon resting in the plate; eyes wide, brows up, delighted (the gasp and "Waah!"). Behind her,
through the doorway, the fridge with the note (our text overlay, small; the drawn note sits at about
x 650 to 900, y 600 to 850, clear of the button zone). Move: slow push 1.00 to
1.06; at 47.15 (before "Ek" 47.27) a 12 px nudge screen-right (plate out). Sticker "5 star!" with
three gold stars (x 120 to 560, y 270 to 420) pops 46.00 (before "Hotel" 46.15). SFX: sparkle 44.90,
pop 46.00, plate-clink 47.80.

**S20 | 11 tail + 12 | 48.30 to 51.80 (3.50 s) | TALKING: no until 49.29, then yes (BETA)** Dining
MS, p13: Beta standing screen-right by the table, apron on, kadhai in one hand and a steel serving
spoon in the other at waist height, chest out, smug proud grin, looking screen-left at Mummy. Chest
puff: scale bump 1.00 to 1.03 at 48.35. Sticker "Masterchef Beta" (x 140 to 900, y 1180 to 1320)
pops 48.40 and exits 49.25. Move: slow push 1.03 to 1.07 under "To Mummy... kal kya banaun?". SFX:
chime 48.40, plate-clink (spoon on kadhai) 48.55.

**S21 | 13 | 51.80 to 52.62 (0.82 s) | TALKING: yes (MUMMY)** p12 again, cut in at 1.06 with a quick
push to 1.10, happy, fast "Kuch bhi!". No sticker, no SFX: the line is the punch.

**S22 | SILENT FREEZE (in 13) | 52.62 to 54.53 (1.91 s) | TALKING: no**
- S22a 52.62 to 53.55, p14 (same framing AND the same pose as p12: plate still held out at chest
  height, spoon resting in it; only the face changes): Mummy frozen, eyes slid screen-right to the
  fridge in the background, tight "oops" mouth. The panel holds dead
  still 0.2 s at 1.10 (the scale S21 ended on), then micro push 1.10 to 1.12. The note overlay on the fridge flashes red at 52.90.
  SFX: record-scratch 52.60 (the callback of S06), ting (ping, low) 52.90, crickets 52.80 to 54.40.
  Music: drop 52.58, d 1.95 (returns 54.53).
- S22b 53.55 to 54.53, p13b (mischievous, not p13's proud face): Beta's slow sly grin, apron just
  pulled off and bunched in his hand, slow push 1.00 to 1.05 anchored on his face, a sparkle on his
  grin at 53.70.
  Sticker "Pakdi gayi!" (x 150 to 880, y 270 to 420) pops 53.62 and exits 54.55. SFX: sparkle
  53.70, pop 53.62.

**S23 | 14 | 54.53 to 57.34 (2.81 s) | TALKING: yes (BETA)** p13b, **same shot as S22b continues,
no cut**, push 1.05 to 1.10, mischievous (slow, with a laugh); the mouth grid starts at 54.53. During the laugh (55.1 to 55.9) the panel jiggles 3 px at about
5 Hz. At 56.70 it slides 20 px screen-left (he steps toward Mummy with the apron; scale 1.10 covers).
"Pakdi gayi!" exits 54.55. SFX: swish-soft 57.10 (the apron flung).

**S24 | 15 + hold | 57.34 to 60.21 (2.87 s) | TALKING: yes (MUMMY; Beta in frame, static)** Dining
MS two-shot, p15: Mummy with the apron now round her neck over her kurta, both hands clutching a phone
at chest height, eyes wide, brows up, panicked; Beta behind her right shoulder laughing, eyes
squeezed shut, closed-mouth grin. Cut on action: the panel drops 16 px as the apron lands at 57.34
(scale 1.04), then pushes 1.04 to 1.10 anchored on Mummy's face by 58.95 (her face reaches about
330 px). Shake 12 px at 58.40 (before "bachao" 58.47). Sticker "Ab Mummy ki baari!" (x 110 to
900, y 1180 to 1330) lands 59.05, after "bachao" ends. SFX: cushion-puff (the apron) 57.36, phone-grab
57.45, impact-bass-1 (low) 58.47, pop 59.05. Music B full again from 59.0.

### G. Close (60.21 to 71.46): narrator asks

**S25 | 16 | 60.21 to 64.42 (4.21 s) | TALKING: no** Kitchen WS, p16: Mummy in the apron at the
stove, phone held up in one hand, stirring the kadhai with the other, resigned but game; Beta leaning
in the doorway at the right, arms crossed, laughing; the fridge with the note on the left (our text
overlay). Steam overlay. Move: slow push 1.00 to 1.05. Share card "Kuch bhi wale ko share karo" with
a paper-plane arrow (white card, x 100 to 900, y 1160 to 1360) lands 63.15 (before "share" 63.32);
the arrow flicks at 63.60. SFX: sizzle-bed-end (low) 60.21, pop 63.15, whoosh-short 63.60.

**S26 | 17 | 64.42 to 67.95 (3.53 s) | TALKING: no** p15 again (Mummy with the phone, Beta laughing):
the answer to the question is on screen. Move: slow push 1.02 to 1.07. Question sticker "Sabse
zyada kuch bhi kaun bolta hai?" with a comment-bubble icon (two lines, x 100 to 900, y 270 to 500)
lands 64.30 and stays to the end (repeated in S27). The share card exits 64.30. SFX: pop 64.30.

**S27 | 17 | 67.95 to 71.46 (3.51 s) | TALKING: no** p16 back at 1.06, slow pull to 1.00 (settled by
71.0). The question sticker stays, its bubble icon bounces at 67.95 (before "Comment" 68.11). "Follow
karo" pill (x 300 to 780, y 1200 to 1330) bounces in at 69.72 (before "follow" 69.88). SFX: pop
67.95, pop 69.72. Music: B fades over the last 1.0 s. **Loop:** the last frame is the kitchen with
the note on the fridge; the first frame is the note being slapped on.

## THE CHAT (our own UI)

Plain light UI, "ChatGPT" as plain grey text in the top bar, no logo, no real app chrome. Panel x 90
to 900, y 260 to 1440, white, 36 px corners, soft shadow over a blurred, darkened p08 (the kitchen
behind). Text Baloo 2, 44 to 52 px. User bubbles right, light grey; the answer on the left, plain.
Every string is from the run; en-dashes in the run's times are shown as hyphens; no em-dashes.

- **C1, 25.10 to 26.12.** The photo bubble slides up at 25.12: 01-fridge.png as a 330 x 420
  thumbnail (the real upload, cropped to its top three shelves). The prompt bubble fills in fast
  25.25 to 25.70: "Isse aadhe ghante mein kya ban sakta hai? Teen option do, best bhi batao." Send
  pressed 25.74, both bubbles lift to the top; three-dot loading bubble 25.85 to 26.20.
- **C2, 26.12 to 27.20.** Photo and prompt compact at the top (y 290 to 520, still readable). The
  answer's first line types in 26.15 to 26.90: "Haan, is fridge mein 30 minutes ke andar 3 solid
  options ban sakte hain:"
- **C3, 27.20 to 30.49.** Three cards pop, one per beat of "teen" (27.22, 27.42, 27.62), stacked y 640
  to 1400, each with a time chip on the right edge of the card (inside x 900):
  1. "Spicy Egg Fried Rice" | "15-20 min"
  2. "Palak Paneer + Rice" | "25-30 min"
  3. "Masala Egg & Tomato Rice" | "20-25 min"
  The chips turn green with a tick one after another at 28.95, 29.15, 29.35 ("aadhe ghante ke andar").
- **C4, 30.49 to 34.95.** 30.90 to 32.05 card 1 pulses in time with the drumroll. A gold rosette
  badge "Best" stamps onto card 1 at 32.05 (before "best" 32.23), chat shakes 8 px. 32.30 to 32.90
  cards 2 and 3 dim to 40 percent and slide down; card 1 grows to the centre (y 600 to 1100). A yellow
  highlighter swipe crosses "Spicy Egg Fried Rice" 33.45 to 33.75 (before "spicy" 33.63). Its
  ingredient chips pop under it 34.00 to 34.75, from the run's "Use:" line: "cooked rice", "eggs",
  "onion", "tomato", "green chilli", "carrot". "cooked rice" glows at 34.85 and the cut to S16 matches
  on the rice.

## 1. ART LIST

Style for every image: the reel-one and reel-two cartoon (modern 2D Indian animated short, bold clean
outlines, soft cel shading, warm colours), vertical 9:16, **no text, numbers or logos anywhere**, the
note blank. Every character panel: characters at most about half the frame, the room always visible;
faces in the middle band (the top quarter is wall or ceiling where stickers land), at least 15
percent in from the left and right edges, no face under the right-side buttons (x > 940, y 900 to
1500). Evening warm light in every panel. Make in the art chat
(`brand/characters/README.md`), and with every grid re-upload `mummy-beta-sheet.png`,
`home-location-sheet.png`, the new kitchen sheet A1, and `media/art/01-fridge.png` for any grid that
shows the fridge. Pairs that must line up (p04 and p05, p03 and p06, p12 and p14) sit in the SAME grid.

**Paste wrapper (every grid, verbatim, then the four panel lines):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same
> cartoon style as the uploaded character and location sheets (modern 2D Indian animated short, bold
> clean outlines, soft cel shading, warm colours). Keep Mummy and Beta exactly as on their sheet
> (Mummy: cream kurta with small pink-green flower print, green dupatta over one shoulder, green
> salwar, bindi, bun, gold bangles; Beta: navy t-shirt, grey track pants with a side stripe). Evening:
> warm lamp light, dusk blue and orange in any window, warm tube light in the kitchen. Absolutely no
> text, letters, numbers or logos anywhere; the paper note on the fridge is blank white. In every
> panel the characters take at most about half the frame and the room shows above the heads and on
> both sides; faces sit in the middle of the panel height, never in the top quarter, and at least 15
> percent in from the left and right edges. Top-left: ... Top-right: ... Bottom-left: ... Bottom-right: ...

**Talking panels (9): p03, p04, p05, p06, p08, p12, p13, p13b, p15.** Each of these panel lines
ends with: "Waist-up medium shot. The face is front or three-quarter to the camera and about ONE
THIRD of the panel width; top of the head about a quarter of the way down the panel, mouth a little
above the middle. Mouth CLOSED and fully visible; no hand, phone, plate, spoon, apron or strap in
front of or just below the mouth or chin." Each later gets its own mouth grid (see below).

Standalone sheet (not a panel):
- **A1 Kitchen and dining sheet (new).** 2x2: (a) top-left, the kitchen wide, camera facing the
  counter: silver two-door fridge (freezer on top, two plain fruit magnets) against the LEFT wall
  with a blank white paper note taped at eye level on the lower door, two-burner gas stove centre
  with a black iron kadhai, steel utensil rack, cream tiles, window over the sink on the right, the
  doorway to the living room at the right edge, warm tube light, dusk in the window, nobody in it;
  (b) top-right, the dining corner: small wooden four-seat table in the living room's right corner
  (olive sofa and lamp glimpsed at the left), the kitchen doorway behind, the fridge and its blank
  note seen at an angle through it at the right of the panel but not at the edge; (c) bottom-left,
  **p13b** (below; it shares (b)'s dining corner, so drawing it here keeps the room identical and
  costs no extra image; the apron's look is fixed by the words in every prompt and first drawn in
  p01); (d) bottom-right, the fridge closed, front on, the blank note on the lower door.

Grid 1, the rule (kitchen and living room, evening):
- Top-left, p01 | kitchen, closed fridge (as A1d) | Mummy, apron on (mustard-yellow cotton, thin red border, one front pocket, white neck strap and ties) | firm satisfied smile, face in profile | seen three-quarter from behind, palm pressing the blank note onto the fridge's lower door | MS | non-talking
- Top-right, p02 | living room wide (home sheet a), lamp on, dusk window | Beta sprawled on the olive sofa, Mummy small in the kitchen doorway on the right, apron on | Beta bored on his phone | the fridge with its blank note visible at an angle through the doorway | WS | non-talking
- Bottom-left, p03 | living room, beside the kitchen doorway | Mummy, apron on | exasperated, tired half-lidded eyes, brows knitted, lips pressed | one hand on hip, other hand raised at shoulder height with the index finger up, well away from the face | waist-up MS | **TALKING (MUMMY)**
- Bottom-right, p06 | the SAME spot and framing as p03, her head in the same place | Mummy, apron OFF | sweet mischievous closed-mouth smile, eyes narrowed | the apron dangling from one hand held out to the side at shoulder height, other hand on hip | waist-up MS | **TALKING (MUMMY)**

Grid 2, caught (living room and kitchen):
- Top-left, p04 | the olive sofa, lamp and wall behind | Beta | distracted, bored, half-lidded, eyes down on the phone | reclining but head upright, phone held low at belly height in both hands, its glow on his face | waist-up MS | **TALKING (BETA)**
- Top-right, p05 | the olive sofa, SAME framing and head position as p04 | Beta | nervous, eyes wide looking up screen-right, sweat drop, lips pressed tight (gulping) | sitting up, phone lowered to his lap | waist-up MS | **TALKING (BETA)**
- Bottom-left, p07 | the olive sofa, wider | Beta with the apron flopped over his head, only his eyes peeking out; Mummy standing beside him letting go of it | Mummy sweet smile, Beta stunned | two-shot | MS | non-talking
- Bottom-right, p08 | kitchen, fridge on the left with its door swung open, the inside exactly as the uploaded 01-fridge.png (top shelf: jars, egg tray, paneer box, white milk packet; middle: palak bunch, two small lidded boxes, steel bowl of cooked rice; lower: tomatoes, red onions, green chillies, steel bowl of curd, half lemon; drawers: carrots, coriander, a capsicum, potatoes, cauliflower), cold white fridge light on him | Beta, apron tied on | panicked and anxious, eyes wide, brows up and pinched together | standing right of the open fridge, phone in one hand at chest height pointed toward the fridge, face three-quarter to camera | waist-up MS | **TALKING (BETA)**

Grid 3, cooking and the proud cook:
- Top-left, p09 | kitchen wide (as A1a) | Beta, apron on | focused, a little proud | tossing rice in the kadhai on the lit stove; on the counter eggs, red onions, tomatoes, green chillies, a carrot, the steel bowl of cooked rice, half a lemon; phone propped against the tiles; fridge closed on the left with the blank note | WS | non-talking
- Top-right, p10 | the stove, close | Beta's hand only | n/a | spicy egg fried rice mid-toss in the black iron kadhai, grains and egg bits in the air, onion, green chilli, carrot, thick steam, steel spatula | ECU insert | non-talking
- Bottom-left, p11 | the kitchen doorframe, seen from inside the kitchen | Mummy, no apron | eyes closed, nose up, blissful sniff | head and shoulders leaning round the doorframe at the right (face still 15 percent in from the edge) | MS | non-talking
- Bottom-right, p13 | dining corner (as A1b), standing at the right of the table | Beta, apron on | smug proud grin with the lips closed, chest out, looking screen-left | kadhai in one hand, steel serving spoon in the other, both at waist height | waist-up MS | **TALKING (BETA)**

Grid 4, the twist (dining corner and kitchen):
- Top-left, p12 | dining corner (as A1b), the fridge with its blank note in the background right, the note at about her eye height and not at the panel edge | Mummy, no apron, seated at the table | delighted, eyes wide, brows up, closed-mouth smile | holding a plate of egg fried rice out toward screen-right at chest height, well below the chin, a spoon resting in the plate | waist-up MS | **TALKING (MUMMY)**
- Top-right, p14 | EXACTLY the same framing, pose, plate and spoon as p12, her head in the same place; only the face changes | Mummy, no apron | frozen, eyes slid screen-right toward the fridge, tight "oops" mouth | the plate still held out at chest height | waist-up MS | non-talking
- Bottom-left, p15 | dining corner | Mummy seated nearer the camera with the apron round her neck over her kurta; Beta standing behind her right shoulder, smaller | Mummy panicked, eyes wide, brows up; Beta laughing, eyes squeezed shut, closed-mouth grin | Mummy clutching a phone in both hands at chest height, below the chin | MS two-shot, Mummy's face about 30 percent of the width, Beta's face at least 15 percent in from the right edge | **TALKING (MUMMY; Beta static)**
- Bottom-right, p16 | kitchen wide (as A1a) | Mummy in the apron, tied, at the stove; Beta leaning in the doorway at the right | Mummy resigned but game, Beta laughing, arms crossed | Mummy reading the phone held up in one hand, stirring the kadhai with the other; fridge with the blank note on the left | WS | non-talking; also the cover candidate

A1 slot (c):
- p13b | dining corner (as A1b), waist-up at the right of the table as p13 will be | Beta, apron just pulled off over his head, held bunched in one hand at waist height; the kadhai set down on the table | sly mischievous grin with the lips closed, one eyebrow up, eyes toward screen-left | standing at the right of the table, leaning slightly toward screen-left | waist-up MS | **TALKING (BETA)**

Total: 17 panels in 4 grids plus the A1 sheet (p13b rides in A1's slot (c)), so still five images.
01-fridge.png is reused as the photo (S11, S16) and the chat thumbnail; it is not redrawn.

### Apron and note, panel by panel

| Panel | Apron | Note visible |
|---|---|---|
| p01, p02, p03 | Mummy wears it | p01, p02 |
| p04, p05 | (Mummy off screen) | no |
| p06 | Mummy holds it out | no |
| p07 | on Beta's head | no |
| p08, p09, p10, p13 | Beta wears it, tied | p09 |
| p13b | Beta holds it, pulled off | no |
| p11, p12, p14 | Mummy has none | p12, p14 |
| p15 | round Mummy's neck | no |
| p16 | Mummy wears it, tied | p16 |

### Mouth grids (after the panels pass the contact sheet)

One per talking panel, nine in all, method as in `lab/lip-flap/README.md`: crop a square box round
the face from the upscaled panel, upload it to the art chat, ask for a 2x2 grid of the same face with
ONLY the mouth changed: closed (as drawn), slightly open, open, wide. Keep each mouth in the panel's
expression: happy and smug mouths open in a smile shape (p12, p13), panicked and nervous ones open
round (p05, p08, p15), tired and bored ones open small and flat (p03, p04), mischievous in a sly
smile (p06), laughing wide in a grin (p13b). Check each face is at least 300 px wide on the 1080
frame before cropping; a smaller one is redrawn, not pushed harder.

| Mouth grid | Panel | Speaker | Drives shots (beats) |
|---|---|---|---|
| M1 | p03 | MUMMY | S03, S04 (02) |
| M2 | p04 | BETA | S05 (03) |
| M3 | p05 | BETA | S07 (04) |
| M4 | p06 | MUMMY | S08 (05) |
| M5 | p08 | BETA | S10 (06), S12 (07) |
| M6 | p12 | MUMMY | S19 (11), S21 (13) |
| M7 | p13 | BETA | S20 from 49.29 (12) |
| M8 | p13b | BETA | S23 (14) |
| M9 | p15 | MUMMY | S24 (15) |

Non-talking uses of talking panels (mouth held at state 0): p04 in S06a, p06 in S06b, p13 in S20
before 49.29, p13b in S22b, p15 in S26.

## 2. SILENT BEATS (all already in the audio)

- LEAD 0.4 (0.00 to 0.55): the note slapped on the fridge, "Aaj ka rule".
- Freeze after "kuch bhi" (11.95 to 12.90, plus the gulp into 04): record scratch, "Rule toda!", Mummy
  already smiling, Beta's eyes up. Music out.
- After "beta" (18.72 to 19.67): the apron lands on his head, "Saza mil gayi!".
- After the prompt (25.10 to 26.12): the chat sends, loading dots, music out.
- Cooking montage (42.55 to 44.85): kadhai toss, Beta tossing, Mummy sniffing round the door.
- After "Ek plate aur" (48.30 to 49.29): Beta's chest puff, "Masterchef Beta".
- Freeze after Mummy's "Kuch bhi!" (52.62 to 54.53): record scratch callback, her eyes on the note,
  crickets, Beta's slow grin, "Pakdi gayi!". Music out.
- After Mummy's "bachao" (58.95 to 60.21): "Ab Mummy ki baari!" on the two-shot.

## 3. SOUND LIST

Beds keep running under every silent beat, so no silence is dead air. Cues are `{t, name, gain}`;
a file plays once to its end, so bed length is the stop time.

Already made (copy from `projects/everyday-ai-ac-16-hi/media/sfx/` into this reel's `media/sfx/`
with their `CREDITS.md` rows): paper-slap, record-scratch, gulp, water-drop, crickets, swish-soft,
cushion-puff, sizzle, clock-tick, stamp-thud. Shared library: whoosh-short, pop, ping, chime,
sparkle, riser, click, click-soft, typing, impact-bass-1, impact-bass-2.

New (Kenney CC0 packs, Wikimedia Commons CC0 or public domain, or synthesized with numpy and ffmpeg;
never ElevenLabs; list each in `media/sfx/CREDITS.md`):
- Beds: `amb-evening` (living room evening, about 20 s: low room tone, faint far street, one distant
  pressure-cooker whistle built in at 0.4 s; Commons for the whistle if a CC0 or PD one exists, else
  skip the whistle), `amb-kitchen` (fridge hum plus soft room tone, 42 s for 19.7 to 60.2 and the end
  card; synthesized), `sizzle-bed` (low frying bed, 6.5 s for 38.30 to 44.80, 0.5 s fade out) and `sizzle-bed-end` (11.3 s for 60.21 to the end), both from reel two's Commons frying source.
- Foley: `marker-squeak` (synth), `fridge-open` (Kenney rpg door creak pitched up plus a synthesized
  seal pop), `camera-shutter` (Kenney interface click layered with a short noise burst),
  `gas-lighter` (synth click plus a soft whoosh of flame), `spatula-clank` (Kenney impact metal
  light), `egg-crack` (Kenney impact soft plus a wet click, or Commons), `plate-clink` (Kenney impact
  plate light), `sniff` (Commons, a CC0 or PD sniff; fallback band-passed noise, two short inhales),
  `phone-grab` (swish-soft plus a soft click).
- Stings: `drumroll` (synthesized snare roll, 1.15 s, rising), plus reel two's record-scratch
  (twice: 11.95 and the callback at 52.60), crickets, stamp-thud at low gain.

Big comic beats (keep to about 3 or 4 per 30 s): record scratch 11.95, apron landing 18.82, SOS
21.05, Best stamp 32.05, "Waah" sparkle 44.90, record scratch 52.60, bachao hit 58.47.

Music (Kevin MacLeod, incompetech, CC BY 4.0, credit in a pinned comment). Pick by ear and by reel
one's speech-band measure; do not reuse reel two's pair (Scheming Weasel, Cheery Monday); avoid
Monkeys Spinning Monkeys, Sneaky Snitch and Fluffing a Duck (cliches).
- A, lively comic, 0.00 to 44.80: audition "Hammock Fight", "Spazzmatica Polka", "Pixel Peeker
  Polka (faster)".
- B, lighter and warm, 44.80 to 71.46: audition "Hamster March", "Easy Lemon", "Wallpaper".
- Build one file of exactly 71.46 s: A trimmed, `acrossfade` 0.6 s centred on 44.80, B trimmed or
  looped, 1.0 s fade out at the end.
- `music-drop` cues (t, d): 11.92 d 3.95 (the first freeze and the gulp), 25.10 d 2.1 (send and
  loading, back with the cards), 30.90 d 1.25 (drumroll only), 52.58 d 1.95 (the second freeze).

## 4. SAFE ZONES

- Nothing that matters at y < 230 or y > 1500, in x > 940 between y 900 and 1500, or inside the 60 px
  side margins, including during shakes, drops, slides and tilts (a tilted sticker's corners count).
- Stickers sit in two bands only: top y 260 to 500, bottom y 1160 to 1360 (allowed because
  `burnCaptions` is false), always x 60 to 940. Two stickers never share a band at once.
- The chat panel is x 90 to 900, y 260 to 1440; its time chips end inside x 900.
- In the art, faces sit in the middle band (y about 500 to 1100 at 1080 wide), at least 15 percent in
  from each side, so the top band lands on wall and the bottom band on bodies or table, never on a
  mouth. The mouth of every talking panel must stay clear of both sticker bands.
- On the real photo (S16) the rice-bowl glow reaches x 990 at y 630 to 860: above the right-side
  button zone and inside the 60 px margin, so it is allowed.
- Run `.claude/skills/reel/scripts/safe_zone_sheet.sh` on every draft.

## Facts note

`facts.md` is empty; add these rows when the scenes are built:
- From the run (`media/runs/2026-09-28-fridge-hindi.md`): the photo (01-fridge.png, the attached
  image); the prompt "Isse aadhe ghante mein kya ban sakta hai? Teen option do, best bhi batao."; the
  answer's first line; the three dish names and times (15-20, 25-30, 20-25 min, en-dashes shown as
  hyphens); the "Best" badge (the run marks option 1 "Best" and "Meri pick"); card 1's ingredient
  chips (the run's "Use:" line, six of its seven items; "basic spices" is left off, a subset, not an invention); the "20 min" sticker ("20 min ke andar ho jayega"); the cooked-rice
  glow ("cooked rice" in option 1's Use line); the narrator's lines 08 and 09.
- Story and comic labels, not AI output: "KUCH BHI" note, "Aaj ka rule", "Saza: khana banao!", "Rule
  toda!", "Saza mil gayi!", "SOS!", "30 min" (Beta's own time limit, from his prompt), "Fridge photo +
  time = Dinner" (restates the narrator's line 10), "5 star!", "Masterchef Beta", "Pakdi gayi!", "Ab
  Mummy ki baari!", the share, question and follow stickers.

## Critic pass (2026-09-30, independent storyboard critic)

Score: **6/10 before, 8.5/10 after.** Changed:
- **Face size (the blocker).** Talking faces were specced at 20 to 30 percent of the width (about
  270 px), so even at a full 1.10 push they missed 300 px, and S05, S07, S03, S24 pushed only to 1.04
  or 1.05 (S10 not at all): eight unreadable mouths. Now a waist-up medium shot with the face about a
  third of the width (340 to 380 px, the approved lab size), head top at y 450 to 500, mouth about
  y 800 to 900, room above and at both sides, under half the frame area. Pushes anchored on faces;
  S10 gets 1.02 to 1.05 (feeding S12's 1.05 to 1.10); S24 pushes 1.04 to 1.10.
- **No same-panel jump cuts.** S03 to S04 was a 1.05 to 1.10 "cut" on one still; it is now one shot
  with a fast punch-in landing on "kuch". S22b to S23 likewise one continuous shot.
- **Emotion split.** p13 served proud (12), mischievous laughing (14) and the scheming freeze grin.
  New p13b (sly grin, apron pulled off in hand) takes S22b and S23; p13 keeps S20. Paid for with A1's
  apron-on-a-hook slot, so still five images. Mouth grids now nine (M8 p13b, M9 p15).
- **Freeze pair fixed.** p14 was a new pose (spoon up, plate down) across a freeze cut; now the exact
  p12 pose, face-only change.
- **Grids regrouped so pairs share an image:** Grid 1 p01 p02 p03 p06, Grid 2 p04 p05 p07 p08,
  Grid 3 p09 p10 p11 p13, Grid 4 p12 p14 p15 p16 (p04/p05 and p12/p14 were split across grids).
- **Paste-ready prompts:** a verbatim grid wrapper (2x2 of four EQUAL 9:16 panels, thin white
  gutters, clothes, evening light, no text, faces mid-band, at most half the frame) plus a talking-
  panel suffix; each line now names its grid position.
- **Continuity and facts:** fridge geography reworded (left wall, seen at an angle through the
  doorway); p12/p14 note pinned to x 650 to 900, y 600 to 850; p08 fridge list completed from
  01-fridge.png; "20 min" sticker no longer claimed to sit over the tomatoes; apron table fixed (p15
  round the neck, p16 tied, p13b in hand); ingredient chips noted as a subset of the run's Use line.
- Checked and left as is: the speaker is on screen for all eleven dialogue lines; chat strings match
  the run; sticker bands never overlap; the rice-bowl glow numbers match the photo scaled to 1080.
  Still open: p08 serves panicked (06) and nervous (07) with one face, acceptable; p15 two-shot must
  be measured on the contact sheet (Mummy's face at least 300 px by 58.0).
