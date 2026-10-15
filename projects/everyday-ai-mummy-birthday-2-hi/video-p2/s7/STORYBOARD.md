# Part 2, S7 storyboard: her door, 11:55 (the sorry he cannot say, the card)

Director: 2026-10-06. Script: `../../script-roman.txt` section "S7. Her door, 11:55" (approved 2026-10-06). Audio: FIXED,
`media/voice/s7/approved/` (s7-audio.mp3 = the six beats back to back, 26.00 s; never re-cut, never re-spaced). Part 1
paths are relative to `projects/everyday-ai-mummy-birthday-hi/` (P1), part 2 paths to
`projects/everyday-ai-mummy-birthday-2-hi/` (P2). Beat reasons: `concepts/s7/S7-merged.md`, `critic-1.md`; research
`docs/research/tearjerker-reunion-craft.md`, `tearjerker-ads-analysis.md`.

Mode: SAD / quiet, the most important scene of both parts. No stickers, no time card, no pops, no bouncy or overshoot
easing (sine.inOut / sine.out only), no comic sound. Every shot moves (whole-panel push or drift); nothing cut out of a
panel ever moves; pose changes are separately drawn panels or masked edits (body and room pixel-identical) joined by a
dissolve or a hard swap. Three long holds go to HER face (shot 8, shot 13, shot 16). No tears drawn anywhere. No hug: the
scene cuts on the palm.

Faces (Sourabh, 2026-10-06): HE is a little emotional and ASHAMED (eyes down, lips pressed, brows a little up), never
about to cry, never breaking; at the palm a small shy smile at most. SHE lifts the mood with the tease; her eyes shine
(catch-lights) but no tears ever; she never looks hurt in a way that says it.

Grade: the hall is S1's cool dark blue; her doorway and room are the warm low lamp; the warm spill from her open door
falls across him and the hall tiles from shot 5 on. The card is the warmest, brightest thing in every shot it is in.

## Duration: 48.00 s

The script's 38.2 s estimate assumed about 12 s of speech; the approved take runs 26.00 s with the holds inside, so the
scene is LEAD 5.24 + 26.00 voice file + 16.76 s after the file (card, recognition, thumb, inside, reading, palm). That is
inside the brief's 15 to 17 s of no words. Trim order if Sourabh wants it shorter (never the card beats 15 to 19): shot 4
to 1.0 s (-0.6), shot 2 to 0.6 s (-0.3), the handover (shot 14) to 1.2 s (-0.3), the post-line hold in shot 13 by 0.5 s
(the music must still be out by then). Floor about 46.3 s; the voice file fixes everything between 5.24 and 31.24.

## The clock: measured voice windows (use these, not timing.json)

Measured from the beat wavs' loudness (20 ms RMS, speech over -40 dBFS, any sound over -45; timing.json word times run
0.2 to 0.5 s early and are not used). Beat 01 starts at LEAD = 5.24; the beats follow back to back exactly as in
s7-audio.mp3. Scene times:

