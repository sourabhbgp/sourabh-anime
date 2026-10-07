# S7 review 3 (strict, fresh eyes): render `render/s7-v4.mp4` (52.67 s) and the join `out/p2-s1-s7.mp4` (S7 from 110.45 s)

Reviewer: fresh-eyes agent, 2026-10-06. Method: I detected the cuts (all 25 cuts land on the v3 table to within one
frame). I pulled full-size frames 0.04 s either side of every cut and every hard swap, plus 2 fps from 31.0 to 52.5, and
cropped faces, hands, the thumb and the card. I took a 10 fps mouth strip of the reply. I ran a per-shot
frame-difference scan for stillness. On audio I measured stereo sample peak, 20 ms speech RMS per line, 0.25 s RMS of
the mix and the music stem, exact sound onsets from 30 s on, a second-difference click scan at every cut and at the
S5/S7 join, and the knock decay. Frames are in the scratchpad
`/private/tmp/claude-501/-Users-sourabh-Desktop-instagram-brand/c0368011-0d92-43ac-941a-622853939c72/scratchpad/r3/`
(called `R3/` below): `pair/<cut>.jpg` puts the frame before and after each cut side by side, `card/<t>.png` is a
full-size frame, and `cardsheet.jpg` is the 2 fps sheet for 31 to 52.5.

## Score: 7.5 / 10

v4 is clearly better than v2. After the handover the card is in her hands in every shot, and every face shot of her is
at arm's length over his shoulder. The reading face really holds back tears. The audio items from review 2 are all
fixed: the S5/S7 join is clean, there is exactly 1.5 s between ticks, the knocks have a wooden body, and "Happy
birthday" is no longer the loudest line.

It is not yet "happy to post". Four problems remain:
1. The payoff palm still hides his face, so his shy smile never shows.
2. The door and mum-hand panels still disagree on the dupatta, the hand and the door leaf. The plan said this was fixed.
3. The handover is chopped into four cuts in 3.8 s, and the card changes shape between angles.
4. The recognition face reads as alarm.

## Sourabh's v2 feedback, item by item

| # | Item | Status in v4 |
|---|---|---|
| 1 | Stay close in one space after the handover | FIXED from 31.3 on: two-shot, then over-the-shoulder at arm's length, then the POVs with his torso behind the card, then a two-shot again. Nobody is ever far away again. Leftover: the walk-up is a jump cut (issue 3) |
| 2 | She notices the hidden card before asking | DONE: concern 24.6, tease 25.89, eyes drop 26.55, `hide` insert 27.3, question 28.37. The eye drop is small at phone size (face about 150 px) but the insert carries it |
| 3 | Her reply before the card opens | DONE: "Thank you, thank you beta!" 35.17 to 37.17 on `ots2`, card closed and tied in her hands. The level is hot (issue 5) |
| 4 | Frames not aligning around the card opening | MOSTLY FIXED: ribbon tied, then sliding (43.07), then loose (44.17, 47.07, 49.27). Card always in her hands, closed or open as planned. Left: the card's shape and thickness change (issue 3) |
| 5a | Palm too small | PARTLY: her face is about 180 to 200 px now (v2: 100), but the frame is knees-up, not the planned waist-up, and his face is covered (issue 1) |
| 5b | Reading face holds back tears | FIXED (`ots2-press` 47.07: lids low, lips pressed, inner brows up, chin tight, no smile) |
| 5c | "Happy birthday" -4 dB | FIXED: 20 ms speech RMS -11.8 dB against his earlier lines at -11.4 and -12.1 |
| 5d | Click at the S5/S7 join | FIXED: second difference at most 0.003 from 110.30 to 110.60, no step |
| 5e | Card-open sound quieter | Overdone: now inaudible (issue 7) |
| 5f | Recognition silence 1.5 s | FIXED: ticks at 39.358 and 40.858, digital zero between them. But see issue 6 |
| 5g | Concern face held about 1.3 s | FIXED: 24.60 to 25.89 |
| 5h | Knock body | FIXED: about 200 ms decay (-30, -38, -47, -56 dB in 50 ms steps) |
| 5i | Push onto the door, braid silhouette | Done, as planned |
| 5j | Slow the push on him at 21.8 | FIXED: the frame difference on that shot is now ordinary (2.5) |

## Geography across every cut (as rendered)

