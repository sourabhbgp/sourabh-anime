# Storyboard: Mummy ka birthday, PART 1 (reel four)

Director's plan, 2026-10-01. Audio is final and approved (19 beats, **69.783 s**,
`media/voice/timing.json`). Cast on screen: Mummy, Beta. Off screen: NARRATOR (deep, warm) and
CHATGPT (calm assistant voice, our chat UI only). Script: `script-roman.txt` (SEE notes are the
creator-approved intent). Run: `media/runs/2026-10-01-card.md`. Model: the fridge remake's
`projects/everyday-ai-fridge-dinner-v2-hi/storyboard.md`. Research: `docs/research/filmmaking-shorts.md`,
`reel-craft.md`, `hooks-and-length.md`.

## Decisions (stated, not asked)

- **The audio is not touched.** Every LEAD and HOLD is inside the beats. Timing below uses the
  **measured loudness windows** of each beat WAV (RMS above -42 dBFS, 50 ms hops), not the Whisper
  word times, which are off by 0.1 to 0.4 s on several beats (03 "kaisi", 04 "kahin", 14 "MUMMY", the
  negative offsets of 06, 08, 09, 11, 15, 16, 18). Scene agents anchor stickers to these windows and
  re-check against the beat WAV before timing a pop.
- **Speaker on screen for every spoken line** of Mummy and Beta (lip flap). CHATGPT and NARRATOR are
  voice-over, so their beats carry the chat UI, the inserts and the montage. No listener cutaways while
  Mummy or Beta speaks.
- **Departure from the SEE note, line 11.** The SEE note types the real prompt on screen under Beta's
  prompt line; the lip flap rule needs his face. So Beta talks on screen for all of 11 (33.94 to
  37.54), the copyable-trick sticker carries the idea during his line, and the full real prompt appears
  in the chat the moment his line ends (37.55). It then stays pinned at the top of the chat in C1 and C2
  (3.0 s, full size); C3 shows prompt 2.
- **Departure, the shutters.** There is no silent time between 06 and 07 (0.18 s). "Shutters down" is
  carried by the art (the hall window behind Beta in p11 shows the lane with closed rolling shutters
  under a streetlight) and a distant shutter rattle at 22.05. No separate shot.
- **Departure, the drawer order.** The SEE note has the crayon card both "on top" and "under the box";
  we follow the later note: the soan papdi box sits on top, the crayon card lies under it. p12 keeps the
  drawer's inside low in frame so the card is first seen in the insert S14.
- **Geography, fixed for every shot.**
  - Hall, main angle (as `home-location-sheet.png` (a)): camera faces the sofa wall; front door LEFT,
    kitchen doorway RIGHT, olive sofa centre, the round wall clock on the back wall above the sofa's
    left end (blank face; hands are our overlay), floor lamp left of the sofa, coffee table in front with
    a small steel plate of mithai (two kaju katli, two laddoos), untouched all night.
  - Hall, reverse angle (from the sofa, as home sheet (b), now fixed by the new sheet SH2(b)): left to
    right, a window (night lane outside: streetlight, two closed rolling shop shutters across the lane),
    the TV unit, **Mummy's bedroom door centre** (the wooden door of sheet (b)), and the **showcase**
    on the right (tall wooden cabinet, glass-front upper shelves with crockery and two small trophies,
    a row of three drawers at waist height; the middle drawer is "Mummy ka khazana").
  - Look screen-left (in the reverse angle) = toward her door.
  - Mummy's bedroom (new sheet SH2(c), (d)): double bed with a wooden headboard against the left wall,
    she lies facing the RIGHT wall (away from the door); the door is behind her at the back of the room;
    bedside table with a small lamp and a steel water glass; a steel almirah; a curtained window.
- **Mummy's look tonight (every Mummy panel).** A new rani-pink (magenta) Banarasi silk saree with a
  broad gold zari border and small gold buttis, pallu over the left shoulder, matching blouse, gold
  jhumka earrings, gold bangles, a thin gold chain, bindi, neat bun with a small jasmine gajra. Face
  exactly as `mummy-beta-sheet.png`. **Earrings:** on in p01 to p07; she is taking one off in p08; OFF
  in p26, p28, p29. Saree, bangles and gajra stay on to the end.
- **Beta's look.** As his sheet: navy t-shirt, grey track pants with a side stripe, messy curly hair,
  black phone.
- **Light.** Hall: warm lamp plus warm ceiling light, windows night blue (10:55 to 11:00). From the
  making montage on (p17 to p25) the hall is lamp-only, warmer and dimmer. Bedroom: small warm bedside
  lamp plus her phone's cool glow on her face at 10:58 (p08); **dark at 11:58** (p26, p28, p29): blue
  moonlight from the window, lamp off, a thin warm line of hall light under the door.
- **The props, one design each, all drawn once in the props sheet SH3 and re-uploaded with every grid
  that shows them:**
  - Crayon card (class 2): folded white card, crayon drawing of a yellow sun, a red heart, a stick-figure
    mother in pink holding a small child's hand, green grass, a **blank white band across the top** for
    our crayon lettering overlay "Happy Birthday Mummy". Slightly bent corner, faded.
  - Old shaadi card: maroon card with a gold paisley border, NO text or deity art on the front, a plain
    cream blank inside. Several in the drawer, tied with a rubber band, blank backs facing up.
  - Gift paper: pink with small gold flowers, ironed flat, folded in a stack.
  - Ribbon: red satin, rolled on itself. On the finished card it is a **lopsided bow** (one loop big,
    one tiny).
  - Soan papdi box: yellow square mithai box with three small blank paper gift tags tied on with string
    (our overlay writes the relation labels).
  - Sketch pens: a pack of coloured sketch pens; a glue stick.
- **The countdown is ours, not art.** A red chip top-right (see SAFE ZONES) appears at 22.30 reading
  "Birthday khatam" over "60:00" and ticks down one per second. Two **time-skip flips** (digits roll
  fast with a whir, not ticks): 47.55 to "05:00" with the sticker "55 min baad...", and 52.30 to "02:00".
  It ticks to "01:59" at 53.30 (the knock), turns full red with a pulse every second, and **keeps
  ticking through the narrator** (everything moves), reaching about "01:43" at the end. "Do minute bache
  hain" stays true.
- **Clock.** The wall clock in p01 is blank in the art; our overlay hands read 10:55 at frame 0 and
  creep about one minute by 3.1 s (a comic speed-up, the second hand sweeping fast). The notification
  stamp reads "11:00 PM". The bedroom phone lock screen in S09 reads "10:58".
- **Crop and scale.** Panels upscaled to 1440 wide. Character pushes stay at or under 1.10x; any shift
  or shake of N px needs scale at least 1 + 2N/1080. Inserts (hands, card, drawer) may push to 1.12.
- **A still cannot move a part of itself.** Motion is the panel (push, pan, drop, bob, shake, tilt),
  cuts, our overlays (clock hands, countdown, notification, lettering, tear, sweat drop, doodles,
  stickers, chat UI) and the mouth states.
- **Sync rule.** A sticker lands 0.1 to 0.2 s before the word it names; a comic sting lands with or
  just after the visual; a twist sticker lands after the punch word.
- **Sticker exits.** A sticker exits with its shot unless stated. Exceptions: the countdown (from 22.30
  to the end), "Isliye nayi saree!" (exits 22.75), "55 min baad..." (exits 49.30), "Part 2" (from 58.40
  to the end).
- **Lip flap.** Every TALKING panel: waist-up, face front or three-quarter, **face about a third of the
  panel width (340 to 380 px on the 1080 frame at scale 1.0, never under 300 px)**, mouth CLOSED and
  clear in the art (no hand, phone, card, box, pallu or pen in front of or just under it), head top
  about y 450 to 500, mouth about y 800 to 900, room visible above the head and at both sides. The
  panel is mouth state 0. Beat 16 is a whisper: run `lipflap.py --cap` so the mouth stays small. Beat 17
  is Mummy lying down: the art props her head high on two pillows so the face tilts no more than about
  25 degrees and the mouth reads near horizontal (a sideways mouth will not align).
- **Faces match the voice.** Mummy: hopeful (01), hurt (03), sad (05), hurt and sulky (17). Beta:
  distracted and bored (02, 04), shocked (06), excited (07), deadpan (08), plain and soft (09), plain
  resolve, a small smile (10), eager (11), sheepish (13), careful whisper (16). No shouting face anywhere.
