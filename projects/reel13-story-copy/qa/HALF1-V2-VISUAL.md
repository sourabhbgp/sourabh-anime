# First half v2: visual QA (independent VISUAL reviewer, 2026-12-02)

Render: `media/half1/HALF1-v2.mp4` (80.0 s, 1080x1920, 30 fps). Layout as v1: Scene 1 0.0-28.0, day-two transition
28.0-29.0, Scene 2 29.0-55.5, Scene 3 55.5-80.0 (shot starts 01 55.5, 02 59.2, 03 62.25, 04 68.6, 05 72.75, 06 74.55,
07 77.0). All times are HALF time.

Method: every frame extracted (full size for Scene 3 and Scene 2 shots 02-03); frame-to-frame change scan over all 2400
frames; contact sheets every 0.35 s (Scene 3) and 1 s (Scenes 1, 2); mouth strips every frame or every 2nd frame for every
Scene 3 line and S2-02 / S2-03, each cell marked with the voice stem level; full-size crops of every face, eye, tear and
hand beat; phone-size frames (1080 to 270 wide) of the S3-04 emotional frames; 12-frame averages of a fan in every
classroom shot; hand handedness worked out from thumb side and which face of the hand shows.

## Issues, ranked

| # | Time | Problem | Where in frame | Exact fix | Who |
|---|---|---|---|---|---|
| 1 | 74.70 to 74.73 (S3-06, L1 to L2) | **Her hand jumps.** L1 holds her palm low at her hip (y about 1565) from 74.55; at 74.73 L2 puts the whole forearm and palm up at his chest (y about 1185): about 380 px, a fifth of the frame height, in one frame. After that the reach is smooth (L2 74.73, L3 74.93, L4 75.23 fingertips on the jaw, L5 75.37, cupped 75.5). At phone size the hand pops in at the tenderest moment. | her reaching hand, lower centre | Add 2 in-betweens between L1 and L2 (hand rising palm up from the hip, at about y 1440 and y 1310), as in-place edits of the same plate (`fix1/lefthand/build06.py` method), and put L1, the two new drawings and L2 on twos: L1 74.55, A 74.62, B 74.68, L2 74.75. No retiming of L3 onward and no sound change. | drawing + build |
| 2 | 36.2-44.27 (S2-04) | **New since v1: the near fan's blade is a big dark slab.** The fan v1 left still now turns, but slowly (about one blade pass every 0.5 s), as a huge solid dark blade that sweeps across the tube light and at 40.0 / 40.5 hangs straight down under the housing like a propeller turning in a vertical plane. It is the largest moving shape at the top of the longest shot and draws the eye off the class. (Every other fan is fine, see checks.) | top left quarter | Either (a) spin it as fast as the other fans with heavy motion blur and 50-60% opacity, and flatten the fit so no blade drops more than about 20 px below the housing bottom (the blade plane is horizontal, seen from just under the ceiling); or (b) go back to the v1 still fan (v1 rated that low). Re-check with a 12-frame average: a soft disc, no dark block. | build |
| 3 | 76.6-76.95 (S3-06 end) | The close of the touch is cut short. His eyes close at 76.6 (good, a quiet small smile under her hand) and the dissolve to 07 starts at 76.93: 0.3 s of his closed eyes. The scene's emotional answer (he lets himself be held) is seen, not felt. Everything before it now flows. | whole frame | Hold S3-06 0.5 s longer on the closed eyes and her still hand (cut to 07 at about 77.5); the sound worker extends the room tone and lets the music run, nothing else moves. If the scene must stay 24.5 s, take the 0.5 s from the start of S3-07 (the silhouette exit 77.1 to 78.0 can run 0.5 s faster). | build + sound |
| 4 | 69.73-69.87, 72.40-72.53 (S3-04) | Two syllables read closed at phone size: "-hi" of "nahi" (voice on, mouth a closed line) and "-ein" of "mein" (the thin ee slit). Everything else in his three phrases opens and closes on time. WEAK, not broken. | boy mouth | Use the `fs-slight` open shape (not the slit) at 69.73-69.83 and at 72.47-72.53. | drawing |
| 5 | 74.73-76.95 (S3-06) | Anatomy note for Sourabh's eye, not a fail at phone size. The hand on his cheek is a correct LEFT hand (back of the hand to us, fingers to his ear, thumb on top), as he asked. But by her drape (pallu over the picture-right shoulder, braid over the picture-left one) her torso faces us, so the arm that comes from behind her braid joins her RIGHT shoulder, and the hanging arm on the picture right (burn mark) is by that reading her left. A careful eye could see a left hand on a right arm. At phone size it reads as a natural, tender cup. | her two arms | No change unless Sourabh sees it. If he does: the only fully consistent version is the near (picture-right) arm reaching across her chest with this same left-hand shape, and the burn mark moved to the far arm. | Sourabh's call |
| 6 | 49.0-55.2 (S2-06) | v1 #14 and #15 still open: in profile facing picture left the visible eye is his LEFT eye but it is gold; and a wet drop sits on his lower lid at 54.0-55.2 (the standard says tears only in S3-04). | boy eye | Ask Sourabh (S2 is approved). If yes: recolour that iris brown; drop the drop, keep the catch light. | drawing (if yes) |
| 7 | 62.25-68.6 (S3-03) | Maa's lower lids carry a bright wet line (glossy water along the lid under the cloudy eye, full size at 63.0). At phone size it reads as "eyes a little moist", which suits her shame; strictly it is a tear outside S3-04. | Maa eyes | Ask Sourabh; if strict, dull the line to the lid colour. | drawing (if yes) |
| 8 | 72.75 (S3-04 to 05) | The boy's eyes are brimming with tears in 04 and fully dry in 05 a beat later. Follows the "tears only in 04" rule, so accepted; noted because a viewer can see the jump. | boy eyes | Optional: one brighter catch light on each lower lid in 05 (no water). | drawing (optional) |
| 9 | 77.1-80.0 (S3-07) | Logic nit: his silhouette leaves to the RIGHT, then the door closes from the LEFT on the squeak "he pulls the door as he leaves". Maa is still for the whole 3 s (steam and door move, so not a still frame). | left door, Maa | Optional: let the silhouette leave to the left (mirror its slide), and a small head dip of Maa at about 79.0. | build (optional) |
| 10 | 32.17, 32.63-32.70, 33.10, 33.77 (S2-02) | Four thin open slits left in the bully's line; the rest now opens well, "teri" opens. Nit. | bully mouth | Same medium open shape as 33.27 on those frames. | drawing (optional) |
| 11 | 57.70 (S3-01) | Nit: the closed door's latch bar sits on the hinge side (the door opens from the left edge). Nobody will see it in a dark wide. | door | Leave. | none |

