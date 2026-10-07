# Part 2, S1 storyboard: 11:06 pm, her room, the call (hook and recap)

**v12 HOOK REWORK (Sourabh, 2026-10-07; script-roman.txt "S1 v12 HOOK REWORK"): S1 29.70 s (891 frames, render/s1-v12.mp4).**
Cold open MID-CALL, no ring, no music. Times live in make_s1.py (also written to times.json for mix.sh, music.py, foley).
| shot | panel | scene time | what |
|---|---|---|---|
| o1 | p2s1-c-drop2 (her sad face, no flap) | 0.00 to 2.30 | Neha "Mummy, sach sach batao..." from 0.22 |
| o2 | p2s1-b-talk3 (hold) | 2.30 to 5.20 | "...Bhaiya ne aaj aapko wish kiya ya nahi?", the pause |
| c | p2s1-a-talk3 (flap) | 5.20 to 8.70 | the forced smile, "Haan... haan, kiya na!" 5.50 to 8.38 |
| sp | p2s1-hall-up2, then SPLIT | 8.70 to 15.37 | him at her door, hand raised; FREEZE 9.50: 1-frame flash, her half (a-talk3, mouth closed) wipes in from the left over 0.30 s while the hall slides right 170 px (his face near x 810), a 10 px dark seam at x 540; v11 freeze grade + vignette; both halves creep. Bars + PART 2 (now at top 1090, under both faces) from 9.50; narrator at 9.66 (speech 10.00 to 14.32); 0.50 s silence; title out 14.82, bars out 14.87 |
| h, hc, h2 | a-talk3 hold, hall-up2, a-talk3 hold | 15.37 to 18.69 | Neha "Pakka? Mujhe toh Bhaiya ne reply bhi nahi kiya." (from 15.64) |
| j | p2s1-c-talk2 (flap), c-drop2 at 25.69 | 18.69 to 26.49 | "Arre, busy hoga... bachcha hai woh. Chalo, so jao, raat ho gayi."; call-end tone 25.54; the smile drops |
| k | p2s1-pillow | 26.49 to 27.49 | phone face down |
| m | hall-up2, mid 28.09, down2 28.69 | 27.49 to 29.70 | his hand comes down (no turn, no walk: S2 opens on his walk) |
Voice: two untouched slices of the approved mp3 (A 0.28 to 9.00 at 0; B 14.28 to end at 15.52, OFF_B 1.24), edges in digital zero (asserted). Dropped: lock screen, ring, call screen, tap, 00-hello.wav, Mummy 03 "Subah subah, sabse pehle.", the turn and walk-away.
Music: none 0 to 15.37. Strings from 15.37 (1.5 s fade in, file 35.62), piano from 18.69 (j, file 36.99); both reach 49.95 / 48.00 at S1's end and keep v11's absolute gains (targets -29.3 / -28.8), so S2 to S7 continue unchanged (their S1_LAYERS updated). Clock ticks quiet in the hook, off 9.50 to 15.37, on again after.

**v11 (Sourabh, 2026-10-07): her preparation (pr, p2s1-prep-fall) is REMOVED; S1 43.10 s (1293 frames, render/s1-v11.mp4).**
"Neha" calling (u 10.32 to 11.32) -> her thumb taps answer (a 11.32, tap 11.57, connected 11.61, speaker ON) -> "Hello..."
(hh 11.71; 00-hello.wav at 11.37). ONE ring (ring2.wav from 9.62), stopped by the tap with a 0.12 s fade; the second
ring's strike and its vibration are gone. LEAD 15.07; every time after the tap is 1.20 s earlier than v10. Music: strings
from file 17.17 so S2 still continues at 49.95 / 48.00. foley.txt rewritten from make_s1.py.

