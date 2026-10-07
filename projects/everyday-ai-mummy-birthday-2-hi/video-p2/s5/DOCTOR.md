# S5 v2 scene doctor (2026-10-07)

Render checked: `render/s5-v2.mp4` (617 frames, 20.57 s). Joined reel `out/p2-full-v2.mp4` as re-joined 16:55 (S1 v13
draft9 399 f, S2 v7 315 f, S3 v7 462 f, S4 v5 699 f): **S5 = 62.50 to 83.07 s**, S6 (draft5) 83.07 to 92.27. All times
below are S5 scene time unless marked "reel". Frames: scratchpad `s5-doctor/q/` (every 0.25 s, full size), `sc/`
(scene cuts plus the 16.85 / 17.85 swaps and every cut edge), `join/` (1 s either side of both joins). Contact sheet:
`doctor-sheet.jpg` (every 0.25 s, time on each). Levels: per 100 ms and 400 ms from the join's own stems
(`out/join-tmp-v2/music.wav`, `pre.wav` at G1 14.9 dB), before the join's final X gain.

Shots as rendered: hp 0.00 / w1 1.30 / cam1 4.15 / w2 6.40 / cam2 7.55 / l 9.75 / cam3 12.40 / cut 15.55 / cp 16.35
(swap 16.85) / cpb 17.35 (swap 17.85) / side 18.35 to 20.57.

## (a) Broken images (17)

| # | Time | Panel | What is wrong |
|---|---|---|---|
| 1 | 15.55-16.35 | `p2s5-cut-land` | **Two rectangles.** A black landscape outline sits over a second, larger pale PORTRAIT piece whose edges carry on below it (ART-MAP admits "a faint lighter tone of the old piece is still visible"; at full size it is a whole second shape). Reads as a glitch. Worst image in the scene |
| 2 | 15.55-16.35 | `p2s5-cut-land` | Scissors do not cut: the blade lies ON the paper at the outline's corner, no slit, no curl, no paper either side of the blades. The right hand shows only a thumb and a sliver of finger round the red handle |
| 3 | 15.55-16.35 | `p2s5-cut-land` | Pushed to 1.18-1.24: upscaled soft, plus the brightest, most daylight-coloured panel in a night scene (jump from the dark POV before it) |
| 4 | 4.15-15.55 (7.6 s) | `p2s5-camview` in the POV | **No hand holds the phone.** It floats and tilts in the dark like a sticker. A POV "from his eyes" needs his hand on it |
| 5 | 4.15-15.55 | `p2s5-camview` | The feed is a photographic ChatGPT render (real rug pile, photo lighting), not our cel style: the "STYLE RISK" in the storyboard happened. Next to `whisper` it reads foreign |
| 6 | 12.40-15.55 | POV orb | The orb (and its glow) sits over the boy's legs and the grass exactly on "wahi is card ki jaan hogi", the line that is about the drawing |
| 7 | 4.15-4.40, 7.55-9.75 | POV feed | 2.4 s on a blank cream page (cam2): an almost empty screen while ChatGPT gives the key instruction. A still frame by another name |
| 8 | 16.35-16.85 | `p2s5-copy-0` | The pen pile above his right hand: the pink and black pens run into his knuckles and the pen caps double at the old crop seam (ART-MAP: "pen caps double at y 560 to 590") |
| 9 | 16.35-17.35 | `p2s5-copy-0/-1` | New card is a different SHAPE from the old one (about 1.6 : 1 against the old 1.3 : 1 on screen) and sits INSIDE the wedding card's red-gold frame, so it reads as drawn on the uncut wedding card, not a cut piece |
| 10 | 16.35-16.85 | `p2s5-copy-0` | Lettering "Happy Bir" breaks off under his fingers in a hard soft-edged mask (the composite under the hand, no shadow) |
| 11 | 17.35-18.35 | `p2s5-copy-b-0/-1` | Pink pen in his hand AND a pink pen still in the row of five: two pink pens |
| 12 | 16.35-18.35 | copy panels | Old card lies flat and overlaps the wedding card; storyboard says propped. With his left hand also flat on the rug, he copies looking down at two flat sheets; fine physically, but the "side by side copy" read is weak |
| 13 | 18.35-20.57 | `p2s5-side-v2` | Scraps are red-gold TRIANGLES. A rectangle cut from the cream inside leaves a frame with a hole, not triangles. Same triangles already lie on the rug in the cut shot BEFORE anything is cut (see d) |
| 14 | 18.35-20.57 | `p2s5-side-v2` | New card is crisper and cleaner than the child's (sketch pen reads neater, not "a bit wobblier"): the payoff "grown-up copy" does not read; it reads as a reprint |
| 15 | 9.75-12.40 | `p2s5-listen` | Hand "on the ear cup" is a lazy head-lean: fingers buried in hair behind the cup, elbow out; and a cloche on the desk at right (the S6 plate, too early) |
| 16 | 0.00-1.30 | `p2s5-hpon` | Cups are already on the ears in the first frame (pressing, not lifting), so the "puts them on" beat has no action; with the 1.03-1.05 push only, it reads as a held still |
| 17 | 0.00-15.55 | `hpon`, `whisper`, `listen` | His "things" are not on the rug: in front of him only the box, lid, boat, elephant, pen tin far right. The camera then shows an open wedding card, five loose pens and the old card on the rug that the wide shots never show |