| Beat | File in scene | Speaker | Measured sound (scene s) | Flap on |
|---|---|---|---|---|
| 01-khaana | 5.24 to 7.53 | MUMMY | "Khaana kha liya, beta?" 5.50 to 7.00 | `p2s7-door` |
| 02-abhi | 7.53 to 10.42 | BETA (off) | "Abhi" 7.66 to 8.16; "nahi..." 8.51 to 9.51 | none (over her face, her mouth0) |
| 03-woh | 10.42 to 15.19 | BETA | gulp 10.80 to 10.92; "Mummy," 11.44 to 11.96; "woh..." 12.22 to 12.68; "shaam ko..." 13.06 to 14.10; "main..." 14.44 to 15.00 | `p2s7-him` (only the part on screen, 10.70 to 13.00) |
| 04-koi-baat | 15.19 to 21.35 | MUMMY | "Arre," 15.37 to 15.81; "koi baat nahi, beta..." 16.21 to 17.37; "busy the na tum." 17.93 to 18.95; "Sab theek hai." 19.51 to 20.19; nothing 20.19 to 21.59 (the script's SILENT hold) | `p2s7-mum` (on screen parts) |
| 05-peeche | 21.35 to 26.87 | MUMMY | "Achha..." 21.59 to 22.92 (soft tail to 23.07); soft laugh 23.19 to 23.79; "ye peeche kya chhupa rahe ho?" 24.11 to 25.82 | `p2s7-door` |
| 06-hb | 26.87 to 31.24 | BETA | his hesitation breath 27.14 to 27.47 (recorded as `[hesitates]`, NOT a laugh; the music drops under whatever breath is there; never add a laugh sound); "Happy" 28.21 to 28.60; "birthday..." 28.68 to 29.06; "Mummy." 29.14 to 29.36; the HOLD 1.6 runs to 31.24 | none (the line plays over HER face) |

The builder re-measures with the same method before rendering and moves cuts, never the audio. The flap uses only the
on-screen part of each line; mouth0 (closed) whenever the speaker is silent or off screen.

## Join

S7 0.00 = the end of S5. S5's `DUR` comes from `python3 video-p2/s5/make_s5.py --dur` (render `s5-v1.mp4`, 21.13 s). S6
no longer exists. HARD CUT from S5's last frame (the finished card close-up `p2s5-card-hero`, lettered, on his rug) to
the hall clock at 11:55: the cut is the time jump. S7 ends on a hard cut at 48.00 from the palm (before any hug) to S8.
The music bed runs through both joins unbroken (sound list).

## Shot table

Scale = whole-panel `.kb` push, ease sine.inOut. A panel with a white gutter sliver starts at 1.03 (P1 `s8a-clock` right
edge). Every push ends at or under 1.10. HER / HIM = a panel that shows that character (at most about half the frame,
room on both sides). INSERT = hands and objects only (may be close). NEW = drawn for S7; EDIT = single masked edit;
REUSE = existing art unchanged.

| # | Start | End | Panel | Size | Expression / action | Move (scale) | Overlays / text | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.20 | REUSE P1 `media/art/s8a-clock-hd.png` | INSERT, the round wall clock in the dark hall (part 1 ended on this clock at 11:05) | Hard cut from S5's card. The clock reads 11:55 | 1.03 to 1.06 on the dial | Clock hands, 11:55 (spec below); the second hand steps at 0.25 and 1.10 (0.07 s, power2.out) | tick 0.25, tock 1.10 |
| 2 | 1.20 | 2.10 | REUSE P2 `p2s1-knock-close-hd` | INSERT, his loose fist an inch from her dark door, the warm line under it | S1's FREEZE frame, now in colour and moving: this time he will knock. No pose change: the knocks land on the cut (sound bridge into her room) | 1.00 to 1.04, origin on the knuckles | Warm line glow (S1's, steady) | tick 2.10 (faint, the cut) |
| 3 | 2.10 | 2.95 | REUSE P2 `p2s1-pillow-hd` | INSERT, her right hand pressing the phone face down on the floral pillow, amber glow at its edges | Her side of the door: the knocks, and the phone goes face down (the lock screen never reaches camera) | 1.00 to 1.04, origin on the phone | none | KNOCK 2.16 and 2.44 (two soft knuckle knocks, heard from inside); phone set on pillow 2.68 |
| 4 | 2.95 | 4.55 | NEW `p2s7-dupatta` (HER) | MEDIUM-WIDE, her room, lamp low; she sits on the edge of her bed, feet on the floor, about 40 percent of the frame | She was in bed without one: she pulls a dupatta ON (the plain pale mint-green one with the thin maroon border, grabbed to answer the door) round her shoulders, eyes closed, lips pressed: one breath before she faces him. (The smile is put ON across the cut: shot 5 opens on it) | 1.00 to 1.04, origin on her face | none | dupatta cloth 3.05; a breath in as cloth 3.70; LATCH 4.48 (over the cut) |
| 5 | 4.55 | 7.53 | NEW `p2s7-door` (HER, TALK) | MEDIUM, from the dark hall at his shoulder (he is off frame left): she stands in her open doorway, knees up, about 48 percent of the frame; her lamp-lit room behind her; the hall chest of drawers with the covered plate in frame right of the door | The small put-on smile, tired eyes, looking up at him: she reads him for 0.95 s, then "Khaana kha liya, beta?" | 1.00 to 1.04, origin on her face | none | door swings in 4.58 (soft hinge, no creak); LIP FLAP 5.50 to 7.00 |
| 6 | 7.53 | 10.70 | NEW `p2s7-mum` (HER) | MEDIUM CLOSE inside the cap: head to upper chest, about 42 percent of the frame, door frame at one side, her warm room behind | Listening, mouth0 (the soft tender smile held): his "Abhi... nahi..." plays over her face. She takes it in; no tsk, no frown | 1.00 to 1.03, origin on her eyes | none | none (voice only) |
| 7 | 10.70 | 13.00 | NEW `p2s7-him` (HIM, TALK) | MEDIUM, reverse from her doorway: him in the dark hall, head to knees, about 45 percent of the frame, her door's warm spill on his face and chest, the hall to his blue room behind | Eyes down, ashamed, lips pressed between words; his right arm behind his back, the card's red-and-gold edge showing at his hip with his thumb on it. The gulp, "Mummy, woh..." | 1.00 to 1.04, origin on his face | none | LIP FLAP 11.44 to 11.96, 12.22 to 12.68 (the gulp has no flap; a small throat move is the push) |
| 8 | 13.00 | 17.40 | `p2s7-mum` (HER, TALK) | as shot 6 | LONG HOLD 1. "shaam ko... main..." over her face (mouth0), then she cuts him off at once: "Arre, koi baat nahi, beta..." Small smile, eyes shining | 1.00 to 1.05, origin on her face (one continuous push) | none | LIP FLAP 15.37 to 15.81, 16.21 to 17.37 |
| 9 | 17.40 | 18.60 | `p2s7-him` (HIM) | as shot 7 | Her "busy the na tum" lands on him: he is more wrecked by her kindness than by any scolding. Mouth0, eyes down | 1.00 to 1.02, origin on his face | none | none |
| 10 | 18.60 | 21.50 | `p2s7-mum` (HER, TALK) | as shot 6 | "...tum. Sab theek hai." Then lips pressed (mouth0), the smile held, eyes shining: the script's SILENT hold 20.19 to 21.50 | 1.02 to 1.05, origin on her eyes | none | LIP FLAP 18.60 to 18.95, 19.51 to 20.19; dupatta cloth 20.70 (she smooths it, off the bottom edge) |
| 11 | 21.50 | 25.95 | `p2s7-door` (HER, TALK) | as shot 5 | The tease, lifting the mood: "Achha... [laughs softly] ye peeche kya chhupa rahe ho?" Her smile is warm and playful here (the same drawn face, the flap and the laugh carry it) | 1.00 to 1.05, origin drifting 30 px LEFT and down (toward him and his hidden hand, off frame left) | none | LIP FLAP 21.59 to 22.92, 23.19 to 23.79 (laugh: mouth1 and 2 only), 24.11 to 25.82 |
| 12 | 25.95 | 28.05 | `p2s7-him`, then EDIT `p2s7-him-up` by a 0.3 s dissolve 26.75 to 27.05 | as shot 7 | Caught. Eyes down (mouth0), then he looks straight at her for the first time all day: eyes up, an unsteady breath in (the recorded hesitation), lips closed, ashamed | ONE continuous push 1.00 to 1.04 across both poses, origin on his eyes | none | his hesitation breath 27.14 (in the voice; no added sound). MUSIC OUT 26.40 to 27.40 |
| 13 | 28.05 | 31.30 | NEW `p2s7-ots` (HER, him at the edge), then EDIT `p2s7-ots-hb` by a 0.6 s dissolve 29.45 to 30.05 | MEDIUM CLOSE over his LEFT shoulder from the hall (the opposite side to `mum`): his shoulder, ear and curly hair dark and soft at the lower left edge (at most a quarter of the width), she head to upper chest in the doorway, about 42 percent of the frame, her hands below the frame, her warm room behind | LONG HOLD 2. "Happy birthday... Mummy." plays over HER face. The put-on smile stops being put on: smile goes, lips press, the inner brows lift, eyes shine on him. Hold | ONE continuous push 1.00 to 1.05, origin on her eyes | none | none but the voice and the faint hall clock |
| 14 | 31.30 | 32.80 | NEW `p2s7-hand` (INSERT) | INSERT in the doorway's warm light | His hands bring the card round and hold it out; her fingers (gold bangles, lavender sleeve) take its edge. We see the card's red-and-gold BACK with the ribbon (its front faces her) | 1.00 to 1.04, origin on the meeting hands | none | paper on fingers 31.45; her bangles, one faint touch 32.10 |
| 15 | 32.80 | 34.00 | NEW `p2s7-thumb` (INSERT, POV) + the card-front COMPOSITE | INSERT over her hands: the card front toward her (and us) | THE VIEWER FIRST: the crayon drawing they made with him in S5, "HAPPY BIRTHDAY / MUMMY", the gift paper held only by the ribbon bow. Her thumbs at the card's side edges, covering nothing | 1.00 to 1.03, origin on the drawing | Card front composite (spec below) | none (nothing synced to the card) |
| 16 | 34.00 | 37.40 | EDIT `p2s7-ots-recog`, then EDIT `p2s7-ots-read` by a HARD swap at 36.30 | as shot 13 (the card is held at her waist, below the frame) | LONG HOLD 3, RECOGNITION. Eyes DOWN on the card, widened a little, lips parted. Then the held blink that does not quite reopen: lids low, chin tight, lips pressed. The only true near-silence of both parts, 34.00 to 35.50 | ONE continuous push 1.00 to 1.03, origin on her eyes | none | NOTHING 34.00 to 35.50 (music out, clock out, no foley); clock back at -6 dB from 35.50 |
| 17 | 37.40 | 38.90 | `p2s7-thumb` + composite, then EDIT `p2s7-thumb-on` by a 0.4 s dissolve 37.70 to 38.10 | as shot 15 | Her right thumb leaves the edge and settles on the drawn little boy's face: the lock-screen move from part 1, never explained | 1.03 to 1.07, origin travelling onto the drawn boy | Card front composite, thumb layer on top (spec below) | none |
| 18 | 38.90 | 41.80 | NEW `p2s7-inside` (INSERT, POV) | INSERT, her hands hold the card OPEN, the ribbon slipped loose over her fingers | The inside, fully legible from 39.10 to 41.80 (2.7 s): "MUMY" / "I LUV YOU." / "SOURABH 2-B" in his grown-up hand | 1.00 to 1.03, origin on the words | Inside lettering (spec below), ON from the cut | ribbon slides off 38.95 (satin whisper); card opens 39.15 (paper). PIANO back from 38.90, almost inaudible |
| 19 | 41.80 | 44.60 | EDIT `p2s7-ots-recog`, then EDIT `p2s7-ots-read` by a 0.5 s dissolve 42.70 to 43.20 | as shot 13 | SHE READS. Eyes down on the inside; then the long blink, chin tight, lips pressed: she fights it and wins. She does not speak | ONE continuous push 1.00 to 1.04, origin on her mouth and chin | none | a small swallow as breath 43.30 (cloth band only, no voice). The piano (back since 38.90) eases up to -16 dB |
| 20 | 44.60 | 48.00 | NEW `p2s7-palm` (HER + HIM), then EDIT `p2s7-palm2` by a 0.4 s dissolve 46.30 to 46.70 | MEDIUM-WIDE two-shot in the doorway from the hall side, both under half the frame, her lamp-lit room and the dark hall both visible | THE PALM. Her right palm on his left cheek; the card held CLOSED against her chest in her left hand (plain back out). Her small real smile reaches her eyes, eyes shining, no tears. Him: eyes down, ashamed, a little emotional. Pose 2: her thumb has moved once across his cheek; he lets out a small shy smile, eyes still low. Cut before any hug | ONE continuous push 1.00 to 1.05, origin between their faces | none | bangle, one faint touch 44.75; THE MUSIC'S ONLY RISE 44.60 to 46.60; HARD CUT to S8 at 48.00 |

