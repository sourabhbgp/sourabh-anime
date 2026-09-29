# Storyboard: AC solah pe (reel two)

Director's plan, 2026-09-29, revised the same day after an independent editor's review. Audio is
final (14 beats, 54.43 s, `media/voice/timing.json`); this plan adds **5.0 s of silence** (a 1.5 s
lead and four holds) for a **59.4 s reel**. Research behind the choices:
`docs/research/filmmaking-shorts.md`. Script: `script-roman.txt`. Facts: `facts.md`.

## Decisions (stated, not asked)

- **Holds do not touch the words.** `build_mix.py` concatenates the beat WAVs back to back in
  timing.json order (it ignores `start`), and every beat WAV starts at or below -63 dB (measured), so
  the negative word offsets are transcription slop. So: back up the 14 WAVs, pad silence with ffmpeg
  (`apad`, or `adelay` for the lead) onto the END of 05 (1.5 s), 07 (0.8), 10 (0.6) and 13 (0.6) and
  1.5 s onto the START of 01, then update timing.json: those beats' `duration`, every later `start`,
  and 01's word times (+1.5). Scene specs (`make_specs.py`) then pick up the new windows. All times
  below are **new**.
- **Lead 1.5 s, not longer.** The hook research measured voice at 0.0 to 0.16 s in winning narrated
  shorts; Sourabh asked for heat first. So the lead carries its own hook: moving thermometer and a
  "45°C" sticker from frame one, and the heat shots continue under line 1.
- **Heat has a time.** A "Dopahar 2 baje" chip joins "45°C" in the lane shot, and every drawn wall
  clock in the house shows 2:00 (our hands) until the 16 AC spins it.
- **Geography, fixed for every shot:** camera faces the sofa wall. Front door on the left wall
  (Papa's side), kitchen doorway on the right (Mummy's side), olive sofa centre (Beta), white split
  AC on the wall above the sofa, ceiling fan centre, TV on a low cabinet by the left wall, wall
  calendar beside the front door, wall clock beside the AC. Same room as reel one (olive sofa, red
  and yellow cushions, wooden coffee table, floor lamp, plants, framed painting), extended. Look
  left = Papa, look right = Mummy.
- **Mummy's prop is the belan** (rolling pin), in every shot (script says belan; the sheet's ladle is
  retired for this reel).
- **Papa, fixed look (as drawn on `brand/characters/family-sheet-papa.png`):** about 55, pale blue
  half-sleeve office shirt with a pen in the pocket, dark grey trousers, black belt, black
  rectangular specs, thick black moustache, dark hair grey at the temples, slight paunch, wristwatch
  with a brown strap, brown leather office bag, white handkerchief.
- **Numbers, words and faces on machines are ours, never in the art.** Thermometer mercury and
  "45", AC displays "16" and "24", clock hands, the meter disc, the bill's lines (no amount), the
  chat, and the AC's face (simple bold-outline SVG eyes and mouth in four states: calm smile, working
  eyes open, resting eyes closed, straining scrunched) are drawn overlays.
- **Crop limit 1.3x.** Panels are about 464 x 834 and already upscaled 2.3x to fill 1080 wide, so no
  shot crops a panel tighter than 1.3x, and no shot "crops wider" than its panel. Every shot size has
  its own panel or is built from overlays.
- **A still panel cannot move a part of itself.** Movement comes from the whole panel (push, pan,
  shake, bob, tilt), cuts between panels, and our overlays (doodles, stickers, SVG). Nothing below
  asks a drawn arm, flap, specs or dupatta to move.
- **Music: two moods, one file.** Fight and idea (0 to 45.4): light, plucky, bouncy (pizzicato or
  clarinet, tabla colour welcome). Release and close (45.4 to the end): warmer and lighter, same
  tempo feel (ukulele or soft strings). The pipeline mixes one music file, so build that one file
  with ffmpeg: track A trimmed to end at 45.4, `acrossfade` 0.6 s into track B, B trimmed or looped
  to 59.43. No code change; `music-drop` cues shape it. Audition for A: Kevin MacLeod "Scheming
  Weasel (faster)" and one Pixabay desi comedy track; for B: "Hamster March" or a Pixabay light
  acoustic comedy track. Pick by ear and by reel one's speech-band measure. Avoid Monkeys Spinning
  Monkeys and Sneaky Snitch (cliches). Fallback if the crossfade sounds wrong: A alone for the whole
  reel with the same drops.
- **Ambience beds** are long, low-gain SFX cues (no code change); new files go into the SFX library
  by name (Pixabay licence, no credit needed). A sticker that spans two scenes is repeated in both at
  the same position.
- **Scale covers every move:** any shift or shake of N px needs the panel at scale 1 + 2N/1080 or
  more for the whole move (16 px shake: 1.03; 30 px slide: 1.06), so the host background never
  shows at an edge.
- **Sync rule:** a sticker, display or pop lands 0.1 to 0.2 s **before** the word it names
  (DESIGN.md); a comic SFX sting lands with or just after the visual. The twist sticker lands after
  the punch word, never before it.