| Cut | From -> To | Him | Her | Card | Hands / dupatta / braid / headphones | Verdict |
|---|---|---|---|---|---|---|
| 1.20 to 5.90 | clock, knock, pillow, dupatta, stepback | at the door, then mid-hall | in her room | behind his back | as v2 | OK |
| 8.90 | stepback -> door | mid-hall, off left | threshold | - | `door`: her RIGHT hand crosses her body to the door LEAF edge; dupatta over ONE shoulder (her right), one end down her front; braid screen right | OK |
| 11.90 | door -> mum-hand | off left | same place | - | `mum-hand`: her LEFT hand on the door JAMB, no door leaf at all, dupatta now a SHAWL over BOTH shoulders in a U | **JUMP** (issue 2) |
| 15.07, 17.37, 21.77, 22.97 | mum-hand <-> him | mid-hall, card at his screen-left hip, headphones on neck | threshold | behind back | as above | OK (known cheat of the reverse) |
| 24.60 | mum-hand -> door-concern | off left | threshold | - | shawl drape and left hand on the jamb -> one-shoulder drape and right hand on the leaf, and the leaf reappears | **JUMP** (issue 2) |
| 25.89, 26.55 | concern -> tease -> notice | off left | face and eyes only | - | no head jump | OK |
| 27.30 | notice -> hide | his card at screen-left hip | (her view) | red-gold, tied | rug behind him at screen LEFT; in `him` it is at screen RIGHT | minor (issue 9) |
| 28.37, 30.30, 30.70 | hide -> tease -> him -> him-up | mid-hall, about 1.5 m | threshold | behind back | OK | OK |
| 31.30 | him-up -> two-step | now at arm's length, feet planted, card in both hands at his waist | threshold edge, left hand up on the door at the frame edge, shawl drape | thick flat landscape box, ribbon tied | headphones on neck | jump cut: about 1 m of travel with no motion in the new panel (issue 3) |
| 32.47 | two-step -> ots2-offer | shoulder and head at left edge | facing us, hands at her sides | held out at her waist, now a square card with a thick edge | OK | OK as a cut; card shape changes (issue 3) |
| 34.00 | offer-hb -> two-give | arm's length, screen left | in front of the doorway, four hands on the card | flat landscape again | OK | OK, but this is the 3rd cut in 2.7 s (issue 3) |
| 35.10 | two-give -> ots2 | shoulder at left | card upright at lower chest, both hands | thin portrait card, red-gold back, tied | braid screen right, shawl | OK, smile carries over |
| 37.45 | ots2 -> ots2-down | - | face only | same | - | OK |
| 38.17 | ots2-down -> pov-front | torso, arms at his sides, headphones at top, slides | (her view) | front, tied band and bow, thumbs on the edges | bangles both wrists | OK, good eyeline |
| 39.37 | pov-front -> recog | shoulder at left | eyes down | same as 35.1 | - | OK |
| 41.57 | recog -> pov-thumb | torso | (her view) | thumb on the drawn boy's mouth and chin | - | OK (the thumb moved off screen) |
| 43.07 | pov-thumb -> untie | shoulder at left | right fingers pull the ribbon | closed, ribbon sliding | - | OK |
| 44.17 | untie -> pov-open | torso | (her view) | open, ribbon loose over both hands | - | OK |
| 47.07 | pov-open -> press | shoulder at left | lids low | closed, flat to her chest, ribbon loose | both hands spread | OK |
| 48.25 | press -> press-up | - | eyes lift | same | - | OK |
| 49.27 | press-up -> palm-close | arm's length, screen left, head bowed | in front of the doorway, right palm on his cheek | closed, left hand at her chest, ribbon hanging | braid screen right, shawl, cup on his neck | OK, but the framing gets WIDER (knees-up), against the plan's "closer, never wider" (issue 1) |

He is always left and she is always right. His headphones are on his neck in every panel, and her braid is on her left
shoulder in every panel. No tears anywhere.

## Issues, ranked by severity

### 1. HIGH: the palm hides his face, and it is wider than planned (49.27 to 52.65)
Her right hand covers the whole camera-side half of his face, from jaw to cheekbone. All that is visible of him is hair,
one ear and one downcast eye (`R3/hisface.jpg`). Pose 2's shy smile (the dissolve at 50.95) cannot be seen at any size;
the only visible change is that her fingers move. Her hand comes up from under his jaw onto his NEAR cheek, which also
looks awkward.