Hands and physics, per panel:

| Panel | Who holds what, how | Would it work |
|---|---|---|
| `hpon` | both hands at the cups, phone face down in lap | yes, but no lift motion (cups already on) |
| `whisper` | right hand holds the phone upright under his chin, screen to him; left hand on his knee | yes (a voice-mode whisper) |
| POV (`camview`) | nobody: the phone floats | **no**: needs his right hand round the phone, thumb on the edge, camera pointed down at the rug |
| `listen` | right hand holds the phone low over his lap; left hand at the head behind the cup | phone yes; the head hand reads as tired, not listening |
| `cut-land` | left thumb pins the page, right hand works scissors | **no**: blade on top of the paper, two outlines, no cut line |
| `copy-0/-1` | right hand: yellow pen tip at the new card's top left; left hand flat on the rug touching the card's lower edge | half: the left hand is not holding the card still (it is on the rug), pen pile merges into the right hand |
| `copy-b-0/-1` | right hand: pink pen at the lower right; left hand as before | pen yes; duplicate pink pen in the row |
| `side-v2` | no hands | yes, but scraps impossible and cards differ in finish |

## (b) Expressions that do not match

1. 1.30-4.15 and 6.40-7.55 `whisper`: wide-eyed, brows up, mouth open in an "o": startled or shocked, not a determined
   quiet ask. Sits OK on "ek ghanta bacha hai", wrong on "ye dekho, mere paas bas ye hai" (resigned) and "Kya banaun?"
   (pleading, hopeful). One face for three moods.