- **Safe zones:** stickers inside x 60 to 940 and y 230 to 1500; nothing in x > 940 between y 900 and
  1500; shake and tilt keep them inside (a tilted sticker's corners count). Stickers below y 1280 are
  allowed only because this reel runs `burnCaptions: false` (DESIGN.md's caption band y 1290 to 1480
  is empty). The chat panel sits at x 90 to 900, y 260 to 1440. In the art, faces sit at least 15
  percent in from the left and right edges and below the top quarter, so top stickers land on wall
  or ceiling, and no face sits under the right-side buttons.

## New timeline

| Beat | Speaker | Start | End | Speech ends | Added after |
|---|---|---|---|---|---|
| LEAD | none | 0.00 | 1.50 | | |
| 01-heat | NARRATOR | 1.50 | 4.17 | 3.86 | |
| 02-papa-in | PAPA | 4.17 | 8.52 | 8.23 | |
| 03-mummy-bill | MUMMY | 8.52 | 12.37 | 12.14 | |
| 04-remote-de | PAPA | 12.37 | 13.75 | 13.40 | |
| 05-mat-dena | MUMMY | 13.75 | 17.09 | 14.70 | HOLD 1.5 (15.59 to 17.09) |
| 06-escape | BETA | 17.09 | 21.64 | 21.19 | |
| 07-prompt | BETA | 21.64 | 27.02 | 25.94 | HOLD 0.8 (26.22 to 27.02) |
| 08-answer | NARRATOR | 27.02 | 33.20 | 32.96 | |
| 09-aaram | NARRATOR | 33.20 | 37.37 | 36.98 | |
| 10-koshish | NARRATOR | 37.37 | 46.02 | 45.16 | HOLD 0.6 (45.42 to 46.02) |
| 11-bachat | BETA | 46.02 | 49.65 | 49.39 | |
| 12-sukoon | PAPA | 49.65 | 52.40 | 51.07 | |
| 13-bill-tum | PAPA | 52.40 | 56.77 | 54.66 | HOLD 0.6 (56.17 to 56.77) |
| 14-follow | BETA | 56.77 | 59.43 | 59.08 | end |

(End column includes the hold.) Word anchors (new absolute seconds), for sync: paintalis 2.48,
garmi 3.40; bhatti 5.33, AC 6.03, solah 7.16, abhi 7.85; Solah? 8.53, Pichhla 9.41, bill 10.06, koi
10.74, chalata 11.68; remote 12.84, do 13.12; mat 14.20, dena 14.42; Ek 17.09, minute 17.86, ChatGPT
18.32, jo 19.83, wahi 20.47, final 20.96; AC 21.64, solah 22.59, jaldi 24.59, kya 25.68; Nahi 27.02,
AC 28.03, speed 30.04, solah 30.25, chaubees 31.58, wahi 32.66; chaubees 33.10, thanda 34.35, AC
35.48, aaram 35.83; solah 37.97, AC 38.79, koshish 40.95, chalta 41.62, bill 43.57, badhta 43.81;
chaubees 46.75, aaram 47.32, bijli 48.40, bachat 48.86; Aah 49.68, sukoon 50.40; Achha 52.40, bill
53.78, tum 53.96, bharoge 54.22 (ends 54.66); Main 56.77, gaya 57.51, follow 58.50.

## Shots

Sizes: EWS extreme wide, WS wide, MS medium, MCU medium close-up, CU close-up, ECU extreme close-up.
Art ids (p01 to p40) refer to the ART LIST. "kb" = Ken Burns drift (1 to 3 percent).

### A. Heat (0.00 to 4.17): no music, outdoor ambience

**S01 | LEAD | 0.00 to 1.00 (1.0 s)** ECU, p01: tall glass tube thermometer (blank scale, empty tube)
on the blue gate pillar, white-hot sky, cartoon sun behind. Our red mercury column rises inside the
tube from frame one (placed by hand on the art); our sun-ray overlay turns slowly. Move: push-in 1.00
to 1.08, heat-haze band (our overlay) wobbling over the lower third. Sticker "45°C" (red, 150 px, x
330 to 750, y 330 to 520) counts 38 to 45 with the mercury, done by 0.8. SFX: cicadas bed from 0.0
(full on, no fade from black), sizzle 0.8. Music: none, via `music-drop` at 0.00, d 4.17.

**S02 | LEAD + 01 | 1.00 to 2.60 (1.6 s)** EWS, p02: empty small-town lane at noon, heat haze, neem
tree with a dog flopped in its only shade, crows on the electricity wire. Move: slow pan left to
right plus kb; haze band keeps wobbling; two of our drawn crow silhouettes flap off the wire at 1.3.
"45°C" shrinks to a chip top-left (x 80 to 330, y 260 to 360); a second chip "Dopahar 2 baje" with a
small drawn clock icon slides in under it at 1.15 (x 80 to 560, y 375 to 455). Both stay through
S03. Voice starts 1.65 ("Bahar paintalis degree"); the "45°C" chip pulses at 2.36 (0.12 before
"paintalis"). SFX: crow caw 1.3, distant horn 2.2.

**S03a | 01 | 2.60 to 3.30 (0.7 s)** WS, p03: house exterior (pale yellow two-storey, blue gate, dusty
outdoor AC unit on the wall, meter box by the gate, neem shadow, short noon shadows). Papa small,
trudging up to the gate, handkerchief on his head, bag dragging. Move: push toward the gate 1.00 to
1.10. SFX: footsteps scuff 2.7 and 3.1 (low), crow 3.0.

**S03b | 01 | 3.30 to 4.17 (0.87 s)** MS, p40: Papa at the gate, shirt dark with sweat, face melting,
shoving the gate open with his shoulder. Expression: wilted, mouth open. Move: push 1.0 to 1.08, sun
flare overlay pulses at 3.28 (before "garmi" 3.40); a 6 px forward lurch at 4.05 (he shoves). SFX:
gate creak 3.95. Cut on action: the shove at 4.05 becomes the door bang inside at 4.17.

### B. Fight (4.17 to 17.09): hard cuts every 0.7 to 1.7 s, music in on the door

**S04 | 02 | 4.17 to 5.20 (1.03 s)** WS inside, p05: the living room, geography shot one. Front door
at the left edge flung open, Papa in the doorway against white glare, bag falling; Beta on the olive
sofa centre turning toward him, remote in hand; AC above the sofa (off), ceiling fan, TV, calendar.
Move: held at 1.04, impact shake 16 px at 4.17, then push 1.04 to 1.10 toward Papa; our fan-blade overlay turning; our wall-clock hands at 2:00.
SFX: door bang 4.17, bag drop thud 4.60. Music: track A starts on the bang. Ambience: switches to
interior (fan hum, faint cicadas through the window).

**S05 | 02 | 5.20 to 5.90 (0.7 s)** CU, p06: Papa wrings his handkerchief, sweat pouring. Expression:
suffering, furious. The cut is the punch: enters at 1.12, snaps to 1.2 by 5.30 (just before
"bhatti" 5.33); our steam doodles off his head, sweat splash doodle. SFX: drip splat 5.40.

**S06 | 02 | 5.90 to 7.00 (1.1 s)** MS over Papa's shoulder, p07: he jabs a finger screen-right at
Beta on the sofa, who looks up, startled, holding the remote. Move: enters with a 12 px forward jolt
at 5.90 (0.13 before "AC"), then fast push 1.0 to 1.12 toward Beta. SFX: whoosh-short 5.88.

**S07 | 02 | 7.00 to 8.70 (1.7 s)** CU, p08: Papa shouting, mouth wide, specs slipping (drawn), fist
raised. Sticker "AC: 16!" (x 140 to 620, y 300 to 470, tilt -6) slams at 7.02 (before "solah"
7.16). Punch-in 1.0 to 1.18 at 7.72 (before "abhi" 7.85) plus shake 12 px; anger-mark doodle
throbs. SFX: pop 7.04, impact-bass-1 7.85. J-cut: Mummy's "Solah?" starts 8.53 while Papa is still
on screen; cut at 8.70.

**S08 | 03 | 8.70 to 9.40 (0.7 s)** MS, p09: Mummy storms out of the kitchen doorway screen-right,
belan raised, dupatta flying. Move: whip pan: the frame content slides in from the right, moving
leftward (camera swinging right toward the kitchen), 0.15 s with a blur streak, then push; our steam
puffs off her head. SFX: whoosh-short 8.68.

**S09 | 03 | 9.40 to 10.70 (1.3 s)** MCU, p10: Mummy, eyes narrowed, holds last month's bill (a blank
white sheet held flat toward camera) out toward screen-left. Our bill lines (no amount) sit on the
sheet. Move: punch-in on 9.93 (before "bill" 10.06) plus a ±1.5 degree whole-panel wobble for 0.3 s
(the waving). SFX: paper flap 10.00.

