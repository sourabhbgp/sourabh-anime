# S1 v3 visual and feeling QA (Reviewer V, 2026-12-02)

Render: `s1anim/out/s1-step2-v3.mp4` (28.0 s, 1080x1920, 30 fps). Judged fresh against `ref/dl/ref.mp4` 0:00 to 0:28
(band crop). Method: every frame extracted; pair sheets (reference over ours) every 0.5 to 1.5 s; mouth strips every 2nd
frame at full size and at phone scale, marked with the voice stem level; a frame-to-frame change scan to find every
drawing change; every drawing change viewed at full size for hands and faces.

## Findings

| Time / shot | Problem | Where in frame | Exact fix |
|---|---|---|---|
| 0.00-1.70 / 01 | **Lid lift far too late; the burnt food is barely seen.** Ours holds still hands for 0.95 s, the lid only clears the food at about 1.30 s and the dissolve starts at 1.67, so the burnt food (the story point) is fully visible for about 0.35 s. Reference: lid starts rising at 0.10, food readable by 0.50, food held clean 1.0 to 1.7. | whole tiffin | Retime `shots/01/seq.json`: start the lift at 0.10 (v03 onward from 0.10, about 2 frames per drawing), lid clear of the food by 0.90, hold the open tiffin (v21) from 0.90 to 1.70. If the clip sounds must stay at 0.0 and 0.47, let the first lift drawings ride over them. |
| 0.93-1.40 / 01 | **Food boils.** The roti cracks and the aloo pieces change shape on every drawing while the lid moves (compare 0.93 / 1.00 / 1.07 / 1.13). Breaks the "outside the moving region pixel-identical" rule. | tiffin contents, centre | Paste the food and box body from one locked plate (01b crop) under every lid drawing; only the lid and hands may differ between drawings. |
| 0.95-1.60 / 01 | Lid slides flat across the table at the same size instead of lifting toward the camera; reads as sliding, not lifting. | lid, top half | Scale the lid up 3 to 6 percent and add a soft shadow under it while it rises, so it reads as coming up off the box. |
| 4.17-4.23, 5.17-5.23 / 02 | Bully mouth stays closed while the voice is on (two syllables missed). 3.23 and 4.70: mouth wide open in silence. | bully mouth, centre right | In `shots/02/seq.json` move the d07 open shape from 3.233 to 3.20 and close it at the first silent frame; put an open shape (d08) at 4.167 and at 5.167; use d05 (closed) at 4.70. |
| 3.43-3.83 / 02 | Mouth set mixes two styles: a big toothy grin (3.23-3.37, 4.70-5.10) and thin dark slits (3.43-3.83). At phone size the slit frames read as closed, so "tera khaana" looks unsaid. | bully mouth | Use one mouth set for the shot: medium open shapes in the same drawn style as the grin, readable at phone size; drop the thin slit drawings. |
| 1.70-5.53 / 02 | Missing motion vs reference: the reference bully leans in toward the boy as he speaks and pulls back; ours rests on his arms with only a small head tilt at 4.6. | bully body | Add a slow whole-body drift of the bully (not a warp: move the full cut-out figure) 15 to 25 px toward the boy over 3.1 to 4.5, back a little by 5.3. |
| 12.30-12.47 / 04 | **Off-model "O" mouth.** The O sits higher on the face (almost under the nose), is tiny and pursed (comic duck face) and a dark mole appears on the cheek right of the mouth for these 6 frames only, then vanishes. | bully mouth and cheek, centre | Redraw the O shape at the same mouth position as the other shapes, rounder and larger, no cheek mark; or replace it with the medium open shape (d05/d06). |
| 11.77-15.47 / 04 | **Eye-line away from the boy.** The bully's pupils look to picture right while he insults the boy, who sits in the foreground picture left. Reference: he looks down-left at the boy. | bully eyes | Redraw the eye set with pupils to picture left, lids half down (smug), for every mouth drawing in the shot. |
| 14.80-14.97 / 04 | Clenched bared-teeth grimace on "bekaar" reads angry or disgusted, not smug. Reference is a loose smug smile. | bully mouth | Swap d11 for a relaxed open "ae" shape with the corners up. |
| 11.77-15.47 / 04 | Missing motion vs reference: reference bully starts leaning toward the boy and sits up and back as he talks, head bobbing on the beats. Ours is fully locked. | bully head and body | Keep the face locked but move the whole bully figure: a slow 10 to 20 px rise and lean back 11.8 to 12.6, one small nod on "bahut bekaar" (14.4). |
| 15.17-15.57 / 04 to 05 | **Ghost double face.** The 10-frame dissolve from the close bully into the wide laugh overlays two different-size bully faces; at 15.40-15.50 a laughing head sits inside the talking head. Very visible on a phone. Plan says 4 frames; reference is a hard cut. | centre | Hard cut at 15.47 (dissolve frames 0 for 05 in `build.py` MOVE), or 3 frames at most. |
| 1.67-1.83 / 01 to 02 | Same issue, milder: the tiffin food floats over the bully's face for 6 frames. Reference cuts hard. | centre | Hard cut, or 3 frames. |
| 15.57-17.10 / 05 | **Laugh with a locked head.** Only the mouth and eyes change; the head and shoulders never move. A big laugh with a frozen head reads pasted on. Reference: head goes back, shoulders shake, then he turns. | bully head and shoulders | Use the plan's 05a head-back pose: 3 to 4 drawings of the head and shoulders going back and bouncing on the laugh peaks (15.8, 16.4, 16.9), whole figure moved, not warped. |
| 17.20-17.30 / 05 | **Turn pops.** The body goes from full front to three-quarter back in one drawing change (largest single jump in the scene), then continues on 5-frame holds (17.30, 17.47, 17.63, 17.80, 18.03), so the turn stutters at about 6 drawings per second. | bully, right half | Add 2 in-betweens between d14 and d15 (the front to three-quarter step) and put the turn on 2s or 3s: about 10 drawings over 17.2 to 18.0. |
| 18.50-19.93 / 05 | Bully freezes for 1.4 s in profile with a fixed toothy grin. Reference: he ends with his back to us, head down, idle, small body shifts. | bully, right half | Finish the turn further (back of head to camera, grin hidden) and add one small shoulder shift or head dip around 19.0. |
| 20.77-21.63 / 06 | Hand holds dead still for 0.9 s between the two scrapes; scrapes are on 4s (about 7 drawings per second) and look choppy at full-screen size. Reference keeps the chopsticks moving through the whole shot. | hand, top left | Add a slow drift drawing or two in the hold (the finger settles, lifts slightly before scrape 2) and put the scrapes on 2s or 3s. |
| 20.00-22.83 / 06 | The hand at full-screen size reads stubby (three visible fingers, very wide knuckle block, no wrist). Not wrong, but the biggest hand in the reel and the eye goes there. | top left | Redraw once with a visible wrist entering from the left edge, slimmer child fingers (he is about 11), four fingers readable. |
| 24.07-28.00 / 07 | **Boy frozen with his hand at his mouth for 4 s.** Hand goes up at 23.9 and never comes down; only one blink at 26.9. Plan: hand to mouth once. | boy, left | Bring the hand back down to the tiffin by 25.0 (reuse the 23.83 drawing), then hold head-down still; that reads as "alone" not "stuck". |
| 23.80 / 07 | All group heads change expression in the same frame (one swap), reads as a cut inside the shot. | group, right | Stagger the group changes by 2 to 4 frames per head, or swap one head per drawing. |
| 7.79-11.79 / 03 | Son lip sync is right (opens on syllables, closed in the 9.33-10.33 silence and from 11.60) but the mouth is very small; at phone scale only some shapes read. | boy mouth | Make the two most open shapes (aa, ee) about 30 percent bigger; keep the rest. |

