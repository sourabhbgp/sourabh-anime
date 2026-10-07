# Part 2, S7 storyboard v4: her door, the flat card, the photo come alive, the grin (CARD REWORK)

Director: 2026-10-06 night (session seventeen). Builds on `STORYBOARD-v3.md` (render `render/s7-v4.mp4`, 52.67 s): every
rule, position and timing of v3 holds unless this file changes it. Inputs: the CARD REWORK block and S7 in
`../../script-roman.txt`, `review-3.md` (7.5), `CONTINUITY-CHECK.md`, `../CARD-ASSETS.md`. Sourabh, 2026-10-06 night:
YES to the grin beat at the end (planned here as a real beat); S10 unchanged.

Mode, faces, no tears, no hug, sine easing, max push 1.10 on people: as v3.

## What changes from v3, in one list

1. **The card** is the new flat LANDSCAPE card (1.15 : 1): front = the NEW CARD composite (the photo's drawing, his
   copy), back = the red-and-gold wedding-card print (he cut through the whole card). No ribbon, no bow, no gift paper,
   no fold, never opened, no inside, no writing. Retired: the untie (`ots2-untie`), the open card (`pov-open`), the inside
   lettering, the old portrait card front (`pov-front`).
2. **The handover is the photo.** After he steps up he lifts the card to his chest in both hands, drawing toward her,
   the pose of little Sourabh in her lock-screen photo: a NEW her-POV shot (`pov-him`) carries "Happy birthday..." with
   a small lip flap, and "Mummy." lands on her face. Her photo has come alive in front of her (never explained).