**S10 | 03 | 10.70 to 12.37 (1.67 s)** WS living room, p11: geography shot two. Papa screen-left by
the door, Mummy screen-right by the kitchen, Beta small on the sofa between, remote clutched. AC on
the wall above him off; our fan blades turning; our wall-clock hands at 2:00. Expression: parents
fuming at each other, Beta sinking. Move: slow push 1.0 to 1.06, a 4 px nudge toward Mummy at 10.62
(before "koi"). SFX: fan creak 11.0 (low).

**S11 | 04 | 12.37 to 13.10 (0.73 s)** MS, p13, Beta's point of view: Papa lunges, hand reaching at
camera, desperate. Move: zoom 1.0 to 1.2 expo landing at 12.72 (before "remote"). SFX: whoosh 12.40.

**S12 | 04 | 13.10 to 13.80 (0.7 s)** CU, p14: Beta shrinks back into the sofa, remote to his chest,
eyes huge. Move: pull back 1.15 to 1.05 (he recoils), shake 8 px at 13.12 ("do"). SFX: sofa squeak
13.15.

**S13 | 05 | 13.80 to 14.70 (0.9 s)** CU, p12: Mummy points the belan straight at camera (at Beta),
stern warning. Move: punch-in landing at 14.30 (before "dena" 14.42). SFX: whoosh-short 13.80,
impact-bass-2 14.42 (low gain).

**S14 | SILENT BEAT, 2.39 s (0.89 in audio + 1.5 added) | 14.70 to 17.09** Tennis-match "trapped"
cuts, all CU, eyelines fixed. The genre exception to the 0.6 s floor: four cuts at 0.45 s, allowed
because each is one simple face on a plain background and the pattern (left, right, camera) is
learned by the second cut.
- S14a 14.70 to 15.15, p15: Beta's eyes and head turned screen-left (to Papa). Enters at 1.06 with a 30 px
  slide leftward (the snap), then micro push to 1.08.