**v10 (Sourabh, 2026-10-06 night): the S1 trims, 53.20 -> 44.30 s (1329 frames, render/s1-v10.mp4).** All times now live
in make_s1.py's v10 block (no more +INS). Opening -0.50 (p 0 to 1.30, x 1.30 to 2.50, hu 2.50, kc 3.30); ring 4.10,
FREEZE 4.30. Title moment -1.75: bars (0.6 s) and PART 2 (0.7 s fade) in together at 4.30, narr.wav at 4.46 (speech 4.80
to 9.12), 0.50 s of silence, RESTART 9.62 (bars out 9.77, title gone 10.12). Ring ONCE (ring2.wav from 9.62, strikes A and
B, its decay) plus only strike A of a second ring (ring3.wav 0 to 0.58 at 12.02, faded before its B); her room 10.32 (u
0.60), prep 10.92 to 12.52 (prep-fall, breath 11.37, smile 11.92; the finger-under-the-eye beat is cut), tap 12.77.
00-hello.wav at 12.57 (its breath under the tap, "Hello" 13.17; tap to "Hello" 0.40, was 0.90; the rest is the approved
take's breath, not cut); her face at 12.92 (hello flap from frame 10, mouth closed at the cut). LEAD 16.27 (hello + 3.70 as
before). The voice splice is widened to original 9.10 to 11.90 (same digital silence): the pause after "kiya na!" is 0.62 s
(was 1.42). Smile drop to the pillow 0.80 (was 1.30), pillow 1.00 (was 1.50); the hall m 2.60 (mid +0.90, down +1.60), turn
0.90, walk 1.08 (was 3.30, 1.20, 1.55). PHONE SCREEN: the class 2 photo shows ONLY on the lock screen in shot x; the
incoming (u, a) and in-call (a, a3) screens are our plain dark gradient with just "Neha" (incoming: end + answer buttons,
answer under her thumb; in call: timer, mic, speaker ON, end; the name sits at the same height on both, and the call
screen connects 0.04 s after the tap, so the tap shot shows the connected screen before the cut). Music: same layers; the strings and piano file offsets are
chosen so S1 ends at the same file positions (49.95, 48.00), so S2 to S7 continue unchanged (their music.py S1_LAYERS
updated); clock re-laid one tick a second; foley.txt rewritten from the v10 times.

