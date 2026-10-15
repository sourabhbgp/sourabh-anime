# Part 2, S7 storyboard v3: her door, 11:55 (one space, arm's length, the reply, the card)

Director: 2026-10-06 (session seventeen). Replaces `STORYBOARD.md` (v1 plan) and the v2 build (`render/s7-v2.mp4`).
Inputs: `CONTINUITY-CHECK.md` (the v2 breaks), `review-2.md`, STATE "PAUSED 2026-10-06 evening" items 1 to 5, and
Sourabh's approved new line, take F1: **"Thank you, thank you beta!"** said BRIGHT and happy with a short soft laugh
first: she hides her own hurt to lift him (never "yaad tha": she would not add to his guilt).
Paths: P1 = `projects/everyday-ai-mummy-birthday-hi/`, P2 = `projects/everyday-ai-mummy-birthday-2-hi/`.

Mode: SAD / quiet throughout. No stickers, no pops, no time card, sine easing only, no comic sound. Every shot is one
whole-panel push or drift (max 1.10); nothing cut out of a panel moves; pose changes are separately drawn panels or
masked edits joined by a hard swap or a face-only dissolve. No tears drawn anywhere. No hug: the scene cuts on the palm.

Faces (unchanged): HE is ashamed and a little emotional (eyes down, lips pressed, brows a little up), never about to cry;
at the palm a small shy smile at most. SHE is a little SLEEPY in every panel (heavy half-lowered lids, braid a bit loose),
lifts the mood with the tease, and from "Happy birthday" on she holds back tears: shine in the eyes, never a tear.

## What changed from v2, in one list

1. **One space after he is caught.** He steps up from mid-hall to arm's length in a NEW side two-shot (`two-step`). From
   then to the end every shot is either the same side two-shot axis, an over-his-shoulder at arm's length (`ots2-*`,
   his shoulder big at the left edge), or her standing POV with HIS torso visible behind the card. The far `ots` and
   the far wide `palm` are retired. Framings only get closer.
2. **She notices first.** On "Achha..." her eyes drop to his hip (`door-notice`, eyes-only edit); during her soft laugh
   an INSERT of his hand pressing the card further behind his back (`hide`); then her face for the question.
3. **Her reply.** "Happy birthday... Mummy." over her moved face with the card held out to her in HIS hands; she takes
   it in a close side two-shot (`two-give`) as her soft laugh breaks through and the smile comes; "Thank you, thank you
   beta!" bright, on her face with a warm real smile and the card closed in HER hands; then she looks down at the card,
   the smile softens, and the card sequence starts.
4. **No jumps around the card.** The thumb-on and every card-state change happen across a cut to a different angle,
   never as a swap inside a POV; the ribbon is seen sliding off in her shot (`ots2-untie`); POV inserts are drawn
   standing (card at chest height, his torso beyond it, no lap). Full cut-by-cut table below.
5. **Review-2 fixes:** reading face holds back tears (`ots2-press`: lids low, lips pressed, inner brows up, chin tight, no
   smile); closer palm (`palm-close`, waist up); beat 06 -4 dB; 5 ms crossfade at the S5 join; card-open sound much
   quieter and low-passed; recognition silence exactly 1.5 s between clock ticks; concern face held 1.29 s; knocks get a
   wooden body; push onto the door during his wait with a BRAID in her silhouette; the fast push on him slowed.
6. **Her hand on the door.** `door` has her hand on the door edge, `mum` did not (a jump on every door/mum cut): a
   hand-only edit `mum-hand` puts the same hand on the door edge in `mum`.

## Duration: 52.65 s (v2 was 52.37 s, v1 plan 48.00 s)

What grew against the v1 plan's 48.00: v2's opening (the drawn knock, his wait, the door opening: +4.35 s, approved
in v2), the reply (+2.77 s file), the ribbon shot `ots2-untie` (+1.10 s). What shrank: beat 06's 1.6 s hold is cut to
the 0.89 s before the reply (-0.98 s; the handover sits there), the recognition and press shots are already trimmed
to 2.2 s each.

Trim order to about 50.5 s if Sourabh wants it (never the card front, the inside or the palm): the wait in shot 5 to
2.4 s (-0.6), shot 24 to 2.6 s (-0.3), shot 25 to 1.9 s (-0.3), shot 19's look-down to 0.4 s (-0.3), shot 23 to 0.9 s
(-0.2), the clock to 1.0 s (-0.2), the palm to 3.0 s (-0.4, the music must still have risen). Floor about 50.4 s.

## Voice: the assembled file and the clock (v3 scene time)

The voice track is ONE file laid at LEAD = **9.59** (v2's LEAD; the opening is v2's, unchanged). All APPROVED
(`media/voice/s7/approved/README.txt`, take F1, 2026-10-06):
- `approved/s7-audio.mp3` file 0.00 to 21.63 (beats 01 to 05, untouched)
- + `approved/beats/06-hb-cut.wav` (beat 06 cut to 3.39 s, ALREADY 4 dB softer: the mix must NOT apply another -4 dB),
  file 21.63 to 25.02 (review-2 issue 3 done in the file)
- + `approved/beats/07-reply.wav` ("Thank you, thank you beta!", 2.77 s, loudnorm -27 LUFS), file 25.02 to 27.79,
  directly after, no added gap (Sourabh approved exactly this join: `reply/pick/reply-f1.mp3`).
Total voice file 27.79 s, scene 9.59 to 37.38. The builder checks the reply against her beat 04/05 level by ear in the
join; gain only, never a re-cut.

Measured (20 ms RMS, speech over -40 dBFS, any sound over -45; v2's re-measured windows + 4.35; the reply measured on
r-b1.wav). Scene times:

| Beat | File in scene | Speaker | Measured sound (scene s) | Flap on |
|---|---|---|---|---|
| 01-khaana | 9.59 to 11.88 | MUMMY | "Khaana kha liya, beta?" 9.85 to 11.35 | `door` |
| 02-abhi | 11.88 to 14.77 | BETA (off) | "Abhi" 12.00 to 12.52; "nahi..." 12.86 to 13.86 | none (over `mum-hand`) |
| 03-woh | 14.77 to 19.54 | BETA | gulp 15.15 to 15.27; "Mummy," 15.79 to 16.31; "woh..." 16.57 to 17.03; "shaam ko..." 17.41 to 18.45; "main..." 18.79 to 19.35 | `him` (15.79 to 17.03 only) |
| 04-koi-baat | 19.54 to 25.70 | MUMMY | "Arre," 19.72 to 20.16; "koi baat nahi, beta..." 20.56 to 21.72; "busy the na tum." 22.28 to 23.30; "Sab theek hai." 23.86 to 24.54; silent 24.54 to 25.94 | `mum` set on `mum-hand` |
| 05-peeche | 25.70 to 31.22 | MUMMY | "Achha..." 25.94 to 27.27 (soft tail to 27.42); soft laugh 27.54 to 28.14; "ye peeche kya chhupa rahe ho?" 28.46 to 30.18 | `door-tease` set (on `door-tease` and on `door-notice`) |
| 06-hb-cut (3.39 s, -4 dB baked) | 31.22 to 34.61 | BETA | hesitation breath 31.50 to 31.84; "Happy" 32.58 to 32.96; "birthday..." 33.02 to 33.41; "Mummy." to 33.71 | none (breath over `two-step`, line over HER face) |
| 07-reply (NEW, F1) | 34.61 to 37.38 | MUMMY | soft happy laugh 34.69 to 34.95; "Thank you," 35.17 to 35.91; "thank you" 36.17 to 36.85; "beta!" 36.93 to 37.17 | laugh: none (over `two-give`, her closed smile); words: NEW `ots2` set |