- S14b 15.15 to 15.60, p17: Papa glaring screen-right, nostrils flared. Micro push.
- S14c 15.60 to 16.05, p16: Beta's eyes and head turned screen-right (to Mummy). Enters at 1.06 with a 30 px
  slide rightward, micro push to 1.08.
- S14d 16.05 to 16.50, p18: Mummy glaring screen-left, belan in hand. The whole panel bobs 4 px
  twice (tap, tap).
- S14e 16.50 to 17.09 (0.59 s), p19: Beta faces camera, gulps; our sweat drop slides down his temple.
  Micro push 1.0 to 1.03.
Sticker "Phas gaya!" (x 260 to 820, y 1200 to 1360) pops at 15.62 (the second look) and stays to
17.09. SFX: tick-tock clock 14.75 to 17.0, fan hum up 3 dB, head-turn swish 14.72 and 15.62 (soft),
belan tap 16.10 and 16.30 (soft), gulp 16.75. Music: `music-drop` 14.70, d 3.2 (no music in the
silence; returns 17.90, after "minute").

### C. The idea (17.09 to 26.95): cuts every 1 to 2 s, chat reactions every 2 s

**S15 | 06 | 17.09 to 18.15 (1.06 s)** MS, p20: Beta throws one palm up ("stop"), other arm hugging
the remote; parents frozen mid-lunge on either side. Move: quick pull-out 1.2 to 1.0 (reveal), then
drift. SFX: record scratch 17.05 (freeze). Music: back in at 17.90.

**S16 | 06 | 18.15 to 19.80 (1.65 s)** CU, p21: Beta whips out his phone with a sly grin, phone glow
on his face. Move: push 1.0 to 1.1; our light-bulb doodle pops at 18.20 (before "ChatGPT" 18.32).
SFX: ping 18.22.

**S17 | 06 | 19.80 to 21.64 (1.84 s)** WS, p22: both parents lean in over Beta's shoulders to peek at
the phone. Expression: Papa suspicious, Mummy curious, Beta confident. Move: slow push. Sticker
"ChatGPT ka faisla final" (x 110 to 900, y 290 to 460, two lines) slams at 20.82 (before "final"
20.96). SFX: gavel knock 20.86 (source; fallback impact-bass-2 at low gain).

**S18 | 07 | 21.64 to 26.22 (4.58 s)** Our light chat UI (plain white, "ChatGPT" as plain text at
top, no logo), x 90 to 900, y 260 to 1440, text 52 px.
- S18a 21.64 to 23.50: Beta's thumbs type the real prompt in sync with the voice: "AC 16 pe chalane
  se kamra jaldi thanda hota hai kya?" ("16" types in and turns gold at 22.47, before "solah"
  22.59). Move: slow drift, cursor blink.
- S18b 23.50 to 24.30: cutaway CU, p23: Papa and Mummy's faces peering down at the phone (Beta's
  point of view), lit by the screen. Micro push. L-cut: voice runs on.
- S18c 24.30 to 26.22: back on the chat; the first sentence finishes at "kya" 25.68, then the rest of
  the real prompt fills in fast (25.75 to 26.10): "Ya 24 pe rakhna sahi hai? Simple Hindi mein,
  chhota jawab do." Send button pressed at 26.15, bubble flies up.
SFX: typing 21.7 to 25.9 (low), click 26.15, whoosh-short 26.18 (send).

**S19 | SILENT BEAT (0.8 s added after 07) | 26.22 to 26.95 (0.73 s)** MCU, p38: the phone's point of view: Beta centre, Papa and Mummy's faces either side
above him, all three lit blue by the screen, all leaning in, one sweat drop on Papa. Our small
three-dot loading bubble overlay bounces at the top edge (x 400 to 680, y 270 to 360), standing in
for the phone. Move: slow push 1.0 to 1.05. SFX: riser 26.25 to 26.70. Music: `music-drop` 26.70,
d 0.7 (0.32 s of silence right before "Nahi"; returns 27.40).

### D. Explanation (26.95 to 46.02): slower, 1 to 3 s shots, narrator L-cuts over cutaways

**S20 | 08 | 26.95 to 27.95 (1.0 s)** Chat: the real answer bubble pops at 26.95 (before "Nahi"
27.02): "Nahi, 16°C par AC chalane se room jaldi thanda nahi hota." Red highlighter swipe over
"Nahi" 26.98 to 27.20. Move: punch-in 1.0 to 1.08. SFX: impact-bass-1 27.02. Music back under at
27.40 (ducked).

**S21a | 08 | 27.95 to 28.65 (0.7 s)** CU, p24: Papa's jaw drops, specs slid down his nose (drawn).
Move: punch-in 1.0 to 1.1 on entry, then micro push; our small "?!" doodle over his head.

**S21b | 08 | 28.65 to 29.35 (0.7 s)** CU, p39: Mummy, arms crossed with the belan, smug told-you-so
smirk, eyebrows up, looking screen-left at Papa (she said "koi solah pe nahi chalata"). Move: micro
push, a 3 degree whole-panel head-tilt rock. SFX: soft ding 28.70 (low, chime at low gain).

**S22 | 08 | 29.35 to 30.10 (0.75 s)** Chat: the next real line, already in the bubble, gets a yellow
swipe on "capacity ke hisaab se hi" at 29.90 (before "speed" 30.04): "AC generally apni capacity ke
hisaab se hi cooling karta hai." Move: slow scroll 40 px.