- **Privacy in the run.** Answer 1 contains a signature with a real first name and the chai coupon. The
  chat UI shows only the prompts and the highlighted lines listed in THE CHAT; it never scrolls to the
  message block, the signature or the coupon.
- **Music: three moods, one file** of exactly 69.783 s (SOUND LIST).

## Timeline (measured)

| Beat | Speaker | Beat start to end | Speech (measured) | Silence that carries a picture |
|---|---|---|---|---|
| 01-din | MUMMY | 0.00 to 3.11 | 0.35 to 3.00 | LEAD 0.35 (frame 0 text) |
| 02-sunday | BETA | 3.11 to 5.40 | 3.26 to 4.81 | **4.81 to 6.20, smile drop (1.4 s)** |
| 03-kaisi | MUMMY | 5.40 to 9.84 | soft sigh to 6.20, 6.20 to 9.70 | |
| 04-jaana | BETA | 9.84 to 13.40 | 9.99 to 12.74 | **12.74 to 13.55, her face falls (0.8 s)** |
| 05-sone | MUMMY | 13.40 to 19.73 | sigh 13.55 to 14.00, 14.25 to 17.11 | **17.11 to 19.88, bedroom + lock screen (2.77 s)** |
| 06-birthday | BETA | 19.73 to 22.46 | 19.88 to 22.28 | 0.18 |
| 07-soan | BETA | 22.46 to 24.53 | 22.66 to 24.41 | |
| 08-teen-ghar | BETA | 24.53 to 27.61 | 24.73 to 27.08 | **27.08 to 27.86, crayon card insert (0.8 s)** |
| 09-class2 | BETA | 27.61 to 30.04 | 27.86 to 29.76 | |
| 10-phir-se | BETA | 30.04 to 33.74 | 30.34 to 33.54 | 0.40 |
| 11-chatgpt | BETA | 33.74 to 37.71 | 33.94 to 37.54 | 0.32 (chat opens) |
| 12-step1 | CHATGPT | 37.71 to 39.66 | 37.86 to 39.46 | voice-over |
| 13-tedha | BETA | 39.66 to 42.52 | 39.86 to 42.41 | |
| 14-step2 | CHATGPT | 42.52 to 48.09 | 42.62 to 47.82 | voice-over: gluing, lettering, **flip to 05:00** |
| 15-step3 | CHATGPT | 48.09 to 54.05 | 48.39 to 53.09 | voice-over: stuck, drawer, writing; **53.09 to 54.25, dark room + knock (1.16 s)** |
| 16-so-gayi-kya | BETA | 54.05 to 56.11 | 54.25 to 55.95 (whisper) | |
| 17-so-gayi | MUMMY | 56.11 to 58.62 | 56.26 to 57.96 | **57.96 to 58.77, one eye opens, freeze (0.8 s)** |
| 18-cliff | NARRATOR | 58.62 to 64.29 | 58.77 to 64.07 | voice-over |
| 19-follow | NARRATOR | 64.29 to 69.78 | 64.54 to 68.49 | 1.29 end |

Word anchors (absolute s, from loudness, about +-0.1): Beta 0.35, pata 1.30, din 2.50; Haan 3.26,
Sunday 4.21; Achha 6.45, dekho 7.55, kaisi 8.70, hoon 9.40; Hmm 9.99, achhi 10.89, kahin 11.89, kya
12.50; Nahi 14.25, main 15.40, sone 15.80, hoon 16.80; Arre 19.88, Aaj 20.43, Mummy 21.03, birthday
21.60, hai 22.05; Arre 22.66, soan 23.10, papdi 23.65; Ye toh 24.73, teen 25.48, ghar 25.80, ghoom 26.15,
aayi 26.60; Ye toh 27.86, class 28.55, card 29.35; Aaj 30.34, phir 30.69, Mummy 31.05, card 31.95,
banaunga 32.84; ChatGPT 33.94, birthday 35.20, kaise 35.75, Step 36.59, batao 37.20; Purana 37.86,
shaadi 38.40, kholo 39.05; Thoda 39.86, tedha 40.41, chalega 41.56 and 42.00; Gift 42.62, front 43.37,
chipkao 43.90, uske 45.07, bada 45.87, likho 46.30, MUMMY 47.22; Grammar 48.39, handwriting 49.24,
tension 49.95, Jo 51.19, yaad 51.45, likho 52.70; Mummy 54.25, so 55.20, kya 55.70; Haan 56.26, So 57.10,
gayi 57.50; Do 58.77, minute 59.25, aur 60.82, naraz 61.50, Maanegi 62.67, nahi 63.70; Part 64.54, aa
65.15, Follow 66.24, miss 67.70.

## Shots

Sizes: WS wide, MS medium (waist-up), MCU medium close-up, INS insert. Panel ids refer to the ART
LIST. **TALKING: yes (SPEAKER)** = that panel's mouth grid is driven by that speaker's beat WAV;
**no** = mouth state 0. **36 shots.** Longest single-panel run under a line: 3.8 s (S17).

### A. The hook (0.00 to 13.55): music A, light comic, from frame one

**S01 | LEAD + 01 | 0.00 to 3.10 (3.10 s) | TALKING: yes (MUMMY)** Hall main angle, MS two-shot, p01:
Mummy standing screen-right, nearer the camera, in the new saree, hands clasped at her waist, bright
hopeful smile, eyes on Beta; Beta behind her on the olive sofa (screen-left of centre, smaller),
slouched, phone held sideways in both hands at belly height, gaming, never looks up. Coffee table front
left with the untouched mithai plate. Clock on the back wall (overlay hands 10:55). **Frame 0 carries the
hook text**: sticker, two lines, white card, red second line, top band x 70 to 900, y 260 to 470:
"Raat ke 11 baje..." / "aur Beta ko abhi tak yaad nahi". It is fully visible at frame 0 (a 1.04 to 1.00
settle over 0 to 0.25 s, never scaling from 0) and exits 3.00. Overlays: game glow flicker on Beta's
face (cool blue-green, 6 Hz random), clock second hand sweeping fast. Move: slow push 1.00 to 1.06
anchored on Mummy's face (her face about 340 px). SFX: amb-night bed from 0.00, game-blips bed (low)
0.00 to 17.0. Music A in at 0.00.

**S02 | 02 | 3.10 to 4.95 (1.85 s) | TALKING: yes (BETA)** Sofa MS, p02: Beta reclined, phone sideways in
both hands at belly height, eyes down on it, bored half-lidded, game glow on his face. Move: slow drift
1.00 to 1.04. A small "+10" score doodle pops off his phone at 4.15 (just before "Sunday" 4.21; no
text sticker). SFX: game-coin 4.15 (low).

**S03 | 02 HOLD + 03 | 4.95 to 7.35 (2.40 s) | TALKING: no until 5.40, then yes (MUMMY)** Hall MS, p03:
Mummy by the sofa end, the smile dropped a notch (hurt, brows slightly up and together, lips pressed,
eyes on Beta), one hand gathering the pallu edge at her waist. Silent reaction 4.95 to 6.20: dead still
0.3 s, then a slow push 1.00 to 1.05; on the soft sigh (about 5.6 to 6.2) the panel sinks 8 px and rises.
"Achha..." 6.45. Music: duck (not drop) handled by the mixer. SFX: game-blips continue, low.

**S04 | 03 | 7.35 to 9.84 (2.49 s) | TALKING: yes (MUMMY)** Hall MS, p04, cut on action: Mummy has done
a little twirl right in his line of sight and lands in a pose, pallu fanned out from one hand at hip
height, other hand on her hip, a forced bright smile with a hopeful look (not a laugh). Entry: the panel
rotates in from -2 to 0 degrees and settles over 7.35 to 7.60 (a 9:16 frame turned t degrees needs
scale cos t + 1.78 sin t: 1.06 covers 2 degrees, not 6), with
our sparkle doodles twinkling round the zari border. Then push 1.06 to 1.09 anchored on her face. SFX:
saree-swish 7.30, sparkle 7.55 (low).

