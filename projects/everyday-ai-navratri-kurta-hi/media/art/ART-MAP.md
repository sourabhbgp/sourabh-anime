# Art map: reel five (Navratri kurta), S1

Account: ChatGPT bottom left shows "qyg7uh8ij / Plus" (the Plus account named in docs/STATE.md; the brief's "Sourabh
Kumar" is the same account's greeting name, "Good to see you, Sourabh").

Chats (parallel tabs, so several):
- Shop chat (A, C2, C3): https://chatgpt.com/c/6accc6b9-aa74-83ec-8935-e8873eeebade
- Costume chat (B, C1): https://chatgpt.com/c/6accc6be-fc44-83ee-a2b1-6f40f2b7a727
- M1 chat (M1, then D mouths): https://chatgpt.com/c/6accc9ef-1c30-83e8-8c69-dc3c323810ad
- M2 chat: https://chatgpt.com/c/6accc9f5-06c0-83ee-9fd4-a0e5f5fcfaf8
- E1 chat: https://chatgpt.com/c/6accd303-1b64-83e8-abb8-71267901a690

Images generated: 10 (A, B, C1, C2, C3, M1, M2, D, plus E1 which came back as two versions). No cap message.

## Image plan

| # | Item | Full or small | Depends on | Uploads (why mistake-free) | Status |
|---|---|---|---|---|---|
| A | Shop location sheet, 4 views | 4 full | none | `brand/characters/home-location-sheet.png` (style only, character-free) | kept |
| B | Costume sheet | 4 full | none | `brand/characters/mummy-beta-sheet.png` (approved sheet) | kept |
| C1 | S1 P1 to P4 | 4 full | A, B | shopA4, shopA1, shopA2 (character-free), grid-B-costume (checked: hands covered, hem below knee) | generated, FAILS checks, kept for reference |
| C2 | S1 P1 to P4 with four camera angles, 2D style for shop and people | 4 full | A, B | same as C1 (NOT any C1 panel) | kept as static versions; P2 and P3 fail framing |
| C3 | Framing fix: P2 and P3, two tries each | 4 full | A, B | shopA1, shopA3, grid-B-costume (no C1 or C2 panel) | P2 = slot TL, P3 = slot BL kept |
| M1 | Tilt-up single image, 2:3 | 1 full | A, B | grid-B-costume, c2-p1 (2D style, passes), shopA1 | kept, replaces P1 in the cut |
| M2 | Push/pull single image, 3:2 | 1 full | A, B | grid-B-costume, c2-p1, shopA2, shopA1 | made before the S1 change; labelled for S5/S6, needs a redraw for that brief |
| D | Mouth sets, Mummy P2 + Beta P3, 4 states each | 8 small, one 4x2, split locally into two 2x2 | C3 | `face-1024.png` crops of c3-mummyA-hd and c3-betaA-hd (checked: correct faces) | kept |

## Grid A (`grid-A-shop.png`) = `brand/characters/shop-navratri-sheet.png`

| Slot | File | Check |
|---|---|---|
| TL | `shopA1-trial.png` | Wide to the trial room (maroon curtain closed, ring rod), two tall mirrors to its right, blank banner, stool. No people, no text. PASS |
| TR | `shopA2-front.png` | Open front: marigold toran, scooters, blue cycle rickshaw, string lights, lit pandal gate with a Durga image far off. No people. PASS |
| BL | `shopA3-counter.png` | Counter with marigold garlands, framed Durga picture with garland, incense stick smoking, diya. PASS |
| BR | `shopA4-curtain-low.png` | Low view: curtain open (tied back, rings bunched left), empty trial room with bench, mirrors to the right. PASS |

## Grid B (`grid-B-costume.png`) = `brand/characters/beta19-kurta-costume-sheet.png`

| Slot | File | Check |
|---|---|---|
| TL | `costB1-beta-front.png` | Beta 19, clean-shaven, deadpan. Hem just below the knee, sleeves cover the hands fully, dropped shoulders, grey track pants, white shoes. 2 arms. PASS |
| TR | `costB2-beta-armsout.png` | Arms out, empty sleeves well past the hands, no fingers. PASS |
| BL | `costB3-beta-side.png` | Side view, hem below knee, dropped shoulder seam. PASS |
| BR | `costB4-mummy.png` | Handbag strap on her RIGHT shoulder, LEFT arm under the packets with left hand over the front, right arm hangs, hand complete. Closed-lip smile. Packets read as 3 (clear, mustard, dark green), not 2. PASS (minor: packet count) |

## Grid C1 (`grid-C-s1.png`): generated BEFORE the camera-angle change, kept, not used

Crops `c1-p1..p4.png`, upscaled `c1-p1..p4-hd.png`, contact sheet `s1-contact-c1.png`.

| Slot | Angle | Check |
|---|---|---|
| P1 | eye-level-ish, not low | FAIL: fingertips show at both sleeve ends (sleeves must cover hands), hem reads at or above the knee, chest in frame. Curtain tied back (ok). |
| P2 | eye level, medium | FAIL framing: Mummy full body about 73 % of panel height (rule: about half). Otherwise right: right hand open toward Beta, packets in left arm, bag on right shoulder, lips closed. Beta's sleeve at left edge. |
| P3 | eye level, medium | FAIL framing: Beta about 71 % of panel height. Otherwise right: arms out, empty sleeves, deadpan, mouth closed, mirrors on the right. |
| P4 | eye level, wide toward the street | Mostly PASS: both small, Beta left, Mummy right gesturing with her right hand, shop boy, customers, street lights. Missing the two mirrors. Hands and arms count correct. |

## S1 as cut (coordinator, 2026-10-12): 3 shots

180-degree rule: Beta always LEFT of frame (trial-room side), Mummy always RIGHT. Style: everything flat 2D cartoon
(shop sheet A is semi-realistic 3D, used for layout only from C2 on).

| Shot | File | Angle and camera path | Check |
|---|---|---|---|
| 1 reveal | `m1-tilt.png` (1024x1536), `m1-tilt-4x.png` (4096x6144) | MOVING: low camera at the trial room looking slightly up. A 9:16 window starts on his shoes and tilts up to his face (about 1.5 s); at the end Beta is about half the window. | Beta shoes to hair about 73 % of image height (asked 60 to 70). Curtain open on the LEFT, rings bunched on the rod, TWO mirrors on the right. Sleeves cover his hands, no fingers. Hem at or just below the knee (low-angle foreshortening). Deadpan, mouth closed. 2 arms, no third hand. PASS |
| 2 Mummy talks | `c3-mummyA.png`, `c3-mummyA-hd.png` (1440x2549) | Over the shoulder from BEHIND Beta: his blurred mustard shoulder in the left foreground, Mummy right facing camera, eye level. Frame cuts at her knees. | Mummy head top to frame bottom about 58 % of panel height (rule about half; a touch over, chosen over try B for a readable lip flap; face about a quarter of panel width, smaller than the one third asked). Bag strap on her RIGHT shoulder, LEFT forearm under the packets with left hand over the front, RIGHT hand open palm up toward Beta, both hands complete. Packets read as 2 plus a clear back layer (may read as 3). Proud smile. PASS (framing marginal) |
| 3 Beta talks | `c3-betaA.png`, `c3-betaA-hd.png` (1440x2592) | Reverse angle from Mummy's side, about EYE LEVEL (not low), Beta in the open curtain gap on the LEFT, the two mirrors to his right. | Beta head to shoes about 58 % of panel height (marginal). Arms out, empty sleeves, no fingers, hem below the knee, white shoes on the doormat. Deadpan, mouth closed. PASS (framing marginal) |

Alternates in the same grid: `c3-mummyB.png` (Mummy behind a display table, about 33 %, face small) and `c3-betaB.png`
(Beta head to toes about 34 %, face small). Use these if the framing gate rejects 58 %.

Lip flap: `mouths/p2-mummy/` (box 800,990 size 520 on c3-mummyA-hd, mouth centre 259,320 in face.png) and
`mouths/p3-beta/` (box 490,560 size 380 on c3-betaA-hd, mouth centre 237,225). Grid `grid-D-mouths.png` (4x2) was split
into `mouths/*/grid-mouths.png` (2x2) for `align_mouths.py cut`; `mouth0..3.png` and `check.png` made, check.png
looked at: mouths sit in place, skin matches, no visible seam. PASS. Mummy mouth0 is a closed smile; the base panel shows a
hint of teeth, so mouth0 is the "closed" state.

Contact sheet: `s1-contact.png` (full size, 2560 high): M1, P2 (c3-mummyA), P3 (c3-betaA), then the C2 statics P1 and P4
for comparison.

## Grid C2 (`grid-C2-s1.png`): four angles, kept as static versions

| Slot | File | Angle | Check |
|---|---|---|---|
| TL | `c2-p1.png`, `-hd` | Low (shin height) at the trial room, knees down | Shoes, grey pants, hem, one sleeve tip, no fingers. Curtain left, mirrors right. PASS (static alternative to M1) |
| TR | `c2-p2.png`, `-hd` | Over the shoulder behind Beta | Mummy about 78 % of panel height. FAIL framing (replaced by C3) |
| BL | `c2-p3.png`, `-hd` | Eye level, Beta in the doorway | Beta about 68 %. FAIL framing (replaced by C3) |
| BR | `c2-p4.png`, `-hd` | High angle from above the counter, wide | Both small, Beta left, Mummy right with right hand open, no fingers on Beta, shop boy, customers, street. The two mirrors are not clearly shown. Not used in S1 |

## Moving shot for the ending: M2 (`m2-ending-s5s6.png` 1536x1024, `m2-ending-s5s6-4x.png` 6144x4096)

Labelled for S5/S6 (the coordinator's latest call; an earlier note said S4). Intended camera path: a slow pull-back
and rise over the whole shop. High angle from above the counter: trial room with two mirrors on the left, open street
front with the pandal gate in the centre back, shop boy on a stool, a mother bargaining, a girl with a dupatta. Beta
left and Mummy right with her right hand open toward him; Beta has no fingers showing; her bag is on her right shoulder
and her left arm holds the packets. Checks: hands and arms PASS, continuity PASS. Off spec: Beta and Mummy are about 50 %
of image height (asked 25 to 30). It does NOT have the S5/S6 content (other mothers holding big clothes on their kids,
the four at the mirrors), so it needs a redraw from the S5 brief; keep it as a layout reference.

## Open issues (2026-10-12)

1. FIXED 2026-10-12 (`fix_curtain.py`): band removed on `c3-betaA-hd.png` (pre-edit kept as `c3-betaA-hd.pre-curtain.png`); diff box x 168 to 329, y 958 to 1111, nothing outside it; the curtain keeps a gentle pinch where the band was. `c2-p1` has no band (checked at full size). Was: Curtain continuity: in `m1-tilt` the maroon curtain hangs loose (rings bunched, no tie-back); in `c3-betaA` (and
   `c2-p1`) a maroon tie-back band holds it at mid-height. Options: remove the band locally on c3-betaA-hd (small-object
   removal, diff against the pre-edit file), or accept.
2. M1 tilt geometry: the image is 1024x1536; a 9:16 window is at most 864x1536 (full height). Beta spans about 1115 px
   (73 %), so with the window at full height there is no room to tilt and Beta stays at 73 %. Keeping him at about half
   the window would need about 2230 px of height. As drawn, the shoes-to-face tilt with Beta at half the window can't be
   cut from this image.
3. P2 base mouth: c3-mummyA shows a hint of teeth, so the bare panel must never show; always draw a mouth layer
   (mouth0 = closed) over it. Put this in `video/LIPFLAP.md`.
4. Mummy's packets read as 2 plus a clear back layer (may read as 3).
5. Two mirrors not clearly shown in c2-p4 (unused); M2 is 3:2, so a 9:16 window sees only 37 % of its width.

## E1 establishing shot (S1 opening, about 1.5 s): `e1-street.png` (1536x1024), `e1-street-4x.png` (6144x4096)

Chat: https://chatgpt.com/c/6accd303-1b64-83e8-abb8-71267901a690. Uploads: a person-free crop of c2-p1-hd (right
third: mirrors and shelves, flat 2D style reference), shopA2-front and shopA1-trial (layout only, character-free).
ChatGPT returned two versions (an A/B choice); 1 image request, 2 images.

Camera path (MOVING): seen from across the street, slightly high. The 9:16 window glides from the street on the LEFT
(pandal gate, dandiya girls, rickshaw) to the shop front on the RIGHT, then pushes in toward the closed maroon curtain
at the back of the shop. A 9:16 window at full height is 576 of 1536 px wide (37 %), so the glide has about 960 px of
travel.

| File | Check |
|---|---|
| `e1-street.png` (kept, version 1) | Festival cues across the full width: marigold garlands and string lights over the whole road; lit Durga pandal gate far LEFT with Durga Maa and the lion inside; two girls in chaniya cholis with dandiya sticks walking toward it; balloon and toy seller; shoppers in bright clothes with shopping bags; scooters and a blue cycle rickshaw; deep blue evening sky. RIGHT: our shop's open front with marigold torans, lit diyas along the step, shelves of kurta packets, garlanded counter, shop boy on a stool, a shopkeeper and shoppers, and at the BACK the trial room with the maroon curtain CLOSED on its ring rod and the TWO tall mirrors beside it. Banner board blank. No Ravan. Beta and Mummy not in the image (no mustard kurta, no cream and green salwar). Hands and arms of visible people fine at this scale. One local fix: a tiny pseudo-text badge on the foreground scooter's rear was blurred out (changed box 189,913 to 253,964 only; pre-edit file `e1-street-raw.png`). Number plates blank. PASS |
| `e1-street-alt.png` (version 2, not used) | More festive girls in front, but the camera is at street level and the trial room sits right at the shop entrance, not at the back: wrong geography for the push to the curtain. |

Style note: E1 is flat 2D and matches C3/M1. The interior through the front matches the S1 shop (curtain left, two
mirrors to its right).

# S2 to S6 (2026-10-12, brief `ART-BRIEF-S2-S6.md`)

Account "qyg7uh8ij / Plus" confirmed. Images for S2 to S6: 23 (22 requests; R3 came back as two versions). Day total
33, no cap message. Chats: one per tab and request (links in the browser history of each grid below):
G2 https://chatgpt.com/c/6acd0c7e-8ff8-83ee-bfb6-d8c1cd6c99d9, R4 https://chatgpt.com/c/6acd0d1b-7c28-83ec-8dd6-8f60acab8796,
M2c https://chatgpt.com/c/6acd0d24-9174-83ee-9ad1-9f0ac521c460, R1 https://chatgpt.com/c/6acd08d3-b1a0-83ee-b94c-bb428896ad5b,
R2 https://chatgpt.com/c/6acd08e9-48c0-83ec-a08b-6cc857c0cb41, R3 https://chatgpt.com/c/6acd0904-dcdc-83e8-a03a-19be82328db3.

## What happened

- H, I, J (first tries, eye level, "cut at the knees"): every person 65 to 85 % of the panel height. FAIL framing. H2
  and I2 (same wording plus "head at the middle"): same result. Kept only `i2-p4` (the tag insert).
- Recipe that worked: fill BOTH ends of the frame. R1, R2, R3 put a low display table with a marigold garland across
  the bottom third (people cut at the hips behind it, head top at or below the middle); R4 used head-to-toe figures
  with floor and a doormat in the bottom quarter. People now about 30 to 45 % of the panel.
- Other family: the first sheet (G) made the boy look like a small Beta and was redrawn after Sourabh's correction
  (G2: purple suit and braid for the mother, round-faced boy with neat side-parted hair in royal blue; uploads were
  style references only, no Beta or Mummy image). Everything drawn from G (J, R3 p1 and p2, K, M2 first two) was
  deleted. Cost of the correction: 5 images (G2, R4, M2c, mouth sets D6 and D7), plus M2b already spent on the old boy.
- Local fixes (pre-edit files kept as `*-raw.png`): `r1-p4` a second tag on the phone-hand cuff removed (box
  332,372 to 360,413, edge rebuilt); `g2` none needed.

## Kept panels (all upscaled to `-hd`, 1440 wide)

| Shot | File | Who holds what, how | Check |
|---|---|---|---|
| 1 S2 Mummy tugs seam | `r1-p1` | Mummy's RIGHT hand pinches Beta's shoulder seam; LEFT arm under 2 packets (reads 2 plus a back layer); bag strap on her right shoulder. Beta's hands inside the sleeves. Table across the bottom. | PASS. Spare angle `r2-p4`. |
| 2 S2 Beta pats stomach | `r1-p2` | Right sleeve over his stomach, no fingers; one tag on the LEFT cuff. | PASS |
| 3 S2 Mummy waves | `r1-p3` | Open RIGHT hand waving, LEFT arm under the packets, both hands complete. | PASS |
| 4 S3 insert | `i2-p4` | Right hand out of the sleeve holds the dark phone flat above the left cuff, lens down at the blank tag; left hand hidden in the sleeve. | PASS (closer insert, no faces) |
| 5 S3 Beta with phone | `r1-p4` | RIGHT hand out of the sleeve holds the phone up, edge-on; one tag on the left cuff (after the fix). | PASS |
| 6 S3 two-shot, phone | `r2-p1` | Beta holds the phone in his right hand; Mummy points with her right index finger, not touching; 2 packets in her left arm. | PASS (we see the phone's back) |
| 7 S3 Beta defeated | `r2-p2` | Phone lowered in his RIGHT hand at his side, eyes down. | PASS |
| 8 S4 boy whines | `r4-p1` | Boy (blue) tugs the front of his kurta with both sleeve-covered hands, no fingers; his mother's hands relaxed at her sides. Beta and Mummy on the left at the first mirror. | PASS |
| 9 S4 other mom tugs seam | `r4-p2` | Other mom's RIGHT hand on the boy's shoulder seam, eyes closed, warm. | PASS |
| 10 S4 Mummy pity | `r2-p3` | Turned right, RIGHT hand flat on her chest, 2 packets in her left arm, bag on her right shoulder. | PASS |
| 11A S4 look at the boy | `r3-p3` | Same framing as 11B, eyes to the right. | PASS |
| 11B S4 look at her son | `r3-p4` | Same framing, brows up, tiny smile, BUT her eyes still look RIGHT. | FAIL on the eye move (also in `r3b-p4`). Needs a face-only eye edit. |
| 12 S4 Beta arms out | `r4-p3` | Beta's arms straight out, sleeves flopping, no fingers; the boy beside him does the same. | PASS (base face has a faint chin shadow; the mouth layers are clean-shaven) |
| 13 S5 laugh | `r4-p4` | Mummy's RIGHT hand swats Beta's arm, packets in her left; the boy lifts a blue sleeve at Beta. | PASS |
| 14 S6 pull-back | `m2-ending-c.png` (1536x1024), `-4x` (6144x4096) | High angle from above the counter: Beta, Mummy (bun), other mom and boy at the two mirrors; two other mothers holding too-big kurtas on their kids; shop boy on a stool; open street with lights. | PASS on content; people about 40 % of the image height (asked 25 to 30). |

Spares: `r2-p4` (shot 1 alternate), `r3b-p3`, `r3b-p4` (11A/11B alternates). Framing note: R4 faces are smaller
(about 150 px at 1440) than R1/R2 faces (about 300 px).

## Mouth sets (`mouths/<shot>/`, mouth0..3 + check.png, all checked: aligned, skin matched, no seam)

| Set | Panel (hd) | Box x,y,size | Mouth centre in face.png | Source grid |
|---|---|---|---|---|
| s2-1-mummy | r1-p1 | 925,690,300 | 100,185 | D1 top |
| s2-2-beta | r1-p2 | 495,560,300 | 150,230 | D1 bottom |
| s2-3-mummy | r1-p3 | 650,715,320 | 192,181 | D2 top |
| s3-5-beta | r1-p4 | 435,560,300 | 195,225 | D2 bottom (smug; covers both shot 5 lines) |
| s3-6-mummy | r2-p1 | 780,790,300 | 130,205 | D3 top |
| s4-8-boy | r4-p1 | 1130,1310,220 | 77,136 | D6 top |
| s4-9-othermom | r4-p2 | 1060,900,220 | 99,128 | D6 bottom |
| s4-10-mummy | r2-p3 | 550,700,340 | 249,215 | D4 bottom |
| s4-12-beta | r4-p3 | 220,870,220 | 139,95 | D7 (2x2) |

Each 4x2 mouth image was split locally into two 2x2 grids (`mouths/*/grid-mouths.png`) for `align_mouths.py cut`.
Contact sheet: `s2s6-contact.png` (shots 1 to 13 in order, labelled).

## Fix batch (2026-10-12, coordinator: one image) `grid-FX.png`, chat https://chatgpt.com/c/6acd0fdb-ec08-83ee-b88d-33b5a7c8e87d

Uploads (mistake-free): grid-B-costume, r1-p3 (Mummy behind the table, correct), r1-p1 (Beta and Mummy behind the
table, correct), c3-betaA (S1 Beta, correct). r1-p2 and r3-p4 were NOT uploaded.

| Slot | File | Check |
|---|---|---|
| TL, TR | `fx-p1`, `fx-p2` (11A/11B try) | Both have her eyes to the right: no eye change. Not used. |
| BL | `fx-p3` = shot 2 (replaces `r1-p2`) | Beta behind the table, RIGHT arm bent across his body, sleeve-covered hand flat on his stomach, no fingers; left arm down with one tag on the left cuff. A stray green strip (no owner) beside his left side removed locally (box 120,495 to 152,610; pre-edit `fx-p3-raw.png`). PASS |
| BR | `fx-p4` = S1 alternate Beta for the long line | Eye level, open curtain gap, curtain hanging loose (no tie-back), two mirrors to the right, Beta head to shins about 50 % of the panel, sleeves past his hands, deadpan, mouth closed. PASS |

Correction: shot 11B (`r3-p4`) did NOT need a fix. At full size her irises sit in the LEFT corners of both eyes
(head turned right, eyes glancing left toward her son), while 11A (`r3-p3`) has them in the right corners. My earlier
FAIL was a misread at small size. 11B is PASS.

Mouth sets (grid `grid-D8-mouths.png`, 4x2 split to 2x2): `mouths/s2-2-beta-v2` (fx-p3-hd box 470,520,440, mouth
301,271) and `mouths/s1-alt-beta` (fx-p4-hd box 520,600,300, mouth 195,210); check.png looked at: aligned, no seam.
PASS. Contact sheet `s2s6-contact.png` rebuilt with shot 2 = `fx-p3`.

## Fix batch 2 (2026-10-12) `grid-FX2.png`, chat https://chatgpt.com/c/6acd13c5-e450-83ee-8447-d2f389e0dea4

My earlier 11B correction was wrong: the coordinator checked r3-p4 at full size (eyes frame-right like 11A, hair
loose instead of the bun). Uploads (mistake-free): r3-p3 (11A, correct bun, outfit, framing), grid-G2-othermom,
grid-B-costume, r1-p1. Faces drawn closer (table across the bottom third keeps people at about half the height).

| Slot | File | Check |
|---|---|---|
| TL | `fx2-p1` = shot 11B (replaces `r3-p4`) | Same framing and pose as 11A, low bun back. ChatGPT again drew the eyes to frame-right, so the irises were moved locally to the LEFT corners of both eyes in `fx2-p1-hd.png` (eye-opening ellipses only, changed box 591,728 to 824,824; pre-edit `fx2-p1-hd-raw.png`; new highlight dots added). Checked at full size: both irises in the left corners, half-smile, brows up. PASS (local edit; the 464 px `fx2-p1.png` is unedited, use the -hd) |
| TR | `fx2-p2` = shot 8 (replaces `r4-p1`) | Boy face about a quarter to a third of the panel width, face centre at about 28 % of the width, body touches the left edge; tugs his kurta with both sleeve-covered hands, no fingers; pout, mouth closed; mother beside him, hands at her sides. PASS |
| BL | `fx2-p3` = shot 9 (replaces `r4-p2`) | Other mom's RIGHT hand pinches his shoulder seam, eyes open, lips closed; boy sulks, face centre at about 22 %. PASS |
| BR | `fx2-p4` = shot 12 (replaces `r4-p3`) | Beta (left) and the boy (right) both arms out, sleeves flopping, no fingers; Beta clean-shaven, mouth closed. The boy's face centre is at about 78 % of the width (asked 15 to 75); he is not the speaker here. PASS (boy slightly right) |

Mouth sets (D9 4x2 split to 2x2, D10 2x2), check.png looked at, aligned, no seams: `mouths/s4-8-boy-v2` (fx2-p2-hd box
180,880,450, mouth 240,293), `mouths/s4-9-othermom-v2` (fx2-p3-hd box 760,520,440, mouth 213,242),
`mouths/s4-12-beta-v2` (fx2-p4-hd box 110,470,440, mouth 242,279). The older `s4-8-boy`, `s4-9-othermom`,
`s4-12-beta` sets belong to the replaced R4 panels. Contact sheet rebuilt with these panels (shot 13 stays `r4-p4`).

# S2 to S6 redraw v2 (2026-10-13, plan `STORYBOARD-v2.md` + its Coordinator change)

Why: no table, counter, packet stack or garland across the bottom in front of anyone (read as a memorial photo);
head-to-toe figures, floor in the bottom quarter; marigold only above head height; the other family (G2) never
looks like Beta or Mummy. Nothing with the garland counter (r1, r2, r3, r3b, fx, fx2, m2-ending-*, c3-mummyB) and no
old boy (j, G) is uploaded.

## Image plan (count 9)

| # | Item | Full or small | Depends on | Uploads (why mistake-free) | Packed into |
|---|---|---|---|---|---|
| 1 | Grid S2/S3: A, B, D, E | 4 full | none | `beta19-kurta-costume-sheet` (approved costumes, plain bg), `othermom-boy-sheet` (G2, the other pair, plain bg, not our cast), `r4-p1-hd` (room and all four, head to toe, no counter; style and room only, camera NOT copied), `c3-betaA-hd` (S1 Beta single, correct, no strip: B's camera) | 2x2 |
| 2 | Grid S3/S4: C, F, G, H | 4 full | none | same four | 2x2 |
| 3 | R, S4 reveal master | 1 full, 2:3 | none | costume sheet, G2 sheet, `r4-p1-hd` (staging NOT copied: the pair must be further back) | single |
| 4 | M, high master | 1 full, 2:3 | none | costume sheet, G2 sheet, `r4-p1-hd` | single |
| 5 | Mouths A-Mummy + B-Beta | 8 small | 1 | face crops of A and B after checks | 4x2 |
| 6 | Mouths D-Mummy + E-Mummy | 8 small | 1 | face crops of D and E | 4x2 |
| 7 | Mouths F-other mom + G-Mummy | 8 small | 2 | face crops of F and G | 4x2 |
| 8 | Mouths H-Beta + C-Beta | 8 small | 2 | face crops of H and C | 4x2 |
| 9 | H laugh faces (Mummy x2, Beta x2) + G eyes-left (x2) | 6 small | 2 | face crops of H and G | 3x2 |

`shop-navratri-sheet` is NOT uploaded: its BL panel is the garlanded counter. `fx-p4`, `r4-p3`, `r4-p4` are not
uploaded (brief's allowed list). Mouth states: closed, slightly open, open, wide "aa" (lipflap.py state 3 = loudest).
G eyes-left: ChatGPT drew eyes frame-right four times before; if image 9 fails, the irises are moved locally on G-hd.

## What was run (2026-10-13)

Account "qyg7uh8ij / Plus" confirmed in the account menu before the first send. Images used: **12** (plan said 9; over
by 3, reasons below). No cap message. One chat per request:
grid 1 (A, B, D, E) https://chatgpt.com/c/6acdf635-f0b0-83ee-9b5c-8b81d1006927 ·
grid 2 (C, F, G, H) https://chatgpt.com/c/6acdf67c-11ec-83e8-a406-988297ad5f9a ·
R try 1 https://chatgpt.com/c/6acdf6d0-0eb8-83ee-9f07-c97339032172 ·
M https://chatgpt.com/c/6acdf6ec-1dc8-83ec-abd1-0f66c026f32c ·
grid 3 redraw (D, E, F, G) https://chatgpt.com/c/6acdf90d-3350-83ee-a2fa-016d7ebb3c04 ·
R try 2 https://chatgpt.com/c/6acdf931-27c4-83ec-ad32-058dd112b6c8 ·
R try 3 https://chatgpt.com/c/6acdfa6c-0d64-83ee-839c-3d64db7c109c ·
mouths A+B https://chatgpt.com/c/6acdf980-5fb0-83ee-942c-287e190304d5 ·
mouths C+H https://chatgpt.com/c/6acdf98b-aa2c-83ee-8642-d62cef5e6796 ·
mouths D+E https://chatgpt.com/c/6acdfa72-0814-83e8-bace-b2c7e5a0850f ·
mouths F+G https://chatgpt.com/c/6acdfa77-2160-83ee-aede-bd67f0c715bb ·
laugh + eyes https://chatgpt.com/c/6acdfa7c-e57c-83e8-afb8-4c5b42097792

Why 12: grid 1's D (74 %) and E (75 %) and grid 2's F (66 %) and G (68 %) were over half the frame, so one redraw grid
(grid 3) with "camera about 4 m away, head top at about 25 %, shoes at about 72 %, ceiling lights visible above the
heads"; that wording worked (all four 48 to 55 %). R took three tries: try 1 put our pair at 59 % of the full image
height (a 70 % start window would hold them at 85 %), try 2 came back 9:16 with the pair at the same depth as ours,
try 3 ("WIDE VIEW OF A LONG, DEEP SHOP", feet at 85 %, far pair in the upper right) passes with a smaller start zoom.
Uploads every time: `beta19-kurta-costume-sheet`, `othermom-boy-sheet`, `r4-p1-hd` (room only), `c3-betaA-hd` (B and
C camera only), and face crops of passing panels. No r1/r2/r3/fx/fx2/m2/c3-mummyB/j/G image and no failed v2 panel
was uploaded. Grids: `grid-V1.png` (A, B, D-old, E-old), `grid-V2.png` (C, F-old, G-old, H), `grid-V3.png` (D, E, F,
G kept), `grid-V-mouths*.png`, `grid-V-laughEyes.png`. The rejected D/E/F/G (grid 1/2 slots) and R tries 1 and 2
were deleted.

## Kept panels (framing = head top to shoe bottom / panel height, measured on the -hd)

| Shot | File | Who holds what, how | Framing | Check |
|---|---|---|---|---|
| 1 | `v2-A-hd.png` | Mummy's RIGHT hand pinches the seam of Beta's LEFT shoulder (her arm reaches across, hand complete); LEFT forearm under 2 packets; bag strap on her right shoulder. Beta in the curtain gap on the doormat, arms down, sleeves over hands, one tag on his LEFT cuff. Other pair at the right by the mirrors, mother's hand on the boy's back, boy facing the mirror. No foreground. | Beta 59 %, Mummy 57 % | PASS (marginal, same as S1's 58 %). Note: the pair stands closer to Mummy than the floor plan's 1.5 m. |
| 2 | `v2-B-hd.png` | Beta's RIGHT arm bent across his body, sleeve end on his stomach, no fingers; LEFT arm down with the tag. Mirrors empty. | 60 % | PASS (marginal) |
| 3 | `v2-E-hd.png` | Mummy's RIGHT hand raised in an open-palm wave (5 fingers), LEFT arm under the packets, bag on her right shoulder; open shop front with string lights behind. Low camera. | 50 % | PASS. Eyeline checked pixel by pixel: both irises sit at the LEFT end of their eye whites (looking up and to frame left, toward Beta). |
| 4 | `v2-C-hd.png` | Beta's RIGHT arm raised in front, empty sleeve hanging; LEFT arm down with the tag; mirrors empty. | 56 % | PASS |
| 5 | `i2-p4-hd.png` (reused) | as before | insert | PASS |
| 7, 9 | `v2-D-hd.png` | Beta turned 3/4 to frame right, his near RIGHT hand out of the sleeve holding the dark phone up toward Mummy (back of phone to camera); far LEFT arm down, tag on that cuff. Mummy leaning in, delighted, LEFT arm under the packets, bag strap on her right shoulder. Boy (both sleeves tugging his kurta front) and his mother behind at the right. | Beta 52 %, Mummy 48 % | PASS |
| 10 | `v2-R.png` (1024x1536), `v2-R-4x.png` (4096x6144) | Beta at the trial-room doorframe, arms down, deflated, tag on LEFT cuff, no phone; Mummy at his right, packets in LEFT arm, bag on right shoulder, head turned right, pleased. Far upper right (x 745 to 990 of 1024, heads at about 41 %): the boy facing mirror 2 tugging his sleeves, his pout in the reflection; his mother beside him looking down. Open floor between. | our pair 49 % of image height | PASS with a changed move: the start window can be at most about 1.2x (720x1280 at x 0, y 256), which holds our pair at about 59 % and keeps the other mother (from x 745) just out; end frame full height at x 160 shows all four. The storyboard's 1.43x start would put them at about 70 %. Background has a second curtain further down the wall (reads as another trial room). |
| 11 | `v2-F-hd.png` | Other mother's RIGHT hand pinches the boy's NEAR shoulder seam (his right shoulder, not the left the brief named); her left hand hidden behind him; boy sulking, sleeves over his hands. Different face, braid, purple suit; boy round face, side parting, royal blue. | 53 % | PASS. Geography note: the trial-room curtain shows at the left behind them (from Mummy's spot it should be behind the camera). |
| 12 | `v2-G-hd.png` + `v2-G-eyesleft-hd.png` | Mummy's RIGHT hand flat on her chest, LEFT arm under the packets, bag on her right shoulder, pitying face; Beta small at the back left by the doorframe, tag on LEFT cuff. Foreground: purple sleeve and a bangled hand at the right edge (about 10 % width). | 55 % | PASS. Eyes-left copy: ChatGPT again drew the eyes to frame right (image 12 cells 5 and 6, 6th failure), so the near iris was moved locally inside its eye lens (changed box 873,747 to 912,768 only, 628 px; pre-edit = `v2-G-hd.png`); the far iris already sits centre-left. Looked at 4x: clean, eyes read frame left. |
| 13 | `v2-H-hd.png` | Low camera. Beta both arms straight out, sleeves flopping, no fingers; his RIGHT sleeve end leaves the frame at the left edge; the tag on his LEFT cuff is not visible (cuff behind Mummy's shoulder line). Mummy centre, half-smile, LEFT arm under packets, bag right shoulder. Boy arms out, his mother behind smiling. | Beta 60 % | PASS (marginal size; sleeve exits frame; tag hidden) |
| 13b laugh | `v2-H-hd.png` + face layers | Mummy and Beta laughing, eyes squeezed, swapped in as whole-face layers on the H drawing. | | PASS (checked at full size) |
| 14 | `v2-M.png` (1024x1536), `v2-M-4x.png` (4096x6144) | High camera. The four laughing at the mirrors: Mummy's RIGHT hand on Beta's arm, packets in her left arm, bag right shoulder; the boy lifts a floppy blue sleeve toward Beta; Beta's tag on his LEFT cuff. Below: two other mothers holding too-big kurtas (yellow, green) on their kids, a shop boy on a stool at a high shelf, a shopper. Foreground: rack edge and a man's head bottom right. | four span x 230 to 735 (49 % of width) | PASS. The storyboard's 45 %-width start window clips them; use about 55 % width (x 200 to 760). |

## Lip flap and face layers (`mouths/<set>/`, mouth0..3 + check.png; all check.png looked at: aligned, skin matched, no seam)

| Set | Panel | Box x,y,size | Mouth centre in face.png | Source |
|---|---|---|---|---|
| v2-A-mummy | v2-A-hd | 545,680,420 | 184,262 | grid-V-mouthsAB top |
| v2-B-beta | v2-B-hd | 422,600,360 | 204,256 | grid-V-mouthsAB bottom |
| v2-C-beta | v2-C-hd | 531,570,360 | 220,252 | grid-V-mouthsCH top |
| v2-H-beta | v2-H-hd | 121,270,400 | 240,275 | grid-V-mouthsCH bottom |
| v2-D-mummy | v2-D-hd | 513,790,380 | 143,261 | grid-V-mouthsDE top (covers "XL..." and "Dekha? ...") |
| v2-E-mummy | v2-E-hd | 580,800,360 | 149,239 | grid-V-mouthsDE bottom |
| v2-F-othermom | v2-F-hd | 650,500,340 | 170,238 | grid-V-mouthsFG top |
| v2-G-mummy | v2-G-hd | 700,560,380 | 219,238 | grid-V-mouthsFG bottom |
| v2-G-mummy-eyesleft | v2-G-eyesleft-hd | 700,560,380 | 219,238 | same mouths, but the mouth ellipse reaches the near eye (alpha 255 there), so the edited eye pixels (face box 173,187 to 212,208) were copied into each mouth layer; check.png over the eyes-left face: eyes stay left in all four states. Use THIS set on the eyes-left copy. |
| v2-H-mummy-laugh | v2-H-hd | 623,584,300 | laugh0, laugh1 (whole-face RGBA) | grid-V-laughEyes cells 1, 2 |
| v2-H-beta-laugh | v2-H-hd | 121,270,400 | laugh0, laugh1 (whole-face RGBA) | grid-V-laughEyes cells 3, 4 |

Laugh layers: ChatGPT returned portrait cells (384x512) for square uploads, so `align_mouths.py` could not cut them;
they were aligned with a scale and shift search on the hair, ears and collar ring and saved as feathered whole-face
layers (`laugh*-check.png` = before and after). Place each layer at its box x,y. Cells 7 and 8 (E eyes-left) came back
as a mirrored face: unused.

`v2-H-laugh-hd.png` = H with laugh0 layers composited (preview and static fallback).

Contact sheet: `s2s6-v2-contact.png` (panels 2560 high, in shot order, with the G eyes-left copy and H with
laugh faces).