**S23 | 08 | 30.10 to 33.20 (3.1 s)** MS explainer, p25: two identical white split ACs side by side
on the living-room wall, calendar between them. Our faces on both (calm smile), our displays: left
lights "16" at 30.13 (before "solah" 30.25), right lights "24" at 31.45 (before "chaubees" 31.58).
Our blue wind lines from both, exactly the same length, drawn in step. A big "=" pops between them
and sticker "Speed same!" (x 300 to 780, y 1220 to 1360) lands at 32.53 (before "wahi" 32.66). Move:
slow push, each AC bobs 4 px (our face and display bob with the panel). SFX: pop 30.15, pop 31.47,
AC hum (both) 30.2 on, chime 32.60.

**S24 | 09 | 33.20 to 35.40 (2.2 s)** WS, p26: section D's living-room wide: the AC above the empty
olive sofa, wall clock (our hands at 2:00) and wall thermometer (our needle) beside it, fan turning.
Our AC face working (eyes open), display "24". A cool blue wash spreads from the AC across the room,
peaking at 34.22 (before "thanda" 34.35); the thermometer needle drops and settles by 34.6. Move:
slow push toward the AC 1.0 to 1.08. SFX: AC hum, soft whoosh-cinematic 33.4 (cool air).

**S25 | 09 | 35.40 to 37.37 (1.97 s)** CU, p27: the AC straight on, cool blue tint, display "24".
Our face's eyelids close into a resting smile, done at 35.70 (before "aaram" 35.83); our "zzz"
doodles float up. Move: micro push, zzz drift, the panel breathes 1 percent. SFX: hum fades to a soft
purr 35.7, sparkle 35.75 (low).

**S26 | 10 | 37.37 to 39.70 (2.33 s)** CU, p27 again with a warm red-orange tint: the 16 AC. Our face
scrunched with effort, our sweat drops flying, display "16" glowing red (lit at 37.85, before
"solah" 37.97). Move: whip in at 37.37, held at 1.04, then continuous low shake 4 px (straining), steam puffs.
SFX: whoosh 37.35, AC motor strain loop 37.5 to 43.5.

**S27 | 10 | 39.70 to 42.10 (2.4 s)** WS, p26 again, warm tint: the 16 AC puffing (our straining
face, shake 3 px, steam) beside the wall clock; our clock hands start spinning fast at 40.82 (before
"koshish" 40.95) from 2:00. Move: slow pull-out 1.14 to 1.02 to take in the clock and the room. SFX:
fast ticking 40.8 to 42.1.

**S28 | 10 | 42.10 to 45.16 (3.06 s)**
- S28a 42.10 to 43.45, ECU p04: the electricity meter in its box on the outside wall; our disc in
  the round window whirs faster and faster. Move: push-in 1.0 to 1.12. SFX: meter whir 42.1.
- S28b 43.45 to 45.16, same p04 held at 1.12: our bill (lines only, no amount) feeds out of the box's
  lower edge from 43.45 (before "bill" 43.57) and unrolls longer and longer ("badhta" 43.81), down to
  y 1400. Move: pan down 60 px following the paper (inside the 1.3x limit). SFX: paper unrolling
  43.5 to 45.0.

**S29 | 10 tail + SILENT BEAT 0.6 s added | 45.16 to 46.02 (0.86 s)** CU, p27, cool blue again: the
24 AC resting (our closed-eye face, zzz). SFX: cash register ka-ching 45.18 (after "hai" ends). STAMP
"24 se 26 best" slams at 45.30, **at the top where it stays** (red rubber-stamp style, tilt -8, box
x 140 to 900, y 250 to 480 with the tilt), panel held at 1.03, shake 10 px. Sticker below at 45.60, two lines, 58 px,
white card, x 100 to 900, y 1150 to 1400: "1 degree upar =" / "lagbhag 3 se 6% bijli bach sakti
hai". **Both stay at these positions (repeated in each scene) through 11 and 12, exit 52.20.** SFX:
stamp thud 45.30 (impact-bass-2 plus a stamp foley), pop 45.60. Music: crossfade from track A to
track B centred on 45.42.

### E. Release (46.02 to 52.40): music lifts, AC on

**S30 | 11 | 46.02 to 47.30 (1.28 s)** CU insert, p37: Beta's thumb on the remote, aimed up at the AC
on the wall behind. Our "24" lights on the remote's own screen at 46.62 (before "chaubees" 46.75), echoed small on the soft AC behind. Move: push toward the
remote 1.0 to 1.08. SFX: remote beep 46.35 and 46.60, AC start chirp 46.70. Stamp and 3 to 6 percent
sticker hold their S29 positions.

**S31 | 11 | 47.30 to 49.65 (2.35 s)** WS living room, p28: the AC is on (our happy face, display
"24"), our blue breeze lines sweep across the room, a few of our paper-scrap doodles flutter; Beta
stands on the sofa in a hero pose, remote raised; parents look up, relieved. Move: slow push plus
breeze-overlay parallax. SFX: whoosh-cinematic 47.30 (breeze), sparkle 48.75 (before "bachat"
48.86). Ambience: AC hum loop from 46.7 to the end. Music: track B, full level in the gaps.

