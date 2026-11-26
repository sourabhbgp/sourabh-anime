# Visual QA: ep 01 "Ghar Ka Naya Boss", step 1 v2 (2026-11-27)

Render: `step1/out/step1-v2.mp4` (48.25 s, 1080x1920, 30 fps), audio A2, shots from `audio/timing-A2.json`, moves
from `step1/build.py` MOVE. Watched as a stranger (2 fps contact sheets), then each shot at start, middle and end,
and every join and pose swap at full size. Step 1 has no lip sync, blinks or in-betweens by design: listed as step 2
needs, not failed. Camera speed = zoom change / (shot length + 0.4 s), the builder's ease window.

## Shot table

| Shot | Keep / cut / change | Why | Exact change |
|---|---|---|---|
| 01 Papa's hand, 0.00-1.80 | keep | Softened face (proud closed smile, eyes up at Papa) is right: he is being trusted. 2.3%/s push reads. Calm picture, but the line sets up everything. | Step 2: hand pats once on "dhyan rakhna" (1.21-1.50), one blink, small nod. |
| 02 feet insert, 1.80-2.40 | **cut** (again) | At 0.6 s it now reads "little feet dangling". But it **breaks continuity with 03, the very next shot**: 02 has knees bent over the seat edge, feet hanging; 03 has his legs straight out along the cushion, soles to camera. A stranger sees two different sittings back to back. And the dangling-feet joke is now drawn properly in 05a (sitting on the edge, feet well above the floor), so 02 says it twice. It also delays the hook picture. | Delete. 03 starts at 1.80 (glint at 2.38 still lands inside 03). If Sourabh wants to keep it: redraw 02 from 03's pose (legs straight, feet past the cushion edge, a big drop below), not dangling. |
| 03 throne, 2.40-6.20 | keep (strongest frame) | Low angle, glasses on, arms crossed, laughing: the boss reads muted in under 1 s. 2.4%/s push to his face works. | Gets 0.6 s from 02. Step 2: lip sync, chin lifts on "boss" (4.84), a toe wiggle on the soles in the foreground (cheap life, the feet are 20% of the frame). |
| 04 Mummy reverse, 6.20-7.30 | keep | Clear "she noticed" beat, 1.1 s is enough. At phone size the eyebrow is barely raised: she reads "pleasant", not "really?". | Step 2: one brow rises on the cut (2 drawings, features only), eyes then drop back to the phone at ~7.0 (that drop motivates 06). |
| 05 slide, 7.30-8.70 | keep, retime | 05a > 05 now shows the slide on the chair-slide sound: v1 fixed. But the hands-on-hips pose is on screen only 0.7 s (8.0-8.7): the script's "hold for comedy" is gone. The 10-frame crossfade 05a > 05 shows two boys at once (frame 8.1: sitting ghost over standing). | Swap pose at 7.75 (on the slide SFX start, not +0.25) so the boss pose holds ~0.95 s. Step 2: 1 in-between (feet touching down, knees bent) replaces the crossfade; a small chest-out bounce on landing. |
| 06 over his shoulder, 8.70-10.29 | keep | The motive for his phone rule (she ignored the new boss) and the first shot with both in the room. Glasses now seen from behind: v1 fixed (thin, fine at phone size). 1.59 s is the minimum for a figure this small. Push 4%/s is the fastest in the film and suits a "he marches in" beat. | Step 2: his head tilts at ~9.3; her thumb scrolls once. |
| 08 two-shot, 10.29-14.90 | keep | Finger reads clearly as an index finger (no rude misread). 1.0 to 1.18 push (3.6%/s) brings his stern face up by "aankhein": v1 fixed. Mummy looks at him amused: right. | Step 2: finger starts at the hip and rises on "Mummy," (10.35), wags on "zyada" and "nahi"; head shake on "kharab"; her smile widens on "jayengi". This is the longest talking hold; without the wag it is a dead still. |
| 09 table, 14.90-17.80 | keep | One plate, one camera, phone laid down then reach: v1 jump cut and arm side-swap fixed. The arm crossfade (16.35-16.68) shows two arms at once. Push 1.5%/s is at the static floor. | Step 2: 2 or 3 hand drawings on `plates/S1-09-plate.png` (lift off the phone, travel, open over the plate), phone contact on 15.45, tick on 16.85. Drift with the hand right to left (fx 0.65 to 0.40) instead of a centred push. |
| 11 stop palm, 17.80-20.40 | keep | Line cross fixed: he is picture-right, she left, as in 08. Clear gag: palm out, her hand caught over the plate, her brows up. Note it is now almost the 08 camera again, only ~1.3x closer; works because 09 sits between, but it is not the "side medium" the script asked for. Push 1.7%/s. | Push 1.0 to 1.10 toward the gap between his palm and her hand (fx 0.45). Step 2: palm snaps out on "khana" (18.47), head shake on "biscuit"; her fingers pull back on "biscuit!" (19.54). |
| 12 Mummy close-up, 20.40-21.90 | keep, small fix | Held-in laugh replaces the soft smile: v1 fixed. Eyeline picture-right, to him: right. Two notes: the narrow eyes read nearly closed at phone size (rule: eyes open on laughs), and the crow's-feet lines plus puffed cheeks age her past ~35. | Features-only edit: irises clearly visible (eyes 60% open, not slits), remove the eye-corner lines. Step 2: one held-in snort (shoulders up, cheeks puff more) at ~21.2, then hard cut to night. |
| 13 night corridor, 21.90-23.90 | keep | The turn lands: warm smile, hard cut, blue corridor, music gone; the shadow says "small boy in the doorway". Dark closed door at the far end plus a still shadow tips toward horror over 2 s. Push 1.7%/s. | Lock the camera (a locked frame is what makes the shadow's move readable). Step 2: shadow leans forward once and pulls back (~22.9). Keep the warm spill bright. |
| 14 feet at threshold, 23.90-26.10 | keep, must animate | The only "wants to go, can't" picture. As a still with one foot already lifted, under two rustles, it is dead for 2.2 s; push 1.15%/s reads static. Bottom third is empty blue floor. | Lock the camera, reframe 10% lower (fy 0.45) so the feet sit at the centre. Step 2: foot lifts on 24.4, hovers, pulls back on 25.35, toes curl (3 drawings). If step 2 cannot draw it, cut 14 to 1.2 s and give 1.0 s to 15. |
| 15 leaning out, 26.10-28.28 | keep | Back of head, voice into the dark: lonely, right. Push toward the corridor end (fx 0.65): v1 fixed. | Step 2: lean on "Mummy..." (26.55), fingers tighten on the door edge. |
| 16 Mummy arrives, 28.28-30.41 | keep | Sides now agree with 15 (door leaf picture-right from the corridor) and with 17/18 (him left, her right): v1 fixed. Her mid-stride pose reads "she came". | Hard cut in (see joins). Step 2: she walks in from the right edge (2 drawings, 28.28-28.9) so the cloth rustle has a picture; her head tilts on "boss?". |
| 16b his plea, 30.41-34.30 | keep | The new close-up is the right call: his worried face carries "Bathroom jaana hai... saath chalo na". Face, light and door edge all match 16. 3.9 s at 1.9%/s. | Step 2: lip sync, eyes flick down on "bathroom", up to her on "saath chalo na", fingers squeeze the door edge. |
| 17 side two-shot, 34.30-37.76 | change (staging) | **New geography break:** in 16 and 16b he is clinging to the door inside the lit doorway; in 17 (and 18, 19) they both stand several metres out in the dark corridor with the bedroom door far behind them. He has crossed the corridor he was too scared to step into, before she even agreed. The ending's meaning (he goes out only holding her fingers) is undercut. Faces and power picture (big bending mum, small boy looking up) are good. | Redraw 17 and 18 at the doorway: him on the threshold, one hand still on the door frame, warm light behind him; her in the corridor bending in from picture-right; camera along the corridor wall at child height. If no redraw: accept, but know 16 > 17 reads as a jump. Step 2: her lip sync, head tilt on "aap ho na?", his eyes drop on "boss" (36.12). |
| 18 sheepish, 37.76-42.95 | keep, add one drawing | Mummy's whole face is in now: v1 fixed. His punch face is right. But he is already in the sheepish head-rub pose from 37.76, so the 2 s pause has no change in it: the pause is where the laugh is built. Push 1.4%/s reads static over 5.2 s. | Step 2: open 18 on him looking up at her, "caught" (same plate, features plus arm), eyes slide away and hand goes to the head at ~39.0, then the line. Her smile widens after "boss ho" (42.17), one blink. Push 1.0 to 1.12. |
| 19 hands, 42.95-48.25 | keep, must animate | The right ending and the brief's picture. Still the v1 problem: the grip is done at frame 1, so the payoff (his hand finding hers) never happens; 5.3 s on one still is the weakest stretch. His hand wraps mainly her index finger (brief: two fingers). The 5% pull-out at 0.9%/s reads as nothing. | Step 2: her hand hangs alone (42.95), his enters bottom-left ~43.4, curls round two fingers by ~44.5 (hand-action method, 3 or 4 drawings), her fingers close on his, then a walking sway with the warm doorway drifting past (45-47). Hard cut or 3 frames in from 18. |

## v1 issues: fixed or not

| v1 item | v2 |
|---|---|
| Cut 07 finger insert | fixed (cut, time to 06) |
| Long shots move (08, 16, 17, 18) | 08 and 17 fixed; 16 replaced by 16 + 16b (better); 18 still 1.4%/s; 14, 19 still static |
| Merge 09 + 10 | fixed (one plate, arm consistent) |
| Cut 02 | **not done** (kept at 0.6 s by the audio brief); now also contradicts 03's pose |
| Outpaint 18 | fixed |
| Hard cuts instead of dissolves | day: fixed. Night: **new ghosts** at 13>14 (23.9: giant legs over the corridor shadow), 14>15 (26.1: legs over the small boy) and 15>16 (28.28: two boys and a ghost Mummy), and 18>19 (42.95: a giant hand over both faces) |
| Step 2 action drawings | 05a, 09m/09n, 16b drawn; 13, 14, 19 still need them |
| 12 held-in laugh | fixed (eyes too closed, ages her: small edit) |
| 11 line cross | fixed |
| 06 glasses lenses | fixed |
| 01 face softer | fixed |
| Trim the 7.4 s hold | fixed (no-voice stretch now 4.4 s, 5.95-10.35, three pictures) |

## Whole film

**As a stranger, straight through.** The day half reads on pictures alone and is tighter: boss, she notices, he
lands, he lays down the phone rule, she obeys, he stops the biscuit, she holds in a laugh. The night half reads too.
The story survives muted. What breaks the spell now is not missing shots but the joins: four night dissolves show
two pictures at once, and the night geography walks him into the corridor before he should be there.

**Hook (0-3 s).** Half yes, unchanged. 01 is sweet, not surprising; the stop is the sunglasses throne, still behind
a 0.6 s feet insert at 2.4 s. Cutting 02 brings it to 1.8 s. Step 2 should give 01 life in its first 0.5 s (the pat)
so the first frame is not a still.

**Night turn.** Lands (hard cut, warm to blue, music out). 13 + 14 are 4.65 s with no voice and no music on two
stills: the most likely scroll point after the hook. Only drawn movement (shadow lean, foot out and back) saves it.

**Ending.** The idea lands; the picture still does not, because the grip is done before we arrive. Step 2's most
important shot.

**Rhythm.** Day is good now: no stretch over 4.4 s without voice, and a picture change every 1.1 to 2.9 s around
it. Night: two silent stills (13, 14), then talk, then the 2 s pause in 18 (needs its drawn look-away), then 5.3 s
of hands.

**Camera.** 17 of 18 shots push in, each starting and stopping inside its own shot (the ease window is the shot
plus 0.2 s, so every cut begins nearly still and ends nearly still: the stop-start look v1 named is still there).
Under the 1.5%/s floor: 14 (1.15), 18 (1.4), 19 (0.9). Variety to add: lock 13 and 14 (the drawn movement is the
move), drift 09 with the hand, push 18 to 1.12, let 19 drift sideways with the walk. Carry speed across same-scene
joins (start each shot already moving).

**Joins.** Day: all hard, clean. Night: change 13>14, 14>15, 15>16 to hard cuts (each is a new angle across the
threshold; 6-frame dissolves only show ghosts) and 18>19 to a hard cut or 3 frames, ideally a cut on action (his hand
leaves his head in 18, enters in 19). Keep the final 1.2 s fade. Pose swaps 05a>05 and 09m>09n crossfade 10 frames
and ghost; step 2 in-betweens replace them.

**Faces vs lines.** All match: 01 proud-trusted, 03 proud, 08 stern-cute, 11 stern, 12 held-in laugh, 15 small,
16b worried, 17 hopeful/caught, 18 sheepish. Weak: 04 (brow too small to read), 18 (no "caught" before sheepish).

**Will read as a dead still even with lips and blinks:** 13, 14, 19 (no dialogue at all) and 09 (hand action).
These need drawn action.

**3 strongest.** 03 the throne. 11 stop palm with her caught hand (now on the right side). 16 > 16b: she arrives
wide, then his worried face for the plea (the best new cut in v2).

**3 weakest.** 19 (5.3 s still, grip already done). 13 + 14 (4.65 s silent stills, horror risk). 17/18 geography
(he is out in the corridor before she agrees) together with the night ghost dissolves.

## Top 8 changes, ranked

1. **Night joins to hard cuts:** 13>14, 14>15, 15>16 hard; 18>19 hard or 3 frames (cut on his hand action in
   step 2). Ghost doubles at 23.9, 26.1, 28.28, 42.95. One-line change in `build.py` MOVE (dissolve column).
2. **Restage 17 and 18 at the doorway** (him on the threshold, hand on the frame; her bending in from picture-right;
   camera along the corridor wall). He must not be out in the corridor until he holds her fingers in 19.
3. **Cut 02** again: it contradicts 03's straight-leg pose back to back, repeats 05a's dangling joke, and delays
   the hook to 2.4 s. 03 starts at 1.80. (Or redraw 02 from 03's pose; his call, since he kept it.)
4. **19 animated:** her hand alone, his hand enters, curls round two fingers, her fingers close, walking sway;
   hard cut in. Without it the ending is a 5.3 s still.
5. **13 + 14 drawn movement and locked camera:** shadow lean (22.9); foot lifts on 24.4, hovers, pulls back on
   25.35. If 14 cannot be drawn, cut it to 1.2 s.
6. **18 gets its pause:** open on a "caught" look at her, eyes slide away and hand to the head at ~39.0, then the
   line; her smile grows after 42.17; push to 1.12.
7. **Camera floor and variety:** 14, 18, 19 above 2%/s or locked on purpose; lock 13 and 14; 09 drifts with the
   hand; start each shot already moving instead of easing from zero at every cut.
8. **Small picture fixes:** 05 pose swap at 7.75 so the boss pose holds ~0.95 s; 12 eyes visibly open and no
   crow's feet; 04 brow raise drawn in step 2; 11 push to 1.10 toward the palm and her hand.