**S05 | 04 | 9.84 to 12.80 (2.96 s) | TALKING: yes (BETA)** Sofa MS, p05, a lower angle than p02: Beta
still gaming, eyes on the phone, thumbs going, bored; the edge of Mummy's pink-and-gold pallu fills the
screen-right edge in the foreground (she is standing right there). Move: slow push 1.00 to 1.05;
a 6 px game-hit jolt at 10.85 ("achhi" lands like a shrug). SFX: game-blips; game-hit 10.85 (low).

**S06 | 04 HOLD + 05 | 12.80 to 15.30 (2.50 s) | TALKING: no until 13.40, then yes (MUMMY)** Hall MS,
p06: Mummy, smile gone, eyes lowered, sad, shoulders a little dropped, hands loosely holding the pallu
end at her waist. 12.80 to 13.55 silent: her face falls (the panel holds at 1.01, then a 4 px sink). The sigh
13.55 to 14.00, "Nahi..." 14.25. Move: very slow push 1.00 to 1.04. Music: crossfade A to B (soft piano)
centred on 13.50.

**S07 | 05 | 15.30 to 17.15 (1.85 s) | TALKING: yes (MUMMY)** Hall reverse angle, MS, p07: Mummy at her
bedroom door (centre), one hand on the door handle, looking back over her shoulder toward the sofa
(camera), face three-quarter, sad, eyes glistening. Move: slow pull 1.06 to 1.02 (she is leaving).
SFX: door-close soft 17.15 (lands on the cut).

### B. Silent: alone in her room (17.15 to 19.88): music B

**S08 | 05 HOLD | 17.15 to 18.55 (1.40 s) | TALKING: no** Bedroom MS, p08: Mummy sitting on the edge of
the bed in the saree, bedside lamp warm and low, head bowed, one hand at her ear taking off a gold
jhumka, phone in her other hand on her lap glowing on her face, eyes wet. Move: slow push 1.02 to 1.05.
SFX: amb-bedroom (quieter room tone, clock tick far) from 17.15; earring-tink 17.60 (low). The jhumka comes off in her palm: a 6 px dip of the panel at 17.60, and our small gold glint doodle on the earring.

**S09 | 05 HOLD | 18.55 to 19.88 (1.33 s) | TALKING: no** INS, her phone, over-the-shoulder, the phone
screen filling the centre (our plain phone frame, rounded black bezel, no brand): lock screen time
"10:58", wallpaper = p09 (little Beta, class 2, proudly holding up the crayon card; a soft photo look,
slightly faded, our crayon lettering "Happy Birthday Mummy" on the card's blank band). A teardrop
(our overlay) lands on the glass at 19.05 and spreads (0.5 s to read the photo first). Move: push 1.00 to 1.06. SFX: soft-drip 19.05;
**J-cut: Beta's phone-buzz (two pulses) 19.60 and 19.75**, heard over this shot. Music: B dips, A
returns at 19.85 with a comic sting.

### C. "Arre!" (19.88 to 22.55): music A

**S10 | 06 | 19.88 to 21.25 (1.37 s) | TALKING: yes (BETA)** Sofa MS, p10: Beta sitting bolt upright,
phone held up portrait at chest height, screen-left of his face (clear of the mouth), eyes wide, brows
up, shocked. Our notification card slides down at 19.90 (top band, x 90 to 600, y 260 to 420; white,
rounded, a grey circle with "M", bold "Mausi", the line "Mummy ko birthday wish kiya?", time "11:00 PM"
small at the right). Move: a 10 px shake at 19.88 (the gasp), then push 1.03 to 1.08. SFX:
notification ping 19.90 (library "notification", low), impact-bass-1 (low) 19.90. Game-blips stop at 19.88.

**S11 | 06 | 21.25 to 22.55 (1.30 s) | TALKING: yes (BETA)** Hall reverse angle, MS, p11: Beta standing
by the sofa arm in the foreground right, turned toward her closed door (background left, a warm line of
light under it), face three-quarter to camera, guilty, eyes wide, one hand on his head; the window at
the far left shows the lane with closed rolling shutters. Move: push 1.04 to 1.08 toward his face.
Sticker "Isliye nayi saree!" (white card, pink text, bottom band x 110 to 900, y 1180 to 1320) lands at
21.95 (after "birthday" 21.60, on "hai"), exits 22.75 (across the cut). **Countdown chip slams in at
22.30** ("Birthday khatam" / "60:00", red, top-right) with a 6 px frame shake. SFX: shutter-rattle
(distant, low) 22.05, clock-tick-fast 22.30 to 22.60, stamp-thud (low) 22.30.

### D. Mummy ka khazana (22.55 to 33.75)

**S12 | 07 | 22.55 to 24.55 (2.00 s) | TALKING: yes (BETA)** Showcase MS, p12: Beta at the showcase, the
middle drawer pulled open at waist height (its front edge at the bottom of the frame, ribbon rolls and
the gift paper stack just visible), holding the yellow soan papdi box high beside his head (trophy pose,
clear of the face), excited open-eyed grin with the lips closed. Entry: whip pan from the right (0.15
s slide plus blur streak). Sticker "Mummy ka khazana" (gold card, top band left, x 70 to 590, y 260
to 380) lands 22.60. Move: push 1.03 to 1.08; a 12 px trophy bob up at 23.55 (before "papdi"). SFX:
whoosh-short 22.50, drawer-open 22.58, tada-sting (synth, short) 23.60.

**S13 | 08 | 24.55 to 27.10 (2.55 s) | TALKING: yes (BETA)** Showcase MS, p13: Beta holding the box at
chest height (below the chin), reading the three tags on its lid, deadpan, half-lidded, mouth flat.
Three tag chips (brown paper tag shapes, string hole, x 110 to 700, three 60 px rows at y 1165, 1230, 1295) pop one per
count: "Padosan ki taraf se" 25.40, "Chachi ki taraf se" 25.75, "Bua ki taraf se" 26.10; a red strike
draws across each 0.15 s after it lands. Move: slow push 1.00 to 1.05; the panel sinks 10 px at 26.70
(he lowers it, the joke deflates). SFX: pop-soft x3 25.40, 25.75, 26.10; deflate (slide-whistle down,
synth, low) 26.75.

**S14 | 08 HOLD | 27.10 to 27.86 (0.76 s) | TALKING: no** INS top-down into the open drawer, p14: the
box gone; the class 2 crayon card lying face up among the ironed pink gift paper, rolled red ribbons
and the rubber-banded shaadi cards (blank backs up). Our crayon lettering "Happy Birthday Mummy" on its
blank band. Move: push 1.02 to 1.10 onto the card. SFX: paper-rustle 27.15, sparkle (low) 27.30. Music:
crossfade A to B centred on 27.15 (the music softens).

**S15 | 09 | 27.86 to 30.10 (2.24 s) | TALKING: yes (BETA)** Showcase MS, p15: Beta holding the crayon
card in both hands at chest height (below the chin), card facing the camera, looking down at it, soft
small smile, eyes gentle. Our crayon lettering on the card. **Callback inset**: at 28.50 (before
"class" 28.55) a small tilted polaroid of the lock-screen photo p09 (white frame, x 90 to 360, y 260 to
500, tilt -6 degrees, no text) floats in top-left and settles; exits with the shot. Move: very slow
push 1.00 to 1.04. SFX: soft-chime 28.50 (low).

**S16 | 10 | 30.10 to 33.75 (3.65 s) | TALKING: yes (BETA)** Showcase MS, a slightly low angle, p16:
Beta standing tall, determined small smile, the shaadi card bundle, the folded gift paper and the
rolled ribbon gathered in his arms at chest height (below the chin), the drawer open beside him.
Move: push 1.00 to 1.07; a 10 px "resolve" nod drop at 32.80 (on "banaunga"). Sticker "Mission: card"
(white card, top band left, x 70 to 560, y 260 to 380) lands 31.85 (before "card" 31.95). Music: B
to A crossfade centred on 30.30 (he is up and going). SFX: whoosh-short 30.15 (gathering), pop 31.85.

### E. ChatGPT and the 55 minutes (33.75 to 53.15)

**S17 | 11 | 33.75 to 37.55 (3.80 s) | TALKING: yes (BETA)** Hall main angle, MS, lamp-only light now,
p17: Beta sitting cross-legged on the floor at the coffee table, the supplies spread on it (shaadi card,
gift paper, ribbon, sketch pens, glue stick; the mithai plate pushed to one side, still full), phone
held up at chest height to the side (screen-right, clear of the mouth), eager, eyebrows up. Move: slow
push 1.00 to 1.06. **Trick sticker** (white card, two lines, bottom band x 90 to 900, y 1160 to 1360):
"Ghar mein kya hai + kitna time" / "+ step by step batao", lands 36.45 (before "Step" 36.59). SFX:
typing-short 35.0 to 36.3 (low; he types as he asks).

**S18 | 12 | 37.55 to 38.75 (1.20 s) | TALKING: no** CHAT C1 (THE CHAT): prompt 1 bubble lands already
sent at 37.55, the answer's first lines type in, the STEP 1 highlight. Sticker "STEP 1" (yellow pill,
top band left, x 70 to 330, y 260 to 360) lands 37.75. SFX: whoosh-short 37.55, pop 37.75, highlighter
swipe (soft scratch) 37.90.