**S32 | 12 | 49.65 to 52.40 (2.75 s, 1.33 s of it silent in the audio)**
- S32a 49.65 to 51.10, MS p29: Papa sinks into the armchair, eyes closed, blissful, shirt drawn
  fluttering, handkerchief slipping; our breeze lines pass over him. Move: slow pull-out 1.10 to
  1.03 plus a 10 px downward drift (he sinks). SFX: sigh is in the voice; cushion puff 49.70.
- S32b 51.10 to 52.40, MS p30: Mummy sits on the sofa arm, belan lowered in her lap, small calm
  smile. Hold on the laugh: micro push 1 percent and our breeze lines passing over her. SFX: AC hum only.

### F. Twist and close (52.40 to 59.43)

**S33 | 13 | 52.40 to 53.66 (1.26 s)** MS, p31: both parents on the sofa either side of Beta, heads
turned toward him, identical smug smiles; Beta in the middle still grinning like a hero. Move: slow
push 1.0 to 1.08, our breeze lines keep drifting, the AC's "24" glow pulses once at the top edge.
Music: `music-drop` 52.25, d 4.5 (no music through the twist and the freeze). SFX: two soft swishes
52.45 (heads turn).

**S34 | 13 | 53.66 to 54.66 (1.0 s)** Insert CU, p32: Mummy's hand slapping the bill into Beta's free
hand, Papa's hand on his shoulder. Revealed by motion: the panel slams in at 1.10 at 53.66 (before "bill"
53.78) with a 6 px shake on the slap, then pans 40 px leftward to Papa's hand on the shoulder at 54.10 (before
"bharoge" 54.22). SFX: paper slap 53.72, shoulder pat 54.15.

**S35 | SILENT BEAT, 2.11 s (1.51 in audio + 0.6 added) | 54.66 to 56.77** ECU Beta: smile frozen,
only his eyes move (a cut between two panels), bill edge visible at the bottom of frame. If the heads do not line up, re-crop one (up to 1.3x) to align, or use a 0.12 s crossfade.
- S35a 54.66 to 55.46, p33: eyes down at the bill.
- S35b 55.46 to 56.06, p34: eyes slid sideways toward the parents; a 30 px pan follows the look.
- S35c 56.06 to 56.77, p33 again: back to the bill; our sweat drop slides.
Sticker "Bill ab Beta ka" (x 200 to 880, y 300 to 460) pops at 54.75, after "bharoge" ends, and
stays to 56.77. Move: micro push 1.06 to 1.09 across all three (room for the 30 px pan). SFX: pop 54.75, crickets 54.9 to
56.6 (the classic awkward silence), AC hum, sweat plink 56.20. Music: still dropped.

**S36 | 14 | 56.77 to 59.43 (2.66 s)** MCU, p35: Beta turns to the viewer, bill in one hand, remote in
the other, sad-puppy eyes; behind him Papa and Mummy relax in the cool air, AC display steady "24"
(our overlay, its glow pulsing slowly). Move: slow push 1.03 to 1.07, our breeze lines drifting; at
57.40 (before "gaya" 57.51) the panel sags 12 px and eases 1.07 to 1.04 (he deflates); ends settled
0.4 s before the end. Sticker "Follow kar do" (x 280 to 800, y 1200 to 1340) pops at 58.35 (before
"follow" 58.50). Music: track B back in softly at 56.80, fades with the reel. SFX: pop 58.37. Loop:
last frame is cool blue indoors; first frame is white-hot outdoors, a clean contrast cut.

## 1. ART LIST

Style for every image: the reel-one cartoon (modern 2D Indian animated short, bold clean outlines,
soft cel shading, warm colours), no text, numbers or logos anywhere, vertical 9:16. Faces and main
action in the middle band: the top quarter is wall, ceiling or sky (stickers land there), faces at
least 15 percent in from the left and right edges. Clocks have blank faces and no hands; the
calendar, thermometer dials, AC display windows and the meter window are blank. The AC is a plain
white split unit with a blank front panel and no face. Make in the existing art chat, re-uploading
`brand/characters/mummy-beta-sheet.png` and `brand/characters/family-sheet-papa.png` with every grid,
plus the home sheet once it exists.

Standalone sheets (not panels):
- **A1 Papa character sheet: exists**, `brand/characters/family-sheet-papa.png` (front and
  three-quarter views, angry, blissful, surprised and smug faces, bag, handkerchief, and a family
  group with Mummy and Beta). Use it as is.
