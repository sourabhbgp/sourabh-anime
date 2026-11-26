# Visual QA: ep 01 "Ghar Ka Naya Boss", step 1 v1 (2026-11-27)

Render: `step1/out/step1-v1.mp4` (49.66 s, 1080x1920, 30 fps). Watched once straight through as a stranger on a
phone (2 fps contact sheets), then shot by shot at mid-frame and at every join. Step 1 has no lip sync, blinks or
in-betweens by design; those are listed as step 2 needs, not failed. Camera speeds are from `step1/build.py` MOVE.

## Shot table

| Shot | Keep / cut / change | Why | Exact change |
|---|---|---|---|
| 01 Papa's hand, 0.00-1.98 | keep | Opens on a big cute face, a serious frown under an adult hand: he takes the job literally. Face matches. Push 2.5%/s reads. | Step 2: the hand pats twice on "dhyan rakhna" (1.19-1.75), one blink, a small nod. Cut to the next shot at 1.80 (line ends 1.75). |
| 02 feet insert, 1.98-2.40 | **cut** | 0.42 s (13 frames): reads only as "chair legs and feet", not "feet don't reach the floor". Shot 03 already shows his feet huge in the foreground, so it adds nothing and delays the sunglasses picture, which is the real hook. | Delete. Shot 03 starts at 1.80. Put the "tiny feet dangling" joke inside 03: in step 2 his feet kick up and down twice on the cushion edge during "aaj se is ghar ka boss". |
| 03 throne, 2.40-6.20 | keep (strongest frame) | Low angle, glasses on, arms crossed, open grin: the boss idea reads muted in under 1 s. | Gets 0.6 s more from 02. Glint SFX at 2.38 now lands on a shot already in. Push 1.0 to 1.10 toward his face (fy 0.35), about 2.5%/s. Step 2: lip sync, chin lifts on "boss", feet kick. Hard cut out (not a dissolve). |
| 04 Mummy reverse, 6.20-7.60 | keep | Eyebrow up over the phone is the clean reaction; 1.4 s is right. | Hard cut in from 03 (the 5-frame dissolve ghosts her body over the chair at 6.1). Step 2: eyebrow rises on the cut (two drawings), then eyes drop. |
| 05 hands on hips, 7.60-9.40 | change | The chair-slide SFX (8.05) plays over a still of him already standing: sound with no picture. He is small in frame and the chair dominates. | Step 2 needs 2 drawings: sliding down the seat front (7.6-8.05), feet land (8.05), then the hands-on-hips pose at about 8.3. Change the pull-out to a push-in toward him (1.0 to 1.06, fx 0.5 fy 0.40): a pull-out here shrinks him further. Hard cut in. |
| 06 over his shoulder, 9.40-10.60 | keep, longer | The only beat that shows she went back to her phone and ignored the new boss: the motive for his phone rule, and the first shot with both in one room. But 1.2 s is too short to read a small far figure. Sunglasses on his head show their lenses (should show the frame's back). | Take 07's 1.1 s: 06 runs 9.40-11.70 (2.3 s). Push toward her (fx 0.30, fy 0.48), 1.0 to 1.08. Step 2: her eyes go from him down to the phone at about 9.8, his head tilts. Fix the glasses (lenses face away from camera). |
| 07 finger insert, 10.60-11.70 | **cut** | Sourabh is right. (a) It gives nothing 08 does not: 08 opens with the same raised finger. (b) A lone upright finger from behind, 1.1 s, on a phone, can still read as a middle finger to a family audience (the board needed two tries for this already). (c) Geography breaks: Mummy sits picture-RIGHT behind the finger, but she is picture-left in 06 and 08. (d) Five pictures in 5.7 s with no voice (04-07) is the slowest stretch of the reel; a cutaway adds a join, not information. | Delete. Give its 1.1 s to 06. Put the finger rise inside 08: hand on hip, then finger up on "Mummy," (11.68). |
| 08 two-shot, 11.70-16.31 | change | The phone line is the comic content but his face is about 8% of frame height, and the push is 0.9%/s (reads static) for 4.6 s. | Push 1.0 to 1.18 toward him (fx 0.68, fy 0.42), log-space smoothstep, about 3.5%/s, so by "aankhein kharab" his stern face reads. Step 2: finger rises on 11.68, wags on "zyada" and "nahi", head shake on "kharab"; her amused smile widens at the end. |
| 09 phone down, 16.31-17.81 | change: merge with 10 | Needed (she obeys, real action with a sound), but 09 and 10 are the same camera on the same table back to back: a jump cut. Her arm also switches sides (09 from the top-left, 10 from the right). | One shot, one plate (09's), 16.31-19.21 (2.9 s): her hand lays the phone face-down (contact at 16.86 on the SFX), lifts, travels right and down to the plate (18.26 on the plate SFX). 3 or 4 hand drawings on the locked 09 plate (hand-action method). Slow drift left to right with the hand, 1.0 to 1.05. |
| 10 biscuit reach, 17.81-19.21 | **cut** (folded into 09) | See 09. Its 4-frame dissolve also jumps the phone and the hand. | Delete; its action is the end of the merged 09. |
| 11 stop palm, 19.21-21.81 | keep, fix the side | Clearest gag picture in the reel: stern face, palm out, her hand frozen over the biscuits. But it crosses the line: in 08 she is left and he right; here he is left facing right. The inserts between soften it, not enough. The 5-frame dissolve from 10 shows a doubled boy at 19.2. | Hard cut in on "Pehle" (19.08). Preferred fix: redraw so he is picture-right facing left (her hand from the left), gold eye still picture-left. If no redraw, keep and accept. Step 2: palm snaps out on "khana", head shake on "biscuit"; her fingers retract on "biscuit!" (21.43). |
| 12 Mummy close-up, 21.81-23.31 | change | The day's button. The face is a soft content smile, not "trying not to laugh", so the gag gets a warm nod instead of a laugh. | Step 2 face swap at about 22.2 (features only, head locked): lips pressed tight, cheeks puffed, eyes squeezed half (still open), shoulders up a touch; one held-in snort. Push 1.0 to 1.06 is fine. Hard cut to night. |
| 13 night corridor, 23.31-25.31 | keep, shorter | The night turn lands: warm close-up to blue corridor, music off. The long shadow says "a small boy is in that doorway" with no face. Risk: a lone shadow figure in a dark corridor is a horror trope; for 2 s it tips spooky. | Trim to 1.6 s (23.31-24.91), give 0.4 s to 14. Step 2: the shadow shifts its weight once (a lean toward the corridor at about 24.2): a still shadow is a dead frame. Keep the warm spill bright. |
| 14 feet at threshold, 25.31-27.51 | keep | The fear beat; nothing else shows "wants to go, can't". As a still under two cloth rustles it is dead. | Starts 24.91. Step 2 needs 3 drawings: foot lifts over the threshold (25.81 rustle), hovers, pulls back (26.76 rustle), toes curl. Without them, cut it. |
| 15 leaning out, 27.51-29.69 | keep | Back of the head, voice going into the dark: hiding the face makes the small "Mummy..." lonelier. | Step 2: a tiny lean forward on "Mummy..." (28.23) and the fingers tighten on the door edge. Push 1.0 to 1.06 toward the dark corridor end (fx 0.65), not toward him: we look where he is afraid of. |
| 16 Mummy arrives, 29.69-35.71 | change | Longest hold (6.0 s) and push 0.8%/s: static. His key plea ("Bathroom jaana hai... saath chalo na", 32.24-35.20) plays while he is a small figure at the left edge behind the door, 15% of the frame. She is already standing there at frame 1, so "enters" is only a rustle. | Camera with a motive: hold wide on both for "Kya hua boss?" (to 31.9), then push 1.0 to 1.45 toward him (fx 0.20, fy 0.55) over 31.9-34.6, easing out, so the confession plays on his face. Step 2: she walks in from the right edge (2 drawings, 29.69-30.4); he peeks out further on "saath chalo na". Hard or 3-frame cut to 17 (the 6-frame dissolve shows two of each person at 35.6). |
| 17 side two-shot, 35.71-39.17 | keep | Pose and faces match her teasing line; clear power picture (big bending mum, small boy looking up). Push 1.2%/s reads static. | Push 1.0 to 1.10 toward the gap between their faces (fx 0.45, fy 0.38). Step 2: her lip sync, head tilt on "aap ho na?"; his eyes dart down at "boss" (37.5). |
| 18 sheepish, 39.17-44.36 | change | The punch line face is right (head rub, hem tug, shy smile). But Mummy's face is cut in half by the right frame edge in the plate itself: her soft smile, the reaction the punch exists for, is half gone. 5.2 s at 0.8%/s. | Outpaint the plate about 20% to the right (or redraw) so her whole face is in, him still left. Then: hold during the 2 s pause while he looks away (eyes slide down-left, hand goes to the head at about 40.0), slow push 1.0 to 1.08 to the pair; after "boss ho" (43.56) her smile widens, one blink. |
| 19 hands, 44.36-49.66 | keep, must animate | The right ending and it follows the brief. As a still, the grip is already done at frame 1, so the payoff (his hand finding hers) never happens; a 2.5 s fade eats half the shot. | Step 2: her hand hangs alone at 44.4; his hand enters from the bottom left at 44.8, reaches, curls around two fingers by 45.9 (3 or 4 drawings, hand-action method); her fingers close a little on his; then a gentle walking sway (hands swing, warm doorway drifts past, 46.5-48.4). Fade 1.2 s (48.46-49.66), not 2.5 s. |

## Whole film

**As a stranger, straight through.** The day half is clear and funny on pictures alone: boss on a throne, mum raises
an eyebrow, kid lays down her rules, she obeys, held-in smile. The night half reads too: scared at the door, mum
comes, he gives the title back, hands. The story survives muted. What does not survive is the life: every long shot
is a still with a push too slow to see.

**Hook (0-3 s).** Would I stop? Half yes. Shot 01 is a big cute face under a hand, but the line is ordinary; the stop
comes from the sunglasses throne, which now arrives at 2.4 s behind a 0.4 s feet flash. Cutting 02 brings it to
1.8 s. That is the cheapest hook gain in the reel.

**Night turn.** Lands: hard cut, warm to blue, music out. It needs one movement inside 13 (the shadow shifting) or
it feels like a paused video, and it must not linger long enough to read as horror.

**Ending.** The idea lands. The picture does not yet, because the grip is done before we arrive. With the reach and
curl drawn and a short fade it will.

**Rhythm.** Day: 12 shots in 23.3 s; four voiceless shots in a row (04-07, 6.0-11.7 s) are where a viewer scrolls.
Night: 4.9 s with no voice (23.3-28.2) carried by two stills. End: 6 s with no voice on one still. The middle of the
night (16-18) has the opposite problem: three long holds that need the camera to work.

**Camera.** Every shot pushes in, almost all from 1.00 to 1.04-1.06, each easing to a stop at its own cut. On 08,
14, 16, 17, 18 and 19 that is 0.8 to 1.2%/s: static on a phone (skill floor 1.5%/s, target 2 to 3.5%/s). Give each
long shot a motivated move (above), let some go the other way (05 must not pull out; 15 looks past him), and carry
the speed across joins instead of stopping at each cut.

**Joins.** Dissolves of 4 to 6 frames between different drawings make ghost doubles at 6.1, 19.2 and 35.6 s. Comedy
wants hard cuts. Hard cut every day cut and 16 to 17; keep soft only 18 to 19 and the final fade.

**Small things.** 06 glasses lenses face the camera. 11 crosses the line. 13 risks horror. 18 Mummy's face cropped.

**3 strongest.** 03 the throne (hook picture). 11 stop palm with her frozen hand (the clearest gag). 12 to 13 the
night cut (warm smile straight into a blue corridor).

**3 weakest.** 07 finger insert (no new info, misread risk, wrong side). 09 plus 10 (same camera twice, arm flips
sides, a jump cut). 16 (6 s still, his plea on a tiny figure).

**Will read as a dead still even with step 2 lips and blinks:** 05 (slide), 09 (phone), 13 (shadow), 14 (feet), 16
(her entrance), 19 (the grip). These need drawn action, not just a mouth.

## Top 8 changes, ranked

1. **Cut 07** (finger insert): no new info, can read as a rude gesture at a glance, puts Mummy on the wrong side.
   Give its 1.1 s to 06 (she goes back to her phone, the reason for his rule) and draw the finger rise inside 08 on
   "Mummy," (11.68).
2. **Make the long shots move:** 08 push 1.0 to 1.18 into him; 16 hold wide for her line, then push 1.0 to 1.45 into
   him over 31.9-34.6 for his plea; 17 to 1.10; 18 to 1.08. Floor 2%/s on every shot over 2 s; no shot pulls him
   smaller (05).
3. **Merge 09 and 10** into one 2.9 s shot on the 09 plate: hand lays the phone down (16.86), then reaches for the
   biscuits (18.26). Removes a same-camera jump cut and the arm switching sides.
4. **Cut 02** and start 03 at 1.80: the sunglasses throne becomes the 1.8 s hook; the dangling-feet joke moves into
   03 as two foot kicks in step 2.
5. **Outpaint 18** about 20% to the right so Mummy's whole smiling face is in the punch-line shot.
6. **Hard cuts** instead of dissolves on all day cuts and 16 to 17 (ghost doubles at 6.1, 19.2, 35.6); soft only into
   19 and the fade.
7. **Step 2 action drawings where a mouth will not save the shot:** 05 slide and land on the 8.05 SFX, 14 foot out
   and back, 13 shadow lean, 16 her walk in, 19 the reach and curl (fade cut to 1.2 s so the grip holds).
8. **12 face:** swap the soft smile for a held-in laugh (lips pressed, cheeks puffed, eyes half squeezed, still
   open) so the day ends on a laugh, not a nod. Then: 11 line cross (redraw him on the right), 06 glasses lenses.

Pushback for Sourabh (not in the list, his call): the 7.4 s HOLD after the boss line makes 5.7 s with no voice.
Even with 07 cut and 05 animated it is the scroll point; trimming that hold by about 1.5 s would help more than any
picture change, but it changes the approved audio.