**S19 | 12 | 38.75 to 39.80 (1.05 s) | TALKING: no** INS, p18: his hands opening the maroon-and-gold
shaadi card flat on the coffee table, the cream blank inside showing. Move: push 1.02 to 1.08; a 6 px
"open" jolt at 39.05 ("kholo"). SFX: paper-open 38.85, paper-fold-crease 39.55 (he folds it).

**S20 | 13 | 39.80 to 42.50 (2.70 s) | TALKING: yes (BETA)** Hall MS, p19: Beta on the floor holding up
the folded shaadi card at chest height beside his face (clear of the mouth), the fold visibly crooked
(corners not meeting), sheepish grin with the lips closed, one eye squinting. Move: the panel tilts to
-1.5 degrees at 40.35 (on "tedha"; needs 1.05, scale 1.06 covers) and stays tilted; slow push 1.06
to 1.09. The crooked fold is sold by the art and the -8 degree sticker, not a big frame tilt. Sticker
"Tedha-medha" (white card, tilted -8 degrees, top band left, x 80 to 520, y 270 to 390) lands 40.30.
SFX: pop 40.30, boing-small (synth, low) 41.60 ("chalega").

**S21 | 14 | 42.50 to 44.30 (1.80 s) | TALKING: no** CHAT C2: STEP 2 lines highlighted. Sticker "STEP 2"
lands 42.50. SFX: whoosh-short 42.48, pop 42.50, highlighter swipe 42.65 and 43.55.

**S22 | 14 | 44.30 to 45.75 (1.45 s) | TALKING: no** INS, p20: his hands pressing the pink gift paper
rectangle onto the card's front, a glue stick on the table, glue smeared on every finger, a scrap of
gift paper stuck to one fingertip. Move: two press bobs, 8 px down at 44.40 and 44.90 (scale 1.03),
push 1.03 to 1.08. SFX: glue-squelch 44.40, paper-peel 45.20.

**S23 | 14 | 45.75 to 47.15 (1.40 s) | TALKING: no** Hall MS, p21: Beta bent over the card on the coffee
table, sketch pen gripped hard, tongue out at the corner of his mouth in concentration, eyes squinting;
the card front angled away so its lettering is not seen yet. Move: slow push 1.01 to 1.05; a 3 px jiggle
at 5 Hz (effort). SFX: marker-squeak 45.85 to 47.05 (three long strokes).

**S24 | 14 HOLD | 47.15 to 48.10 (0.95 s) | TALKING: no** INS top-down, p22: the finished front: pink
gift paper on the maroon card, the red ribbon in a lopsided bow at the top corner. Our marker lettering
"MUMMY" stamps on big and wobbly, overflowing the gift paper, at 47.18 (on "MUMMY" 47.22). **Countdown
time-skip flip to "05:00" at 47.55**, with the sticker "55 min baad..." (white card, top band left, x 70
to 520, y 260 to 380) at 47.55, exits 49.30. Move: push 1.02 to 1.08. SFX: stamp-thud (low) 47.18,
clock-whir (fast ticks rising, 0.5 s) 47.55.

**S25 | 15 | 48.10 to 49.95 (1.85 s) | TALKING: no** CHAT C3: prompt 2 bubble, answer 2's line
highlighted. Sticker "STEP 3" lands 48.15 (the "55 min baad..." sticker sits under it until 49.30, both
top-left: STEP 3 at y 260 to 360, "55 min baad..." moves down to y 380 to 480 at 48.10). SFX:
whoosh-short 48.08, pop 48.15, typing-short 48.20 to 48.70, highlighter swipe 48.45 and 49.30.

**S26 | 15 | 49.95 to 51.15 (1.20 s) | TALKING: no** Hall MS, p23: Beta on the floor, the card open in
front of him, the inside page blank, sketch pen hovering, the pen's cap at his chin, stuck, eyes up and
lost. Our wobbly "?" doodle pops over his head at 50.05 and a second at 50.50. Move: slow push 1.00 to
1.04. SFX: pop-soft 50.05, 50.50.

**S27 | 15 | 51.15 to 52.25 (1.10 s) | TALKING: no** Hall reverse angle, over-the-shoulder MS, p24:
Beta (back and right shoulder in the foreground, face in lost profile) looking at the open showcase
drawer, the crayon card lying on top of the gift paper inside. Warm. Move: push 1.00 to 1.08 toward the
drawer on "Jo yaad aaye". Music: crossfade A to B centred on 51.10 (soft for the card moment); a
soft glow ring (our overlay) breathes round the crayon card.

**S28 | 15 | 52.25 to 53.15 (0.90 s) | TALKING: no** INS, p25: his hand writing one line inside the card
in big messy sketch-pen letters; the writing is unreadable (the hand and pen cover it, the page is at a
steep angle). **Countdown flip to "02:00" at 52.30.** Move: push 1.02 to 1.06, follows the hand 20 px
left to right. SFX: marker-squeak (softer) 52.30 to 53.05, clock-whir (short) 52.30.

### F. The knock (53.15 to 58.77)

**S29 | 15 HOLD | 53.15 to 54.20 (1.05 s) | TALKING: no** Bedroom WS, dark, p26, camera on the window
side: Mummy lying on her side facing the right wall (toward camera, eyes open, staring), still in the saree (earrings off), blue moonlight, lamp off; the door at the back
with a thin warm line of hall light under it. Our overlay: two soft dark feet shadows slide into that
line at 53.40 (before the knock; not drawn in the art, too small to draw reliably). Countdown
ticks to "01:59" at 53.30, turns full red and starts its pulse. Move: very slow push 1.00 to 1.03.
SFX: music-drop 53.10 d 5.6 (silence for the knock); amb-bedroom (clock tick) under; knock x2 at 53.60
and 53.85 (soft knuckles on wood).

**S30 | 16 | 54.20 to 56.15 (1.95 s) | TALKING: yes (BETA, --cap)** Hall reverse angle, MS, p27: Beta at
her door (door screen-left, his face three-quarter to camera), leaning toward it, one hand raised near the
door at shoulder height (clear of his face), the finished card held behind his back with the lopsided
bow peeking out at his hip; careful, eyebrows up, whispering. Lamp-only light. Move: slow push 1.00 to
1.05. SFX: none but the bed (the whisper is the sound).

**S31 | 17 | 56.15 to 58.05 (1.90 s) | TALKING: yes (MUMMY)** Bedroom MS, dark, p28: camera at the right
wall looking at her face: Mummy lying on her side, head propped high on two pillows, eyes shut tight,
lips pressed, hurt and sulky; the door blurred in the background behind her with the light line under
it. Moonlight on her face. Move: slow push 1.00 to 1.06 anchored on her face. Our three "Z" doodles
float up from her head at 57.95 (the fake sleep).

**S32 | 17 HOLD + 18 | 58.05 to 60.75 (2.70 s) | TALKING: no** Bedroom MS, p29 (exact framing and pose
of p28, only the eyes change): one eye open a crack, the eyeball slid toward the door behind her, lips
still pressed. Cut at the same scale S31 ended on (1.06). The "Z" doodles freeze mid-air at 58.20.
**Freeze at 58.20**: a white flash (0.08 s), the frame desaturates 30 percent with a fine grain, a thin
white comic border draws in; under it a slow push 1.06 to 1.10 continues (never a still). Sticker
**"Part 2"** (big red card, white text, bottom band x 300 to 780, y 1180 to 1340) slams 58.40 and stays
to the end. At 58.70 (before "Do minute" 58.77) the countdown chip grows 1.25x for 1 s from its
top-right corner (transform-origin top right, so it grows down and left, never above y 255) and settles.
SFX: ping (low) 58.10 (the eye), impact-bass-1 58.20, stamp-thud 58.40. Music C (playful suspense)
fades in from 58.50.