The panel is also knees-up, so her face is about 180 to 200 px wide even at the end of the push. The cut from the close
`ots2-press-up` to this framing is wider, not closer. It is the last image of the peak, and a phone viewer gets her
smile only at small size and never sees him.

**Fix:** redraw `palm-close` (and the `palm-close2` edit) truly waist-up, each about half the frame height. Turn him a
little toward the camera, 3/4, with her palm on his FAR cheek, so her arm passes behind his jaw line and his eyes,
mouth and the later small smile stay visible. Frames: `R3/card/49.50.png`, `R3/card/52.50.png`, `R3/palm.jpg`,
`R3/pair/49.266667.jpg`.

### 2. MEDIUM-HIGH: `door` vs `mum-hand`: dupatta, hand and door leaf jump on every cut (11.90, 24.60; also every door-family to mum cut)
The plan (v3 item 6) says the `mum-hand` edit copies `door`'s hand. As rendered it does not:
- In `door`, `door-concern`, `door-tease` and `door-notice`, her RIGHT hand crosses her body to the edge of an open door
  leaf, and the dupatta is over her right shoulder only.
- In `mum-hand`, her LEFT hand rests on the jamb, the door leaf is gone (an empty doorway), and the dupatta is a shawl
  round both shoulders.

This is the exact kind of pose jump Sourabh called out, and it happens twice in plain view. The shawl drape is the one
used from 31.3 to the end, so the door family is the odd one out.

**Fix:** one body-region edit on `door` (dupatta to the shawl drape, same border). Re-lay the concern, tease and notice
head edits on top of it, since they share the body. Then make `mum-hand` show the door leaf, with the hand that is on
the door in `door`. Or, cheaper but weaker, edit `mum-hand` to `door`'s drape, hand and leaf, and accept the drape
change at the 31.3 time cut. Frames: `R3/pair/11.9.jpg`, `R3/pair/24.6.jpg`, `R3/door_mum.jpg`.

### 3. MEDIUM: the handover is choppy, and the card changes shape between angles (30.70 to 35.10)
- Him-up, then two-step, then offer, then two-give, then ots2: 4 cuts in 3.8 s, swinging side, over-the-shoulder, side,
  over-the-shoulder in the quiet mode.
- The walk is a jump cut: in `two-step` he already stands planted at arm's length, with no mid-step weight shift.
- The card reads as a thick flat landscape gift box in `two-step` and `two-give`, a square card with a thick edge in
  `ots2-offer`, then a thin portrait card in `ots2` and the POVs.

**Fix:** keep the camera behind his shoulder from 32.47 to 38.15. Replace `two-give` with an `ots2-take` edit of
`ots2-offer`: hands and card only, with her hands now on the card. Hard-swap or hand-dissolve to it at 34.0. That saves
two angle changes, and the take happens in the same frame. Start `two-step` 0.2 s earlier (him-up held 0.4 s) and hold
it to 32.6, so the step and the scuff read. Edit the card in `two-step` and `offer` to the thin portrait card of `ots2`.
Frames: `R3/pair/31.3.jpg`, `R3/pair/32.466667.jpg`, `R3/pair/34.jpg`, `R3/card/32.00.png`.

### 4. MEDIUM: the recognition face reads as alarm, not being moved (39.37 to 41.57)
`ots2-recog` has very wide round eyes, brows high, and the mouth open far enough to show teeth. At phone size it reads
"oh no", like she found something wrong, which breaks the arc from bright to moved to holding back.

**Fix:** a softer face edit from `ots2`: eyes only a little widened and starting to shine, inner brows up, lips just
parted (no teeth), the jaw a little slack. Frame: `R3/faces1.jpg` (2nd face), `R3/card/40.00.png`.

### 5. MEDIUM-LOW: the reply is the loudest line in the scene (35.17 to 37.17)
20 ms speech RMS is -10.6 dB, against her other lines at -12.1 to -14.0 ("koi baat" -13.1, "Achha" -14.0, "peeche"
-12.1). The 0.25 s window at 36.25 is -8.2 dB, the hottest moment in S7. After 1.2 s of near silence it jumps out.
Bright is right, loud is not.

**Fix:** -2 dB gain on 34.61 to 37.38 in `mix.sh`, gain only.