**v9 (Sourabh, 2026-10-06 night): the PART 2 title moment is cinematic, with the narrator.** 6.00 s inserted in the
freeze (make_s1.py `INS`; LEAD 21.90; DUR 53.20, 1596 frames, render/s1-v9.mp4). 4.60 ring 1 and the knuckle jolt as
before; 4.80 FREEZE: ring 1 and the impact cut with a 0.12 s fade (silent by 4.93), no music (Sad Trio already stopped at
4.57, the strings no longer creep in under the freeze), no foley, the whoosh-hit and the 4.80 to 5.60 vibration removed.
4.80 to 5.30 black letterbox bars (211 px, 11 percent each) slide in, sine. 5.30 to 6.20 "PART 2" (Baloo 2 800, 190 px)
fades up and settles from scale 1.04 to 1.00 while its letter spacing opens 2 to 14 px (2.2 s); the rule and "Mummy ka
birthday" follow softly; block centred at y 880 with a soft dark scrim behind it (it sits on his forearm). A very slow push
on the frozen frame (1.07 to 1.095, 5.00 to 12.80). 6.50 narr.wav ("Part 1 nahi dekha? Toh pehle wo dekhiye... link
description mein hai.", speech 6.84 to 11.16, -5 dB = about -27 LUFS, S1's dialogue loudness; no lip flap). Silence. 12.00
the RING again (ring2.wav from its start, gain 0.32, A 12.00, B 12.60; the restart vibration 3x for the jolt). 12.20 title
fades, 12.25 bars slide out, 12.80 the cut to her room as before. Strings come back on that cut (file 9.55, where v8 was at
its cut, 1.5 s fade in), so the bed from there and S2's continuation are unchanged. Everything after old 6.00 is +6.00.

**v8 (Sourabh, 2026-10-06): the black-and-white scold flashback is REMOVED** (shots r and e, the grey dip, g's grey open, the
muffled part 1 shout). Voice 9.40 to 11.40 (digital silence around the shout) is spliced out, so the scene is 2.00 s shorter
(47.20, render/s1-v8.mp4) and every time after voice 9.40 is 2.00 s earlier. Her lie face a-talk3 (shot c) now runs on from
"Haan... haan, kiya na!" through the 1.4 s pause (mouth closed, one push), then b-talk3 for "Subah subah". make_s1.py is the
source of truth; the tables below are the v1 plan.

Director: 2026-10-05. Script: `../../script-roman.txt` section S1 (approved). Audio: `../../media/voice/s1/approved/s1-audio.mp3`
(take 7, 26.89 s, approved, never re-cut inside). Part 1 paths below are relative to
`projects/everyday-ai-mummy-birthday-hi/` (P1 = that folder), part 2 paths to `projects/everyday-ai-mummy-birthday-2-hi/` (P2).

Mode: SAD / quiet for the whole scene. No music baked into S1 (the reel-wide bed comes later, see SOUND LIST). No pops, no bouncy or overshoot easing (sine.inOut / sine.out only), no
comic sounds, no stickers except "Part 2" and the time card. Every shot moves (whole-panel push or drift); nothing cut out of
a panel ever moves (pose changes are separately drawn panels). Cool night grade on the present-time shots (S6 of part 1 is the
model: dark, one warm phone glow); the three recap cuts are in FULL colour, ungraded, as part 1 showed them.

## Duration: 30.30 s

The approved mp3 runs 26.89 s and is silent from 24.20. Picture needs about 6 s after her last word: call ends and the smile
drops (1.3 s), phone face down plus HOLD 1.2 (1.5 s), the hall: hand frozen (1.6 s), hand comes down plus HOLD 1.2 (1.6 s).
24.20 + 0.25 (call-end beat) + 5.85 = 30.30. The mp3 is used untouched from 0.00; digital silence is appended to 30.30. The
clock tick carries the tail. (timing.json lists a `99-guard` narrator beat at 25.49: it is NOT in the mp3; ignore it.)

## The clock: measured voice windows (use these, not timing.json)

timing.json word times run 0.2 to 0.5 s early on this take. Measured from the mp3 loudness (25 ms RMS, -52 dB gate):

| Beat | Speaker | Measured voice | Notes |
|---|---|---|---|
| 01 | NEHA (phone, voice only) | 0.50 to 4.83 | small gap 2.20 to 2.47 ("batao..." / "Bhaiya") |
| 02 | MUMMY | 5.78 to 8.68 | "Haan... haan, kiya na!" |
| shout | (part 1, baked in) | 9.98 to 10.75 | about -45 dB RMS, muffled; leave its level alone |
| 03 | MUMMY | 12.10 to 14.08 | "Subah subah, sabse pehle." |
| 04 | NEHA | 14.43 to 17.30 | "Pakka?" 14.43 to 14.88 |
| 05a | MUMMY | 17.68 to 20.40 | "Arre, busy hoga..." |
| 05b | MUMMY | 20.70 to 24.20 | "bachcha hai woh. Chalo, so jao, raat ho gayi." (inner gap 21.75 to 22.30) |

Builder: re-check these against the beat wavs before final cut timing; a cut must sit in a gap, never on a word.

## Shot table

Scale = whole-panel `.kb` push, ease sine.inOut unless stated. Panels with a 3 to 5 px white gutter sliver (s6a-thumb,
s6a-bed-sad, and any new panel that shows one) start at 1.03. Origins are on the face (or the screen) of the shot.

| # | Start | End | Panel | Size | Expression / action | Move (scale) | Overlays / text | Lip flap | Sound |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 2.45 | P1 `media/art/s6a-thumb-hd.png` (+ `s6a-thumb-front.png` in front, quad from P1 storyboard S6) | INSERT (the one allowed close-up): her hand, the phone, screen toward camera | Her thumb rests just below the speaker button: it reads as "she just put it on speaker" | 1.03 to 1.08 on the screen centre | OUR call UI on the screen (spec below), class 2 photo as wallpaper with the crayon "Happy Birthday Mummy". "Part 2" pill and the time card ON at frame 0 (spec below) | no (Neha is voice only) | clock ticks begin; Neha 0.50 |
| 2 | 2.45 | 4.95 | P1 `media/art/s6a-bed-sad-hd.png` (S6 bed treatment: dark copy, amber phone glow on her face) | MEDIUM-WIDE, she lies on her side, small | Part 1's last face: deep quiet sadness, eyes on the phone (we see its back). She is listening; her true face before she fakes the smile | 1.03 to 1.06 on her face (origin about 200,980 as S6) | time card stays, fades out 4.45 to 4.85 with the pill (0.4 s, sine.inOut) | no (mouth closed in the art) | Neha 2.47 to 4.83 |
| 3 | 4.95 | 8.80 | NEW `p2s1-a-talk` | MEDIUM-WIDE | She has SAT UP against the pillow (the pose swap is the sitting up), phone held up in front of her chest on speaker. Forced bright closed smile, eyes heavy and sad | 1.00 to 1.04 on her face (1.03 to 1.07 if a gutter shows) | none | YES, beat 02, 5.78 to 8.68 | soft bedsheet rustle 4.95 |
| 4 | 8.80 | 9.80 | P1 `media/art/s1a-twirl-hd.png` + `mouths/s1a-twirl/mouth0.png` on for the whole shot (closed smile, as part 1 S1 shot 5) | MEDIUM-WIDE, morning hall, full colour | Her hopeful twirl in the rani-pink silk saree; his feet on the sofa end at the left edge (no part 1 panel has the twirl AND him lit by his phone; s1b-two has both but she is on her phone, not twirling, so the twirl wins) | 1.04 to 1.07, drift 14 px left toward his feet | none | no | NONE (memory cuts are silent but for the shout) |
| 5 | 9.80 | 10.95 | P1 `media/art/s5r-angry-b.png` (the ear-fixed one; NEVER `s5r-angry`), his monitor composite as part 1 S5 (`screens/s5r-angry-screen-mask.png`, `s5-game`) | MEDIUM-WIDE, his room, dusk, full colour | Shouting at the door, headphones near cup ON the ear (the part 1 S5 look) | 1.04 to 1.07 on his face | game on his monitor, static frame (no HUD animation needed in 1.1 s; keep the "1 LEFT" pill) | YES, on the baked shout 9.98 to 10.75, mouth set `mouths/s5r-angry/` (fits s5r-angry-b, ART-MAP). lipflap.py will read the -45 dB shout as silence: run it on a copy of the 9.80 to 10.95 window raised +35 dB (analysis only, never in the mix), or hand-set states: mouth3 on the stressed syllables | the baked shout only |
| 6 | 10.95 | 11.95 | P1 hook C shot "d" rig: `video/assets/img/v9c/hk-open.png` + `hk-spoon.png` sprite + `hk-open-hand.png` on top (`video/compositions/hook-c.html` lines 29 to 35 and the shot 4 poses) | INSERT, kitchen, evening, full colour | Her open hand; the steel spoon slips out of her fingers and falls out of the bottom of the frame by 11.75 (real speed, no slow motion here) | 1.00 to 1.02 (as hook C shot d) | none | no | silence (no clang: the fall ends out of frame) |
| 7 | 11.95 | 14.25 | NEW `p2s1-b-talk` | MEDIUM-WIDE, other angle (from the window side) | Back to her, the smile held: small closed smile, head tilted, eyes not smiling; she pulls her braid forward with one hand, phone lower in the other | 1.00 to 1.04 on her face | none | YES, beat 03, 12.10 to 14.08 | clock ticks resume 12.25 |
| 8 | 14.25 | 17.45 | NEW `p2s1-a-talk` + `mouths/p2s1-a-talk/mouth0.png` held (closed) | MEDIUM-WIDE (same panel as shot 3) | Listening to Neha push: the smile stays on, the eyes go a little lower (no art change; the push does the work) | 1.04 to 1.07 (picks up tighter than shot 3 ended, same origin) | none | NO (Neha speaks; her mouth closed) | Neha 14.43 to 17.30 |
| 9 | 17.45 | 20.55 | NEW `p2s1-b-talk` | MEDIUM-WIDE | "Arre, busy hoga...": the small smile, a little brighter, covering for him | 1.04 to 1.07, drift 10 px toward her face | none | YES, beat 05a, 17.68 to 20.40 | |
| 10 | 20.55 | 24.45 | NEW `p2s1-c-talk` | MEDIUM-WIDE, frontal from the foot of the bed | Tender mothering smile at the phone in her lap ("bachcha hai woh"), then "Chalo, so jao" | 1.00 to 1.05 on her face | none | YES, beat 05b, 20.70 to 24.20; mouth0 from 24.20 | call-end tone 24.30 |
| 11 | 24.45 | 25.75 | NEW `p2s1-c-drop` (face-only edit of c-talk, so the cut changes only her face) | MEDIUM-WIDE, same frame as shot 10 | The call is over: the smile drops at once. Lips pressed, chin tight, brows up and together, eyes down on the phone. No tears | 1.05 to 1.07 (same origin as shot 10, continues its push) | phone glow on her face as shot 10 | no | ticks louder (the room is quiet now) |
| 12 | 25.75 | 27.25 | NEW `p2s1-pillow` | INSERT: her hand and the phone on the pillow | Her hand presses the phone face down on the pillow and stays on it (HOLD 1.2) | 1.00 to 1.04 toward the phone | a thin warm glow leaking at the phone's edges fades out over 0.6 s from 25.95 (our own soft overlay) | no | pillow thump 25.95 |
| 13 | 27.25 | 30.30 | NEW `p2s1-hall-up`, then the pose change to NEW `p2s1-hall-down` (edit of hall-up, pixel-identical room) by a 0.5 s dissolve 28.85 to 29.35 so the hand reads as coming down slowly | MEDIUM-WIDE, the dark hall, his side of her door; he is at most half the frame | HARD CUT from shot 12. Frozen, hand raised to knock, eyes wide: he heard every word. Then the hand down at his side, head a little lower (HOLD 1.2 to the end) | ONE continuous push 1.00 to 1.08 across both poses (27.25 to 30.30, sine.inOut) | the warm line of light under her door: our soft screen-blend glow on it, steady (no flicker) | no | hall clock ticks; cloth whisper 28.95 |

Every hard cut sits in a voice gap (2.45, 4.95, 8.80, 11.95, 14.25, 17.45, 20.55, 24.45) or on silence. The three recap cuts
(shots 4 to 6, 1.0 to 1.15 s each) are the script's sanctioned exception to the sad-mode "no cut under 2.5 s" rule: Bao's
hurt beat does exactly this (three fast cuts, then a long still), `docs/research/emotional-shorts-pacing.md`.

Lines per panel in a row (max about 4 s): s6a-thumb 1.7 s (Neha), s6a-bed-sad 2.4 s (Neha), a-talk 2.9, b-talk 2.0, a-talk
listening 2.9 (Neha), b-talk 2.7, c-talk 3.5. Longest shot on screen: 13 (3.05 s, two poses), then 10 (3.9 s).

## Overlays and text (Baloo 2 800 from `video/assets/fonts`, Latin only, no em-dashes)

**"Part 2" pill.** ON at frame 0 at full opacity (feed preview), no entrance animation. Text "Part 2", 58 px, warm off-white
#FFF4E6, letter-spacing 1 px, on a rounded pill (radius 40) of muted plum rgba(58,34,70,.82) with a 2 px border
rgba(255,230,200,.35), padding 14 x 34. Position: left 80, top 250 (box about 80 to 330 x 250 to 340): clear of the phone
(screen top-left corner at about x 487, y 292 in the frame). Rides with the frame (inside the shot, not the push). Out 4.45
to 4.85, opacity only.

**Time card "Mummy ka birthday, 11:06 pm".** ON at frame 0 at full opacity (no rise, no pop); a very slow 6 px upward drift
over 0 to 4.45 so it is not dead. Two lines, left-aligned at left 80, top 1150: line 1 "Mummy ka birthday," 60 px #FFF4E6;
line 2 "11:06 pm" 84 px warm amber #FFC46B. Soft dark card behind it: rgba(20,14,30,.55), radius 28, padding 22 x 30, so
the box spans about x 80 to 700, y 1150 to 1370 (inside x 60 to 940, above 1500). Text shadow 0 3px 14px rgba(0,0,0,.5).
Out 4.45 to 4.85 with the pill. (The hand and pillow sit under it in shot 1, the quilt in shot 2.)

**Our call UI on the phone (shot 1).** Our own design, no real OS or app look, no logo. Built on a virtual screen
(about 800 x 1680 units, like part 1 S6's `.lock`) warped onto the s6a-thumb screen quad, `s6a-thumb-front.png` keeps the
thumb and bezel in front.
- Wallpaper: the class 2 photo with our crayon "Happy Birthday Mummy" lettering (`video/assets/img/v8/s6-photo.png`, made
  by P1 `video-v8/s6/make_photo.py`), full screen, slightly dimmed (brightness .85) with a dark gradient over the top 22 %
  and the bottom 25 % for legibility. His face (gap-tooth grin) and the lettering must stay clear of every control.
- Status line (tiny, top): "11:06" left, small signal and battery glyphs right (our SVG).
- Top block, centred: "Neha" 110 units, white, Baloo 2 700; under it the call timer "0:04" counting up once per real
  second (0:04 at frame 0, so the call is clearly already connected), 56 units, white 80 %. No ringing animation.
- One control row of three round translucent buttons (diameter about 150 units): mute (mic glyph), SPEAKER (glyph in a
  filled white circle, icon dark: clearly ON), end call (red #E5484D, phone glyph). Place the row so the speaker button sits
  just above her thumb tip. If the row would cover his face or the lettering, move the photo up within the screen first;
  his face and the lettering beat the thumb trick.
- Screen light: the screen's light spills on her thumb and the pillow (soft screen-blend glow as S6), steady.

**Phone glow (shots 2, 3, 7 to 11).** The screens face her (blank in the art, never composited): a soft amber glow on her
face and hands only, as part 1 S6 round 3 (about half opacity, wide falloff, no white halo). Steady (no flicker: a call
screen does not change). Shot 12 kills it.

**Grade.** Present-time shots: S6's night treatment (cool blue multiply, darker copy), so they match part 1's last images.
Recap shots 4 to 6: no grade at all, full colour (they must read instantly as "that day").

No other text in S1.

## SOUND LIST (no music baked into S1; the reel-wide bed is added after the join)

**Reel-wide music bed (Sourabh, 2026-10-05).** Part 2 gets ONE music bed under the joined scenes; Sourabh picks the track
and its entry point by ear later. S1 renders and reviews WITHOUT music. Intended entry: the hook (Neha's first line, 0.00
to 4.95) stays music-free; a soft sad bed fades in from about 5.40 over about 2 s, so it is there under "Haan... haan, kiya
na!" (5.78) and runs on under the three recap cuts and the rest of S1. Nothing after 4.95 depends on zero music: the holds
(24.45 to 30.30) are written to play with a quiet bed under them (the bed rises a little in the gaps as part 1's ducking
recipe does; the clock ticks may sink under it, which is fine). Two things the reel-wide mix must keep:
- the baked part 1 shout (9.98 to 10.75, about -45 dB RMS) must stay audible: the bed dips about 6 dB under 9.80 to 10.95
  (0.3 s ramps), or the shout is lost and recap cut 2 loses its sound;
- the call-end tone (24.30) and the pillow thump (25.95) stay above the bed (raise them about 3 dB if they sink).
No shot, art or time changes because of the bed.

Levels are starting points for the builder's ear; final mix loudnorm I=-14, TP=-1.5 like part 1. The voice mp3 is used as
is (Neha's phone filter and the muffled shout are already in it).

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 0.00 to 30.30 | Voice | `P2 media/voice/s1/approved/s1-audio.mp3` + appended silence to 30.30 | as approved | never re-timed |
| 0.25, then every 1.00 s to 8.25 | Room clock, tick and tock alternating | P1 `media/sfx/clock-tick.mp3`, 0.30 s trims of one tick and one tock (S8's method), one-shots, not a loop file | gain 0.03 (about -38 dBFS peak) | under the call it is felt more than heard |
| 8.80 to 11.95 | clock OFF | | | the memories have no foley but the shout (the reel-wide bed runs under them later) |
| 12.25, every 1.00 s to 24.25 | Room clock | same | 0.03 | |
| 25.25, 26.25, 27.25 ... 30.25 | Clock, the only foley (over the quiet bed in the final mix) | same | 0.06 in her room (25.25, 26.25), 0.08 in the hall (27.25 on; the hall clock of part 1 S8 is near) | the tick on 27.25 lands on the hard cut to the hall |
| 4.95 | She sits up: bedsheet rustle | P1 `media/sfx/swish-soft.mp3` (K-rpg cloth), low-passed 3 kHz | gain 0.08 (about -34 dBFS) | soft, dry |
| 24.30 | Call-end tone | NEW synth, `P2 media/sfx/make/call-end.wav`: two soft sine notes 660 Hz 0.10 s then 495 Hz 0.14 s, 0.05 s apart, 8 ms attack, 40 ms release, band-passed 400 to 3000 Hz (phone speaker), our own | peak about -30 dBFS | a sad falling interval, not a cheerful chime |
| 25.95 | Phone face down on the pillow | NEW synth, `P2 media/sfx/make/pillow-thump.wav`: 70 ms brown-noise burst low-passed 250 Hz plus a 120 ms fabric press (pink noise band-passed 1 to 4 kHz, 12 dB under) | peak about -32 dBFS | muffled; a pillow, not a table |
| 28.95 | His arm coming down: cloth whisper | `swish-soft.mp3`, low-passed 2 kHz | gain 0.05 | barely there |

Not used, by decision:
- **No ceiling fan.** Part 1's fan lived in `amb-night.mp3` (room tone plus fan swish), which Sourabh rejected as "a machine";
  part 1 S6 (this same room) had no fan; any fan bed is a loop. The script's "fan, clock" becomes clock only.
- **No phone buzz or ringtone:** the call is connected at frame 0 (Neha talking at 0.50); a buzz would read as ringing.
- No whoosh or hit on the recap cuts, no clang under the spoon (it falls out of frame), no room tone, no hum.

## ART LIST (new panels only; style per P1 `storyboard.md` wrapper, rewritten for this night)

New art chat (fresh), Sourabh's Chrome. First message uploads: `brand/characters/mummy-beta-sheet.png`,
`brand/characters/home-night-sheet.png`, P1 `media/art/s6a-bed-sad-hd.png` (her look and the room in the dark),
`s6a-switch-hd.png` (the same room lit: bed, lamp, wardrobe, door, window geometry), `s6a-dark-hd.png`, and for grid 2
`s8a-door-hd.png` (the dark hall and her door from his side) and `s7a-freeze-hd.png` (his look at 11 pm: headphones round
his neck). Record everything in a new `P2 media/art/ART-MAP.md`. Time cap 3 tries per image.

**Style wrapper (prefix every grid, verbatim):**

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character and location sheets and the uploaded night panels (modern 2D Indian animated short, bold clean
> outlines, soft cel shading). Keep Mummy and Beta exactly as on their sheets. It is NIGHT, about 11 pm: her bedroom from
> the night sheet and the uploaded panels, ceiling light OFF, bedside lamp OFF, cool dark blue room, moonlight through the
> window, the bedroom door shut with a thin warm line of light under it; the only warm light is a soft amber glow from her
> phone screen on her face and hands. Mummy: pale lavender cotton nightie, long soft braid over one shoulder, a few thin
> gold bangles, small gold stud earrings, red bindi, no saree, no gajra. Same bed, floral pillow and sheet, plum quilt,
> lamp, wardrobe, door and window as the uploaded panels. Absolutely no text, letters, numbers or logos anywhere; every
> phone screen is blank and faces the person holding it (we only see the plain dark back of the phone, no logo). No tears,
> no wet streaks, no shine dots on the cheeks: sadness only in the eyes, brows, pressed lips and chin. Characters take at
> most about HALF the frame; MEDIUM-WIDE or wider (head to knees at the closest), the room always shows above her head and
> on both sides; her face in the middle band, at least 15 percent in from both edges.

**Talking-panel suffix (from part 1):** "Medium-wide, head to knees, the character about half the panel height, face front
or three-quarter, mouth CLOSED and clearly visible, nothing in front of or just below the mouth."

### Grid 1, `p2-gridA.png` (her room, four panels)

1. `p2s1-a-talk` (TALKING): "She sits up in bed against the propped pillow at the headboard, the plum quilt over her legs,
   holding the phone up in front of her chest with her right hand, screen toward her face (we see the phone's dark back),
   talking on speaker. Her face: a bright polite smile with the mouth closed, but the eyes heavy and sad, brows slightly up
   in the middle. Seen three-quarter from the foot of the bed; the lamp and nightstand on one side, the wardrobe and the
   shut door with the warm line under it behind." + talking-panel suffix.
2. `p2s1-b-talk` (TALKING): "Same night, same bed, seen from the window side (other angle): she sits up against the pillow,
   her left hand drawing her long braid forward over her shoulder, the phone held lower in her right hand at her waist,
   screen toward her. Head tilted, a small closed-mouth smile that does not reach her eyes, eyes a little down. The door
   with its warm line and the wardrobe behind her." + talking-panel suffix.
3. `p2s1-c-talk` (TALKING): "Same night, frontal from the foot of the bed: she sits against the pillow, the phone held in
   both hands in her lap, screen up toward her, the amber glow from below on her face; a tender, soft mothering smile at
   the phone, mouth closed. The bed foot and the quilt in the foreground, the window with moonlight on one side, the lamp
   on the other." + talking-panel suffix. (Keep this framing wide: it is the base of the smile-drop edit.)
4. `p2s1-pillow` (INSERT, hands and objects): "Insert of the floral pillow on her bed in the dark: her hand (lavender sleeve,
   thin gold bangles) pressing the phone face DOWN onto the pillow, the plain dark back of the phone up, no logo, a faint
   amber glow escaping at the phone's edges, her fingers relaxed on it. Moonlight on the pillow, the braid end just in the
   corner. Close insert of the hand and the phone only."

### Grid 2, `p2-gridB.png` (the hall, plus spares)

Wrapper changes for this grid: "It is NIGHT, about 11:06 pm, the dark hall from the night sheet and the uploaded hall
panel: lights off, cool dark blue, the shut wooden door of her bedroom with a thin warm line of light under it, faint blue
light from his open room door further down the hall. Beta: navy t-shirt, grey track pants with a side stripe, messy
curly hair, black over-ear headphones resting round his NECK (not on his ears), as in the uploaded panel."

1. `p2s1-hall-up`: "Medium-wide, the dark hall: Sourabh stands just outside her shut bedroom door, three-quarter profile
   toward the door, his right hand raised in a loose fist near the door at head height, about to knock, frozen. Face: eyes
   wide, brows up, lips parted a little, stricken, he has heard everything. The warm line under her door lights his black slides
   and the floor; the hall wall, a framed picture and the dark floor tiles visible around him; he is about half the
   panel height, the door on one side, empty hall on the other." (Full body visible, head to feet.)
2. `p2s1-hall-up-alt`: "Same moment from a slightly wider, more side-on angle down the hall: him smaller (about 40 percent
   of the panel height), hand raised to knock, frozen, the line of warm light under her door, his own room door glowing
   faint blue far behind." (Pick whichever of 1 and 2 reads better at phone size; the other is deleted.)
3. `p2s1-sit-dark` (SPARE, not in the timeline): "Wide, her room in the dark, no phone glow: she sits against the pillow,
   hands in her lap, head a little down, the phone face down on the pillow beside her, moonlight from the window, the warm
   line under the door; she is small, about a third of the panel height." (Builder may insert 1.2 s of it between shots 12
   and 13 if a reviewer finds the tail rushed.)
4. `p2s1-phone-ins` (SPARE, fallback for frame 0 only): "Insert: her hand holding the phone up in the dark bedroom,
   the screen facing the viewer this one time, blank and glowing pale; floral pillow and plum quilt behind; thumb resting at
   the lower edge of the screen, not over the middle." Used only if the call UI cannot be made to read on `s6a-thumb`.

### Single edits (Version B method from P1 ART-MAP: square crop, edit, fit back, feathered paste; room pixel-identical)

- `p2s1-c-drop`: face-only edit of `p2s1-c-talk`: "the same face, only the expression changes: smile gone at once, lips
  pressed together, chin tight, brows up and drawn together, eyes down on the phone. No tears, no cheek shine." Paste only
  the face ellipse; check no white cheek dot reads as a tear.
- `p2s1-hall-down`: edit of `p2s1-hall-up`: "the same picture, only his right arm changes: hand lowered, hanging at his
  side, fist loosened; head a little lower, eyes down." Paste only the arm-and-head region; the door, the light line and
  the hall stay pixel-identical (the 0.5 s dissolve between the two must ghost nothing but the arm).

### Mouth grids (P1 SCENE-BRIEF step 3; one per talking panel)

| Panel | Expression to keep in all four mouths |
|---|---|
| `p2s1-a-talk` | the bright polite smile with sad, heavy eyes and brows slightly up (the smile the eyes do not have) |
| `p2s1-b-talk` | small closed smile, head tilted, eyes a little down |
| `p2s1-c-talk` | tender mothering smile, eyes down on the phone |

Existing sets reused: `mouths/s1a-twirl/mouth0.png` (shot 4, held closed), `mouths/s5r-angry/` (shot 5). No mouths for
`p2s1-c-drop`, the pillow or the hall.

Gate before scenes (reel SKILL step 6 and 9): a separate checker agent judges framing on every new panel (character at most
about half the frame, room visible both sides); full-size crops of every face and hand: fingers on the phone, phone back
toward us on every panel but the frame 0 insert, no tears or cheek dots, his headphones round his neck (two cups on the
neck, both ears bare and normal), bangles and studs present, braid over one shoulder, the same bed and quilt as s6a.

## Decisions for the producer

1. Duration 30.30 s (mp3 + 3.41 s of appended silence), for the script's two HOLD 1.2 beats.
2. Frame 0 reuses part 1's `s6a-thumb` (the close-up of this very phone in this bed; mask and front layer exist). No new
   close-up unless the UI cannot read (spare slot B4).
3. Headphones ROUND HIS NECK in the hall, overriding the brief summary's "near cup ON the ear": his last part 1 look at
   11:02 to 11:05 (`s7a-freeze`, `s7b-guilt2`) is headphones slid down to the neck, and S1 is 11:06. The near-cup-on-ear
   look appears only in the recap cut `s5r-angry-b` (that morning), where it is correct.
4. Recap cut 1 is `s1a-twirl` (his feet at the edge), not a two-shot: no part 1 panel shows both the twirl and him on his
   phone. If Sourabh wants him visible, `s1b-two` (him on the sofa, her looking at her phone) is the only alternative.
5. No fan sound (see SOUND LIST), clock only.
6. Neha's line 04 plays over her listening on `p2s1-a-talk` (no extra listening panel); every talking panel is used at most
   twice, never twice in a row.
