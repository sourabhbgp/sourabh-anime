# Part 2, S4 storyboard v5: the box, the photo, the memory (CARD REWORK)

Director: 2026-10-06 night (session seventeen). Replaces the photo/card half of `STORYBOARD.md` (v4 render `render/s4-v4.mp4`).
Script: `../../script-roman.txt` S4 "S4 v2, THE PHOTO (APPROVED 2026-10-06 night)" and the CARD REWORK block. Shared card
and print assets: `../CARD-ASSETS.md`. P1 = `projects/everyday-ai-mummy-birthday-hi/`, P2 = this project.

Mode: SAD / quiet (sine easing only, no stickers, no pops, no comic sound). Every shot is one whole-panel push or drift;
pose changes are drawn panels or masked edits joined by a hard swap or a dissolve; nothing cut out of a panel moves.
Characters at most about half the frame (HIM panels); INSERTS and the photo itself may be close. No tears drawn.

## What is kept from v4, what changes

Kept unchanged: shot 1 (`p2s4-untie`), shot 2 (`p2s4-ins-box` / `p2s4-ins-elephant` with her slips "Class 1", "Class 3"),
his face panels (`p2s4-face`, `-blink`, `-mouth`), `p2s4-idea` / `-idea-set`, `p2s4-phone`, the grade, the clock grid
through his shut door, the sound recipes.
Changed: the print is now `beta-class2-photo.png` (no lettering); the sleeve slip is gone (her words move to the back of
the print); the old card in the sleeve and in his hand is the OLD CARD composite (nothing written, never opened, so the
inside insert `p2s4-ins-card` and "MUMY I LUV YOU" are retired); NEW: a big print insert with a push into the grin, the
B/W flashback, the back of the print, his inner voice, the contrast cut. Cut: the glue-stick beat (the "no glue"
problem left the story with the S5 v2 lines; ChatGPT now answers "what do I make", not "how do I stick it").

## Young Mummy (the flashback), decided

The same woman about 15 years younger (late 30s): the same face shape, eyes, nose and smile as `mummy-beta-sheet.png`,
fuller cheeks, no grey, smooth skin. Long thick black hair in a LOW BUN at the nape with a few loose strands (the child's
drawing shows her with a bun: he drew what he saw), a small red bindi, a thin line of sindoor, a thin black-bead
mangalsutra, thin gold bangles, small gold studs. A PINK cotton saree with a thin darker-pink border, pallu over the left
shoulder: the same pink as the saree in his drawing (the B/W grade keeps 10 percent colour, so a hint of the pink survives
and rhymes with the drawing). Barefoot at home. A small silver compact digital camera on a black wrist strap (no logo):
she took the photo herself, which is why it is hers. The room: the plain cream wall from the photo with morning sunlight
falling through a window grille in soft diagonal bars, a red-oxide floor at the bottom edge, nothing else (the photo's
own background, so the click lands on the exact frame). Little Sourabh exactly as in the photo: messy curly black hair,
gap-tooth grin, white half-sleeve school shirt, navy tie, navy shorts. The 4th panel of grid R is her model sheet, saved
to `brand/characters/mummy-young-sheet.png` (for re-use and for edits).

Why it reads as memory: the S1 scold-flashback look exactly: `.shot.grey` = `grayscale(.9) brightness(.78) contrast(.88)`
plus the `.mem` vignette (`make_s1.py` lines 322 to 323), a grey dip in and out (S1 `MEM_DIP`), and the voice-free sound
with a small room on her laugh. Daylight inside B/W against the night-blue present also separates them.

## Duration: 23.30 s (v4 16.20), 16 shots

Trim order to about 21.5 s if Sourabh asks (never the flashback core, the print back or the contrast): shot 3 cut (the
print is then first seen in shot 4; shot 12 still shows the sleeve) (-1.2), shot 10 to 0.6 (-0.3), shot 14's hold to 1.0
after the line (-0.55), shot 1 to 1.4 (-0.4).

## Voice and audio (approved, fixed)

- His inner voice: `media/voice/s4i/approved/thought.wav` (6.27 s), laid at **LEAD 13.20**. Measured (silencedetect -40 dB,
  0.18 s): "Mummy ne..." file 0.25 to 0.81 (scene 13.45 to 14.01); "sab kuch sambhaal ke rakha hai" 1.45 to 2.94 (14.65 to
  16.14); the [sighs] is soft, inside 2.94 to 4.15 (one short peak 3.55 to 3.76, scene 16.75 to 16.96); "Meri har ek cheez"
  4.15 to 5.95 (17.35 to 19.15). Thought, no lip flap, level and EQ like S2's thought (`video-p2/s2/mix.sh`). The builder
  re-measures and moves cuts, never the audio.