### 6. LOW-MEDIUM: the "one silence" has nothing around it to contrast with (37.43 to 44.42)
From the end of "beta!" to the piano entry, the mix is digital zero apart from 70 to 90 ms clock ticks, about 7 s of
dead air. The planned 1.5 s silence is just one missing tick inside it, so it does not register as an event. On a phone,
dead digital zero can also read as an audio dropout.

**Fix (keep the no-hum rule):** put the faintest sustained piano or string note under `pov-front` (38.15 to 39.35, about
-40 dB), and cut it dead together with the clock on the 39.35 cut. Then the silence is a stop, not more of the same. Or
raise the clock ticks 3 dB before 39.35 so their absence is felt.

### 7. LOW: the card opening is inaudible (44.20)
The `paper-open` peak in the render is -59.5 dBFS at 44.208, under nothing, and the piano enters at 44.42. Review 2
asked for quieter, not gone. **Fix:** gain 0.04 to about 0.08, keep the 3.5 kHz low-pass, and check the peak stays
about 6 dB over the piano RMS that follows.

### 8. LOW: the piano starts abruptly on the inside (44.25 to 44.50)
The music stem goes from -60 to -30 dB RMS in 0.25 s, from dead silence. **Fix:** a 0.6 s sine fade-in from 44.15.
For the record, the palm rise is real but late: -24 at 49.25, back to -28 to -31 by 49.75 to 50.5, then -19 to -23 from
50.75. Optional: start the rise 0.3 s earlier so it builds through the first touch instead of dipping.

### 9. LOW: the `hide` insert does not really hide (27.30 to 28.37)
His right hand holds the card at his side with most of it in view, and the rug sits at screen left behind him, while in
`him` it is at screen right. It reads, but "pressing it further out of sight" is not what is drawn. **Fix (optional):**
mirror nothing; re-edit the hand so only the corner and bow show past his hip, and remove the rug. Frame:
`R3/pair/27.3.jpg`.

### 10. LOW: the inside lettering sits against the left border (44.17 to 47.07)
The text is readable ("MUMY" cap height about 55 px at mid-push), but the block hugs the left page's red border ("S" of
SOURABH about 10 px from it). The right page is blank and the composition looks off-centre. **Fix:** move the block
about 40 px right and 20 px down, centred on the left page. Frame: `R3/card/45.50.png`.

## Checked and fine
- **Nothing still:** every shot has motion from start to end (minimum frame difference 0.34, no static steps). Nothing
  cut out of a panel moves on its own. No background warping seen.
- **Lip flap:** the reply flaps inside the words (10 fps strip `R3/mouth_ty.jpg`) and closes in the 35.91 to 36.17 gap.
  No flap on the laugh (two-give), on "Happy birthday" (her face, his line), or on any silent panel. The smiling mouth
  set keeps the face.
- **Faces:** the thank-you face is a real warm smile with catch-lights, a little sleepy-soft rather than beaming. Press
  (47.07) and press-up (48.25) hold back tears exactly as briefed. The palm smile (hers) is the quiet true one. He is
  ashamed in every panel. No tears anywhere.
- **Card front composite:** it sits flat in her hands with consistent light, and the drawing is identical between
  `pov-front` and `pov-thumb`. No pale seam around the thumb or the lower-left forearm at full size (`R3/thumb_crop.jpg`).
  The thumb lands on the drawn boy's mouth and chin rather than his whole face; acceptable.
- **S5 to S7 seam:** the hard cut from S5's finished card to the clock is clean, the music has no click, and the card
  design matches S5 (band, bow, gift strip, inside lettering).
- **Loudness:** S7 true peak -2.0 dBFS (stereo sample peak -1.83). No clicks at any cut (second difference at cuts within
  the local 99th percentile, apart from speech and tick onsets).
- **Safe zone and text:** only the card's own lettering is on screen. No stickers, no em-dashes.

## Pacing
The opening to the question (0 to 30.3) is well paced, and the notice beat adds a real turn. The handover (31.3 to 35.1)
is the only rushed stretch (issue 3). The card section alternates face and insert at a good rhythm. The press (2.2 s)
lands. The palm's 3.4 s is long enough, but it is spent on a face we cannot see (issue 1). On a phone, the emotion
peaks at the press face and then flattens at the palm instead of releasing. Fixing issues 1 to 4 should put this at
8.5 or above.