## v1 issues: status

| v1 # | Item | v2 |
|---|---|---|
| 1 | Tears read at phone size; smaller forced smile | FIXED. At 270 px wide the brimming water lines read clearly (69.9 on); the smile on the sad face with brows up reads as smiling through tears, not happy. One tear on the lid edge from 72.0, never falls. No red under the eyes. |
| 2 | Smile only after the eyes reopen | FIXED. Mouth flat and pressed while shut 70.43-70.95, smile from 70.97. |
| 3 | S3-06 visible eye gold | FIXED. Same gold as S3-05 picture-left eye. |
| 4 | "Thank you, Mummy" lip sync | FIXED. Opens on Tha, you, Mu, my; closed on both m's and from 74.37. The "you" O is small but readable. |
| 5 | Touch rushed | FIXED in timing (about 0.9 s that searches, touches the jaw, settles; a thumb stroke after). New defect at its first step: issue 1. |
| 6 | Frozen blade S2-05 | FIXED (12-frame average clean). |
| 7 | Smug half-lid at S3-05 start | FIXED (eyes open from the first frame). |
| 8 | S3-07 door does not move | FIXED: the leaf swings in from 78.2 on the squeak, one leaf, no texture change; Maa left alone in a narrowing slice of warm light. Strong last image. |
| 9 | Boy pops into the S3-01 doorway | FIXED: revealed by the opening door 57.8-58.4. |
| 10 | S2-02 bully lip sync | MOSTLY FIXED (issue 10 leftovers). |
| 11 | KID2 late opens | FIXED. |
| 12 | Maa "Le beta, tera tiffin" | FIXED: clear opens through the line, closed in the breath. |
| 13 | Glossy open mouths S3-03 | FIXED: open and closed lips now the same matte pink. |
| 14, 15 | S2-06 eye side, welling drop | NOT DONE (his call, issue 6). |
| 16 | Double faces in dissolves | FIXED: 48.5 one soft frame, 62.23 and 72.73 two frames. |
| 17 | S3-03 bundle not in her hands | NOT DONE (optional, accepted). |
| 18 | Still fans S2-04 | DONE, but the fix made a new visible problem (issue 2). |