Checks that passed:
- Lip sync, only the speaker moves: the boy never talks under the bully's lines (02, 04, 05); the bully's mouth is not seen in 03.
  Mouth closed in silences in shots 02 (except 3.23, 4.70), 03 and 04 (14.33 slight).
- Gold eye: the boy's RIGHT eye is gold on the picture LEFT in every shot where the face shows (02, 03, 04 foreground, 05, 07), matching `S0-boy.png`.
- No smile on the boy anywhere; his face matches the sheet; eyes stay down in 03 with one blink at 9.73.
- Hands checked at full size at every drawing change (01 both hands, 02 and 03 eating hand, 05 bully hand, 06, 07): no extra or fused fingers, no floating hands, no visible paste seams, no ghost limbs (only the dissolve ghosts above).
- Rain sits only on the window glass (03, 05), never on the boy's hair; it moves and does not shimmer.
- Head locked in talking shots, no part warps, no cloth flutter.

## Top fixes, in order

1. Shot 01: start the lid lift at 0.10, food clear by 0.90 and held to 1.70; food and box locked (no boiling).
2. Hard cut (or 3 frames at most) into shot 05 and into shot 02: remove the ghost double faces.
3. Shot 04: bully eye-line to the boy (picture left); fix the off-model O mouth and cheek mole; soften the bared-teeth grimace.
4. Shot 05: laugh with head and shoulders going back; smooth the turn (in-betweens at 17.2 to 17.3, on 2s or 3s); end turned away, not frozen grinning.
5. Shot 07: bring the boy's hand down from his mouth by 25.0.
6. Shot 02: one bully mouth set that reads at phone size; fix the missed and silent-open syllables; small lean-in.
7. Shot 06: keep the hand alive between scrapes; scrapes on 2s or 3s; slimmer child hand.
8. Shot 04 and 02: whole-figure body drift on the bully to match the reference's leans.

## Feeling vs the reference

The mood is right: grey rain, a run-down classroom, the boy small, head down, eating quietly, never reacting. Shot 03 and the
lonely wide in 07 are the strongest. What breaks it: the food reveal is too short to land; the bully looks away from the boy
while insulting him, so the cruelty does not hit; the laugh and turn feel mechanical; the boy freezes with his hand at his mouth
at the end. Two ghost dissolves pull a viewer out at exactly the beats that matter.

**Score: 6/10.**