2. 9.75-12.40 `listen`: a settled, almost smug smile while ChatGPT is still mid-instruction ("aur bachpan wali wahi
   drawing..."): the hope has not landed yet, and S5 is still the sad block. Should be listening hard, eyes softening,
   the smile only starting at the end.
3. 0.00-1.30 `hpon`: face set and quiet: right, keep.
4. The montage has no face at all (5 s of hands): the emotional turn (he can do this) is never on his face. One face
   insert (focused, lip bitten, then a small breath of relief) is missing.

## (c) Music and sound

Bed per 400 ms (music stem dBFS, reel offset 62.50 subtracted):

```
S4 -4.0..-1.4  -26 -24 -23 -20 -18 -18 -20 -18 -17 -17 -18 -20 -20 -21
S5  0.0..2.6   -21 -21 -25 -27 -28 -28 -28 -27 -26 -24 -24 -26 -26 -25
    7.2..10.0  -28 -29 -28 -27 -25 -23 -24 -26 -27 -28 -28 -26 -26 -25 -25
    14.0..15.4 -27 -28 -29 -30 -31 -32 -33 -33
    15.6..18.2 -32 -31 -30 -28 -26 -25 -21 -20 -20 -19 -18 -17 -17 -18
    18.4..20.6 -19 -21 -22 -23 -25 -26 -27 -23 -21 -24 -22 -21
S6  20.8..26.4 -23 -25 -27 -29 -27 -26 ... -24 -24 -26 -28 -30 -31 -33 -35 -37 -38 -39 -41 -47 | -inf (26.1 = S6 5.53)
```

Integrated (LUFS): S4 last 3 s music -21.0 | S5 hp-on -26.0 | under whisper -26.0 | under ChatGPT -27.4 | montage and
close -21.9 | S6 first 3 s -26.7. Dialogue (G1 applied): whisper -14.0, ChatGPT -11.4. Montage foley -44.4.

1. **0.4-1.2: the bed drops 7 dB** (-21 to -28) in the first second of S5, while nothing is said (the whisper starts
   1.57). `music.py` EASE starts the duck at 0.25 and reaches WD -7 by 1.30, stacked on a quiet stretch of the source.
   Heard as "the music goes" right at the cut.
2. **14.6-15.6: the bed sinks to -33** (a quiet bar in both files under the duck) exactly on "wahi is card ki jaan
   hogi", then **+16 dB in 2.4 s** (-33 at 15.4 to -17 at 17.8) as the LIFT and a loud source bar coincide. Heard as
   "the music comes in out of nowhere".
3. 18.4-19.6: falls again 10 dB (-17 to -27) inside the 2.2 s close-up, then back to -21 at 20.0: a pump on the payoff.
4. S5 to S6: S6 EASE pulls -4 dB over its first second right after S5's lift (the lift is undone in 1 s), then from S6
   4.10 the bed falls 17 dB in 2 s (-24 to -41) before the clang cut at S6 5.50 (reel 88.6). The dead stop is designed
   (the clang), but the long fade before it makes the music "go away" before the hit, so the hit loses its edge.
5. The "hope lift" is only +4 dB on paper and moves with source dynamics: montage -21.9 LUFS against -22 to -21 at
   the end of S4, i.e. no new colour. The bed is the same sad strings and piano from S2 to S6; nothing changes when
   the story turns from sad to hope.
6. Standalone render `s5-v2.mp4`: the bed starts at full level on frame 0 (-26 dBFS in the first 100 ms) and ends at
   -26 with a 10 ms cut: reviewed alone, the music literally switches on and off.
7. Montage foley is inaudible (per-cue numbers taken against the pre-16:55 S5 bed; the integrated -44.4 LUFS is from the
   current join): pen squeaks peak -29 dBFS (RMS -44) under a -20 dBFS bed; the one snip -19 peak. The
   montage plays as a silent slideshow with music. Camera UI tick -60 RMS: inaudible (fine, but it is doing nothing).
8. Clock ticks at -56 RMS under the hp-on: inaudible; OK as intended (headphones on).
9. Dialogue: ChatGPT is 2.6 LU louder than his whisper although it is "in his headphones": acceptable, keep; speech to
   music 12 to 16 LU, clear.

## (d) Continuity jumps

1. **S4 to S5 (reel 62.50)**: S4 ends wider, him holding the old card OPEN like a folded booklet (CARD REWORK says one
   flat sheet) and the phone; S5 opens tighter, the card gone, the phone face down in his lap. The room is a different
   drawing (S4: lamp and desk next to him, box left of centre; S5: door centred behind him). **Headphones pop**: reel 62.433 cups on his NECK, 62.50
   both cups already ON his ears with his hands on them (see (a) #16): the jump the storyboard meant to remove is now a
   one-frame pop at the join.
2. The old card: held (S4) -> not on the rug (hp, whisper, listen) -> on the rug in the camera feed -> flat next to the
   wedding card (copy) -> side by side (side). Never shown being put down.
3. The wedding card design changes in every shot: feed = cream inside with a thin red line; cut = thick red floral
   frame inside; copy = red-gold frame round the cream piece; side = closed, red-gold top. One card, four looks.
4. Pens: feed = 5 loose (yellow red blue green pink); wide shots = pens in a tin, far right; copy = row of red blue
   green pink black + yellow in hand (6); copy-b = 5 in the row incl. pink + pink in hand; side = red blue green pink
   black, no yellow.
5. Scraps: red triangles already on the rug in the cut shot before the first snip; triangles again in side.
6. New card: sits in the wedding card's frame (copy) -> loose separate piece (side); size and aspect change between
   copy and side.
7. Ribbon roll and gift paper pile visible in copy and side (retired by the CARD REWORK; tolerated, but they pull the
   eye in the close-up).
8. S5 to S6 (reel 83.07): headphones ON (S5, last seen 15.55) to on his NECK (S6), card on the rug to card in his
   hand behind his back, sitting to standing at the desk with the plate. A time jump with no bridge; acceptable as a
   cut only if S5's last image is a beat of him taking the headphones off or picking the card up.
9. `listen` desk carries the cloche (S6's plate) that the `whisper` desk does not.

## (e) Pacing against part 1

Part 1 (`final-instagram-c.mp4`, 140.8 s): about 48 cuts, median shot about 2.5 s, montage cuts no shorter than about
1.2 s except comic beats (0.3 to 0.5 s). S5: 11 shots, average 1.9 s, but badly balanced:
- 0 to 15.55 (talk): 7 shots, of which **7.6 s are the same floating phone** in three inserts (cam1 2.25, cam2 2.20,
  cam3 3.15). Slow: the same picture three times, two of them close to static.
- 15.55 to 18.35 (the whole making): 2.8 s for the cut and both drawing shots, 0.8 / 1.0 / 1.0 with hard state swaps
  every 0.5 s. Rushed: no single action is completed on screen, and the creator called exactly this part broken.
- Close 2.2 s: right length.
Net: slow middle, rushed end. Move about 2.5 s from the POV to the making.

## (f) REBUILD PLAN

Keep: the approved audio (LEAD 1.30, untouched), `p2s5-hpon`, `p2s5-whisper` (+ mouths), the phone UI code, the card
assets (`card-old-aged.png`, `card-new*.png`). Retire: `p2s5-cut-land`, `p2s5-copy-0/-1`, `p2s5-copy-b-0/-1`,
`p2s5-camview` (photo feed), `p2s5-side-v2`, `p2s5-listen` (after redraw). Candidates for the "one or two frames" he
wants out: the cut shot 15.55-16.35 (#1, #2) and the blank-page POV 7.55-9.75 (#7); both are gone in this plan.

### Shot list (22.00 s, S5 grows 1.43 s: the 16:55 join is 5222 frames = 174.07 s, 5.9 s UNDER 3:00, so the making gets the time)

| # | Start | End | Panel | Action | Move |
|---|---|---|---|---|---|
| 1 | 0.00 | 1.30 | `p2s5-hpon` FIX (mid-lift + things on rug) | first frame: cups at his jaw, hands lifting (matches S4's neck position); they settle on his ears by 0.9 via a hard swap to the current `hpon`; eyes down at his things laid out in front: open wedding card, pens, old card flat | 1.03 to 1.06 |
| 2 | 1.30 | 4.15 | `p2s5-whisper` FIX (same rug) | "Mummy ka birthday hai, ek ghanta bacha hai..." | 1.03 to 1.06 |
| 3 | 4.15 | 6.40 | NEW `p2s5-pov-hand` + NEW `p2s5-camfeed` (cel) | his hand holds the phone over the rug; "ye dekho...": the feed pans wedding card -> pens -> old card | frame 1.00 to 1.03, feed pan as now |
| 4 | 6.40 | 7.55 | `p2s5-whisper` | "Kya banaun?" | 1.06 to 1.08 |
| 5 | 7.55 | 9.75 | NEW `p2s5-listen2` | ChatGPT: "Shaadi card ka safed hissa lo": he listens hard, hand pressing the cup, phone low; eyes go to the wedding card on the rug | 1.03 to 1.06 |
| 6 | 9.75 | 12.40 | POV (as 3) | "aur bachpan wali wahi drawing...": the feed moves from the cream page to the OLD CARD (the instruction is now on screen) | feed pan |
| 7 | 12.40 | 14.20 | POV (as 3) | "Perfect nahi chahiye...": in on the drawn boy and Mummy; orb shrinks to the bottom edge (no glow over the drawing) | feed 1.50 to 1.65 |
| 8 | 14.20 | 15.55 | `p2s5-listen2` FIX face (small smile lands, breath) | "wahi is card ki jaan hogi": the smile arrives here, phone lowered, he reaches for the scissors | 1.06 to 1.08 |
| 9 | 15.55 | 17.05 | NEW `p2s5-cut2` | scissors mid-cut along a pencil rectangle in the cream inside, a cut slit visible, offcut lifting | 1.00 to 1.04 |
| 10 | 17.05 | 18.75 | NEW `p2s5-draw-a` | old card PROPPED against the box, new piece in front (same size), yellow pen: sun done, heart next (one swap at 17.90) | 1.00 to 1.04 |
| 11 | 18.75 | 19.95 | NEW `p2s5-draw-b` | pink pen colouring Mummy's saree, boy done | 1.03 to 1.06 |
| 12 | 19.95 | 22.00 | NEW `p2s5-side2` | the two cards side by side, his fingertips just letting go of the new one (the last touch); hold | 1.00 to 1.05 |

Pacing: 1.3 / 2.85 / 2.25 / 1.15 / 2.2 / 2.65 / 1.8 / 1.35 then the making 1.5 / 1.7 / 1.2 / 2.05. POV total 6.7 s
in two shots (was 7.6 in three); the making 4.4 s plus the close 2.05 (was 2.8 plus 2.2). Every making shot is at or
above part 1's montage floor (about 1.2 s). The reel goes 174.07 to 175.50 s.

### New images: 3 ChatGPT images (2 grids of 4 full panels, 1 small-fix sheet)

Art chat in Sourabh's Chrome, fresh chat, references attached as named. Style line for every prompt: "Same cartoon
style, same boy (navy t-shirt, grey track pants with white side stripes, black over-ear headphones), same night room
lit by one warm desk lamp and cool blue window light. Vertical 9:16 panels in a 2x2 grid, thin white gutters. No text,
letters or numbers anywhere. Five fingers on every hand."

**Grid S5-A (the making)**. References: `p2s5-whisper.png` (boy, room), `p2s5-cut.png` (rug, box, elephant),
`brand/characters/beta-class2-photo.png` (card shape only).
- TL `p2s5-cut2`: "Top-down close view of his two hands on the patterned rug. An opened Indian wedding card: red with
  gold print outside, the inside page plain cream with a thin red-gold line border. A faint pencil rectangle, wider
  than tall, is drawn on the cream page. His right hand holds red scissors with the blades INSIDE the paper, halfway
  along the top line of the rectangle, a visible cut slit behind the blades; his left hand holds the card's left edge
  flat. No scraps on the rug yet. Lamp light from the top right."
- TR `p2s5-draw-a`: "Top-down, same rug. A small plain white card (wider than tall) is propped upright against the
  side of the red box at the top. In front of it, flat on the rug, a separate cream rectangle of the SAME size and
  shape (cut from the wedding card; the wedding card with a rectangular hole lies to the right). His right hand holds an
  uncapped YELLOW sketch pen with its tip near the cream card's upper left; his left fingertips hold the cream card's
  lower left corner still. Four more sketch pens (red, blue, green, pink) and a black one lie in a loose row at the
  bottom left. Both cards BLANK."
- BL `p2s5-draw-b`: "Exactly the same view, the same propped card and the same cream card in the same places; his right
  hand now holds an uncapped PINK sketch pen with the tip at the cream card's lower right; the yellow pen lies capped
  beside the row (the row: red, blue, green, black; no pink in it). Both cards blank."
- BR `p2s5-side2`: "Top-down, the two cards lying side by side on the rug in the lamp light, exactly the same size and
  shape: the white old card at the left, the cream new card at the right; his right fingertips just letting go of the
  cream card's edge. Around them: the wedding card with a rectangular hole cut from its inside page, a thin cream
  offcut strip, red scissors, six sketch pens (yellow, red, blue, green, pink, black), the carved elephant. Both cards
  BLANK."
Gate: both cards blank, same size in every panel; the propped card in TR and BL identical in place; scissors blades
in the paper; five fingers; the wedding card is the same design in TL, TR, BR.

**Grid S5-B (the talk)**. References: `p2s5-whisper.png`, `p2s5-listen.png`, `media/runs/2026-10-06-camera-things.png`
(layout only, to be redrawn in our style).
- TL `p2s5-camfeed`: "Straight down onto the patterned rug, as a phone camera sees it, in our cartoon style: an opened
  Indian wedding card (red-gold outside, cream inside with a thin red-gold line border) at the top, six loose sketch
  pens (yellow, red, blue, green, pink, black) at the left, a plain white card wider than tall lying at the lower right.
  Cool night light. The white card is BLANK. No hands."
- TR `p2s5-pov-hand`: "Over-the-shoulder point of view: his right hand holds a black phone upright in the middle of the
  frame, thumb on the left edge, four fingers behind; the phone screen is plain flat mid-grey (it will be replaced);
  behind it, out of focus, the patterned rug with his things and the box. Dark room, the phone's glow on his fingers."
- BL `p2s5-listen2`: "The same boy in the same room and pose as reference two: sitting cross-legged on the rug, phone
  low in his right hand over his lap, his LEFT palm pressed flat on the left ear cup (the hand on the cup, not in his
  hair), head tilted toward it, eyes down at his things on the rug, brows slightly raised, lips closed, listening hard.
  Opened wedding card, pens and a white card lie on the rug in front of him. No plate on the desk."
- BR spare: the same as BL with "a small soft smile starting, eyes shining, chest letting out a breath" (used as the
  shot 8 face; saves the small fix below if it matches).
Gate: feed in cel style next to `whisper`; hand has five fingers and holds the phone (would not drop); listen2 room
matches `whisper` (bed left, door centre, lamp right); no cloche.

**Small-fix sheet S5-C (one image, 4 to 6 crops, Version B: square crops, edit, fit-paste, feathered, diff)**.
Upload one 2x3 collage of crops (now 5 tiles), prompt: "Edit each tile separately, change only what each note says, keep everything
else pixel-identical":
1. `p2s5-hpon` rug strip in front of his feet: "add, flat on the rug in front of him: an opened wedding card (red-gold
   outside, cream inside), six loose sketch pens, a small plain white card wider than tall".
2. `p2s5-whisper` the same strip (same instruction; the room is identical, so one result can serve both: diff check).
3. `p2s5-listen2` face only (if the spare is unusable): "small soft smile starting, eyes shining".
5. `p2s5-hpon` figure box, new file `p2s5-hpon-lift`: "the same picture, only his arms and the headphones change: both
   hands lift the black over-ear headphones from round his neck, the cups at the level of his jaw, not yet on his ears;
   ears visible and normal; five fingers on each hand".
4. `p2s5-whisper` face, for shot 4 only (optional): "brows drawn together, lips slightly parted, a pleading look".
Reserve: 2 tries per image; total ChatGPT images **3** (plus up to 3 retries).

### Card faces (code, no art)

`card-old-aged.png` on the propped card (draw-a, draw-b) and the left card in side2, on the feed's white card;
`card-new` parts on the cream card: draw-a sun (17.05) + heart (swap 17.90), draw-b sun, heart, boy + Mummy's outline,
side2 complete. Roughen `card-new.png` for side2: +1.5 px line jitter and 10 percent less saturation so it reads as his
copy, not a reprint. Hands that overlap a card are masked ON TOP of the composite with a 2 px soft shadow.

### Foley (audible)

Snip x2 at 15.70 and 16.25 at -24 dBFS peak, paper rustle 16.70 at -34; pen squeak at 17.10, 17.95, 18.80, 19.40
at -32 dBFS peak (+3 dB on now, and above a bed that no longer surges); cloth breath 20.20 at -36. All high-passed
200 Hz so they sit above the strings.

### Music cue sheet, S4 -> S5 -> S6 (one bed, Unraveling + Sad Trio; levels = music stem dBFS short-term, target +-2 dB)

Pin the source first: `music.py` places the bars by `S2_DUR + S3_DUR + S4_DUR` (S3 read live), so the S3 v7 change
already moved the bars under S5 by 4.2 s between two joins (S5's first 100 ms went -25.8 to -18.7 dBFS); the quiet bar
under "wahi is card ki jaan hogi" is an accident of upstream lengths and moves again with any S1 to S4 trim. Either
pin S5's (and S6's) source offsets as constants chosen by ear for these beats, or make the rider below mandatory.
Then fix the method: `music.py` EASE only moves gain; the source's own bars swing 10 to 16 dB. Add a slow level
rider (1.5 s RMS window, max 4 dB of correction) after the EASE so the TARGETS below hold, and choose the source
offsets so no quiet bar lands on 13.8 to 15.6.

| Time (S5) | Target | Move | Why |
|---|---|---|---|
| S4 last 3 s | -21 | hold | S4 as approved |
| 0.00 to 1.00 | -21 | hold, no duck yet | the cut must not drop the music |
| 1.00 to 1.57 | -21 -> -26 | 0.57 s sine | duck lands as the whisper starts |
| 1.57 to 6.89 | -26 | flat | his whisper |
| 6.89 to 7.76 | -26 | flat (no swell in the 0.9 s gap) | |
| 7.76 to 13.78 | -26 -> -25 | flat, +1 dB by 8.4 | ChatGPT, warmer |
| 13.78 to 16.80 | -25 -> -20 | 3 s sine, starts on "wahi is card ki jaan" | the turn to hope, on the beat, not after |
| 16.80 to 22.00 | -20 | flat (rider holds it) | the making and the close; no pump |
| S6 0.00 to 4.10 | -20 -> -23 | 4 s sine (not -4 dB in 1 s) | S6 opens in the same music |
| S6 4.10 to 5.40 | -23 -> -26 | 1.3 s | the hesitation thins it a little, not 17 dB |
| S6 5.50 | stop | 10 ms declick on the clang (designed, keep) | the silence is the hit |

Code changes: `s5/music.py` EASE points as above plus the rider; `s6/music.py` EASE start (0.0, S5 end level) easing to
-3 over 4.10 s and only -3 dB more to 5.40; standalone review renders get a 0.5 s fade in and out so a scene reviewed
alone does not switch on and off (join mode unchanged).

### Gate before the build

Full-size check of every new panel for: hands (five fingers, grip that would hold), both cards same size, the wedding
card one design, pens counted per shot (feed 6, draw-a 5 + yellow in hand, draw-b 4 + yellow capped + pink in hand,
side2 6), no scraps before the cut, headphones on both ears from shot 1 to 12. Then a 100 ms level printout across
S4 end to S6 5.5 against the cue sheet before showing Sourabh.