### G. Close (58.77 to 69.78): narrator, music C

**S33 | 18 | 60.75 to 62.55 (1.80 s) | TALKING: no** Hall reverse angle, p27 again (mouth at state 0),
recut at 1.04 with a slow pull to 1.00: Beta at the door, waiting, nervous. Our sweat drop slides down
his temple 60.85 to 61.45. "Part 2" stays. SFX: gulp 60.95 (low), water-drop plink 61.40 (low).

**S34 | 18 | 62.55 to 64.35 (1.80 s) | TALKING: no** p29 again (freeze look kept), recut at 1.06 pushing
to 1.10. Sticker "Maanegi ya nahi?" (white card, top band left, x 70 to 600, y 260 to 380) lands 62.55
(before "Maanegi" 62.67), with two chips under it, "Haan" (green) and "Nahi" (red), at y 390 to 470,
pulsing in turn every 0.3 s. SFX: pop 62.55, tick-tock (clock-tick) 62.6 to 64.3 (low).

**S35 | 19 | 64.35 to 66.10 (1.75 s) | TALKING: no** Hall reverse angle, over-the-shoulder from behind,
p31: Beta's back, the finished card in his hand behind his back facing the camera (the pink gift paper
front, our "MUMMY" lettering in perspective on it, the lopsided bow), her closed door ahead of him.
Move: push 1.00 to 1.08 onto the card. "Part 2" bounces at 64.40 (before "Part" 64.54). SFX: pop
64.40, sparkle 64.60 (low).

**S36 | 19 | 66.10 to 69.78 (3.68 s) | TALKING: no** Hall reverse angle WS, p32: the whole hall at night,
lamp-only: her door centre with Beta small beside it, card behind his back; the showcase drawer still
open on the right; the coffee table in the foreground with the craft mess and the mithai plate still
full (the frame-0 plate, untouched: the loop). Move: slow pull 1.06 to 1.00, settled by 69.3. Pill
"Follow karo" (white pill, red text, top-left, x 70 to 560, y 270 to 380) bounces in 66.10 (before
"Follow" 66.24); "Part 2" stays in the bottom band. Countdown still ticking (about 01:43 at the end).
SFX: pop 66.10. Music C fades over the last 1.2 s; the mixer adds its own tail fade.

## THE CHAT (our own UI)

Plain light UI, "ChatGPT" as plain grey text in the top bar, no logo, no real app chrome. Panel x 90
to 900, **y 430 to 1440** (below the countdown chip and the STEP sticker), white, 36 px corners, soft
shadow over a blurred, darkened p17 (the hall behind). Text Baloo 2, 40 to 48 px. User bubbles right,
light grey; the answer on the left, plain. Every string is from the run, copied exactly except: emojis
dropped, en-dashes in times shown as hyphens, the run's em-dash never shown. Highlight = a yellow
highlighter swipe behind the text plus the line growing 1.04x. **Never shown:** the message block
("Mummy, Jab mujhe bukhar..."), the signature, the coupon section.

- **C1, 37.55 to 38.75.** Prompt 1 bubble already sent at the top (y 450 to 760, readable, 40 px):
  "Mummy ka birthday bhool gaya, ek ghanta hai, dukaanein band. Ghar mein purana shaadi card, gift
  paper, ribbon aur sketch pen hai. Card kaise banaun? Step by step batao." Answer types in 37.60 to
  37.85: "Bilkul. 1 ghante mein ek handmade card bana sakte ho" / "0-5 min: Card ka base" /
  "1. Purana shaadi card kholo." The highlight swipes "1. Purana shaadi card kholo." 37.90 to 38.30
  (before "shaadi" 38.40).
- **C2, 42.50 to 44.30.** Prompt 1 stays FULL at the top, same place and size as C1 (so the viewer
  gets 3 s to read the copyable prompt, not 1.2 s), the answer below it scrolled to: "5-15 min: Front cover" / "Gift paper se ek chhota rectangle kaato aur front
  par chipkao." / "Uske upar sketch pen se bada likho:" / "MUMMY" (in quotes as the run has it). Swipe 1
  over "front par chipkao" 42.65 to 43.30 (before "front" 43.37); swipe 2 over "bada likho:" and
  "MUMMY" 43.55 to 44.20.