3. **The take stays behind his shoulder** (review-3 #3): `two-give` is replaced by `ots2-take`, an edit of `ots2-offer`,
   so offer, take and thank-you share one camera.
4. **Review-3 fixes:** #1 a new waist-up palm (`palm-v4`), him 3/4 to camera, her palm on his FAR cheek, his eyes and
   mouth visible; #2 `door` gets the shawl drape and `mum-hand` gets the door leaf and the same hand; #4 a softer
   recognition face (moved, not alarmed); #5 audio: the reply -2 dB, a faint held note before the silence so the silence
   is a stop, an audible card sound, a 0.6 s piano entry; #9 `hide` hides (corner only, no rug).
5. **THE GRIN (new last beat, approved):** after the palm he looks up at her, holds the card up at his chest exactly like
   the photo (he took it gently from her hands) and gives her a shy grown-up version of that grin. 2.2 s, then cut to S8.

## Duration: 51.45 s, 27 shots (v3 plan 52.65; v4 render 52.67)

Shots 1 to 14 and their audio are v3, unchanged. Removed: the untie and the open card (-4.00 s). Added: the POV handover,
the hand-back and the grin. Trim order (never the POV handover, the card POV, the palm or the grin): shot 5 wait to 2.4 (-0.6), the
clock shot to 1.0 (-0.2), shot 18 to 0.9 (-0.2), shot 24 to 1.9 (-0.3). Floor about 49.5 s.

## Voice (unchanged from v3)

One assembled file at LEAD 9.59: `approved/s7-audio.mp3` 0 to 21.63 + `beats/06-hb-cut.wav` (-4 dB baked) +
`beats/07-reply.wav`; scene 9.59 to 37.38. v3's measured table holds. The ones that matter here:
his breath 31.50 to 31.84; "Happy" 32.58 to 32.96; "birthday..." 33.02 to 33.41; "Mummy." 33.41 to 33.71; her laugh 34.69
to 34.95; "Thank you," 35.17 to 35.91; "thank you" 36.17 to 36.85; "beta!" 36.93 to 37.17. **Reply -2 dB** on scene 34.61 to
37.38 in `mix.sh` (gain only; review-3 #5). No new recording.

## Shot table (v4 scene time)

Shots 1 to 14: exactly v3 (0.00 to 30.30), with two art swaps: shots 6, 12, 14 use `door-v4` (and the concern, tease and
notice heads re-laid on it); shots 7, 9, 11 use `mum-hand-v4`; shot 13 uses `hide-v4`.

| # | Start | End | Panel | Size | Positions (him / her / card) | Expression / action | Move | Sound |
|---|---|---|---|---|---|---|---|---|
| 15 | 30.30 | 31.10 | `p2s7-him`, hard swap to `p2s7-him-up` at 30.70 | as v3 | mid-hall / - / behind his back (red-gold corner at his screen-left hip) | caught; he looks straight at her; `him-up` held 0.40 s (review-3 #3) | 1.07 to 1.09 (v3) | MUSIC OUT 30.60 to 31.60 (v3) |
| 16 | 31.10 | 31.75 | EDIT `p2s7-two-step-v4` | MEDIUM two-shot, side-on (v3) | HIM left, mid-step, weight on the front foot, back heel lifting, arriving at arm's length; the card brought round and lifted to his chest in both hands, drawing toward her (we see its red-gold back edge-on) / HER right on the threshold, door hand on, eyes on the card | the step and the lift in one picture | 1.00 to 1.04, origin travelling from him toward between them (v3) | slide scuff 31.12 (v3, 0.03); his breath (voice) 31.50 |
| 17 | 31.75 | 33.40 | NEW `p2s7-pov-him` (TALK) + NEW CARD on his card | MEDIUM, HER POV from the doorway: him head to waist, about half the frame height, the dark hall and his blue room far behind him (the `him` reverse cheat, closer), warm door light on him | him at arm's length facing her, holding the card up at his chest with both hands exactly like the photo, the drawing toward her (and us) / her (camera) / in his hands, front to us | THE PHOTO COME ALIVE, grown up: head up, looking straight at her for the first time, eyes shining, brows a little up and together, ashamed and a little emotional, lips pressed between words; near-whisper "Happy birthday..." | ONE push 1.00 to 1.04, origin between his face and the card (both stay in frame) | flap 32.58 to 32.96, 33.02 to 33.40 (cap state 2, near whisper) |
| 18 | 33.40 | 34.50 | EDIT `p2s7-ots2-offer-v4` with the v3 `ots2-offer-hb` face re-laid | MEDIUM CLOSE over his shoulder (v3) | his shoulder at the LEFT edge; his hands and the card are up at his own chest, hidden by his shoulder (one red-gold corner may show at the lower left) / her hands at her sides | "Mummy." lands on HER face: the soft smile goes, lips press, inner brows lift, eyes shine on him (v3's hurt face) | ONE push 1.00 to 1.04, her eyes | "Mummy." 33.41 to 33.71; the faint clock |
| 19 | 34.50 | 35.15 | EDIT `p2s7-ots2-take` | as 18, same camera | his two hands bring the card forward from his chest; her two hands have come up and taken its far edges at her chest height: four hands on the landscape card, red-gold back toward us | the take; her warm closed-mouth smile rising through shining eyes (her laugh plays here, mouth closed) | 1.04 to 1.05 (continues 18's push) | stiff card between fingers 34.55 (sound list); bangle 34.70 (v3); her laugh (voice) 34.69 to 34.95 |
| 20 | 35.15 | 38.15 | EDIT `p2s7-ots2-v4` (TALK), hard swap to `ots2-down` (face re-laid on `ots2-v4`) at 37.45 | as 18 | her two hands hold the card at lower-chest height, front toward her, red-gold back to us | "Thank you, thank you beta!" BRIGHT (v3), then eyes down to the card, the smile softening | ONE push 1.00 to 1.04 (v3) | flap as v3 (the `ots2` mouth set; the face box is untouched by the edit) |
| 21 | 38.15 | 39.35 | NEW `p2s7-pov-card` + NEW CARD | INSERT, her standing view: the landscape card upright in her two hands at chest height, thumbs on the side edges only; beyond it, soft, his navy t-shirt and hands at his sides at arm's length; the dupatta border at the bottom edge | front toward her (us) | THE VIEWER FIRST: the same drawing as her lock-screen photo, in his hand | 1.00 to 1.04, the drawing | THE HELD NOTE: the strings at about -40 dBFS RMS under this shot only (sound list) |
| 22 | 39.35 | 41.55 | EDIT `p2s7-ots2-recog-soft` | as 18 | as 20 | RECOGNITION, moved not alarmed (review-3 #4): eyes on the card only a little widened and starting to shine, inner brows up, lips just parted (no teeth), jaw a little slack, no smile | ONE push 1.00 to 1.03, her eyes | the held note and the clock CUT DEAD together on the 39.35 cut (10 ms); THE ONE SILENCE 39.35 to 40.85; clock back at -6 dB from 40.85 (v3) |
| 23 | 41.55 | 43.05 | EDIT `p2s7-pov-thumb` + NEW CARD (thumb layer on top) | as 21 | her thumb already resting on the drawn boy's face (it moved while we were on her face) | the lock-screen move, never explained | 1.03 to 1.06, origin onto the drawn boy | PIANO back from 41.55, 0.6 s sine fade-in (review-3 #8) |
| 24 | 43.05 | 45.25 | EDIT `p2s7-ots2-press-v4`, hard swap to `ots2-press-up` (eyes re-laid) at 44.25 | as 18 | the card pressed flat to her chest with both hands, red-gold back out | lids low, lips pressed, no smile, inner brows up, chin tight; then her eyes lift to him, shining (v3) | ONE push 1.00 to 1.04 (v3) | the card meets her chest 43.07 (sound list); swallow 43.65 (v3) |
| 25 | 45.25 | 48.65 | NEW `p2s7-palm-v4`, face/hand dissolve to EDIT `p2s7-palm-v4b` 46.95 to 47.35 | side two-shot, the same axis as 16, CLOSER: both from the waist up, each about half the frame height (review-3 #1) | him LEFT at arm's length, turned 3/4 toward the camera, head a little bowed / her RIGHT on the threshold: her RIGHT palm on his FAR cheek (her arm passes behind his jaw line, his eyes, nose and mouth all visible), her LEFT hand holds the card flat to her chest, red-gold back out | THE PALM: her quiet true smile reaches her eyes, shining, no tears; him eyes low, ashamed. Pose 2: her thumb one stroke toward his ear; his small shy smile, readable | ONE push 1.00 to 1.05, origin between their faces | bangle 45.40 (v3); THE MUSIC'S RISE from 44.95 (0.3 s early, review-3 #8) to 46.95 |
| 26 | 48.65 | 49.25 | EDIT `p2s7-palm-v4c` (hard swap from `palm-v4b`, same panel) | as 25 | as 25, but her right hand has left his cheek: BOTH her hands hold the card out to him between them at chest height, front toward him; his two hands come up and take its side edges; he lifts his eyes to her | the hand-back, shown in the two-shot (not hidden in a cut): she gives him the card so he can hold it like then | continues 25's push 1.05 to 1.06 | stiff card between fingers 48.70 (as 34.55, softer: 0.6x) |
| 27 | 49.25 | 51.45 | NEW `p2s7-pov-grin` + NEW CARD on his card | the framing of 17 exactly (HER POV, him head to waist, about half the frame) | him at arm's length facing her, the card up at his chest in both hands, drawing toward her, exactly the photo's pose; at the bottom edge her two hands (bangles, lavender sleeves) just letting go of its lower corners (continuing 26) | THE GRIN: head up, looking straight at her, a shy grown-up version of the photo's grin (a wide boyish smile showing teeth, cheeks lifted, eyes shining and a little embarrassed, head a little tilted as in the photo). The photo, grown up, and this time he is smiling | ONE push 1.00 to 1.04, origin on his face (the card stays in frame) | none new: the music holds its risen level; hard cut to S8 at 51.45 |

Pacing: the handover is now step (0.65) -> the photo pose (1.65) -> her face (1.1) -> the take (0.65) -> the thank-you (3.0):
one angle change fewer than v4 and a held key image. The card section: 1.2, 2.2, 1.5, 2.2; the palm 3.4; the hand-back 0.6; the grin 2.2.
Her face line: moved (18) -> hides it, bright (19, 20) -> the card breaks the mask (22) -> holds back tears (24) -> the
quiet true smile (25). His: ashamed (15 to 25) -> the grin (26), the one release.

## Geography across the changed cuts

Positions as v3 "The space": he is LEFT and she is RIGHT in every two-shot and over-the-shoulder; her POV looks out into
the hall (the `him` reverse axis). Dupatta: the SHAWL drape (round both shoulders, both ends down her front) in EVERY
panel now, `door-v4` included. Braid over her LEFT shoulder (screen right).

| Cut | From -> To | Him | Her | Card | Why it reads continuous |
|---|---|---|---|---|---|
| 8.90, 11.88, 24.60 (and every door/mum cut) | `door-v4` <-> `mum-hand-v4` | off left | the SAME hand on the door leaf edge, the leaf in both, the shawl drape in both | - | review-3 #2 fixed by the two edits |
| 30.70 | him -> him-up | mid-hall | - | behind his back | face-only swap (v3) |
| 31.10 | him-up -> two-step-v4 | mid-step at arm's length, card rising to his chest | threshold, door hand on | in his two hands, back toward us edge-on | cut on action: he looked up, he moves (the walk in the cut, v3) |
| 31.75 | two-step -> pov-him | arm's length, facing her, card at his chest | (camera) | front toward her/us, the drawing | eyeline: she was looking at the card; we see what she sees. Same card height as the end of 16 |
| 33.40 | pov-him -> ots2-offer-v4 | shoulder at left, card at his chest hidden by his shoulder | facing him, hands at her sides | at his chest | reverse on the same line, same distance; "Mummy." starts on the cut |
| 34.50 | offer -> take | same | her hands come up to it | brought forward, four hands, her chest height | same camera, the take is the action (one swap, the card moves a short way) |
| 35.15 | take -> ots2-v4 | hands down out of frame | both hands, card at lower chest, bright smile | hers, front toward her | same camera; she drew it to her (v3 logic) |
| 38.15 | ots2-down -> pov-card | torso beyond the card | (her view) | front to us, thumbs on the edges | eyeline match (v3) |
| 39.35 | pov-card -> recog-soft | shoulder at left | eyes down | as 20 | back to her face (v3) |
| 41.55 | recog -> pov-thumb | torso beyond | (her view) | thumb on the drawn boy | the thumb moved off screen (v3) |
| 43.05 | pov-thumb -> press-v4 | shoulder at left | lids low | flat on her chest, back out | she held it to her heart (v3; no ribbon now) |
| 45.25 | press-up -> palm-v4 | arm's length, LEFT, 3/4 to us | threshold, RIGHT; one hand left the card for his face | on her chest under her left hand | same side axis, CLOSER than 16 (waist up); never wider |
| 48.65 | palm-v4b -> palm-v4c (hard swap) | same spot, hands up to the card, eyes lift to her | her right hand leaves his cheek; both hands hold the card out to him | from her chest to between them, four hands on it | a hands-only swap in the same two-shot: the transfer happens on screen |
| 49.25 | palm-v4c -> pov-grin | arm's length, the same spot as in 17, card now up at his chest | (camera); her hands at the bottom edge letting go | in his hands, front to her/us | reverse onto her POV on the action of the take (he lifts it); the 17 framing repeated exactly: the rhyme is the point; her fingertips leaving the card carry the action across the cut |

Closer, never wider, after he is caught: two-step -> POV (medium) -> over-the-shoulder and POV inserts -> the waist-up
palm -> the POV again at the 17 size (the same size, not wider). `two-give`, the far `ots`, the wide `palm` stay retired.

## Overlays (Latin only, no em-dashes)

- Clock (shot 1): v3.
- NEW CARD on `pov-him`, `pov-card`, `pov-thumb`, `pov-grin`: `../CARD-ASSETS.md`. Multiplied by the warm door light; his
  or her fingers masked from the art and laid on top. On `pov-thumb` the builder marks the drawn boy's face point on the
  composite first and the edit draws the thumb there (v3 method).
- No stickers, no other text (the inside lettering is gone).

## Mouth list

| Panel | Lines | Face in all four shapes | Status |
|---|---|---|---|
| `door-v4` (+ concern, tease, notice heads re-laid) | 01, 05 | as v3 | REUSE the v3 sets; the builder checks each mouth box is pixel-identical after the drape edit (the edit mask stays below the chin) |
| `mum-hand-v4` | 04 | as v3 | REUSE (`mum` set) |
| `him` | 03 | as v3 | REUSE |
| `ots2-v4` | 07 | as v3 | REUSE (the hands edit never touches the face box) |
| **`pov-him` (NEW)** | 06 "Happy birthday..." 32.58 to 32.96, 33.02 to 33.40 | ashamed, eyes shining, brows up and together; mouths: closed, slightly open, open (cap state 2: near whisper) | NEW mouth grid |

No flap on `pov-grin` (silent), `two-step-v4`, `ots2-offer-v4`, `ots2-take`, `pov-card`, `pov-thumb`, `palm-v4*`.

## SOUND LIST (changes from v3; everything else as v3)

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 4.35 to 39.35, every 1.00 s | the hall clock | v3 | v3 | review-3 #6: +3 dB on the ticks from 36.35 to 39.35 so their stop is felt |
| 34.55 | the stiff card between their fingers | P1 `paper-fold-crease.mp3` first 0.12 s, hp 600 Hz (card stock, not a rustle) | peak about 6 dB over the local room level, about -40 dBFS | replaces the v3 rustle at 34.15; audible (review-3 #7 lesson) |
| 38.15 to 39.35 | THE HELD NOTE | the music bed's strings layer only, at about -40 dBFS RMS (a level move in `music.py`, no new cue) | -40 dBFS | cut dead (10 ms) with the clock at 39.35: the silence becomes a stop (review-3 #6) |
| 43.07 | the card meets her chest | P1 `swish-soft.mp3` 0.12 s lp 1500 + P1 `paper-fold-crease.mp3` 0.06 s at 0.03 | about -42 dBFS | cloth and a hint of card |
| 45.40 | her bangle at the palm | `sfx/bangle.wav` | 3.0 (v3) | |

Removed: ribbon slide (43.25), card open (44.20), the v3 rustle at 34.15, the 47.07/47.65 cues (moved to 43.07/43.65).

**Music** (`music.py`, the same bed continued from S5 v2 at piano +1, strings -1; `S5_RENDER = s5-v2.mp4`):

| Time | Piano | Strings | Why |
|---|---|---|---|
| 0.00 to 30.60 | v3 | v3 | unchanged |
| 30.60 to 31.60 | down to off | down to off | v3 |
| 31.60 to 38.15 | off | off | the step, the photo pose, "Mummy.", the take, the bright reply: no music under her brave smile (v3) |
| 38.15 to 39.35 | off | at about -40 dBFS RMS (in by 38.35, sine) | the held note under the card front |
| 39.35 | off | CUT (10 ms) | the stop |
| 39.35 to 41.55 | off | off | the silence, then the clock alone |
| 41.55 to 42.15 | 0.6 s sine fade in to IN_P | off | her piano, almost inaudible, on the thumb |
| 42.15 to 44.95 | IN_P to READ_P | off | she holds it to her heart |
| 44.95 to 46.95 | READ_P to PALM_P | off to PALM_S | THE ONE RISE (0.3 s earlier than the cut) |
| 46.95 to 51.45 | holds | holds | the hand-back and the grin ride the risen bed; S8 continues from here |

## ART LIST

### Reused unchanged
P1 `s8a-clock`; `knock-back`/`knock-hit`; `p2s1-pillow`; `dupatta`; `stepback`/`dooropen-braid` (check at full size that
no ribbon shows at his hip; if it does, a hand-only edit, not counted); `him`, `him-up`; the v3 mouth sets; the v3 face
edits `ots2-offer-hb`, `ots2-down`, `ots2-press-up`, `door-concern`, `door-tease`, `door-notice` (their face or eye masks
re-laid in code onto the new bases: no new images).
Retired: `two-give`, `ots2-untie`, `pov-front`, `pov-open`, `ots2-recog` (alarm), `palm-close`, `palm-close2`, and the v3
retired list. Delete after v4 is approved.

### Grid U, `p2-gridU.png` (S7 v4: her POV of him, the card, the palm, the grin). Art chat (fresh), Sourabh's Chrome.
Uploads: `brand/characters/mummy-beta-sheet.png`; `edits/ref-hall-up-900.png`; 941 px copies of `p2s7-ots2-hd.png` (HER
exact sleepy look and the SHAWL drape), `p2s7-him-hd.png` (the hall seen from her doorway: the POV background),
`p2s7-two-step-hd.png` (the camera side for the two-shot: him left, her right); `brand/characters/beta-class2-photo.png`
(the POSE only: how the boy holds the card up at his chest).

Style wrapper: v3's wrapper VERBATIM except its card sentences ("The handmade card he carries: its BACK is red-and-gold
with a red satin ribbon tied round it in a bow ... left BLANK plain off-white inside a red-gold border.") are replaced by:

> The handmade card is ONE flat landscape card, a little wider than tall (about 1.15 to 1), about the size of a large
> postcard, never folded: its BACK is the red-and-gold floral print of an old Indian wedding card (he cut it from one);
> its FRONT is plain cream and completely BLANK (a drawing will be added later). There is NO ribbon, NO bow, NO gift paper
> anywhere.

and its dupatta sentence adds: "worn as a shawl round BOTH shoulders with both ends hanging down her front, exactly as in
the uploaded over-the-shoulder panel."

1. `p2s7-pov-him` (HIM, her view): "Her own view from her lamp-lit doorway, looking out into the dark blue hall: Beta
   stands one arm's length in front of her, facing us, from the top of his head to his waist, about half the panel height,
   the hall running behind him to his blue-lit room at the far end, room above his head and on both sides. He holds the
   flat card up at his chest with BOTH hands, its blank cream FRONT toward us, exactly the way the little boy holds his
   card in the uploaded photo (hands at the left and right edges, covering nothing in the middle). His head is up, looking
   straight at us for the first time: eyes shining, the inner ends of his brows a little up and together, lips pressed:
   ashamed and a little emotional, NOT crying. Warm light from her door on his face and the card. Headphones round his
   neck, both ears bare and normal. Mouth closed. Five fingers on each hand."
2. `p2s7-pov-card` (INSERT, her view): "Her own view, standing, looking a little down at the flat card she holds upright
   in front of her chest with both hands (thin gold bangles, lavender sleeves): its blank cream FRONT faces us and fills
   about 70 percent of the panel width, landscape; her thumbs rest only on the card's LEFT and RIGHT edges, covering
   nothing in the middle. Behind the card, soft and a little out of focus, his navy t-shirt and his hands hanging at his
   sides one arm's length away, the dark hall tiles beyond, warm door light. At the very bottom edge only the maroon border
   of her mint-green dupatta (she is standing)."
3. `p2s7-palm-v4` (HIM + HER): "Side-on two-shot from the hall, the camera side of the uploaded two-shot panel but closer:
   both from the waist up, each about half the panel height, room above their heads, the dark hall behind him on the left,
   her warm room and door frame behind her on the right, one arm's length apart. Beta at the LEFT is turned three-quarters
   TOWARD us, head a little bowed, so his whole face is visible. Mummy at the RIGHT reaches with her RIGHT hand and rests
   her palm on his FAR cheek (the cheek away from us): her forearm passes behind his jaw line, her thumb on his far
   cheekbone, and his eyes, nose and mouth stay fully visible. Her LEFT hand holds the flat card against her chest, its
   red-and-gold back outward. Her face: a small, quiet, real smile that reaches her drowsy shining eyes, no tears. His
   face: eyes lowered, brows a little up and together, lips pressed, ashamed, a little emotional, NOT crying. His hands at
   his sides. Five fingers on every hand."
4. `p2s7-pov-grin` (HIM, her view): "Exactly the same view, distance and size as panel 1: Beta one arm's length in front of
   her, head to waist, about half the panel height, the hall behind him. He holds the flat card up at his chest with both
   hands, blank cream FRONT toward us, exactly the pose of the uploaded photo; at the very bottom edge her two hands (gold
   bangles, lavender sleeves) are just letting go of the card's lower corners. His face: head up and a little tilted like
   the boy in the uploaded photo, looking straight at us with a SHY grown-up version of that boy's big grin: a wide boyish
   smile showing his teeth, cheeks lifted, eyes shining and a little embarrassed. No tears. Five fingers on every hand."

### Single edits (Version B; diff every edit against its base; never chained except where stated: `palm-v4c` is an edit of `palm-v4b`)

1. `p2s7-door-v4` (base `p2s7-door`, BODY below the chin): upload the `door` crop and the `ots2` crop: "The same picture,
   only her dupatta changes: the same mint-green dupatta with the thin maroon border is now worn as a shawl round BOTH
   shoulders with both ends hanging down her front, exactly as in the second uploaded picture; her hand on the door edge,
   her face, braid and the doorway exactly the same." Mask: shoulders, chest and the dupatta ends; NOT the face or the
   hand. Then the builder re-lays `door-concern`, `door-tease`, `door-notice` heads (their own masks) on it.
2. `p2s7-mum-hand-v4` (base `p2s7-mum-hand`, the right side): upload the crop and `door-v4`: "The same picture, only the
   right side changes: the edge of the open door leaf stands at the right as in the second uploaded picture, and her hand
   rests on its edge exactly as in the second picture (the same hand, crossing her body the same way); her other hand
   hangs relaxed at her side, off the door frame. Thin gold bangles, five fingers." Mask: the door-frame side and both
   forearms; the face box untouched.
3. `p2s7-two-step-v4` (base `p2s7-two-step`, his hands, the card and his feet): "The same picture, only his hands, the
   card and his back foot change: he holds the flat landscape card up at his CHEST with both hands, its blank front toward
   her, so we see its red-and-gold back almost edge-on; his weight is on his front foot, his back slide's heel lifting as
   he arrives. No ribbon. Five fingers." Mask: his arms, hands, the card and his lower legs and feet.
4. `p2s7-ots2-offer-v4` (base `p2s7-ots2-offer`, the lower middle): "The same picture, only his two hands and the card are
   gone from the lower middle (he holds it up at his own chest, hidden by his shoulder); her lavender nightie and the
   dupatta ends continue where they were, her hands at her sides. Everything else exactly the same." Mask: his hands, the
   card and the area around them. The builder re-lays the `ots2-offer-hb` face.
5. `p2s7-ots2-take` (base `p2s7-ots2-offer-v4`, hands, card, face): "The same picture, only three things change: his two
   hands come in from the lower left holding the flat landscape card forward at the height of her chest, red-and-gold back
   toward us, no ribbon; her two hands (thin gold bangles) have come up and hold its far edges: four hands on the card; her
   face shows a warm real closed-mouth smile rising, eyes shining with catch-lights under drowsy lids, as if about to laugh
   softly. No tears. Five fingers on every hand." Mask: the lower middle and her face.
6. `p2s7-ots2-v4` (base `p2s7-ots2`, HANDS AND CARD ONLY): "The same picture, only the card in her hands changes: it is
   now a flat LANDSCAPE card, a little wider than tall, its red-and-gold floral back toward us, with NO ribbon and NO bow;
   held upright in both her hands at lower-chest height the same way. Her face exactly the same." Mask: hands and card,
   never the face box (the `ots2` mouth set and the `ots2-down` face are re-laid on it).
7. `p2s7-ots2-recog-soft` (base `p2s7-ots2-v4`, FACE ONLY): "The same picture, only her face changes: still looking DOWN
   at the card in her hands; her eyes only a LITTLE wider and beginning to shine, the inner ends of her brows lifted, lips
   just softly parted with no teeth showing, jaw a little slack: she is moved, recognising something dear. Not alarmed, not
   shocked. No tears." Ellipse over the face.
8. `p2s7-ots2-press-v4` (base `p2s7-ots2-press`, HANDS AND CARD): "The same picture, only the card and the ribbon change:
   the card pressed flat against her chest under both her hands is the flat landscape card with its red-and-gold back
   outward; there is NO ribbon anywhere (remove the hanging red ribbon; her nightie and dupatta continue where it was).
   Her face exactly the same." The builder re-lays the `ots2-press-up` eyes on it.
9. `p2s7-pov-thumb` (base `p2s7-pov-card`, ONE THUMB): v3 method, the point marked on the composited drawn boy's face.
10. `p2s7-palm-v4b` (base `p2s7-palm-v4`, HER RIGHT HAND + HIS FACE): "The same picture, only two things change: her thumb
    has moved a little along his far cheek toward his ear (one tender stroke), and his face shows a small shy smile, eyes
    still lowered, no tears." Polygon over her right hand and his face only.
11. `p2s7-hide-v4` (base `p2s7-hide`, HAND, CARD, BACKGROUND left): "The same picture, only his hand, the card and the
    background at the left change: his right hand presses the flat card firmly against his lower back, so only ONE small
    red-and-gold corner of it peeks out past his hip on the LEFT side, his fingers tight over it; no ribbon; the patterned
    rug behind him on the left is gone (plain dark blue hall floor). Five fingers." Mask: the left third.
12. `p2s7-palm-v4c` (base `p2s7-palm-v4b`, HANDS AND CARD, HIS EYES): "The same picture, only the hands, the card and his
    eyes change: her right hand has left his cheek; with BOTH hands she holds the flat card out to him between them at
    chest height, its blank cream front toward him (its red-and-gold back toward us); his two hands come up and take its
    side edges; his eyes lift to her face, his small shy smile the same. Five fingers on every hand, no tears." Polygon over
    both people's arms and hands, the card and his eyes; faces otherwise pixel-identical to `palm-v4b`.

### Mouth grid (1)
`p2s7-pov-him`: `scripts/align_mouths.py crop` on the face box, then in the edits chat: "four versions of this same face
in a 2x2 grid, only the mouth changes: closed, slightly open, open, a little more open (small: a near whisper); the
ashamed, shining-eyed face and brows kept exactly", then `cut`. Box and centre in ART-MAP.

S7 new ChatGPT images: grid U (1) + 12 edits + 1 mouth grid = 14.

**Gate before scenes** (as v3, plus): framing on `pov-him`, `pov-grin`, `palm-v4`, `two-step-v4` (about half, room around);
`pov-him` and `pov-grin` the same camera, distance and his position (overlay check: his head and the card in the same
place within about 3 percent); the card LANDSCAPE in every panel, no ribbon anywhere, front blank in the art; the shawl
drape in every her-panel; his face visible in `palm-v4` (eyes and mouth); his grin reads as shy and grown-up, not a
child's face; headphones on his neck, both ears bare; five fingers; no tears. Every edit diffed.

## Builder notes

- `make_s7.py`: shots 1 to 14 unchanged in time; the tail rewritten from 30.30. Re-lay functions for the reused face edits
  on the v4 bases (mask PNGs kept from v3). `--dur` prints 51.45. Render as `render/s7-v5.mp4`.
- `mix.sh`: reply -2 dB (34.61 to 37.38); the clock +3 dB 36.35 to 39.35; no other voice change.
- `music.py`: `S5_RENDER = "video-p2/s5/render/s5-v2.mp4"`; the EASE tail per the table (strings to about -40 dBFS RMS
  38.15 to 39.35, 10 ms cut; piano 0.6 s in at 41.55; the rise from 44.95).
- Join: `../CARD-ASSETS.md` "What S5's new length and S4's new voice change downstream".

## Decisions for the producer

1. The card's back is the wedding card's red-and-gold outside (he cut through the whole card): every existing back
   view stays usable and only the ribbon and the shape are edited.
2. "Happy birthday..." is said to her on the photo pose (her POV, small flap); "Mummy." lands on her face: the line still
   ends on her, as approved.
3. The grin: she hands the card back in the two-shot (`palm-v4c`, on screen, 0.6 s), he lifts it to his chest in her
   POV like the photo and grins: the same POV and size as the handover, so the two images rhyme (ashamed then, smiling
   now). Approved by Sourabh as a real beat (2026-10-06 night); he will judge how it looks.
4. DEVIATION from the approved v3 staging, for his eye: "Happy birthday..." now plays on HIS face in her POV (small lip
   flap) and only "Mummy." lands on her face; the locked SEE said the line plays over her face. Reason: the photo pose
   is the new key image and needs about 1.6 s on screen. Fallback if he says no: hold `pov-him` 31.75 to 32.55 (his
   breath only, no flap) and play the whole line on `ots2-offer-v4` as v3 (drops the mouth grid: 13 images).
5. 14 new images for S7 (grid U, 12 edits, 1 mouth grid); every reused face edit is re-laid in code, no redraws.