- Her soft laugh in the flashback: REUSED from her approved S7 audio, no new recording: `media/voice/s7/approved/beats/05-peeche.wav`
  file 1.84 to 2.44 (the soft laugh after "Achha..."), low-passed 4.5 kHz, a small-room reverb (pre-delay 12 ms, decay
  0.5 s, wet 18 percent), -3 dB against her S7 level, laid at scene 10.15. It is part of S4's complete audio, so Sourabh
  hears it at the S4 audio gate before any video work (his rule: the audio is final before video).

## Shot table

Scale = whole-panel `.kb` push, sine.inOut. HIM = shows him (about half the frame). INSERT = hands/objects (may be close,
`/* framing-ok */`). FB = flashback (B/W grade + `.mem`). REUSE / EDIT / NEW as in the art list.

| # | Start | End | Panel | Size | Action / expression | Move | Overlay | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.80 | REUSE `p2s4-untie` (HIM) | MEDIUM-WIDE | unties the string (v4) | 1.00 to 1.04 (v4) | none | string 0.45, lid 1.40 (v4) |
| 2 | 1.80 | 4.20 | REUSE `p2s4-ins-box`, dissolve 2.95 to 3.35 to `p2s4-ins-elephant` | INSERT | boat, then elephant, her slips (v4) | 1.00 to 1.05 (v4) | "Class 1", "Class 3" (v4 spec) | boat 1.95, clay tick 3.10 (v4) |
| 3 | 4.20 | 5.40 | EDIT `p2s4-ins-photo-noslip` | INSERT | he lifts the print out of the box; below it, in its clear sleeve, the old card | 1.00 to 1.04, origin on the print | PRINT front on the print quad; OLD CARD (aged) under the sleeve + a faint plastic sheen | stiff print lifted 4.25. MUSIC: the piano rises from 4.20 |
| 4 | 5.40 | 7.60 | NEW `p2s4-print` (grid S) | INSERT, the print fills about 80 percent of the width in his two hands, the box soft below | he holds it still. The face is the point | ONE push 1.00 to **1.20** (insert), origin travelling from the print centre onto the child's grin (the composite is from the 1440 px source, so it stays sharp at 1.20). 7.10 to 7.60: the print layer only turns grey (filter to `grayscale(.9) brightness(.78) contrast(.88)`) and the `.mem` vignette fades in over the whole frame | PRINT front | none |
| 5 | 7.60 | 8.10 | the EXACT photo, full frame (FB) | the photo itself, `beta-class2-photo.png`, fitted so the grin sits where shot 4 ends | a MATCHED dissolve 7.45 to 7.75 from the grey print to the grey photo (the face in the same place and size: the builder aligns them): the hands and the print border fall away, only the photo is left | 1.00 to 1.02, origin on the grin | none | none |
| 6 | 8.10 | 9.40 | NEW `p2s4-fb-hold` (FB, both) | MEDIUM-WIDE, both about half the frame, the sunny cream wall | HARD CUT: the photo comes alive, wider. Little Sourabh holds his card up at his chest with both hands, drawing toward her, the photo's grin, eyes up on her; young Mummy at screen right, half-crouched to his height, the little camera at her eye | 1.00 to 1.04, origin on the boy | none (card faces her; its blank back edge toward us) | only the music |
| 7 | 9.40 | 10.00 | the EXACT photo again (FB) | as 5 | THE CLICK: 2 white frames at 9.40 (opacity 1 then 0.5), then the photo, grey: the moment it was taken (bookends shot 5) | 1.02 to 1.03 | none | NEW synth `shutter.wav` at 9.40: a small compact-camera click (two 6 ms mechanical clicks 40 ms apart, band-passed 2 to 6 kHz, plus a 25 ms soft motor whirr), peak about -36 dBFS |
| 8 | 10.00 | 10.80 | NEW `p2s4-fb-take` (FB, both) | as 6 | she has let the camera hang from her wrist; she holds his card in both hands, looking at it: lips parted, inner brows up, eyes shining, the start of a moved smile; the boy beside her grins up at her | 1.00 to 1.03, origin on her face | none | her soft laugh from 10.15 |
| 9 | 10.80 | 12.20 | NEW `p2s4-fb-hug` (FB, both), dissolve from 8 over 10.60 to 11.00 | as 6, a step closer | she HUGS THE CARD flat to her chest with her right hand, her left hand on his head in his curls; eyes almost closed and shining, a deeply moved closed-mouth smile, no tears; he leans into her side, still grinning up | 1.00 to 1.04, origin on her face | none | the laugh's tail; a faint cloth sound 10.85 (P1 `swish-soft.mp3`, lp 1.5 kHz, 0.02) |
| 10 | 12.20 | 13.10 | `p2s4-print` again | as 4 | back to now: a grey dip (S1 `MEM_DIP` recipe, 0.15 in, 0.20 out) at 12.20, then the print in colour in his hands | 1.10 to 1.04 (a slow pull back: he is holding a picture again) | PRINT front | none |
| 11 | 13.10 | 15.10 | NEW `p2s4-print-back` (grid S) | INSERT, the print turned over, a little tilted, his thumbs on its lower corners | the back, her handwriting. His inner voice begins | 1.00 to 1.05, origin on the words | PRINT back ("Mera Sourabh, Class 2." / "Pehla card."), fully written from the cut, at least 48 px cap height on the 1080 frame, inside x 60 to 940, y 230 to 1500 | paper flick 13.12 (P1 `paper-fold-crease.mp3` first 0.12 s, 0.05); VOICE from 13.45 |
| 12 | 15.10 | 16.40 | `p2s4-ins-photo-noslip` again | INSERT | "sab kuch sambhaal ke rakha hai" over what she kept: his eyes go from the boy holding the card in the print to the card itself, kept in its sleeve (he has turned the print face up again in the cut) | 1.04 to 1.08, origin travelling from the print's card (upper) down to the old card in the sleeve | as 3 | plastic sleeve touched 15.90 (S3 `sfx/poly-crinkle.wav`, about -46 dBFS) |
| 13 | 16.40 | 17.10 | the photo, full frame, COLOUR (no grey, no vignette) | the grin, tight | CONTRAST A: that boy's grin, in the present's colour | 1.12 to 1.15 (photo layer, origin on the mouth) | none | the sigh (voice) |
| 14 | 17.10 | 20.70 | REUSE `p2s4-face` (HIM), blink swap `p2s4-face-blink` 17.85 to 17.98, dissolve to `p2s4-face-mouth` 18.30 to 18.80 | MEDIUM | CONTRAST B: his face now in the dark, no smile, eyes shining on the photo and the card (now out of its sleeve, in his hand), then the back of his hand to his mouth. "Meri har ek cheez" lands on it. That boy remembered; this one forgot | ONE push 1.00 to 1.05 across the three (v4) | OLD CARD (aged) on the flat sheet he holds where its quad is over about 120 px (front toward us in `face`) | voice 17.35 to 19.15; cloth 18.40 (v4 recipe) |
| 15 | 20.70 | 22.30 | REUSE `p2s4-idea`, hard swap to `p2s4-idea-set` at 21.60 | MEDIUM-WIDE | he looks from the card to his own things on the rug (the wedding cards, the sketch pens): he will make it again | 1.00 to 1.04, origin drifting toward the pile (v4) | none | breath as cloth 21.55 (v4) |
| 16 | 22.30 | 23.30 | REUSE `p2s4-phone` | MEDIUM | phone to silent, brightness down (headphones still on his NECK: S5 starts with him putting them on) | 1.00 to 1.03 (v4) | screen glow dims 22.65 to 22.95 | switch click 22.55; HARD CUT to S5 |