- **A2 Home and street sheet**: (a) the living room wide, camera facing the sofa wall (geography in
  Decisions: front door on the left wall, kitchen doorway on the right, olive sofa centre, white
  split AC above it, ceiling fan, TV on a low cabinet by the left wall, calendar by the door, round
  wall clock by the AC, reel one's lamp, plants, painting, wooden table); (b) the lane outside at
  noon (a neem tree, which is a big shady Indian tree, electricity pole with wires, small shops with
  shutters down); (c) the house exterior (pale yellow two-storey, blue gate, outdoor AC unit, meter
  box by the gate).

Grid 1, outside (noon, harsh sun, short shadows):
- p01 | gate pillar | none | n/a | a tall glass tube thermometer fixed to the pillar, blank scale, empty tube; blazing cartoon sun behind | ECU, thermometer centre, sky in the top quarter
- p02 | the lane at noon | a dog flopped in the neem tree's shade, crows on the wire | dog panting, tongue out | empty, shimmering road | EWS
- p03 | house exterior | Papa small, trudging to the gate | wilted | handkerchief on head, bag dragging | WS
- p04 | meter box on the outside wall | none | n/a | old electricity meter in an open metal box, round blank window, the box's lower edge in frame | ECU

Grid 2, Papa arrives (living room):
- p05 | living room wide (as A2a) | Papa in the front doorway on the left, Beta on the sofa centre | Papa red-faced and furious, Beta startled, turning toward the door | door flung open, white glare behind Papa, bag falling; AC off above the sofa | WS
- p06 | by the front door | Papa | suffering, furious | wringing the handkerchief, sweat pouring | CU
- p07 | living room | Papa's back and pointing arm in the foreground left, Beta on the sofa beyond | Beta startled | finger jab screen-right, Beta holding the remote | MS over the shoulder
- p08 | living room | Papa | shouting, mouth wide, specs slipping | fist raised | CU

Grid 3, Mummy arrives:
- p09 | kitchen doorway | Mummy | fierce | storming out, belan (rolling pin) raised, dupatta flying | MS
- p10 | living room | Mummy | eyes narrowed, lecturing | holding a blank white paper bill flat toward the camera, arm out toward screen-left, belan in the other hand | MCU
- p11 | living room wide (as A2a) | Papa left by the door, Mummy right by the kitchen, Beta small on the sofa between | parents fuming at each other, Beta sinking | face-off, AC off above the sofa | WS
- p12 | living room | Mummy | stern warning | belan pointed straight at the camera | CU

Grid 4, the grab:
- p13 | living room, from the sofa | Papa | desperate, grabby | lunging, hand reaching at the camera | MS
- p14 | sofa | Beta | terrified, eyes huge | shrinking back, remote clutched to his chest | CU
- p15 | sofa, plain cushion background | Beta | panicked | eyes and head turned to screen-left | CU
- p16 | sofa, plain cushion background | Beta | panicked | eyes and head turned to screen-right | CU

Grid 5, glares and the idea:
- p17 | living room wall behind | Papa | glaring, nostrils flared | leaning in, looking screen-right | CU
- p18 | kitchen doorway behind | Mummy | glaring | leaning in, looking screen-left, belan in hand | CU
- p19 | sofa | Beta | gulping, looking straight at the camera | remote clutched | CU
- p20 | sofa | Beta centre, parents either side | Beta commanding, parents frozen mid-lunge | one palm up "stop", other arm hugging the remote | MS

Grid 6, the phone:
- p21 | sofa | Beta | sly grin | whipping out his phone, screen glow on his face | CU
- p22 | sofa | Beta seated, parents leaning over both shoulders | Papa suspicious, Mummy curious, Beta confident | all look at the phone | WS
- p23 | looking up from Beta's lap | Papa and Mummy's faces side by side | wide-eyed, lit by the screen | peering down | CU
- p24 | living room | Papa alone | jaw dropped, specs slid down his nose | staring at the phone off-frame | CU

Grid 7, the AC (plain white split unit, blank front panel, no face, small blank display window):
- p25 | the living-room wall, calendar between | two identical ACs side by side | n/a | flaps open, neutral daylight | MS, ACs in the middle band
- p26 | living room wide, camera facing the sofa wall | the AC above the empty olive sofa, round wall clock (blank face, no hands) on one side, plain wall thermometer (blank dial) on the other, ceiling fan | n/a | neutral daylight, no tint | WS
- p27 | the living-room wall | the AC straight on | n/a | neutral daylight, plain wall around it | CU, AC filling the middle band
- p28 | living room wide, cool blue light | Beta standing on the sofa, parents looking up | Beta proud hero, parents relieved | remote raised at the AC, flap open | WS

Grid 8, release and twist:
- p29 | armchair | Papa | blissful, eyes closed | sinking back, shirt fluttering, handkerchief slipping | MS
- p30 | sofa arm | Mummy | calm small smile | sitting, belan lowered in her lap | MS
- p31 | sofa | Papa and Mummy either side of Beta | parents' identical smug smiles, Beta still grinning | both heads turned toward Beta | MS
- p32 | sofa, close | hands only plus Beta's shoulder | n/a | Papa's hand on Beta's shoulder (left of frame), Mummy's hand slapping a blank paper bill into Beta's hand (right of frame) | CU insert

Grid 9, the freeze and the cover:
- p33 | sofa | Beta | frozen smile, eyes down at the bill | holding the bill, its edge at the bottom of frame | ECU
- p34 | sofa | Beta | the same frozen smile, eyes slid sideways | holding the bill, its edge at the bottom | ECU; ask for p33 and p34 as the grid's two top panels with the head in the same spot
- p35 | living room, cool blue | Beta front, parents relaxed behind | Beta sad-puppy at the viewer | bill in one hand, remote in the other | MCU
- p36 | living room | all three (cover) | Papa sweating and pointing up at the AC, Mummy waving the bill, Beta squeezed between with the remote | the whole fight in one frame | MS, faces in the centre square

Grid 10, inserts:
- p37 | living room | Beta's hand only | n/a | thumb on an AC remote with a large blank screen facing the camera, blank buttons, aimed up; the AC on the wall behind, soft | CU insert, remote screen in the middle band
- p38 | seen from the phone, looking up | Beta centre, Papa and Mummy's faces either side above him | all three tense and leaning in, sweat drop on Papa | lit blue by the screen, dim room behind | MCU
- p39 | living room | Mummy | smug told-you-so smirk, eyebrows up | arms crossed, belan in one hand, looking screen-left | CU
- p40 | outside the blue gate | Papa | wilted, melting, mouth open | shoving the gate open with his shoulder, shirt dark with sweat, handkerchief on head, bag dragging | MS

## 2. SILENT BEATS

- before line 1: LEAD 1.5 s, heat establishing (thermometer, lane, time chip) under cicadas
- after line 5 (05-mat-dena): HOLD 1.5 s, the trapped look-left look-right look-at-camera beat
  (2.39 s with the 0.89 s already in the take)
- after line 7 (07-prompt): HOLD 0.8 s, right after the send: three faces lit by the phone, loading dots, riser, then
  0.3 s of true silence before "Nahi"
- after line 10 (10-koshish): HOLD 0.6 s, ka-ching, the "24 se 26 best" stamp and the 3 to 6 percent
  sticker land before Beta speaks
- after line 13 (13-bill-tum): HOLD 0.6 s, Beta's frozen smile (2.11 s with the 1.51 s already in the
  take), "Bill ab Beta ka" lands at its start