## Checks that passed

- **Maa's hand on the cheek:** palm on his right cheek, fingers to the ear, thumb under the cheekbone, wrist and bangles
  right, her other arm down holding the pallu with the burn mark; no ghost of the old right-arm hand, his jaw never jumps
  (crops at 75.27, 75.40, 75.50, 75.80, 76.20, 76.50, 76.80). Reads tender at phone size. Only issue 1 (and the note in 5).
- **S3-05 hands:** her palms slide out from under the bundle in one in-between; the far palm passes behind her near upper
  arm (no floating hand); no elbow seam.
- **Faces:** gold eye on the picture left in every frontal and three-quarter boy shot (S1, S2-02, S2-05, S3-04, S3-05)
  and on the visible right eye in S3-06. No face drift inside a shot; S3-04 eye and mouth changes on a locked head. The
  one head change (S3-03a to 03b at 65.55) is hidden inside her blink and reads as her dropping her head: keep.
- **Maa:** one steady sad tone; cloudy eyes read instantly; S3-03 lines open and close on the syllables and close in every breath.
- **The boy:** calm and hiding it: wet eyes, flat pressed mouth, then a small forced smile; never a grin.
- **Fans:** every turning fan (S1 02, 04, 05, 07; S2 02, 03, 05, 06) blurs to nothing in a 12-frame average (no still
  blade, no wedge), and in single frames every blade meets the hub (Sourabh's "gap" note is fixed). Only S2-04 is a problem (issue 2).
- **Overlays:** rain only inside the window glass in S3-03, S3-04, S3-06 next to hair (checked at full size); classroom
  rain on the glass only; no paste boxes or seams found at any drawing change.
- **Joins:** S1 fade 27.6-28.0, transition, the white flash 55.0-55.5 easing into the dark kitchen, all dissolves: no
  black, frozen or flashing frames.
- **Poor and matte:** nothing shiny in Scene 3 now that the open mouths are matte.
- **Story read (first-time viewer):** burnt tiffin and bullying (S1), public shame (S2), then the kitchen: the white eyes
  and "Meri aankhein" explain the burnt food, he says it was good while his eyes fill, she cannot see it, she finds his
  face by touch, the door closes on her alone. Clear without words.

## Scene 3 pace (his question)

It no longer drags and the emotion now lands where it matters: S3-04 (4.15 s) is enough for the eyes to fill, close,
reopen wet and smile. Maa's half still flows and lands. The only rushed spot is the very end of the touch (issue 3): his
closed eyes get 0.3 s before the dissolve. Add 0.5 s there and nowhere else.

## Top fixes in order

1. S3-06: two in-betweens for the hand rise (74.62, 74.68) so the reach does not pop (issue 1).
2. S2-04: fast blurred near fan in its own plane, or back to still (issue 2).
3. S3-06: +0.5 s on his closed eyes before the cut (issue 3).
4. S3-04: open shapes on "-hi" and "-ein" (issue 4).
5. Ask Sourabh: S2-06 eye and drop, Maa's lid shine, the arm-side note (issues 5, 6, 7).

## Score

**7.5 / 10.** A first-time viewer stays and now feels the payoff: a boy smiling for his mother while his eyes fill, and
a blind mother finding his face by touch, then the door closing on her. Every v1 blocker is fixed. Sourabh would most
likely send it back for the hand pop at 74.73 and the S2-04 fan slab (both quick fixes); with those and the 0.5 s hold
I expect 8 or more.