Measured on the beat files (06-hb-cut: breath 0.28 to 0.62, "Happy" 1.36, "Mummy." ends 2.49; 07-reply: laugh 0.08 to
0.34, words 0.56 to 1.30, 1.56 to 2.24, 2.32 to 2.56) plus their place in the file. "Mummy." to the laugh: 0.98 s;
"Mummy." to "Thank you": 1.46 s. The builder re-measures the assembled file the same way and moves
cuts, never the audio. Flap uses only the on-screen speaker's windows; mouth0 elsewhere.

## Join

S7 0.00 = the end of S5 (`video-p2/s5/make_s5.py --dur`). Hard cut from S5's card close-up to the hall clock. The music
bed runs through unbroken; **the S5 to S7 audio join gets a 5 ms equal-power crossfade** (or S7's bed starts from S5's
last real sample; S5's `music-join.wav` must not end in zero samples) (review-2 issue 4). S7 ends on a hard cut to S8 at
52.65 from the palm.

## The space (fixed for every shot)

- **The hall:** cool dark blue, tiles, the long red patterned rug along its left side, framed flower prints, the hanging
  plant, his room glowing blue at the FAR end. The **camera side** is the hall's NEAR end, where the low dark-wood
  chest of drawers with the covered steel plate stands just right of her door. Seen from the camera side her door is
  in the RIGHT wall (as in `stepback`, `dooropen`, v2 `palm`). Every shot of the two of them is taken from this side of
  the line between them, so on screen **he is always LEFT, she is always RIGHT** (doorway shots, two-shots,
  over-the-shoulders, the inserts of hands). The one reverse (`him`, from her doorway) keeps the card at his screen-left
  hip, the hip toward the camera side.
- **His dialogue position (shots 5 to 15):** mid-hall, about 1.5 m from her threshold, facing her door: where he stepped
  back to after knocking (`stepback`). The card is behind his back in his RIGHT hand (red edge at his right hip), the
  ribbon TIED. Headphones round his neck, slides on, the whole scene.
- **His close position (shot 16 to the end):** he steps up to arm's length (about 60 to 70 cm) in front of her threshold,
  still in the hall, facing her. He never moves again.
- **Her position (all scene):** standing on her threshold in the open doorway, the door leaf open INTO her room on the
  screen-right side; lamp-lit room behind her. Braid over her LEFT shoulder (screen right when she faces us; the near
  side in the two-shots). The mint-green dupatta with the maroon border round both shoulders, both ends hanging down her
  front, the same drape in every panel. Until she takes the card her LEFT hand (screen right) rests on the door edge;
  from the handover on both hands are on the card (and at the palm one hand on his cheek).
- **The card:** closed, ribbon tied, behind his back (to shot 16) -> held low in front of him in both hands (16, 17) ->
  both their hands on it (18) -> closed, tied, in both her hands at lower-chest height, front toward her, red-and-gold
  back toward us (19 to 22) -> ribbon sliding off (23) -> open (24) -> closed and pressed flat to her chest, ribbon loose
  (25) -> closed against her chest in her left hand, ribbon loose (26). Each face keeps S5's design: the BACK is
  red-and-gold with the crossed red ribbon and its bow (as `p2s5-done`, v2 `hand`); the FRONT is the crayon drawing with
  the flower gift-paper strip and the ribbon band and bow (as `p2s5-card-hero`). Never drawn with text; the front is
  always the S5 composite.

## Shot table

Scale = whole-panel `.kb` push, sine.inOut. Positions use the space above. INSERT = hands/objects only (may be close).
NEW = new grid panel; EDIT = single masked edit; REUSE = existing art unchanged. "(v2)" = as built in v2.

| # | Start | End | Panel | Size | Positions (him / her / card) | Expression / action | Move (scale, origin) | Sound |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.20 | REUSE P1 `s8a-clock` | INSERT, hall clock | nobody | 11:55 (v2 hands) | 1.03 to 1.06, dial | tick 0.25, tock 1.10 (v2) |
| 2 | 1.20 | 3.45 | REUSE `p2s7-knock-back` / `knock-hit` (v2 hard swaps 1.20 back, 1.75 hit, 2.00 back, 2.45 hit, 2.70 back) | INSERT, his fist at her shut door | him at her door, fist raised / her inside / card behind his back | two knocks, then the held silence | 1.03 to 1.06 (v2) | KNOCK 1.75, 2.45: P1 tap + NEW wooden body (sound list) |
| 3 | 3.45 | 4.30 | REUSE `p2s1-pillow` | INSERT | her right hand puts the phone face down | (v2) | 1.00 to 1.04 (v2) | phone on pillow 4.03 |
| 4 | 4.30 | 5.90 | REUSE `p2s7-dupatta` | MEDIUM-WIDE, her room, door SHUT | she sits on the bed edge pulling the dupatta on | eyes closed, one breath | 1.00 to 1.04 (v2) | dupatta 4.40, breath 5.05 |
| 5 | 5.90 | 8.90 | REUSE `p2s7-stepback`, then EDIT `p2s7-dooropen-braid` by a 0.4 s dissolve 7.70 to 8.10 | WIDE, the hall from the camera side | him mid-hall about 1.5 m from her door, facing it, card behind his back (red at his screen-left hip) / her behind the door, then a lit gap with her silhouette (BRAID over the shoulder, no bun) | he waits, head down; the latch; the door opens a hand's width | ONE push 1.00 to 1.08, origin travelling from (800, 900) [between him and the door] to the door gap (about 1150, 760 hd; builder measures on the edit) so the opening grows in frame (review-2 issue 9) | latch 7.62, creak 7.72, swing 7.75 (v2) |
| 6 | 8.90 | 11.88 | REUSE `p2s7-door` (TALK) | MEDIUM, from the hall at his shoulder (he is off frame LEFT) | him off left at 1.5 m / her on the threshold, LEFT hand (screen right) on the door edge, braid screen right / no card in frame | put-on smile; reads him 0.95 s; "Khaana kha liya, beta?" | 1.00 to 1.04, her face | flap 9.85 to 11.35 |
| 7 | 11.88 | 15.05 | EDIT `p2s7-mum-hand` | MEDIUM CLOSE, same side, closer | him off left / her same place, the SAME hand on the door edge (new edit) / - | listening over "Abhi... nahi..." | 1.00 to 1.03, her eyes | none |
| 8 | 15.05 | 17.35 | REUSE `p2s7-him` (TALK) | MEDIUM, reverse from her doorway | him mid-hall, card at his screen-left (right) hip, thumb on it / her off (camera is at her doorway) | gulp; "Mummy, woh..." eyes down | 1.00 to 1.05, his face | flap 15.79 to 16.31, 16.57 to 17.03 |
| 9 | 17.35 | 21.75 | `p2s7-mum-hand` (TALK) | as 7 | as 7 | LONG HOLD 1: "shaam ko... main..." on her, then "Arre, koi baat nahi, beta..." | 1.00 to 1.05, her face | flap 19.72 to 20.16, 20.56 to 21.72 |
| 10 | 21.75 | 22.95 | `p2s7-him` | as 8 | as 8 | her kindness lands; mouth0, eyes down | **1.07 to 1.10** (was 1.04 to 1.10: half the rate, review-2 issue 10) | none |
| 11 | 22.95 | 24.60 | `p2s7-mum-hand` (TALK) | as 7 | as 7 | "...tum. Sab theek hai." Cut 0.06 s after "hai" ends | 1.02 to 1.04, her eyes | flap 22.95 to 23.30, 23.86 to 24.54 |
| 12 | 24.60 | 27.30 | REUSE `p2s7-door-concern`, HARD swap to `p2s7-door-tease` at 25.89, HARD swap to EDIT `p2s7-door-notice` at 26.55 | as 6 | as 6 (hand on the door in all three) | CONCERN held **1.29 s** (24.60 to 25.89, review-2 issue 7): she sees he is unhappy. Then the bright "Achha..." looking at him; at 26.55 her EYES DROP down-left to his hidden hand (eyes-only edit), the "Achha" still on her lips | ONE push 1.00 to 1.04, origin drifting 40 px left and 40 px down (toward his hand off frame left) | flap 25.94 to 27.27 on the `door-tease` mouths (valid on `door-notice`: its mouth region is pixel-identical) |
| 13 | 27.30 | 28.36 | NEW `p2s7-hide` | INSERT, her eye line, his hip | his right hand behind his back presses the card further out of sight; the red-gold corner and tied ribbon peek past his screen-left hip; warm door light on him | what she sees. Her soft laugh plays over it | 1.00 to 1.06, origin on his fingers and the card corner (a slow push-in; inserts may be close) | her laugh (voice) 27.54 to 28.14; tiny paper press under his thumb 27.40 |
| 14 | 28.36 | 30.30 | `p2s7-door-tease` (TALK) | as 6 | as 6 | eyes back up on him, the knowing smile: "ye peeche kya chhupa rahe ho?" | 1.04 to 1.06, same origin as the end of shot 12 (the push resumes where it left off) | flap 28.46 to 30.18 |
| 15 | 30.30 | 31.30 | `p2s7-him`, HARD swap to `p2s7-him-up` at 30.70 | as 8 | him still mid-hall, card behind his back / - | caught: eyes down, then he looks straight at her | 1.07 to 1.09, his eyes | MUSIC OUT 30.60 to 31.60 |
| 16 | 31.30 | 32.45 | NEW `p2s7-two-step` | MEDIUM two-shot, side-on from the camera side, both head to knees, each about half the height | HIM screen left: he has just taken the last step up to her, weight on his front foot, now at arm's length; the card brought round in front of him, held low at his waist in both hands, back up, ribbon tied. HER screen right on the threshold, left hand still on the door edge, looking down at the card then at him | the step (the walk is the cut from 15 into this mid-step pose; see geography) | 1.00 to 1.04, origin starting on him and travelling right to between them | his breath 31.50 to 31.92 (no flap, mouth closed); one felt slide scuff on the tile 31.32 |
| 17 | 32.45 | 34.00 | NEW `p2s7-ots2-offer`, face-only dissolve to EDIT `p2s7-ots2-offer-hb` 33.05 to 33.60 | MEDIUM CLOSE over HIS shoulder at arm's length: his hair, ear, a headphone cup and navy shoulder at the LEFT edge (about a third of the width); her head to waist about half the height | him at arm's length, his two hands reaching in from the lower left holding the card out to her at her waist height, back toward us, ribbon tied / her hands at her sides (her left hand has left the door: she let go as he came close; the door edge is behind her at screen right) | LONG HOLD 2: "Happy birthday... Mummy." on HER face. The soft smile goes: lips press, inner brows lift, eyes shine on him (the hurt shows for one moment) | ONE push 1.00 to 1.04, her eyes | the line (-4 dB in the file) and the faint clock |
| 18 | 34.00 | 35.10 | NEW `p2s7-two-give` | the side two-shot of 16, CLOSER: both head to waist, each about half the height | him screen left at arm's length, both hands on the card; her screen right, BOTH hands have taken its edges (four hands on the card) at waist height; red-gold back toward us | the handover, and she HIDES the hurt: a real warm closed-mouth smile coming up through shining eyes as she takes it (her soft laugh plays here, mouth closed); his eyes down | 1.02 to 1.04, origin on the card between them | paper between fingers 34.15; bangle touch 34.40; her laugh (voice) 34.69 to 34.95 |
| 19 | 35.10 | 38.15 | NEW `p2s7-ots2` (TALK), HARD swap to EDIT `p2s7-ots2-down` at 37.45 | as 17 (same camera, a separate base panel) | him at arm's length (shoulder left), his hands down out of frame / her two hands hold the card CLOSED at lower-chest height, front toward her, back and tied ribbon toward us | "Thank you, thank you beta!" BRIGHT: a warm real smile, eyes shining with catch-lights, brows lifted happily, to lift him. At 37.45 her eyes go down to the card in her hands and the smile softens to tender | ONE push 1.00 to 1.04, her face | flap 35.17 to 35.91, 36.17 to 36.85, 36.93 to 37.17 (NEW mouth set) |
| 20 | 38.15 | 39.35 | NEW `p2s7-pov-front` + card-front COMPOSITE | INSERT, her standing view down onto the card at chest height | her two hands hold it upright, thumbs on the side edges, ribbon tied; BEYOND the card, soft: HIS navy t-shirt and his hands at his sides at arm's length; the dupatta border at the bottom edge (no lap) | THE VIEWER FIRST: the crayon front from S5 | 1.00 to 1.03, the drawing | none |
| 21 | 39.35 | 41.55 | EDIT `p2s7-ots2-recog` | as 19 | as 19 (card closed, tied, both hands, chest height) | LONG HOLD 3, RECOGNITION: the smile gone, eyes down on the card, a little widened, lips slightly parted | ONE push 1.00 to 1.03, her eyes | THE ONE SILENCE: a clock tick exactly on the cut at 39.35, NOTHING until 40.85 (1.5 s), clock back at -6 dB from 40.85 |
| 22 | 41.55 | 43.05 | EDIT `p2s7-pov-thumb` + composite (thumb layer on top) | as 20 | as 20, but her thumb ALREADY rests on the drawn boy's face from the cut (it moved while we were on her face) | the lock-screen move, never explained | 1.03 to 1.06, origin travelling onto the drawn boy | none |
| 23 | 43.05 | 44.15 | EDIT `p2s7-ots2-untie` | as 19 | her right fingers pull the ribbon's end: the bow undone, the ribbon sliding off the card's edge and hanging; card still closed at chest height, left hand holding it | eyes down on it, lips parted, a held breath | 1.00 to 1.03, between her face and the card | ribbon slides 43.25 |
| 24 | 44.15 | 47.05 | NEW `p2s7-pov-open` + inside lettering | as 20 | the card OPEN in her two hands at chest height, ribbon loose over her fingers, gift strip loose; beyond it, soft, his navy t-shirt at arm's length | the inside fully legible 44.30 to 47.05: "MUMY" / "I LUV YOU." / "SOURABH 2-B" | 1.00 to 1.06 (drawn big enough that no push over 1.10 is needed) | card opens 44.20 (much quieter, low-passed); PIANO back from 44.15, almost inaudible |
| 25 | 47.05 | 49.25 | EDIT `p2s7-ots2-press`, HARD swap to EDIT `p2s7-ots2-press-up` at 48.25 | as 19 | card CLOSED again, pressed flat to her chest with both hands, red-gold back out, ribbon loose hanging down her front | she read it and holds it to her heart: lids LOW (not closed), lips pressed, NO smile, inner brows up, chin tight: she fights it and wins. At 48.25 her eyes lift to him, shining, lips still pressed | ONE push 1.00 to 1.04, origin on her mouth and chin | card against cloth 47.07; a swallow (cloth band) 47.65 |
| 26 | 49.25 | 52.65 | NEW `p2s7-palm-close`, face/hand dissolve to EDIT `p2s7-palm-close2` 50.95 to 51.35 | the side two-shot of 18 (same axis, same scale): both head to waist, each about half the height | him screen left at arm's length; her screen right on the threshold: her RIGHT palm on his cheek, thumb on his cheekbone; her LEFT hand holds the card closed flat against her chest, ribbon loose hanging | THE PALM: her small real smile reaches her eyes (not the bright smile of the thank-you: a quieter, true one), eyes shining, no tears; him eyes down, ashamed. Pose 2: her thumb strokes once toward his ear; his small shy smile, eyes still low. Cut before any hug | ONE push 1.00 to 1.05, origin on HER face and hand (review-2: her smile is the subject) | bangle 49.40; THE MUSIC'S ONLY RISE 49.25 to 51.25; hard cut to S8 at 52.65 |

Pacing: shots in the talk run 1.0 to 4.4 s; long holds on her (9: 4.40 s, 17: 1.55 s on the line, 19: 3.05 s on the
reply, 21: 2.20 s). The card section alternates face and insert (1.20, 2.20, 1.50, 1.10, 2.90, 2.20) and ends on the
3.40 s palm. The emotional line of her face: moved (17) -> hides it, bright (18, 19) -> the card breaks the mask
(21) -> holds back tears (25) -> the true quiet smile (26).

## Geography across every cut

Positions as defined in "The space". "Door hand" = her left hand on the door edge (screen right).

| Cut | From -> To | Him | Her | Card | Hands, dupatta, braid | Why it reads continuous |
|---|---|---|---|---|---|---|
| 1.20 | clock -> knock | at her shut door | in her room | behind his back | his right fist up | time jump on the clock, then the knock (v2) |
| 3.45 | knock -> pillow | at her door | in bed | behind his back | her right hand on the phone | sound bridge: the knocks heard from her side (v2) |
| 4.30 | pillow -> dupatta | at her door | sits on the bed edge | - | dupatta going on, braid left shoulder | same room, same moment (v2) |
| 5.90 | dupatta -> stepback | stepped back to mid-hall, 1.5 m from her door | behind the shut door | behind his back, right hand | headphones on neck, slides on | his side while she gets up; the stepping back is the reason he is mid-hall from now on |
| 8.90 | stepback/dooropen -> door | off frame LEFT, 1.5 m | on the threshold, door hand on, braid screen right, dupatta on | behind his back | the silhouette in the gap had the braid (edit): same woman | the push ended on the door gap; we cut to what the gap opens onto, from his side of the hall |
| 11.88 | door -> mum-hand | off left | same place, door hand ON (edit), same drape | - | identical hand position (the edit copies `door`'s hand) | a closer framing on the same axis: nothing moves |
| 15.05 | mum-hand -> him | mid-hall | (camera at her doorway) | screen-left hip | - | reverse on his line; same distance as `stepback` |
| 17.35 | him -> mum-hand | mid-hall | door hand on | - | as 11.88 | standard reverse; nobody moved |
| 21.75 | mum-hand -> him | mid-hall | - | at his hip | - | as above |
| 22.95 | him -> mum-hand | mid-hall | door hand on | - | - | as above |
| 24.60 | mum-hand -> door-concern | off left | door hand on, same drape | - | `door` and `mum` share the hand now | wider framing, same axis, before the turn of the scene (allowed: he has not been caught) |
| 25.89 | concern -> tease (hard swap) | off left | face only changes | - | head edit; the v2 swap had no visible head jump (review-2 strength 3) | face-only swap |
| 26.55 | tease -> notice (hard swap) | off left | eyes only change | - | eyes-only mask; mouth, hair, hand pixel-identical | her eyes move: the swap IS the action |
| 27.30 | notice -> hide | mid-hall, his hand behind his back | (her view) | red corner at his screen-left hip, ribbon tied | his right hand | eyeline match: her eyes dropped down-left, we cut to what she sees |
| 28.36 | hide -> tease | off left | eyes back up, door hand on | - | - | returns to the same framing at the same push value: she looks up from his hand to his face |
| 30.30 | tease -> him | mid-hall | - | at his hip | - | reverse on the end of her question |
| 30.70 | him -> him-up (hard swap) | mid-hall | - | at his hip | face only | face-only swap (v2) |
| 31.30 | him-up -> two-step | mid-step, arriving at arm's length | threshold, door hand still on, looking at the card | brought round to his waist, both hands, tied | his front foot forward | cut on action: he looked up, he moves. The side angle shows BOTH of them and the gap closing in one picture; the push travels with him toward her. The walk itself (about two steps, 1 s) falls in the cut |
| 32.45 | two-step -> ots2-offer | arm's length, shoulder at left edge | facing him, hands now at her sides | held out in his two hands toward her, waist height, tied, back to us | she let go of the door as he came close (cut on the move) | same axis, closer: we go from the side to behind his shoulder; the card is in the same hands at the same height |
| 33.05 to 33.60 | offer -> offer-hb (dissolve) | - | face only | - | face-only dissolve (the v2 `ots-hb` dissolve was clean) | her face changes, nothing else |
| 34.00 | offer-hb -> two-give | arm's length | the moved face turns into a closed smile as she takes it (the hurt hidden) | four hands on it, waist height | her hands come up to take it | same side axis as 16, closer; the card has not moved, her hands have arrived on it (cut on the take); the change of face is motivated by her laugh on the soundtrack |
| 35.10 | two-give -> ots2 | arm's length, hands down (out of frame) | both hands on the card, lifted to lower chest; bright smile, the same smile as in 18, now talking | closed, tied, hers, front toward her | she draws it up to her as she takes it | cut on action back to her face; same OTS camera as 17; the smile carries over the cut |
| 37.45 | ots2 -> ots2-down (hard swap) | - | eyes drop, smile softens | same | face-only edit from the ORIGINAL `ots2` | face only |
| 38.15 | ots2-down -> pov-front | his torso soft beyond the card at arm's length | (her view) | front toward her, tied, chest height, thumbs on edges | gold bangles, lavender sleeves, dupatta border at the bottom | eyeline match: she looked down at the card in her hands; we see it at the same height, and HE is still right there behind it |
| 39.35 | pov-front -> ots2-recog | shoulder at left | eyes down, widened, the smile gone | same as 19 | same hands | back to her face, same OTS; the card is in the same place; the lost smile is the reaction to what we just saw |
| 41.55 | recog -> pov-thumb | torso beyond | (her view) | her thumb on the drawn boy | thumb moved off screen | the thumb's move happens while we are on her face, so no swap inside the insert (the v2 hard swap of a thumb is gone) |
| 43.05 | pov-thumb -> ots2-untie | shoulder at left | eyes down | closed; she pulls the ribbon end, it slides off | right fingers on the ribbon | the next action, on her angle: the ribbon is seen leaving the card |
| 44.15 | untie -> pov-open | torso beyond | (her view) | OPEN, ribbon loose over her fingers | both hands at the bottom corners | cut on the opening (paper sound on the cut); ribbon state matches 23 |
| 47.05 | pov-open -> ots2-press | shoulder at left | lids low | CLOSED, pressed flat to her chest, ribbon loose | both hands flat over it | she read it, closed it and held it to her heart: a closing is a single small move, hidden by the cut from her view to her face; the ribbon stays loose |
| 48.25 | press -> press-up (hard swap) | - | eyes lift to him | same | face-only edit of `ots2-press` | face only |
| 49.25 | press-up -> palm-close | arm's length, screen left | screen right, threshold; right hand now on his cheek, left hand keeps the card on her chest | closed against her chest, ribbon loose | one hand left the card for his face | same side axis and SAME scale as 18 (never wider); she was looking at him, now she reaches him |
| 50.95 to 51.35 | palm-close -> palm-close2 (dissolve) | small shy smile | thumb one stroke | same | polygon over her right hand and his face only | the touch moves, nothing else |

Closer, never wider, from 30.30 on: him (medium, the last time we see the hall between them) -> two-step (medium two-shot,
the gap closing) -> ots2 and two-shots at head-to-waist from there to the end. The far `ots` and the wide `palm` are not
used anywhere.

Known cheat kept from v2: `him` (reverse from her doorway) shows the hall running behind him to his room, while
`stepback` shows his room at the far end from the camera side. It reads as "his room behind him" and is not a
position jump; not changed.

## Overlays and text (Latin only, no em-dashes)

- **Clock hands (shot 1):** as v2 (P1 s8 recipe, 11:55).
- **Card front composite (shots 20 and 22):** v2's recipe, re-measured on the NEW blank front of `pov-front`: the S5
  lettered face of `p2s5-card-hero` warped onto the blank front quad, multiplied by the doorway's warm light; her thumbs
  and fingers masked from the art and laid ON TOP. For `pov-thumb` the builder first composites the front on
  `pov-front`, measures the drawn boy's face point (hd px), marks it on the edit upload; the edit draws her thumb there
  over the blank card; the builder masks the changed hand region and lays it over the same composite. Note the new
  background (his torso) behind the card: the mask must not catch it.
- **Inside lettering (shot 24):** v2's spec unchanged ("MUMY" / "I LUV YOU." / "SOURABH 2-B", his grown-up hand, Patrick
  Hand, black ink, the S5 write-lines layout), fitted to the new inside quad, at least 56 px cap height on the 1080 frame
  WITHOUT a push over 1.10 (the art is asked to draw the open card filling about 80 percent of the width), inside the
  safe box (x 60 to 940, y 230 to 1500). Fully written from the cut.

No stickers, no other text.

## Mouth list (lip flap)

| Panel | Lines | Face to keep in all four shapes | Status |
|---|---|---|---|
| `p2s7-door` | 01 | small warm smile, drowsy kind eyes | REUSE |
| `p2s7-mum` set, used on `p2s7-mum-hand` | 04 | tender smile, drowsy shining eyes | REUSE (the hand edit is far from the face box; builder checks the box region is pixel-identical) |
| `p2s7-him` | 03 | ashamed | REUSE |
| `p2s7-door-tease` set, used on `door-tease` AND `door-notice` | 05 | the playful warm tease | REUSE (`door-notice` is an eyes-only edit; builder checks the mouth box is pixel-identical, else make a notice set) |
| **`p2s7-ots2` (NEW)** | 07 "Thank you, thank you beta!" 35.17 to 35.91, 36.17 to 36.85, 36.93 to 37.17 (the laugh 34.69 to 34.95 is over `two-give`, no flap) | BRIGHT and warm: a real happy smile (cheeks lifted, eyes smiling and shining with catch-lights, drowsy lids, brows lifted happily, no sadness, no tears); the four shapes are SMILING mouths: closed smile, slightly open smile, open smile, a little more open smile (cap 3: this line is bright, not a whisper) | NEW grid |

No flap on: `ots2-offer(-hb)`, `two-*`, `palm-close*`, `ots2-down/recog/untie/press/press-up`, `him-up`, `hide`.

## SOUND LIST (v3 scene time)

Every sound small and real; the house is asleep. Synth files in `video-p2/s7/sfx/` (`make_sfx.py`).

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 0.25, 1.10 | clock step tick, tock | P1 `clock-tick.mp3` trims (v2) | 0.06 | v2 |
| 1.75, 2.45 | knocks: the tap | P1 `knock.mp3` (v2) | 0.085, 0.077 | v2 |
| 1.75, 2.45 | **NEW: the wooden body under each tap** | NEW synth `knock-body.wav`: a 170 Hz sine with a 3 ms attack and a 150 ms exponential decay, plus brown noise low-passed 400 Hz under it, then a very short small-room tail (two quiet reflections at 18 and 31 ms, -14 dB) | about 10 dB under the tap peak | same onset sample as the tap; the second 10 percent softer. Review-2 issue 8 |
| 4.35 to 39.35, every 1.00 s (4.35, 5.35 ... 39.35) | the hall clock | v2 trims, low-passed 1.5 kHz | 0.03 (v2) | re-phased so the silence is exact; the 39.35 tick sits ON the cut to her recognition face |
| 39.35 to 40.85 | **THE ONE SILENCE** | nothing: no clock, no music, no foley | - | exactly 1.5 s between ticks (review-2 issue 6) |
| 40.85, 41.85 ... 51.85 | the hall clock again | same | -6 dB from 40.85 | |
| 4.03, 4.40, 5.05 | phone, dupatta, breath | v2 | v2 | |
| 7.62, 7.72, 7.75 | latch, soft creak, swing | v2 | v2 | |
| 27.40 | his thumb presses the card behind his back | P1 `paper-rustle.mp3` 0.10 s, high-pass 1200 | 0.03 | barely there; under her laugh |
| 31.32 | his slide on the tile as he steps up | P1 `swish-soft.mp3` 0.15 s, low-pass 600 | 0.03 | one felt scuff, not a footstep; drop it if it reads as a step sound effect |
| 34.15 | the card passes between their fingers | P1 `paper-rustle.mp3` 0.20 s, hp800 | 0.08 (v2 0.12) | before her laugh, never on it |
| 34.40, 49.40 | her bangles, one faint touch | `sfx/bangle.wav` | 3.0 (v2) | |
| 43.25 | the ribbon slides off | S5 `sfx/ribbon-pull.wav`, first 0.30 s | 0.45 | a satin whisper, on the shot that shows it |
| 44.20 | the card opens | P1 `paper-open.mp3` | **0.04, low-pass 3500** (v2 0.15 peaked at -6 dBFS) | review-2 issue 5; check its peak stays under the piano's RMS + 6 dB |
| 47.07 | the card meets her chest | P1 `swish-soft.mp3` 0.12 s, low-pass 1500 | 0.02 | cloth, not paper |
| 47.65 | a swallow, felt | P1 `swish-soft.mp3` 0.12 s, low-pass 800 | 0.02 | v2 |

Removed: v2's dupatta-smooth at 25.05 (it now falls on the concern shot, where her hands are visibly still).
Not used, by decision: no fan, no room tone, no hum, no creak but the door's, no sound on the card front or the thumb.

**Voice:** the assembled file above. Beat 06's -4 dB is already in `06-hb-cut.wav` (do NOT add it again in `mix.sh`);
beats 02 and 03 -3 dB as v2 (file 2.288 to 9.950); the reply as approved (loudnorm -27 LUFS), checked by ear against
her tease in the join, gain only.

**Join:** 5 ms equal-power crossfade at S5/S7 0.00 in the join script.

**Music** (`music.py`, the same bed: piano "Sad Trio", strings "Unraveling", continued from S5's end, S5's end levels).
Per-layer EASE in v3 scene time:

| Time | Piano | Strings | Why |
|---|---|---|---|
| 0.00 to 1.20 | +1 to off | -1 to off | out by the end of the clock: the knocks land in silence (v2) |
| 1.20 to 9.30 | off | off | knock, her side, his wait, the door (v2) |
| 9.30 to 11.80 | in to TALK_P | in to TALK_S | under her first line (v2) |
| 11.80 to 30.60 | TALK_P (+1.5 in the silent hold 24.54 to 25.94) | TALK_S | the bed under the talk (v2 levels) |
| 30.60 to 31.60 | down to off | down to off | OUT under his caught face and breath, so "Happy birthday" lands on the clock only |
| 31.60 to 44.15 | off | off | the step, the line, her bright reply (no music under her brave smile: it would sweeten it), the card front, the silence, the thumb, the ribbon: 12.55 s without music |
| 44.15 to 44.65 | in to IN_P (-20 dB) | off | the inside: her piano, almost inaudible |
| 44.65 to 47.05 | IN_P | off | she reads |
| 47.05 to 49.25 | IN_P to READ_P (-16) | off | she holds it to her heart |
| 49.25 to 51.25 | READ_P to PALM_P (-4) | off to PALM_S (-8) | THE PALM: the one rise |
| 51.25 to 52.65 | holds | holds | S8 continues from here |

If the piano phrase at 49.25 lands in a gap, start the rise up to 0.5 s earlier; never move the cut.

## ART LIST

### Reused unchanged, and why each is continuity-safe

| Panel | Shots | Why safe |
|---|---|---|
| P1 `s8a-clock` | 1 | nobody in it |
| `p2s7-knock-back` / `knock-hit` | 2 | before they meet; v2 checked (knuckles on the wood) |
| `p2s1-pillow` | 3 | her room, hands only |
| `p2s7-dupatta` | 4 | her room, door shut; the dupatta drape is being put on |
| `p2s7-stepback` | 5 | DEFINES his dialogue position (1.5 m from her door, facing it, card at his screen-left hip) used through shot 15 |
| `p2s7-door`, `door-concern`, `door-tease` | 6, 12, 14 | he is off frame left at 1.5 m and has not moved; her door hand, braid and drape are the reference for every later panel |
| `p2s7-him`, `him-up` | 8, 10, 15 | mid-hall, card at his hip: the same position as `stepback` (the one reverse; known background cheat, above) |
| `p2s5-card-hero` face (composite) | 20, 22 | the exact card the viewer saw made |

Retired (not used in v3): `ots`, `ots-hb`, `ots-recog`, `ots-read` (far, hands empty), `hand` (replaced by the two-shot
handover), `thumb`, `thumb-on`, `inside` (seated/lap look), `palm`, `palm2` (too small), and the spares `door-wide`,
`mum-b`, `palm-b`, `dupatta-b`, `hall`. Delete them after v3 is approved (git keeps text only; art is local).

### New items: 8 grid panels in two grids, 11 single edits, 1 mouth grid (20 items)

**Art chat (fresh), Sourabh's Chrome.** First message uploads: `brand/characters/mummy-beta-sheet.png`;
`edits/ref-hall-up-900.png` (hall, his look); `edits/ref-s5r-door-941.png` (dupatta colour and border only);
`edits/ref-done-941.png` (the card's red-and-gold back, crossed ribbon and bow); `edits/ref-card-front-941.png` (the
front's border, gift strip and ribbon band only); a 941 px copy of `p2s7-door-hd.png` (HER exact sleepy look, braid side,
dupatta drape, the doorway); a 941 px copy of `p2s7-palm-hd.png` (the CAMERA SIDE and angle for the two-shots: him left,
her right, the chest of drawers with the plate right of her door); a 941 px copy of `p2s7-ots-hd.png` (the camera side
for the over-the-shoulder: his shoulder at the LEFT edge). Time cap 3 tries per image. If a grid panel draws a person over
about half the height, redraw that panel as a single 9:16 image in the same chat (v2's lesson). Record every panel, edit,
card quad and mouth box in `media/art/ART-MAP.md` under "S7 v3".

**Style wrapper** (prefix both grids, verbatim from v1/v2):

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

Framing note (reel SKILL framing gate): the prompts never say "close-up" or "waist-up" alone; each gives the body range
AND "about half the panel height" with the room above and on both sides. The two-shots and over-the-shoulders are closer
than v2 by showing less of the body, not by making the people bigger than half the frame.

#### Grid P, `p2-gridP.png` (S7 v3: the two of them from the hall side, and his hidden hand)

Grid line: "All four panels: her open bedroom doorway at night, seen from the dark blue hall on the side where the low
chest of drawers with the covered steel plate stands just RIGHT of her door, exactly the camera side of the uploaded
two-shot panel: Beta always on the LEFT facing right, Mummy always on the RIGHT in her doorway facing left; her door
leaf open into her room on the right; her braid over her LEFT shoulder, the side toward us; the same mint-green dupatta
with the maroon border round both shoulders, both ends hanging down her front."

1. `p2s7-two-step` (HIM + HER): "Side-on two-shot from the hall, the angle of the uploaded two-shot panel but a little
   closer: both from the knees up, each about half the panel height, the dark hall and his blue room far behind him on
   the left, her lamp-lit room behind her on the right, plenty of room above their heads. He has JUST walked up to her:
   his weight on his front foot, his back slide's heel lifting from the last step, now standing about one arm's length
   from her. He has brought the card out from behind his back and holds it low in front of him at his waist in BOTH
   hands, its red-and-gold back with the crossed red ribbon and bow facing up, the ribbon TIED. Head bowed, eyes down,
   brows a little up and together, lips pressed: ashamed. She stands on her threshold, her left hand still resting on
   the edge of the open door, looking down at the card in his hands: a soft, tired, slightly surprised face, a very
   small closed-mouth smile. Headphones round his neck, slides on."
2. `p2s7-two-give` (HIM + HER): "The same side-on two-shot, closer: both from the waist up, each about half the panel
   height, her lamp-lit room and door frame behind her on the right, the dark blue hall behind him on the left, room
   above their heads. They stand one arm's length apart. Between them, at the height of their waists, the closed card:
   his two hands still hold its near edge, her two hands (thin gold bangles, lavender sleeves) have just taken its far
   edge: four hands on the card, its red-and-gold back with the TIED red ribbon and bow toward us. His face: eyes down,
   lips pressed, ashamed. Her face: a warm real closed-mouth smile rising, eyes shining with catch-lights on him under
   drowsy lids, as if about to laugh softly: she hides her hurt to lift him. No tears. Five fingers on every hand. Headphones round his neck."
3. `p2s7-palm-close` (HIM + HER): "The same side-on two-shot as panel 2, the same distance and size: both from the
   waist up, each about half the panel height, her warm room behind her on the right, the dark hall behind him on the
   left, room above their heads, one arm's length apart. Her RIGHT palm rests gently on his cheek, thumb on his
   cheekbone, exactly the gesture of the uploaded two-shot panel; her LEFT hand holds the card CLOSED flat against her
   chest, its red-and-gold back outward, the red ribbon UNTIED and hanging loose from under her fingers down her front,
   the flower gift-paper strip loose. Her face: a small real smile that reaches her drowsy eyes, eyes shining, no tears.
   His face: eyes lowered, brows a little up and together, lips pressed: a little emotional and ashamed, NOT crying.
   His hands at his sides. Headphones round his neck."
4. `p2s7-hide` (INSERT): "Close insert at hip height, no faces, seen from the front as she would see it from her
   doorway: his navy t-shirt hem and grey track pants with the two white side stripes fill the middle; his right arm is
   bent behind his back and his hand presses the closed card flat against his lower back, trying to hide it, but its
   red-and-gold corner and a bit of the TIED red ribbon peek out past his hip on the LEFT side of the panel; his
   fingers tight on its edge, knuckles showing. Her warm door light falls on him from the front; the dark blue hall
   behind him. Five fingers."

#### Grid Q, `p2-gridQ.png` (S7 v3: her, over his shoulder at arm's length, and her own view of the card)

Grid line: "All four panels: the same moment at her open doorway; Beta stands one arm's length in front of her in the
hall; Mummy in her lavender nightie, braid over her LEFT shoulder, the same mint-green dupatta with the maroon border
round both shoulders, both ends down her front; warm lamp light on her from her room and on him from the door."

1. `p2s7-ots2` (HER, she will talk; him at the edge): "Over HIS shoulder from the hall, the camera side of the uploaded
   over-the-shoulder panel but one step closer, because he now stands only one arm's length from her: the back of his
   curly head, one bare normal ear, a black headphone cup on his neck and his navy shoulder dark and soft at the LEFT
   edge, taking about a third of the panel width. She stands on her threshold facing us, from the top of her head to
   her waist, about half the panel height, her lamp-lit room and the door frame behind her, room above her head, the
   open door edge at the right. In BOTH hands, at the height of her lower chest, she holds the CLOSED card upright
   toward herself: we see its red-and-gold back with the crossed TIED red ribbon and bow. Her face: BRIGHT and happy for
   him, a warm real closed-mouth smile with lifted cheeks, eyes smiling and shining with catch-lights on him under the
   drowsy lids, brows lifted happily: a mother hiding her own hurt to make her son feel better. No sadness in the face,
   no tears. Mouth closed. Five fingers on each hand."
2. `p2s7-ots2-offer` (HER, him at the edge): "The same over-the-shoulder view as panel 1, the same distance and size: his
   head, ear, headphone cup and navy shoulder dark at the LEFT edge, about a third of the width; she faces us from the
   top of her head to her waist, about half the panel height, her room behind her. Now HIS two hands reach in from the
   lower left holding the closed card out toward her at the height of her waist, its red-and-gold back with the TIED
   ribbon and bow toward us; her hands hang at her sides, not yet touching it. Her face: a soft, tired, gentle look at
   him, a very small closed-mouth smile, drowsy eyes. Mouth closed. Five fingers on every hand."
3. `p2s7-pov-front` (INSERT, her standing view): "Her own view, standing, looking a little down at the card she holds
   upright in front of her chest with both hands (thin gold bangles, lavender sleeves): the card fills the middle of the
   panel, about 70 percent of the width; its FRONT faces us and is BLANK plain off-white inside a red-gold border, with a
   strip of flower gift paper round its lower part held by a red satin ribbon band tied in a bow, like the uploaded card
   front but with NO drawing and NO letters. Her thumbs rest only on the card's LEFT and RIGHT edges, covering nothing in
   the middle. Behind the card, soft and a little out of focus, HIS navy t-shirt and his hands hanging at his sides, one
   arm's length away, the dark hall tiles beyond, warm door light. At the very bottom edge only the maroon border of her
   mint-green dupatta (no lap, she is standing)."
4. `p2s7-pov-open` (INSERT, her standing view): "The same view as panel 3, the card now OPEN in her two hands in front of
   her chest: a cream inside spread with a thin red-gold border, completely BLANK, filling about 80 percent of the panel
   width, nothing covering the pages, her hands at the lower corners. The red satin ribbon is UNTIED and hangs loose over
   her fingers, the gift-paper strip loose at the edge. Behind the card, soft, his navy t-shirt one arm's length away.
   At the bottom edge only the dupatta's maroon border. Same warm light."

#### Single edits (Version B: square crop, edit, `edits/fitpaste.py` back, feathered paste; outside the mask pixel-identical; diff every edit against its base)

Every `ots2-*` face edit is made from the ORIGINAL `p2s7-ots2` (never chained), except `ots2-press-up`, which is a
face-only edit of `ots2-press` so its hands and card match for the hard swap.

1. `p2s7-door-notice` (base `p2s7-door-tease`, EYES ONLY): "The same picture, only her eyes change: she looks DOWN and
   to the LEFT, toward something at a man's hip just outside the left edge of the picture; eyelids a little lowered,
   brows the same; everything else, including her mouth, exactly the same." Mask: ellipse over both eyes and brows,
   NOT the mouth (so the `door-tease` mouth set still fits).
2. `p2s7-mum-hand` (base `p2s7-mum`, HAND ONLY): upload the `mum` crop and the `door` panel: "The same picture, only add
   her left hand resting on the edge of the open door at the right, exactly as her hand rests on the door in the second
   uploaded picture: thin gold bangles, lavender sleeve, the dupatta end falling over the forearm, five fingers." Mask:
   the door edge and the arm region only, never the face box.
3. `p2s7-dooropen-braid` (base `p2s7-dooropen`, the lit gap only): "The same picture, only the dark silhouette of the
   woman in the narrow lit gap of the door changes: her head and one shoulder, with a long BRAID falling over her
   shoulder (no bun), a little loose hair at the crown." Mask: the gap only.
4. `p2s7-ots2-offer-hb` (base `p2s7-ots2-offer`, FACE ONLY): "The same picture, only her face changes: the small smile
   is gone, lips softly pressed together, the inner ends of her brows lifted, drowsy eyes wide open and shining on him
   with catch-lights, no tears, no wet marks." Ellipse over the face, neck included if the raw redraws the chin (v2).
5. `p2s7-ots2-down` (base `p2s7-ots2`, FACE ONLY): "The same picture, only her face changes: her eyes look DOWN at the
   card in her hands; the bright smile softens to a small tender one, inner brows a little up, no tears."
6. `p2s7-ots2-recog` (base `p2s7-ots2`, FACE ONLY): "The same picture, only her face changes: still looking DOWN at the
   card in her hands, her eyes a little widened, brows lifted, lips slightly PARTED (not smiling): she has just
   recognised it. No tears."
7. `p2s7-ots2-untie` (base `p2s7-ots2`, FACE + HANDS + CARD): "The same picture, only her hands, the ribbon and her face
   change: her left hand holds the closed card; her right fingers pull the end of the red ribbon, the bow undone, the
   ribbon sliding off the card's edge and hanging down; her eyes down on the card, lips slightly parted, holding her
   breath. No tears." Polygon over the face and the hands-and-card region; her hair, dupatta, his shoulder and the room
   identical.
8. `p2s7-ots2-press` (base `p2s7-ots2`, FACE + HANDS + CARD): "The same picture, only her hands, the card and her face
   change: the card is CLOSED and pressed flat against her chest with both hands spread over it, its red-and-gold back
   outward, the untied red ribbon hanging loose from under her fingers down her front; her eyelids LOW (not closed),
   lips pressed tightly together with NO smile, the inner ends of her brows lifted, chin tightened: she is holding back
   tears. No tears, no wet lashes." Polygon as 7, a little higher on the chest. If the edit drifts outside the mask,
   redraw it as a single 9:16 image in the chat with `ots2` uploaded ("the same picture, same camera").
9. `p2s7-ots2-press-up` (base `p2s7-ots2-press`, FACE ONLY): "The same picture, only her eyes change: they lift to look
   straight at him, shining with catch-lights, lips still pressed, no smile, no tears."
10. `p2s7-pov-thumb` (base `p2s7-pov-front`, HAND ONLY): v2's method: "The same picture, only one thumb moves: it now
    rests on the blank card face at the marked point; the rest of the hand the same." The builder marks the drawn boy's
    face point (after compositing) on the upload; paste the changed hand region only.
11. `p2s7-palm-close2` (base `p2s7-palm-close`, HER RIGHT HAND + HIS FACE): "The same picture, only two things change:
    her thumb has moved a little along his cheek toward his ear (one tender stroke), and his face shows a small shy
    smile, eyes still lowered, no tears." Polygon over her right hand and his face only.

#### Mouth grid (1)

`p2s7-ots2`: `scripts/align_mouths.py crop` on the face box (measured on the new panel), then the ChatGPT mouth grid in
the edits chat: "four versions of this same face in a 2x2 grid, only the mouth changes: closed, slightly open, open, a
little more open (never wide); the moved tender face, shining eyes and soft brows kept exactly", then `cut`. Box and
centre in ART-MAP.

**Gate before scenes:** a separate checker judges framing on `two-step`, `two-give`, `palm-close`, `ots2`, `ots2-offer`
(each person about half the height or less, room above and both sides; inserts exempt). Full-size checks: he is LEFT and
she is RIGHT in every two-shot and over-the-shoulder; his shoulder at the LEFT edge in `ots2` and `ots2-offer`; her braid
over her LEFT shoulder and the same dupatta drape as `door`; card state per "The space" (TIED in `two-step`, `two-give`,
`ots2`, `ots2-offer`, `pov-front`, `hide`; LOOSE in `pov-open`, `ots2-press`, `palm-close`); his torso visible behind the
card in both POVs and no lap; five fingers on every hand; both headphone cups on his neck; every card face and page
blank; no tears or cheek dots. Every edit diffed against its base.

## Builder notes

- `make_s7.py`: v3 shots are written directly in v3 scene time (no X() shift table for the new part); the opening (shots
  1 to 5) keeps v2's code with the shot 5 origin travel. `FOLEY` per the sound list; clock grid re-phased to whole seconds.
- Hard swaps where start == end (v2 convention); the two dissolves (`ots2-offer-hb`, `palm-close2`) are face/hand only.
- `scripts/check_framing.py` must pass (no scale over 1.10 anywhere; the inside insert no longer needs 1.20 to 1.24).

## Decisions for the producer

1. Handover is AFTER "Happy birthday... Mummy" and BEFORE "Thank you, thank you beta!": he holds it out as he says it
   (over her moved face, his hands and the card in frame); she takes it in the two-shot as her soft laugh starts (the
   smile comes up there, motivated by the laugh); then the bright thank-you on her face with the card closed in her
   hands. The thank-you answers the wish and the card at once. Her bright face is the mask; the card breaks it (21),
   she holds back tears (25), and the palm smile is the quiet true one.
2. He stays mid-hall (about 1.5 m) for the whole dialogue: it is where `stepback` put him and the distance is the
   story (he cannot come close until he is caught). He walks up in ONE new side two-shot right after he looks up.
3. The approved audio (take F1) is used exactly as approved, no re-spacing: the step fits between his look-up and
   "Happy" (his breath plays over it), the handover fills the 0.98 s after "Mummy." plus her 0.26 s laugh.
4. The card closes between the inside insert and her face (shot 25): she presses it to her chest. This replaces v2's
   "reading" face over an open card, which would need the crayon front composited into a small over-the-shoulder.
5. 20 new art items (8 panels in two grids, 11 edits, 1 mouth grid); 12 reused panels; 15 retired.