Pacing: 1.2 and 0.9 s to land the time and the knock, then her side (0.85, 1.6), then the dialogue at 2.3 to 4.5 s per
shot cut on the line breaks, three long holds on her (4.4 s, 3.25 s, 3.4 s), then the card in short inserts between her
face shots (1.5, 1.2, 1.5, 2.9) and the 3.4 s palm. No panel holds over 4.5 s without a change (shot 8's change is her
mouth: listening, then the instant cut-off). No cut lands on a music beat.

Departures from the script, decided:
1. Her eyes do not flick to the plate on "Abhi nahi" (that needs a face edit of a talking panel and a second mouth set).
   The plate is planted instead: it sits in frame beside her in shots 5 and 11, so the viewer and S8 have it.
2. The handover is one pose (one insert), not two; the knock is a sound bridge, not a drawn knuckle touch (S1's freeze
   panel, now in colour, then the knocks heard from her side).
3. The smile is put ON across the cut from shot 4 (eyes closed, a breath) to shot 5 (smile on), not inside one shot.
4. At the palm the card is held CLOSED against her chest (its plain back out), not open: open, its outside (the crayon
   front) would face the camera, and the card front is shown only in inserts.
5. Shot 19 opens on `ots-recog` (the widened eyes) 8 s after the recognition: a known compromise that saves a fourth
   face edit; the dissolve into the long blink carries the reading.