Pacing: the quiet opening (1.8, 2.4, 1.2), the long push into the grin (2.2), the memory at 0.5 / 1.3 / 0.6 / 0.8 / 1.4
(4.6 s, inside Sourabh's 4 to 5; the exact photo bookends the living moment: photo, alive, click, photo), the return
(0.9), the back of the print and the kept card under the voice (2.0, 1.3), the two-beat contrast (0.7, 3.6), the
decision (1.6, 1.0).

## Continuity

His look as v4 (navy t-shirt, grey track pants, slides off beside him, headphones round his NECK in every panel, messy
curly hair), his room at night as v4, the door shut with the cool line. The print: front = PRINT front composite in 3, 4,
10, 12 and on the small print in 14 and 15 where over about 120 px; back only in 11. Between 11 (back toward us) and 12
he turns it face up again inside the cut (a small print, an insert, the same hands): accepted. The old card leaves its
sleeve ONCE: in the sleeve in 3 and 12; out of it, the flat sheet in his hand, in 14 and 15 (he slid it out across the
12 to 13 cut, while we are on the photo's grin); never opened, nothing written anywhere. The flashback: the boy's card
faces Mummy or her chest in every FB panel, so no card face needs compositing; the exact-photo frames (5, 7) are the only
FB card faces, and they are the real photo.

## Overlays and text (Latin only, no em-dashes)

- Her slips "Class 1", "Class 3": v4 spec unchanged. The sleeve slip is GONE (edit removes it).
- PRINT front, PRINT back, OLD CARD: `../CARD-ASSETS.md`, quads in ART-MAP "Card rework".
- Shots 5 and 7 (and 13 in colour): the photo fitted to cover 1080 x 1920 (scale to height, crop the sides symmetric); grey + `.mem`.
- No stickers.

## SOUND LIST

All v4 recipes (`sfx/make_sfx.py`, P1 files) for shots 1, 2, 14, 15, 16. New or moved:

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| on S3's tick grid | hall clock through his door | v4 | v4 | continue unbroken; DROP the ticks 7.60 to 12.20 (the memory is daytime, not this house tonight), back on the first grid tick after 12.20 |
| 4.25 | print lifted | v4 recipe | 0.05 | |
| 9.40 | shutter | NEW synth `shutter.wav` (above) | about -36 dBFS peak | the only sharp sound in the memory |
| 10.15 | her soft laugh | reused voice (above) | -3 dB vs her S7 level | small room reverb |
| 10.85 | cloth, the hug | P1 `swish-soft.mp3`, lp 1.5 kHz | 0.02 | |
| 13.12 | the print flicked over | P1 `paper-fold-crease.mp3` 0.12 s | 0.05 | |
| 15.90 | sleeve touched | S3 `sfx/poly-crinkle.wav` | about -46 dBFS | |
| 22.55 | side switch | v4 `switch-click.wav` | v4 | |

Removed: the glue sounds (cap, twist, snap), the card-open sound.

**Music** (`s4/music.py`, the same bed continued from S3; rewrite EASE in v5 time):

| Time | Piano | Strings | Why |
|---|---|---|---|
| 0.00 to 4.20 | -3 dB | -3 dB | as v4 |
| 4.20 to 6.20 | to +1 | to -1 | the photo: the piano rises (v4) |
| 6.20 to 12.20 | +1 | -1 | the memory rides the same bed (no new cue: "the music" in the script) |
| 12.20 to 13.20 | to -2 | to -4 | back to now; make room for the inner voice |
| 13.20 to 19.40 | -2 | -4 | under the voice (a thought must sit on top; check against S2's balance) |
| 19.40 to 20.70 | to +1 | to -1 | the hold on his face and the card |
| 20.70 to 22.30 | to -3 | to -3 | the decision: the bed steps back (v4) |
| 22.30 to 23.30 | -3 | -3 | S5 starts at this level (as `s5/music.py` expects) |

## ART LIST

### Reused unchanged
`p2s4-untie`, `p2s4-ins-box`, `p2s4-ins-elephant`, `p2s4-face`, `p2s4-face-blink`, `p2s4-face-mouth`, `p2s4-idea`,
`p2s4-idea-set`, `p2s4-phone`. Full-size check before the build: the sheet in his hand in `face`, `face-mouth` and `idea`
must read as ONE flat sheet (it does in `face`: a flat card, drawing toward us); if `face-mouth` or `idea` shows a folded
open card, a hands-region edit "the same picture, only the white card in his hand changes: one single flat sheet, its
plain back toward us" (one try each; not counted, only if needed).
Retired: `p2s4-ins-card` (the inside), `p2s4-ins-glue`, `p2s4-ins-glue-crack`, `p2s4-chest`. Delete after v5 is approved.

### Grid R, `p2-gridR.png` (the memory: 4 panels, daytime). Art chat (fresh), Sourabh's Chrome.
Uploads: `brand/characters/mummy-beta-sheet.png` (her face), `brand/characters/beta-class2-photo.png` (the boy, the wall,
the light: "the same moment"), `brand/characters/mummy-saree-sheet.png` (saree drape only).

Style wrapper (the earlier storyboards' wrapper, adapted to day):

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character sheet and the uploaded photo of the little boy (modern 2D Indian animated short, bold clean outlines,
> soft cel shading). It is a sunny MORNING about fifteen years ago, in the same spot as the uploaded photo: a plain cream
> wall with soft diagonal bars of sunlight from a window grille, a red-oxide floor at the bottom. LITTLE SOURABH exactly
> as in the uploaded photo: about 7, messy curly black hair, a big gap-tooth grin, white half-sleeve school shirt, navy
> tie, navy shorts, black school shoes. YOUNG MUMMY: the SAME woman as the Mummy on the uploaded character sheet (same
> face shape, eyes, nose and smile) but about fifteen years younger, late thirties: fuller cheeks, no grey hair, long
> thick black hair in a low bun at the nape with a few loose strands, a small red bindi, a thin line of sindoor in her
> parting, a thin black-bead mangalsutra, thin gold bangles, small gold studs, a PINK cotton saree with a thin darker-pink
> border, the pallu over her left shoulder, barefoot. A small plain silver compact digital camera with a black wrist strap
> (no logo, no text). The boy's handmade card is a single flat sheet of white paper, held so that its drawing faces HER and
> only its plain white back or edge is toward us. Absolutely no text, letters, numbers or logos anywhere. No tears, no wet
> streaks, no shine dots on the cheeks: emotion only in the eyes, brows, mouth. In panels that show people they take at
> most about HALF the panel height, the wall visible above their heads and on both sides, faces at least 15 percent in from
> both edges.

1. `p2s4-fb-hold`: "Side-on view, both from the knees up, each about half the panel height. Little Sourabh at the LEFT
   holds his card up at his chest with both hands, exactly the pose of the uploaded photo, grinning his gap-tooth grin up
   at his Mummy. Young Mummy at the RIGHT, half-crouched to his height, holds the little silver camera up to her eye with
   both hands, aiming at him, her mouth in a soft smile. Sunlight bars on the wall behind them."
2. `p2s4-fb-take`: "The same view and size. Young Mummy has lowered the camera, which hangs from the strap on her right
   wrist; she now holds his card in both hands in front of her, looking down at the drawing (its back toward us): lips
   softly parted, the inner ends of her brows lifted, eyes shining, the beginning of a moved smile. Little Sourabh stands
   beside her at the LEFT, grinning up at her, hands clasped behind his back, rocking on his heels."
3. `p2s4-fb-hug`: "The same view, one step closer, both from the waist up, each about half the panel height, the wall
   above and around them. Young Mummy hugs the card flat against her chest with her right hand (its plain back outward),
   eyes almost closed and shining, a deeply moved, warm closed-mouth smile, no tears; her left hand rests on Little
   Sourabh's head in his curls. He leans into her side, grinning up at her. The camera hangs from her wrist."
4. `mummy-young-sheet` (model sheet): "A character model panel of YOUNG MUMMY alone: standing full body, front view,
   relaxed, a gentle smile, the pink saree drape clearly shown, plain light cream background, no props."

Crop: `scripts/crop_grid.py p2-gridR.png ... p2s4-fb-hold p2s4-fb-take p2s4-fb-hug mummy-young-sheet`; upscale as usual;
copy the sheet to `brand/characters/mummy-young-sheet.png` and add a line to `brand/characters/README.md`.
Gate: young Mummy reads as the same woman as present-day Mummy (side by side with `p2s7-door-hd.png`), clearly younger;
the boy matches the photo (hair, gap tooth, uniform); no card face toward us; five fingers; framing about half.

### Grid S, `p2-gridS.png` (his room at night, inserts: 2 panels for S4, 2 for S5). Same chat batch, after grid R.
Uploads: `edits/ref-hall-up-900.png` (his look), a 941 px copy of `p2s4-ins-photo-hd.png` (his hands, the box, the rug,
the lamp light), a 941 px copy of `p2s5-cut-hd.png` (the wedding card's red-gold print and cream inside).

Style wrapper (verbatim for the night grids, the S4/S5 room):

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded panels (modern 2D Indian animated short, bold clean outlines, soft cel shading). It is NIGHT, about 11:15 pm,
> in BETA's room exactly as in the uploaded panels: he sits on the patterned red-and-navy rug in the warm small pool of a
> low desk lamp, the rest of the room cool dark blue. BETA's hands and arms only unless a panel says otherwise: his navy
> t-shirt sleeves, grey track pants with two white side stripes at the bottom edge. Every card face, photo face and paper
> in these panels is BLANK (plain cream or plain light grey), it will be filled later. Absolutely no text, letters,
> numbers or logos anywhere. Close inserts of hands and objects; five fingers on every hand.

1. `p2s4-print`: "Close insert: his two hands hold a small printed photo up in front of him, filling about 80 percent of
   the panel width, a 2:3 vertical print with a thin white border, its picture area PLAIN LIGHT GREY and blank; his
   thumbs only on the white border at the left and right edges, covering nothing inside. Below, soft and out of focus, the
   open maroon box on the rug in the lamp light."
2. `p2s4-print-back`: "The same moment a second later, a slightly different angle, a little tilted: he has turned the
   print over; its BACK faces us, plain off-white photo paper, blank, filling about 75 percent of the panel width, his
   thumbs on its two lower corners. The maroon box soft below."
3. `p2s5-copy`: "Close insert from his eyes, looking down at the rug: at the LEFT, a flat landscape white card (a plain
   blank sheet, about 1.15 times as wide as tall) propped against the side of the maroon box; at the RIGHT, side by side
   with it and the same size and shape, a flat landscape cream card cut from a wedding card, lying on the closed box lid,
   plain and blank; his right hand holds an uncapped yellow sketch pen, its tip touching the UPPER LEFT corner area of the
   cream card; his left hand flat at the cream card's lower edge holding it still; other capped sketch pens (red, blue,
   green, pink, black) beside it. Both cards fully visible apart from his pen hand at the upper left of the cream card."
4. `p2s5-side`: "The same spot, no hands: the two cards stand side by side, both propped against the maroon box in the
   lamp light, the same size and landscape shape, both faces BLANK: the white one at the LEFT, the cream one at the RIGHT;
   the sketch pens capped in a row in front of them, the cut-up red-and-gold wedding card and a pair of red scissors to
   the side. Calm, finished."

### Single edit (Version B: square crop, edit, `edits/fitpaste.py` back, feathered paste; diff against the base)

1. `p2s4-ins-photo-noslip` (base `p2s4-ins-photo`, the sleeve area only): "The same picture, only the small white paper
   slip taped on the clear plastic sleeve is removed: the sleeve and the card under it continue where it was, the same
   plastic shine; everything else exactly the same." Mask: the slip plus 20 px. The card under the sleeve is then covered
   by the OLD CARD composite anyway.

S4 new ChatGPT images: grid R (1) + edit (1) = 2; grid S is counted in S5 (shared).

**Gate before the build:** framing check on `fb-hold`, `fb-take`, `fb-hug` (people about half, wall around); every
print face and card face blank in the art; headphones on his neck in every HIM panel; diffs of the edit.

## Builder notes

- `make_s4.py`: new SHOTS; a `FB` set gets `.shot.grey` plus a `.mem` layer (copy S1's CSS lines 322 to 323); the grey
  dip at 12.20 as S1 `MEM_DIP`; shot 4's print-layer grey tween (the print composite is its own layer above the panel,
  so only the photo greys, the hands stay in colour until the dissolve); the white click frames at 9.40; shots 5 and 7 are one photo layer (the builder aligns its face to the print's face at the end of shot 4's push for the matched dissolve).
- `voice.wav` now exists for S4 (the thought at LEAD 13.20 plus the reused laugh at 10.15); `mix.sh` mixes it like S2.
- `scripts/check_framing.py`: shot 4 (1.20) and shot 13 (1.15) carry `/* framing-ok */` (inserts / the photo itself).
- `--dur` prints 23.30. Render as `render/s4-v5.mp4`.

## Decisions for the producer

1. The glue beat is cut (its problem left the script with S5 v2); S4 ends on the phone, headphones on his neck, so S5 can
   open on him putting them on.
2. She took the photo herself (the little camera): the click is her, and it explains why it is her photo.
3. Her flashback laugh reuses her approved S7 laugh (no new recording); he hears it at the S4 audio gate.
4. The old card is never opened; the slip is gone; her words live on the back of the print.
5. 23.30 s (v4 16.20). The trim order above reaches about 21.5 s.
6. Her flashback laugh is a reused TEASING laugh (after "Achha..."): the S4 audio gate tests whether it reads as moved; if not, the fallback is one new soft-laugh line in her voice (ElevenLabs, his approval).