- Already in the audio, unchanged: 0.89 s after 05, 1.33 s after 12, 1.51 s after 13.
- **Total added: 5.0 s. Reel: 54.43 + 5.0 = 59.43 s.**

## 3. SOUND LIST

In the library (`~/.agents/skills/media-use/audio/assets/sfx`): whoosh, whoosh-short, whoosh-cinematic,
impact-bass-1, impact-bass-2, pop, ping, chime, sparkle, riser, click, click-soft, typing, key-press,
notification, error, glitch-1 to 3.

Used from it: whoosh-short (jab, whips, send), whoosh (lunge, whip to 16 AC), whoosh-cinematic
(cool air, breeze), impact-bass-1 (abhi, Nahi), impact-bass-2 (dena, stamp), pop (stickers, AC
displays), ping (idea), chime (speed same; Mummy's smug ding at low gain), sparkle (aaram, bachat),
riser (loading), typing (prompt), click (send).

Layers per section (beds keep running under every silent beat, so silence is never dead air):
- A heat: cicadas bed, street heat, crows, footsteps, gate creak. No music.
- B fight: fan hum bed, faint cicadas through the window, foley per hit, 3 stings (abhi, dena,
  record scratch). Track A.
- C idea: fan hum, typing, gavel, riser. Track A, dropped before "Nahi".
- D explanation: fan hum, AC hum, strain loop, ticking, meter whir, paper unroll, ka-ching, stamp.
  Track A, crossfading to B at 45.4.
- E release: AC hum bed (fan fades under it), breeze, beeps. Track B.
- F twist: AC hum, slap, pat, crickets. Music dropped 52.25 to 56.75, track B back for the close.

To source (Pixabay sound effects, Pixabay licence, no credit; add to the library by these names):
- Ambience beds (cues are `{t, name, gain}` and play the file once, so length matters):
  `amb-cicadas` (at least 6 s at full level for 0 to 4.4, then re-cued every 10 s at low gain under
  the fight to 46), `amb-street-heat` (distant traffic and a far horn, 5 s+), `crow-caw`,
  `amb-fan-hum` (ceiling fan hum with a slow creak, 56 s+ for 4.17 to the end, or re-cue every 10 s),
  `ac-hum` (13 s+ for 46.7 to the end, plus short uses at 30.2 and 33.4)
- Foley: `door-bang`, `bag-drop`, `footsteps-scuff`, `gate-creak`, `water-drop` (sweat drip and
  plink), `paper-flap`, `sofa-squeak`, `gulp`, `belan-tap` (wood on palm), `clock-tick` (steady) and
  `clock-tick-fast`, `remote-beep`, `ac-start-chirp`, `ac-strain` (straining motor loop), `meter-whir`,
  `paper-unroll` (printer or receipt), `paper-slap`, `shoulder-pat`, `cushion-puff`, `swish-soft`
  (head turn), `sizzle`
- Comic stings: `record-scratch`, `gavel`, `stamp-thud`, `cash-register`, `crickets`
- Music (two tracks built into one file, see Decisions): A plucky fight and idea, 0 to 45.4; B warm
  light release, 45.4 to the end, `acrossfade` 0.6 s. Kevin MacLeod tracks are CC BY 4.0 (credit in
  caption); Pixabay tracks need no credit. Drops (`music-drop`, t and d): 0.00 d 4.17 (A starts on the
  door bang), 14.70 d 3.2, 26.70 d 0.7, 52.25 d 4.5.

Facts note: every chat string traces to the run (prompt 1; answer 1's first two sentences) and the
stamp and 3 to 6 percent sticker have rows. Add a row for "Speed same!" (restates answer 1:
"capacity ke hisaab se hi cooling karta hai") when the scenes are built. "45°C", "Dopahar 2 baje",
"AC: 16!", "Phas gaya!", "ChatGPT ka faisla final", "Bill ab Beta ka" and "Follow kar do" are story
and comic labels, not AI claims; list them in facts.md as story, not as run output.