6. The script's "the fan" is not a sound bed (the no-hum rule): there is no fan sound at all.

Continuity:
- HIM: exactly as S1's hall: navy t-shirt, grey track pants with two white side stripes, black slides with white stripes
  ON his feet, messy curly black hair, black over-ear headphones round his NECK (both cups on the neck, both ears bare).
  NOT S5's look (headphones on, bare feet): he took them off and put his slides on to come out. The card he made in S5:
  off-white front with a red-gold border, its BACK red-and-gold (the outside of the old wedding card) with a red satin
  ribbon round it and a bow, exactly as in `p2s5-done`.
- HER: as S1's night panels: pale lavender cotton nightie, long soft braid over one shoulder, thin gold bangles, small
  gold studs, bindi. In S1 (`p2s1-c-talk-hd` and the rest) she wears NO dupatta in bed. NEW: she GRABS a dupatta
  to answer the door, so shot 4 must read as her pulling it ON. The dupatta: a plain pale mint-green cotton dupatta with a thin maroon border,
  no buttis, soft cotton: exactly the colour and border of her part 1 evening saree (P1 ART-MAP S5 look: "pale
  mint-green cotton saree with a thin maroon border, plain, no buttis", seen in P1 `s5r-door` and `s5k-call`). The
  same dupatta, the same colour and border, round both shoulders in every panel of her from shot 5 to 20.
- Her room: S1's (bed with the floral sheet and the maroon checked quilt, bedside lamp ON and LOW, wardrobe, framed
  flower prints, her door). Her phone stays face down on the pillow from shot 3 on; it is never seen again in S7.
- The hall: S1's (cool dark blue, tiles, framed flower prints, the hanging plant, the long rug, his room glowing blue at
  the far end, the low dark-wood chest of drawers just beside her door). The covered plate: a steel plate under the
  closed steel domed cover (P1 `s7b-cover-closed`), on top of that chest of drawers by her door. He carried it out of
  his room; he will carry it in for S8.
- End state for S8: she holds the card; the plate is still on the chest of drawers; her lamp is on; he is in her doorway
  with his headphones round his neck.

## Overlays and text (Latin only, no em-dashes)

**Clock hands (shot 1).** P1 `video/compositions/s8.html` recipe (our SVG on the blank face of `s8a-clock`, dial centre
801, 840 hd, radius about 306 x 316; 60 muted tick marks and the numerals 1 to 12 in Baloo 2, dark navy hands with a soft
shadow, a thin muted red second hand). Time 11:55: minute hand at 330 deg (on the 11), hour hand at 357.5 deg (visibly
short of the 12); check at phone size that it does NOT read as 12:00 (if it does, thicken the hour hand and shorten it
to 55 percent of the minute hand). Second hand from :20, one 6 deg step at 0.25 and 1.10.

**Warm lines.** Shot 2: S1's soft screen-blend glow on the line under her door, steady. Shot 4: her door from inside is
SHUT with no line (the hall is dark). From shot 5 the door is open: the warm spill on the hall tiles and on him is in the
art; no overlay.

**Card front composite (shots 15 and 17).** Do not let the art redraw the drawing: the viewer must recognise EXACTLY the
card from S5's close-up. The art draws the card in her hands with its face BLANK (plain off-white, the red-gold border
and the ribbon band may be drawn but will be covered). The builder takes the card face from `p2s5-card-hero` AS
LETTERED in S5 (`video/assets/img/p2/p2s5-card-hero.png`, written by `video-p2/s5/make_art.py`: "HAPPY BIRTHDAY" / "MUMMY", S4 crayon recipe, seed 7), cropped to the card's
outer border quad (no rug, no old card), and warps it onto the blank card's quad in `p2s7-thumb` (and `p2s7-thumb-on`),
multiplied by the doorway's warm light (a faint warm tint, saturation down 5 percent) so it sits in her hands. Her
thumbs and fingers that overlap the card edge are cut from the art (a feathered hand mask) and laid ON TOP of the
composite. For `p2s7-thumb-on`: the builder first composites the card on the base panel, measures where the drawn boy's
face lands (hd px), and gives that point to the art edit; the edit draws her right thumb resting there over the BLANK
card; the builder masks the thumb (and the hand region that changed) from the edit and lays it on top of the same
composite. Card quads and the boy's face point go in `media/art/ART-MAP.md`.