- **C3, 48.10 to 49.95.** Prompt 2 bubble types in fast 48.20 to 48.70: "Message main khud likhunga,
  apni yaadon se. Bas batao andar kya aur kaise likhun, short mein." Answer 2's last paragraph appears
  at 48.80: "Bas. Grammar, handwriting, decoration ki tension mat lena. Jo yaad aaye, waise hi likho."
  (shortened at the run's dash; the voice drops "decoration": words dropped, never invented). Swipe 1
  over "Grammar, handwriting, decoration ki tension mat lena." 48.45 to 49.20; swipe 2 over "Jo yaad
  aaye, waise hi likho." 49.30 to 49.90 (ahead of the voice; the picture then leaves for the inserts).

## Other graphics (ours, HTML)

- **Countdown chip**: red (#D7263D) rounded card, x 640 to 920, y 255 to 395; "Birthday khatam" Baloo
  2 800 30 px white, the time 64 px white tabular digits. 22.30 to the end. Flips at 47.55 and 52.30
  (digit roll 0.35 s). Full red pulse (scale 1.00 to 1.04) every second from 53.30.
- **Notification** (S10): our plain card, no app icon or app name: grey circle "M", "Mausi", "Mummy ko
  birthday wish kiya?", "11:00 PM". Relation label only.
- **Phone frame** (S09): plain rounded black bezel, lock time "10:58" white Baloo 2 thin, no date, no
  icons, no brand.
- **Crayon lettering** "Happy Birthday Mummy" (S09, S14, S15, the polaroid): a free crayon-look font
  (OFL, e.g. "Gochi Hand" or "Gaegu" with a rough texture mask), red and blue alternating letters, fitted
  to the card's blank band in each panel's perspective.
- **Marker lettering** "MUMMY" (S24, S35): "Permanent Marker" (Apache 2.0), black, wobbly baseline,
  overflowing the gift paper. Both fonts declared with `@font-face` from `video/assets/fonts`.
- Doodles: sparkle, "+10", "?", "Z", sweat drop, teardrop, glow ring, earring glint, feet shadows (S29).

## 1. ART LIST

Style for every image: the reel-one to reel-three cartoon (modern 2D Indian animated short, bold clean
outlines, soft cel shading, warm colours), vertical 9:16, **no text, numbers or logos anywhere**
(clock face blank, card bands blank, tags blank, phone screens dark or blank). Characters at most about
half the frame, the room always visible; faces in the middle band, at least 15 percent in from both
edges, never in the top quarter, no face under x > 940 between y 900 and 1500. Make in the art chat
(`brand/characters/README.md`); with every grid re-upload `mummy-beta-sheet.png`, the saree sheet SH1,
the location sheet SH2, and the props sheet SH3 for any panel that shows a prop.

**Paste wrapper (every grid, verbatim, then the four panel lines):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same
> cartoon style as the uploaded character, location and props sheets (modern 2D Indian animated short,
> bold clean outlines, soft cel shading, warm colours). Keep Mummy and Beta exactly as on their sheets.
> Mummy tonight: rani-pink Banarasi silk saree with a broad gold zari border and small gold buttis,
> pallu over the left shoulder, matching blouse, gold bangles, thin gold chain, bindi, neat bun with a
> small jasmine gajra, gold jhumka earrings unless the panel says they are off. Beta: navy t-shirt, grey
> track pants with a side stripe, messy curly hair. It is NIGHT: windows dark blue, warm lamp light
> inside. Absolutely no text, letters, numbers or logos anywhere; clock faces, cards, tags and phone
> screens are blank. In every panel the characters take at most about half the frame and the room shows
> above the heads and on both sides; faces sit in the middle of the panel height, never in the top
> quarter, and at least 15 percent in from the left and right edges. Top-left: ... Top-right: ...
> Bottom-left: ... Bottom-right: ...

**Talking-panel suffix** (append to each talking panel line): "Waist-up medium shot. The face is front
or three-quarter to the camera and about ONE THIRD of the panel width; top of the head about a quarter of
the way down the panel, mouth a little above the middle. Mouth CLOSED and fully visible; no hand, phone,
card, box, pen or saree pallu in front of or just below the mouth or chin."

### Sheets (make first, in this order)

- **SH1 Mummy in the saree** (2x2): (a) full body front, standing, the saree as in the wrapper; (b)
  three-quarter, pallu over the left shoulder, hands clasped; (c) back view showing the pallu and the
  gajra in the bun; (d) waist-up face front, gentle hopeful smile. Plain warm-grey background. Face
  exactly as `mummy-beta-sheet.png`.
- **SH2 Night locations** (2x2), nobody in them: (a) hall main angle at night as home sheet (a): front
  door left, kitchen doorway right, olive sofa centre, round wall clock with a BLANK face above the
  sofa's left end, floor lamp on, coffee table with a small steel plate of two kaju katli and two
  laddoos; (b) hall reverse angle from the sofa as home sheet (b): left to right, a window showing the
  night lane (one streetlight, two closed rolling shop shutters across the lane), the TV unit, a closed
  wooden bedroom door in the centre with warm light under it, and a tall wooden showcase on the right
  (glass-front upper shelves with crockery and two small trophies, three drawers at waist height); (c)
  Mummy's bedroom at night with the small bedside lamp on: double bed with a wooden headboard against
  the left wall, pillows, bedside table with the lamp and a steel water glass, steel almirah, curtained
  window, the door at the back; (d) the same bedroom DARK: lamp off, blue moonlight from the window, a
  thin warm line of light (from the hall lamp) under the closed door.
- **SH3 Props** (2x2; slots (a), (c), (d) are also panels):
  - (a) = **p09**, the lock-screen photo: little Beta, about 7 years old (class 2), same curly hair and
    face shape as adult Beta, in a white school shirt, at home, proudly holding up a folded white
    handmade card toward the camera with both hands at chest height: crayon sun, red heart, stick-figure
    mother in pink holding a small child's hand, green grass, and a BLANK white band across the top of
    the card (no letters). Big gap-toothed grin. Soft daylight, a slightly faded photo look. This image
    fixes the crayon card's design for every later panel.
  - (b) reference: the old shaadi card twice, closed (maroon, gold paisley border, no text, no deity
    art) and opened flat (plain cream blank inside); beside them the pink gift paper with small gold
    flowers folded flat, a roll of red satin ribbon, a pack of sketch pens, a glue stick, and the yellow
    soan papdi box with three small BLANK brown paper tags tied on with string.
  - (c) = **p14**, top-down into the open showcase drawer: the class 2 crayon card (same as (a), older,
    one corner bent, blank band) lying face up in the centre among the pink gift paper ironed flat, rolled
    red ribbons, a stack of old shaadi cards tied with a rubber band, plain backs up, and a few of his
    childhood things she kept (a second crayon drawing, a small school badge, a tiny paper boat). No soan
    papdi box.
    Warm lamp light.
  - (d) = **p22**, top-down on the coffee table: the finished card front: the maroon shaadi card folded
    into a card, a pink gift-paper rectangle glued a little crooked on the front, the paper BLANK, the red
    ribbon tied into a lopsided bow at the top corner (one loop big, one tiny), a glue smear, two sketch
    pens beside it. Lamp light.

### Grids

**Grid 1, the hook (hall main angle, 10:55):**
- Top-left, **p01** | hall main angle (SH2a), clock blank on the back wall | Mummy standing screen-right
  nearer the camera, hands clasped at her waist, bright hopeful smile, eyes toward Beta; Beta smaller
  behind her on the olive sofa, slouched, phone held sideways in both hands at belly height, eyes on
  it | the mithai plate on the coffee table front-left | MS two-shot, Mummy's face about a third of the
  width | **TALKING (MUMMY)**
- Top-right, **p03** | hall, by the sofa end | Mummy | hurt: smile dropped a notch, brows slightly up
  and together, lips pressed, eyes toward screen-left (Beta) | one hand gathering the pallu edge at her
  waist | waist-up MS | **TALKING (MUMMY)**
- Bottom-left, **p04** | hall, the coffee table and lamp behind | Mummy just finishing a little twirl,
  pallu fanned out from one hand at hip height, other hand on her hip | forced bright hopeful smile, lips
  closed | waist-up MS | **TALKING (MUMMY)**
- Bottom-right, **p06** | hall, the same spot and framing as p03, her head in the same place | Mummy |
  sad: eyes lowered, smile gone, shoulders a little dropped | hands loosely holding the pallu end at her
  waist | waist-up MS | **TALKING (MUMMY)**

**Grid 2, Beta on the sofa and the realisation:**
- Top-left, **p02** | the olive sofa, lamp and wall behind | Beta reclined, head upright | bored,
  half-lidded, eyes down on the phone | phone held SIDEWAYS in both hands at belly height, its blue-green
  glow on his face | waist-up MS | **TALKING (BETA)**
- Top-right, **p05** | the olive sofa from a lower angle | Beta still gaming, thumbs on the phone | bored,
  eyes on the phone | the edge of Mummy's pink-and-gold saree pallu fills the right edge in the
  foreground | waist-up MS | **TALKING (BETA)**
- Bottom-left, **p10** | the olive sofa | Beta sitting bolt upright | shocked: eyes wide, brows up, lips
  pressed | phone held up PORTRAIT at chest height to the left of his face, well below and beside the
  chin | waist-up MS | **TALKING (BETA)**
- Bottom-right, **p11** | hall reverse angle (SH2b): window with the shuttered lane far left, the closed
  bedroom door in the background left with a warm line of light under it | Beta standing in the
  foreground right by the sofa arm, turned toward the door, face three-quarter to the camera | guilty,
  eyes wide, mouth closed | one hand on his head | waist-up MS | **TALKING (BETA)**

**Grid 3, leaving and her room (pairs p28 and p29 share this image):**
- Top-left, **p07** | hall reverse angle, her bedroom door centre | Mummy, one hand on the door handle,
  looking back over her shoulder toward the camera, face three-quarter | sad, eyes glistening, lips closed
  | waist-up MS | **TALKING (MUMMY)**
- Top-right, **p08** | bedroom with the bedside lamp on (SH2c) | Mummy sitting on the edge of the bed,
  head bowed | sad, eyes wet | one hand at her ear taking off a gold jhumka (the other earring still on),
  her phone in the other hand on her lap, screen lit cool white on her face (screen not visible) | MS |
  non-talking
- Bottom-left, **p28** | bedroom DARK (SH2d), camera at the right wall looking at her | Mummy lying on her
  side facing the camera, head propped high on two pillows (face tilted no more than about 25 degrees),
  still in the saree, earrings OFF | hurt and sulky: eyes shut tight, lips pressed | the door blurred in
  the background behind her with a warm line of light under it, moonlight on her face, a hand resting
  on the pillow BELOW the chin, clear of the mouth | MS | **TALKING (MUMMY)**
- Bottom-right, **p29** | EXACTLY the framing, pose and light of p28, her head in the same place; only
  the eyes change | Mummy | one eye open a crack, the eyeball slid toward the door behind her, lips still
  pressed | MS | non-talking. **Fallback (likely needed):** a grid rarely repeats a pose exactly; if
  p29 does not overlay p28 within a few px, make p29 from p28 itself: crop the face box as for a mouth
  grid (`align_mouths.py crop`), ask the art chat for the same face with only one eye open a crack
  toward the door, and composite it back. The S31 to S32 cut depends on it.

**Grid 4, the drawer (showcase, hall reverse angle):**
- Top-left, **p12** | the showcase, the middle drawer pulled open at waist height at the bottom of the
  panel (ribbon rolls and pink gift paper just visible) | Beta | excited grin, eyes wide, lips closed |
  holding the yellow soan papdi box high beside his head in a trophy pose, well clear of the face |
  waist-up MS | **TALKING (BETA)**
- Top-right, **p13** | the showcase | Beta | deadpan: half-lidded, mouth flat | holding the soan papdi
  box at chest height, below the chin, reading the three blank tags on its lid | waist-up MS |
  **TALKING (BETA)**
- Bottom-left, **p15** | the showcase, drawer open beside him | Beta | soft, touched, small closed smile,
  eyes gentle, looking down | holding the class 2 crayon card (as SH3a, blank band) in both hands at chest
  height, below the chin, facing the camera | waist-up MS | **TALKING (BETA)**
- Bottom-right, **p16** | the showcase, slightly low angle | Beta standing tall | determined small
  smile, lips closed | the shaadi card bundle, folded pink gift paper and rolled red ribbon gathered in
  his arms at chest height, below the chin; the crayon card laid back on top inside the open drawer
  beside him, visible | waist-up MS | **TALKING (BETA)**

**Grid 5, making the card (hall main angle, lamp-only, warmer and dimmer):**
- Top-left, **p17** | hall main angle, Beta sitting cross-legged on the floor at the coffee table | the
  supplies spread on the table (shaadi card, pink gift paper, red ribbon, sketch pens, glue stick), the
  mithai plate pushed aside, still full | eager, eyebrows up, lips closed | phone held up at chest height
  to the right side, clear of the mouth, screen not visible | waist-up MS | **TALKING (BETA)**
- Top-right, **p18** | the coffee table top, close | Beta's hands only | opening the maroon-and-gold
  shaadi card flat, its plain cream inside showing | INS | non-talking
- Bottom-left, **p19** | hall, Beta on the floor at the coffee table | sheepish grin, lips closed, one eye
  squinting | holding up the folded shaadi card beside his face (not in front of the mouth), the fold
  clearly crooked, corners not meeting | waist-up MS | **TALKING (BETA)**
- Bottom-right, **p20** | the coffee table top, close | Beta's hands only | pressing the pink gift-paper
  rectangle onto the card's front, glue smeared on every finger, a scrap of gift paper stuck to one
  fingertip, a glue stick lying open | INS | non-talking

**Grid 6, the message:**
- Top-left, **p21** | hall, Beta bent over the coffee table | concentrating hard, tongue out at the
  corner of his mouth, eyes squinting | sketch pen gripped hard on the card, the card front angled away
  from the camera | MS | non-talking
- Top-right, **p23** | hall, Beta on the floor | stuck, eyes up and lost | the card open in front of him,
  the inside page blank, sketch pen cap resting at his chin | waist-up MS | non-talking
- Bottom-left, **p24** | hall reverse angle, over Beta's right shoulder (his back and shoulder in the
  foreground, face in lost profile) | looking at the open showcase drawer: the crayon card (blank band)
  on top of the pink gift paper inside | quiet, warm | MS | non-talking
- Bottom-right, **p25** | the card's inside page, close, at a steep angle | Beta's hand writing one line
  in big messy sketch-pen strokes, the hand and pen covering the words so nothing is readable | INS |
  non-talking

**Grid 7, the knock and the end (hall reverse angle and the dark room):**
- Top-left, **p26** | bedroom DARK (SH2d), wide, camera on the right-wall/window side (the same side as p28, further back) so her back is to the door and the door sits in the background | Mummy lying on her side facing the
  right wall (toward the camera), back to the door, eyes open and staring, still in the saree, earrings off | the door at the back with a thin warm
  line of light under it, the line EMPTY (the feet shadows are our overlay) | WS | non-talking
- Top-right, **p27** | hall reverse angle, lamp-only, her closed door screen-left | Beta leaning toward
  the door, face three-quarter to the camera | careful, eyebrows up, lips closed | one hand raised near
  the door at shoulder height clear of his face; the finished card (pink front, lopsided red bow) held
  behind his back, the bow peeking out at his hip | waist-up MS | **TALKING (BETA)**
- Bottom-left, **p31** | hall reverse angle, over-the-shoulder from BEHIND Beta at her closed door |
  Beta's back and head | n/a | the finished card held behind his back in one hand, its front facing the
  camera (pink gift paper BLANK, lopsided red bow), the door ahead | MS | non-talking
- Bottom-right, **p32** | hall reverse angle WS, lamp-only (as SH2b) | Beta small at her closed door,
  card behind his back | the showcase drawer still open on the right; the coffee table in the foreground
  with the craft mess (scraps of pink gift paper, ribbon bits, sketch pens) and the mithai plate still
  full | WS | non-talking; also the cover candidate

Total: **3 sheets + 7 grids = 10 images, 31 panels** (28 in the grids, p09, p14 and p22 in SH3).
p27 is reused in S33 (mouth closed) and p29 in S34.

### Continuity table

| Panels | Earrings | Light | Card state |
|---|---|---|---|
| p01 to p07 | on | hall warm, ceiling plus lamp | not made |
| p08 | one coming off | bedroom lamp, phone glow | not made |
| p10 to p16 | (Mummy off screen) | hall warm | crayon card found (p14, p15) |
| p17 to p25 | (off screen) | hall lamp-only | being made |
| p26, p28, p29 | off | bedroom dark, moonlight, light under door | done (p27, p31, p32) |

### Mouth grids (after the panels pass the contact sheet)

One per talking panel, **17 in all**, method as in `lab/lip-flap/README.md` (crop the face box with
`align_mouths.py crop`, a 2x2 of the same face with only the mouth changed: closed, slightly open, open,
wide). Mouth shapes follow the panel's mood: hopeful and forced-bright open in a soft smile (p01, p04),
hurt and sad open small and down-turned (p03, p06, p07, p28), bored flat and small (p02, p05),
shocked round (p10, p11), excited wide grin (p12), deadpan flat (p13), soft small (p15), resolve smile
(p16), eager open (p17), sheepish lopsided grin (p19), whisper small and rounded (p27). Check each face is
at least 300 px wide on the 1080 frame before cropping; a smaller one is redrawn, not pushed harder.

| Mouth grid | Panel | Speaker | Drives shots (beats) |
|---|---|---|---|
| M1 | p01 | MUMMY | S01 (01) |
| M2 | p02 | BETA | S02 (02) |
| M3 | p03 | MUMMY | S03 from 5.40 (03) |
| M4 | p04 | MUMMY | S04 (03) |
| M5 | p05 | BETA | S05 (04) |
| M6 | p06 | MUMMY | S06 from 13.40 (05) |
| M7 | p07 | MUMMY | S07 (05) |
| M8 | p10 | BETA | S10 (06) |
| M9 | p11 | BETA | S11 (06) |
| M10 | p12 | BETA | S12 (07) |
| M11 | p13 | BETA | S13 (08) |
| M12 | p15 | BETA | S15 (09) |
| M13 | p16 | BETA | S16 (10) |
| M14 | p17 | BETA | S17 (11) |
| M15 | p19 | BETA | S20 (13) |
| M16 | p27 | BETA (`--cap`) | S30 (16) |
| M17 | p28 | MUMMY | S31 (17) |

Mouth timing: a talking shot's grid is driven only from its beat's start; before that and after the
speech ends the mouth sits at state 0. A beat split over two panels (03 over S03 and S04, 05 over S06 and
S07, 06 over S10 and S11) drives each panel with the same beat WAV at the beat's clock, so the cut never
resets the mouth.

## 2. SILENT BEATS (where each one gets its time)

| Silent beat | Time | Sits in | Shots |
|---|---|---|---|
| Frame 0 hook text | 0.00 to 0.35 | LEAD | S01 |
| Her smile drops after "Sunday" | 4.81 to 6.20 (1.4 s) | HOLD 0.5 in 02 plus the soft sigh head of 03 | S03 |
| Her face falls after "Kahin jaana hai kya?" | 12.74 to 13.55 (0.8 s) | HOLD 0.5 in 04 | S06 head |
| **Mummy alone on her bed, the lock screen** | 17.11 to 19.88 (2.77 s) | HOLD 2.5 in 05 | S08, S09 |
| Shutters down | none | under 06, in the art plus sound | S11 |
| The drawer reveal | 22.55 to 24.55 | under 07 (drawer in his shot) | S12 |
| The crayon card under the box | 27.08 to 27.86 (0.8 s) | HOLD 0.4 in 08 | S14 |
| The 55-min montage | 42.50 to 53.15 | under CHATGPT 14 and 15 (voice-over) | S21 to S28 |
| He looks at the drawer, writes | 51.15 to 53.15 | under CHATGPT 15 | S27, S28 |
| Dark room, the knock | 53.09 to 54.25 (1.16 s) | HOLD 0.8 in 15 | S29 |
| Her one eye opens, freeze | 57.96 to 58.77 (0.8 s) | HOLD 0.5 in 17 | S32 head |

The bedroom beat is the one place the SEE note asks for more than the time allows: it now has 2.77 s
(S08 1.40 s, S09 1.33 s). See the creator decision at the end.

## 3. SOUND LIST

Beds keep running under every silent beat. Cues are `{t, name, gain}`; a file plays once to its end.

Copy from earlier reels into `media/sfx/` with their `CREDITS.md` rows: from the fridge remake
(`projects/everyday-ai-fridge-dinner-v2-hi/media/sfx/`): marker-squeak, typing-short, gulp, water-drop,
stamp-thud, swish-soft, pop-soft, riser; from reel two (`projects/everyday-ai-ac-16-hi/media/sfx/`):
clock-tick, clock-tick-fast, paper-flap (as paper-open). Shared library: pop, whoosh-short, sparkle,
chime, ping, notification, impact-bass-1, click-soft.

New (Kenney CC0 packs, Wikimedia Commons CC0 or public domain, or synthesized with numpy and ffmpeg;
never ElevenLabs, never BigSoundBank; each in `media/sfx/CREDITS.md`):
- Beds: `amb-night` (hall: low room tone, soft ceiling-fan hum, faint crickets outside, 69 s),
  `amb-bedroom` (quieter room tone with a far clock tick, 17.15 to 19.88 and 53.10 to 58.8),
  `game-blips` (8-bit mobile-game loop, Kenney "Digital Audio" or synthesized square-wave blips, 17 s,
  low), plus `game-coin` and `game-hit` one-shots (Kenney Digital Audio).
- Foley: `saree-swish` (cloth swish, Commons or band-passed noise), `door-close-soft` (Kenney RPG Audio
  door close, low-passed), `earring-tink` (Kenney impact "metal light" pitched up), `soft-drip` (synth
  water drop for the teardrop), `phone-buzz` (synthesized 170 Hz vibration, two 0.25 s pulses with a
  table rattle), `shutter-rattle` (Commons rolling shutter, CC0 or PD; fallback: synthesized metal
  ratchet, distant, low-passed), `drawer-open` (Commons wooden drawer slide, or Kenney RPG "drawerOpen"
  if present), `paper-rustle`, `paper-open`, `paper-fold-crease` (Kenney RPG "cloth"/"book" sounds or
  Commons paper), `glue-squelch` (synth: short wet click plus pitch drop), `paper-peel` (synth tear),
  `knock` (Commons CC0 knock on a wooden door, two soft knuckle knocks), `clock-whir` (clock-tick-fast
  sped up 3x with a rising pitch, synthesized from reel two's clock-tick).
- Stings: `tada-sting` (synth brass-like two-note, 0.4 s), `deflate` (synth slide whistle down, 0.5 s),
  `boing-small` (synth).

Big comic beats (about 3 or 4 per 30 s): the game coin on "Sunday" 4.15, the twirl 7.30, the buzz and
"Arre!" 19.60 to 19.90, the countdown slam 22.30, the soan papdi tada 23.60, the deflate 26.75, the
"MUMMY" stamp plus clock whir 47.18 to 47.55, the knock 53.60, the freeze hit 58.20, the "Part 2" stamp
58.40.

**Music** (Kevin MacLeod, incompetech.com, CC BY 4.0; credit as the caption's last line). Do not reuse
the five tracks already used (Scheming Weasel faster, Cheery Monday, Wallpaper, Pixel Peeker Polka
faster, Easy Lemon) or the clichés (Monkeys Spinning Monkeys, Sneaky Snitch, Fluffing a Duck). Pick by
ear; confirm each title on incompetech before downloading.
- **A, light comic** (hook, the panic, the making): audition "Hammock Fight", "Spazzmatica Polka",
  "Hamster March", "Bumbly March".
- **B, soft** (her sadness, the bedroom, the crayon card, the drawer look): audition "Touching Moments
  Two - Higher", "Heartwarming", "Dreamer", "Gymnopedie No 1" (MacLeod's recording).
- **C, playful suspense** (the narrator's cliffhanger): audition "Investigations", "Sneaky Adventure",
  "Hidden Agenda".
- **Build one file of exactly 69.783 s** (`media/sfx/make/music.sh`, switch points as variables, each
  track matched to -16 LUFS, limiter at -1 dBFS, the fridge remake's script as the model, including its
  tail and trim check). A and B each run on **their own continuous clock** (A at reel time t plays A at
  t; B likewise), so each return sounds like the same piece coming back, not a restart. Crossfades 0.6 s
  (qsin), centred on: A to B 13.50 (her sigh), B to A 19.85 ("Arre!"), A to B 27.15 (the crayon card),
  B to A 30.30 ("Aaj phir se"), A to B 51.10 ("Jo yaad aaye"), B to C 58.50 (the freeze; C from its
  start). 1.5 s fade down 6 dB at the end, not to silence.
- `music-drop` cues: **53.10 d 5.6** (silence for the dark room, the knock, the whisper and "So gayi";
  only amb-bedroom and the clock tick; C enters on its own at 58.50 as the drop eases back).

## 4. SAFE ZONES

- Nothing that matters at y < 230 or y > 1500, in x > 940 between y 900 and 1500, or inside the 60 px
  side margins, including during shakes, tilts (S04 rotate, S20 tilt) and the freeze border.
- Fixed slots: **countdown chip x 640 to 920, y 255 to 395** from 22.30 to the end; every other top
  sticker sits **top-left, x 60 to 600, y 260 to 500**; bottom stickers **y 1160 to 1360, x 60 to 940**.
  Two stickers never share a slot at once (S25 stacks STEP 3 above "55 min baad...", stated).
- The chat panel is x 90 to 900, y 430 to 1440.
- In the art, faces sit in the middle band (y about 500 to 1100 at 1080 wide), 15 percent in from each
  side; the mouth of every talking panel stays clear of both sticker bands. p01's clock sits on the back
  wall left of centre, below y 500, so the frame-0 text never covers it.
- Run `.claude/skills/reel/scripts/safe_zone_sheet.sh` on every draft.

## Facts note

`facts.md` gets these rows when the scenes are built:
- From the run (`media/runs/2026-10-01-card.md`): prompt 1 verbatim (C1); "Bilkul. 1 ghante mein ek
  handmade card bana sakte ho" (answer 1, first sentence, cut before the run's dash); the section heads
  "0-5 min: Card ka base" and "5-15 min: Front cover" (en-dashes as hyphens, emojis dropped); "1. Purana
  shaadi card kholo."; "Gift paper se ek chhota rectangle kaato aur front par chipkao."; "Uske upar
  sketch pen se bada likho:" "MUMMY" (heart emoji dropped); prompt 2 verbatim (C3); "Bas. Grammar,
  handwriting, decoration ki tension mat lena. Jo yaad aaye, waise hi likho." (answer 2, cut at the
  dash). CHATGPT voice lines 12, 14, 15 are these lines with words dropped. The trick sticker restates
  prompt 1's parts (what is at home, the time, "step by step batao").
- Story and comic labels, not AI output: "Raat ke 11 baje... aur Beta ko abhi tak yaad nahi", the
  notification (relation label "Mausi"), "Isliye nayi saree!", the countdown, "Mummy ka khazana", the
  three tags (relation labels only), "Mission: card", "Tedha-medha", "55 min baad...", "STEP 1/2/3",
  "Maanegi ya nahi?" with "Haan"/"Nahi", "Part 2", "Follow karo", the crayon "Happy Birthday Mummy" and
  the marker "MUMMY" (props).

## Creator decision (taken)

The bedroom silent beat was raised from `# HOLD 1.5` to `# HOLD 2.5` (re-split only, no re-recording):
the reel is now 69.783 s and every time after 17.15 is +1.0 s from the first draft. The beat plays as
S08 (1.40 s) and S09 (1.33 s).