**Inside lettering (shot 18).** This is HIS remade card, so it is S5's `p2s5-write` spec, NOT S4's child pencil: three
lines "MUMY" / "I LUV YOU." / "SOURABH 2-B", his grown-up hand (Patrick Hand OFL, black ink), the same line breaks,
sizes relative to the page and letter spacing as `video-p2/s5/write-lines.json` and the S5 write-on's final frame,
multiplied onto the drawn blank inside page, fitted to its quad (perspective from the builder's flood-fill corners),
filling about 70 percent of the page width, at least 56 px cap height on the 1080 frame, inside the safe box (x 60 to
940, y 230 to 1500). The misspellings stay exactly as written. The ink is fully written from the cut (no write-on).

No other text. No stickers anywhere in S7.

## Mouth list (lip flap)

| Panel | Lines | Face to keep in all four mouth shapes |
|---|---|---|
| `p2s7-door` | 01 (5.50 to 7.00), 05 (21.59 to 25.82, the laugh on mouth1 and 2 only) | small warm closed smile, tired kind eyes looking up at him |
| `p2s7-mum` | 04 (15.37 to 17.37 in shot 8; 18.60 to 20.19 in shot 10) | tender small smile, eyes shining with catch-lights, brows a little up |
| `p2s7-him` | 03 (11.44 to 11.96, 12.22 to 12.68 in shot 7) | ashamed: eyes down, brows a little up and together; small hesitant mouth shapes (no wide open) |

Each grid: closed, slightly open, open, wide (him: closed, slightly open, open, a little more open). Method as S1/S5
(`scripts/align_mouths.py crop` then `cut`; box and centre recorded in ART-MAP). No mouth set for `p2s7-ots` (it carries no line: "Happy birthday" is his, and she is silent in shots 16 and 19) nor for
any edit: `ots-hb`, `ots-recog`, `ots-read`, `him-up`, `palm`, `palm2` never talk.

## SOUND LIST

Every sound small and real; the house is asleep. Synth files go in `video-p2/s7/sfx/` with a `make_sfx.py` like S4's;
all ours, no credit. Levels are starting points; check by ear in the S1 to S7 join.

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 0.25, 1.10 | Clock tick, tock (the second hand's steps) | P1 `media/sfx/clock-tick.mp3`, S3's 0.30 s tick and tock trims | gain 0.06 (P1 S8 used 0.08) | on the steps, in the hall |
| every 1.00 s from 2.10 to 34.00, and from 35.50 to 48.00 | The hall clock, on (shot 1's grid) | same trims, low-passed 1.5 kHz | about 0.012 (felt, not heard) | the only steady sound in the house; OUT 34.00 to 35.50 (recognition); back at -6 dB from 35.50 |
| 2.16, 2.44 | Two soft knocks on her door, heard from inside | NEW synth `knock.wav`: a dull wood knock (60 ms, a 180 Hz body with a fast decay plus band-passed noise 300 Hz to 2 kHz), the second 10 percent softer | peak about -26 dBFS | listen to P1 `media/sfx/knock.mp3` first: use it (two soft hits, low-passed 2.5 kHz) if it is soft; synthesize only if it is a firm knock |
| 2.68 | Phone set face down on the pillow | P1 `media/sfx/swish-soft.mp3`, low-passed 1.5 kHz, first 0.15 s | gain 0.04 | soft cloth, no hard tap |
| 3.05 | Dupatta pulled round her shoulders | P1 `media/sfx/swish-soft.mp3`, low-passed 2.5 kHz | gain 0.05 | |
| 3.70 | A breath in (no voice) | P1 `media/sfx/swish-soft.mp3`, low-passed 1.2 kHz | gain 0.03 | |
| 4.48 | Her door latch | S3 `sfx/latch-soft.wav` (her side of the house, the same latch family) | peak about -32 dBFS | over the cut into shot 5 |
| 4.58 | The door swings in | NEW synth `door-swing.wav`: 0.5 s of very soft low air (brown noise low-passed 500 Hz, swell and fall) | peak about -44 dBFS | no creak (a creak is comic) |
| 20.70 | She smooths her dupatta | P1 `media/sfx/swish-soft.mp3`, low-passed 2 kHz | gain 0.03 | |
| 31.45 | The card passes between their fingers | P1 `media/sfx/paper-rustle.mp3`, 0.20 s, high-passed 800 Hz | gain 0.04 | |
| 32.10, 44.75 | Her bangles, one faint touch each | NEW synth `bangle.wav`: two thin glass-metal ticks 25 ms apart, band-passed 3 to 8 kHz, 80 ms decay | peak about -44 dBFS | not a jingle |
| 38.95 | The ribbon slides off | S5 `sfx/ribbon-pull.wav`, softer, first 0.3 s | gain 0.3 of S5's | a satin whisper |
| 39.15 | The card opens | P1 `media/sfx/paper-open.mp3` | gain 0.05 | |
| 43.30 | A swallow, felt | P1 `media/sfx/swish-soft.mp3`, low-passed 800 Hz, 0.12 s | gain 0.02 | barely there; no voice sound |

Not used, by decision: no fan, no room tone or hum (no-hum rule), no footsteps, no door creak, no sparkle or chime on the
card, no sound synced to the card front or the thumb.

**Music** (`video-p2/s7/music.py`, written like `s5/music.py`): the SAME bed, strings "Unraveling" (Scott Buckley, CC BY
4.0) and piano "Sad Trio" (Kevin MacLeod, CC BY 4.0), each file continued at S5's end point (S5's file positions plus
S5's `DUR` from `make_s5.py --dur`), S1's own gains, starting at S5's END levels (piano +1 dB, strings -1 dB): no fade
in, no step. Per-layer EASE, sine-shaped between points:

| Time | Piano | Strings | Why |
|---|---|---|---|
| 0.00 to 1.20 | +1 to -3 dB | -1 to -4 dB | the card's warmth gives way to the clock |
| 1.20 to 4.55 | -3 to -8 dB | -4 to -10 dB | the knock and her side: felt, not heard |
| 4.55 to 26.40 | -9 dB (under voice; -8 in the gaps 20.19 to 21.59) | -11 dB | the bed under the talk, never competing with a whisper-level line |
| 26.40 to 27.40 | down to off (-60 dB) | down to off | OUT under his hesitation breath (whatever breath is recorded; no laugh sound is added), so "Happy birthday... Mummy" lands on the hall's quiet (only the clock) |
| 27.40 to 38.90 | off | off | the handover, the card front, the recognition (34.00 to 35.50 also without the clock: the only full silence), the thumb: no music |
| 38.90 to 41.80 | in from off to -20 dB | off | the inside: her piano comes back, almost too quiet to hear |
| 41.80 to 44.60 | -20 to -16 dB | off | she reads |
| 44.60 to 46.60 | -16 to -4 dB | off to -8 dB | THE PALM: the one gentle rise of the scene |
| 46.60 to 48.00 | holds -4 dB | holds -8 dB | S8 continues from here |

Check by ear: if the piano phrase at 44.60 lands in a gap, start the rise up to 0.5 s earlier rather than moving the
cut. The music gap is 27.40 to 38.90 (11.5 s); never bring the piano back before the inside insert.

## ART LIST (new art only)

Three grids: 9 new whole panels used, plus 3 SPARE slots in grid O (drawn for free in the same image, used only if a
primary fails the gate), plus six single edits: 15 used items in all. Mummy's face shots are split over two bases so
no base carries more than about 12 s: `door` 7.45 s (shots 5, 11), `mum` 10.47 s (shots 6, 8, 10), `ots` 9.45 s
(shots 13, 16, 19). Reused, not redrawn: P1 `s8a-clock`
(shot 1), P2 `p2s1-knock-close` (shot 2), P2 `p2s1-pillow` (shot 3), the S5 lettered card face of `p2s5-card-hero`
(composite, shots 15 and 17).

**Art chat (fresh), Sourabh's Chrome.** First message uploads: `brand/characters/mummy-beta-sheet.png` (their looks),
a 941 px copy of P1 `media/art/s5r-door-hd.png` (ONLY for the dupatta's colour and border: her pale mint-green saree
with the thin maroon border), P2 `edits/ref-hall-up-900.png` (the hall at night, his look with headphones on the neck and slides),
a 941 px copy of `p2s1-b-talk2-hd.png` (her night look and room: lavender nightie, braid, lamp), a 941 px copy of
`p2s5-done-hd.png` (the card's red-and-gold back and ribbon), a 941 px crop of `p2s5-card-hero-hd.png` (the card's front
design, for the blank card's border and ribbon only). Record every panel, edit, card quad and mouth box in
`media/art/ART-MAP.md`. Time cap 3 tries per image. Check every panel at full size before any scene work.

**Style wrapper (prefix all three grids, verbatim; then the grid's own line, then the four panel lines):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character sheet and night panels (modern 2D Indian animated short, bold clean outlines, soft cel shading).
> It is NIGHT, 11:55 pm, in the same house as the uploaded hall and bedroom panels. MUMMY exactly as in the uploaded
> bedroom panel: pale lavender cotton nightie, long soft black braid over one shoulder, thin gold bangles, small gold
> studs, a small red bindi; at 11:55 she has not slept yet but was just about to, so she looks a little SLEEPY: heavy,
> half-lowered eyelids, soft drowsy eyes, a little puffy, hair slightly loose from the pillow (braid a bit messy), the
> look of someone woken from almost-sleep; still awake and alert enough to talk, not yawning, not eyes closed; in the
> emotional beats her eyes still shine, with that drowsy weight (Sourabh, 2026-10-06); she was in bed without a dupatta and has just GRABBED one to answer the door: a plain pale mint-green cotton dupatta with a thin maroon border, no buttis, soft cotton, the exact colour and border of
> the saree in the uploaded doorway panel; the SAME dupatta in every panel. BETA exactly as in the uploaded hall panel: navy t-shirt, grey track pants with two white side stripes, black
> slides with white stripes on his feet, messy curly black hair, black over-ear headphones resting round his NECK (both
> cups on his neck, both ears bare and normal, never on his ears). The hall is dark and cool blue (tiles, framed flower
> prints, a long red patterned rug, a low dark-wood chest of drawers beside her bedroom door with a steel plate under a
> closed steel domed cover on top of it). Her bedroom is lit only by her bedside lamp, ON but LOW, a warm small pool;
> when her door is open the warm light spills out onto the hall tiles and onto him. The handmade card he carries: its
> BACK is red-and-gold with a red satin ribbon tied round it in a bow, exactly as in the uploaded card panel (tied only until a panel says it is loose); its FRONT
> is always either turned toward the person holding it or, when the panel says so, left BLANK plain off-white inside a
> red-gold border. Absolutely no text, letters, numbers or logos anywhere: every card face and page is BLANK, the phone
> has no logo. No phone screen faces the viewer. No tears, no wet streaks, no shine dots on the cheeks: sadness only in
> the eyes, brows, pressed lips and chin. In panels that show a person they take at most about HALF the panel height,
> the room visible above the head and on both sides, faces at least 15 percent in from both edges. Close inserts of hands
> and objects are the one exception.

### Grid M, `p2-gridM.png` (S7: Mummy alone, her room and her doorway)

Grid line: "All four panels: Mummy in the same lavender nightie and braid, with the same plain pale mint-green cotton dupatta with a thin maroon border she has just grabbed to answer the door; the same low warm lamp light."

1. `p2s7-dupatta` (HER): "Medium-wide inside her bedroom, from the foot of the bed, the angle of the uploaded bedroom
   panel: she sits on the EDGE of her bed, feet on the floor, pulling the plain pale mint-green cotton dupatta with a thin maroon border ON round her shoulders with
   both hands, one end still sliding off her arm: she has just grabbed it off the chair to answer the door. Eyes closed, lips pressed, chin a little up: one breath to gather herself. Her phone lies FACE DOWN on the
   floral pillow behind her. The bedside lamp on, low; her bedroom door in the back wall SHUT (no light under it, the
   hall is dark). She is about 40 percent of the panel height."
2. `p2s7-door` (HER, she will talk): "Medium shot from the dark hall, at the height of a grown son standing just off the
   left edge: her bedroom door is wide open inward and she stands in the doorway, from the knees up, about 48 percent of
   the panel height, one hand resting on the door edge, the plain pale mint-green cotton dupatta with a thin maroon border she grabbed
   for the door round her shoulders. Behind her, her bedroom
   in low warm lamp light (the bed corner with the floral sheet and maroon quilt, the lamp, the wardrobe). The dark cool
   hall wall on both sides; on the RIGHT of the door frame the low dark-wood chest of drawers with the steel plate under
   its closed domed cover, clearly visible. Warm light spills out across the hall tiles. Her face: a small warm closed-
   mouth smile, tired kind eyes looking slightly UP and to the left at him, brows soft. Mouth closed."
3. `p2s7-mum` (HER, she will talk): "Medium close from the hall, the same doorway, closer and from a slightly different angle, about 30 degrees to the
   right of panel 2: head to upper chest, about 42
   percent of the panel height, her hands NOT in the frame (below the bottom edge). The door frame on one side, her warm
   lamp-lit room behind her, dark hall wall on the other side, plenty of room above her head. The plain pale mint-green cotton dupatta with a thin maroon border round her shoulders.
   Her face: a tender small
   closed-mouth smile, eyes shining with catch-lights (no tears), brows a little up, looking slightly up and left at
   him. Mouth closed."
4. `p2s7-ots` (HER, him at the edge; she does not talk in it): "Medium close over HIS LEFT shoulder from the dark
   hall, the opposite side from panel 3: his shoulder, ear (normal, bare, a headphone cup on his neck) and curly hair
   dark and soft at the lower LEFT edge, taking at most a quarter of the panel width; she stands in her open doorway,
   head to upper chest, about 42 percent of the panel height, her hands NOT in the frame (below the bottom edge), the
   plain pale mint-green cotton dupatta with a thin maroon border she grabbed for the door round her shoulders. Her warm lamp-lit room behind her, plenty of
   room above her head. Her face: the same tender small closed-mouth smile as panel 3, eyes shining with catch-lights (no
   tears), looking at him. Mouth closed."

### Grid N, `p2-gridN.png` (S7: Beta in the hall, and the card in their hands)

Grid line: "All four panels: the same dark blue hall lit by the warm light from her open bedroom door."

1. `p2s7-him` (HIM, he will talk): "Medium shot, the reverse angle from her open doorway: he stands in the dark hall,
   head to knees, about 45 percent of the panel height, her warm door light on his face and chest, the dark hall behind
   him running back to his own room glowing blue at the far end, the hanging plant and framed prints on the walls. His
   right arm is behind his back; at his right hip the edge of the card shows, its red-and-gold back with the red ribbon,
   his thumb pressed on its edge. Eyes DOWN, brows a little up and together, lips pressed: ashamed, a little emotional,
   NOT crying. Mouth closed."
2. `p2s7-hand` (INSERT): "Close insert in the warm doorway light, hands only, no faces: his two hands (navy sleeve edge)
   hold the handmade card out between them, its red-and-gold BACK with the red ribbon and bow toward us; her right hand
   (thin gold bangles, lavender sleeve, the edge of the plain pale mint-green cotton dupatta with a thin maroon border) reaches in and takes the card's edge with her
   fingertips. The dark hall tiles below, the warm door frame edge at one side. Five fingers on every hand."
3. `p2s7-thumb` (INSERT, her view): "Close insert looking down over her hands: her two hands (thin gold bangles,
   lavender sleeves) hold the handmade card upright toward herself and us, the card nearly filling the middle of the
   panel: its FRONT is BLANK plain off-white inside a red-gold border, with a strip of flower gift paper round its lower
   part held by a red satin ribbon and bow, like the uploaded card front but with NO drawing and NO letters. Her thumbs
   rest only on the card's LEFT and RIGHT edges, covering nothing in the middle. Below, out of focus, her lavender
   nightie and the plain pale mint-green cotton dupatta with a thin maroon border in warm light."
4. `p2s7-inside` (INSERT, her view): "The same view as panel 3, the card now OPEN in her two hands: a cream inside page
   with a thin red-gold border, completely BLANK, filling the middle of the panel, nothing covering it. The red satin
   ribbon has slipped loose and hangs over her fingers; the gift paper strip loose at the edge. Same warm light."

### Grid O, `p2-gridO.png` (S7: the palm, and three spares)

Grid line: "All four panels: her open doorway at night, her warm lamp-lit room and the dark blue hall; Mummy in the
lavender nightie and braid with the same plain pale mint-green cotton dupatta with a thin maroon border she grabbed to answer the door; Beta with
headphones round his neck and slides on."

1. `p2s7-palm` (HER and HIM): "Medium-wide two-shot from the side, in her open doorway: she stands just inside the door
   frame in the warm lamp light, he stands in the dark hall facing her; both from the knees up, each at most about 45
   percent of the panel height, her warm room on one side and the dark blue hall on the other. The plain pale mint-green cotton dupatta with a thin maroon border she grabbed for the door round
   her shoulders. Her RIGHT palm rests
   gently on his LEFT cheek, thumb on his cheekbone; her left hand holds the card CLOSED flat against her chest, its
   red-and-gold back outward; the red ribbon is UNTIED and hangs loose from her fingers, the gift paper strip loose. Her face: a small real smile that reaches her eyes, eyes shining, no
   tears. His face: eyes lowered, brows a little up and together, lips pressed: a little emotional and ashamed, NOT
   crying. His hands at his sides. Headphones round his neck."
2. `p2s7-palm-b` (SPARE for `palm`, used only if `palm` fails the gate): "The same moment as panel 1 from the hall side
   a little behind him, slightly wider: her face toward us, his face in three-quarter; her right palm on his left
   cheek, the card closed against her chest with its red-and-gold back outward and the ribbon untied; both from the
   knees up, each at most about 45 percent of the panel height. Same faces as panel 1."
3. `p2s7-dupatta-b` (SPARE for `dupatta`, used only if shot 4 does not read as her pulling it ON): "Inside her
   bedroom, medium-wide: she has just stood up from the edge of her bed and swings the plain pale mint-green cotton dupatta with a thin maroon border
   up and round her shoulders with one hand, its end in the air; eyes closed, lips pressed, one breath. Her phone FACE
   DOWN on the floral pillow, the lamp on low, her door SHUT with no light under it. About 45 percent of the panel
   height."
4. `p2s7-hall` (SPARE for shot 2, used only if S1's freeze frame reads as a replay of S1): "The dark hall from the
   angle of the uploaded hall panel: he stands side-on at her shut door, loose fist raised to knock, his left hand
   holding the card behind his back (its red-and-gold back with the tied red ribbon visible behind him), the covered
   steel plate on the low chest of drawers beside her door, the warm line of light under her door on the tiles. Face:
   nervous, ashamed, lips pressed. About 46 percent of the panel height."

### Single edits (Version B method: square crop, edit, fit back with `edits/fitpaste.py`, feathered paste; outside the mask pixel-identical)

- `p2s7-ots-hb` (face only, base `p2s7-ots`): "the same picture, only her face changes: the polite smile is gone, lips
  pressed softly together, the inner ends of her brows lifted, eyes wide open and shining on him with catch-lights, no
  tears, no wet marks." Ellipse over the face (forehead to chin).
- `p2s7-ots-recog` (face only, base `p2s7-ots`): "the same picture, only her face changes: she looks DOWN at something
  she holds at her waist (below the frame); her eyes a little widened, brows lifted, lips slightly parted: she has
  just recognised it. No tears." Ellipse over the face.
- `p2s7-ots-read` (face only, base `p2s7-ots`): "the same picture, only her face changes: still looking down, her eyelids
  closed in a long slow blink, chin tightened, lips pressed together, brows lifted at the inner ends: holding it in. No
  tears, no wet lashes." Ellipse over the face. Every ots edit is made from the ORIGINAL `p2s7-ots`, never chained, so
  any two of them hard-swap with only the face moving.
- `p2s7-him-up` (face only, base `p2s7-him`): "the same picture, only his face changes: his eyes lift to look straight
  ahead at her, brows still a little up and together, lips closed, a small unsteady breath in (no laugh, no smile):
  ashamed, a little emotional, not crying." Ellipse over the face.
- `p2s7-thumb-on` (hand only, base `p2s7-thumb`): "the same picture, only her right thumb moves: it now rests on the
  blank card face at the marked point (the builder marks the drawn boy's face position on the upload), the rest of the
  hand the same." Paste the right hand region only. See the composite spec above for how it is layered.
- `p2s7-palm2` (her right hand and his face, base `p2s7-palm`): "the same picture, only two things change: her thumb has
  moved a little along his cheek toward his ear (one tender stroke), and his face shows a small shy smile, eyes still
  lowered, no tears." Polygon over her right hand and his face only; her face, the card, both bodies and the room
  pixel-identical.

**Gate before scenes** (reel SKILL steps 6 and 9): a separate checker agent judges framing on the five people panels
(`dupatta`, `door`, `mum`, `ots`, `palm`, `him`, and any grid O spare that is used: at most about half the frame, room both sides; the three inserts are exempt).
Full-size crops of every face and hand: five fingers on every hand, two headphone cups on his neck and both ears bare,
his slides ON, her braid and bangles and the SAME plain pale mint-green cotton dupatta with a thin maroon border in every panel of her (colour and border matched side by side; in `dupatta` it reads as being pulled ON), the phone face down on the pillow in
`dupatta`, the covered plate on the chest of drawers in `door`, the card's red-and-gold BACK toward the camera in
`him`, `hand` and `palm`, the ribbon TIED in `him`, `hand` and `thumb` and LOOSE in `inside` and `palm`, every card face and the inside page BLANK, no logos, no text, no tears or cheek dots, the door
SHUT with no line in `dupatta`, the warm spill on him in `him` and `palm`. Each edit diffed against its base: outside
the mask pixel-identical.

## Decisions for the producer

1. S7 runs 48.00 s, not the script's 38.2: the approved voice is 26.00 s and the card section after it is 16.76 s (the
   brief's 15 to 17). Trim order above; the card beats are never cut.
2. S5's card close-up is NOT reused for the card-front insert: it lies on his rug with the old card beside it, and S7's
   card is in her hands at her door. Instead its exact lettered card face is composited into her hands (shots 15, 17),
   so the viewer recognises the very card they saw made.
3. Opening: P1's last clock, now at 11:55 (part 1 ended on it at 11:05), then S1's freeze frame of his fist, now in
   colour, then the knocks heard from her side. No hall wide is drawn.
4. 15 used art items (9 grid panels, 6 edits) plus 3 grid O spares, 3 mouth grids. Four reused panels.
5. The only true silence of both parts is 34.00 to 35.50 (recognition). Music is out from 27.40 to 38.90; the piano returns, almost inaudible, on the inside insert.
