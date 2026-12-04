# Reel 14 Darwaza: art map, Scene 1 hook (S1-H1 to S1-H8)

Drawn with scripts/codex_image.py into the board slots. Refs are the five approved S0 refs only.

## Image plan

| # | Item | Full panel or part | Depends on | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | S1-H1 her face + conflict | full | - | S0-mummy68 (approved), S0-hall-old (approved), S0-beta7 (approved) | own |
| 2 | S1-H2 hand on armrest, phone slides | full insert | - | S0-mummy68, S0-hall-old | own |
| 3 | S1-H3 feet, slipper catches runner | full insert | - | S0-mummy68, S0-hall-old | own |
| 4 | S1-H4 fall: tip (home frame, vertical) | full | - | S0-hall-old, S0-mummy68 | own |
| 5 | S1-H4b fall: airborne | edit of H4 (same frame, pose only) | 4 | S1-H4 once checked, S0-mummy68 | own |
| 6 | S1-H4c fall: hands reaching the floor | edit of H4 (same frame, pose only) | 4 | S1-H4 once checked, S0-mummy68 | own |
| 7 | S1-H5 forehead to tile, floor ECU | full insert | - | S0-mummy68, S0-hall-old | own |
| 8 | S1-H6 boys at the door | full | - | S0-laneboys, S0-porch-old | own |
| 9 | S1-H7 finger lifts off switch | full insert | - | S0-porch-old, S0-laneboys | own |
| 10 | S1-H8 pull-back end frame + boys running | edit of S0-porch-old | - | S0-porch-old, S0-laneboys | own |

## State list (every prompt)

- Her: about 68, thin white-grey hair in a loose low bun with loose strands; faded dusty-pink crumpled cotton saree
  with a dark maroon border over a maroon half-sleeve blouse; worn grey-blue rubber flip-flops; tiny ear studs only;
  no sindoor, bindi, mangalsutra, bangles. Bony veined hands, cracked heels.
- Hall: dusk, dim cool grey-blue, weak warm window light from the right; front door SHUT at picture left; runner from
  the door to the near right, curled corner at its near end two steps from her chair; chair + stool (glass, pill
  strips, Beta's school photo) at picture right; phone: in her lap (H1), sliding to the seat (H2), on the seat after.
- She moves and falls toward picture LEFT (toward the door) in every hall shot.
- Outside: dusk, porch lamp ON warm, door SHUT, gate ajar; bell switch = the small yellowed square switch on the wall
  just right of the door frame (not the round brass button on the gate pillar). Boys: A red tee, khaki shorts, black
  chappals (ringer); B olive tee with hem hole, grey shorts, blue chappals, curly; C smallest, too-big sky-blue tee off
  one shoulder, navy shorts, green chappals, buzz cut.

## Check per frame (full size)

| Frame | Hands / feet | Physics | Continuity | Result |
|---|---|---|---|---|
| S1-H1 v2 | right hand on armrest at frame edge, 4 + thumb; feet out of frame | phone out of frame (in lap) | saree, hair, chair, door shut upper left, photo soft lower right | PASS (v1 too wide: face 21% of width, redrawn as MCU) |
| S1-H2 | right hand on armrest, 4 fingers + thumb under; both feet in flip-flops | phone mid-slide off lap onto seat | same saree, chair, door shut behind | PASS |
| S1-H3 | two feet, two slippers, cracked heels | left slipper toe under the curled corner | runner leads to the shut door upper left | PASS |
| S1-H4 | two hands open, two feet; right toe on the curl | tipping forward toward picture left | vertical view of hall-old; door shut | PASS |
| S1-H4b | two hands, back foot up, slippers on | airborne, ~60 degrees | set diff vs H4: 2 to 3 (held) | PASS |
| S1-H4c v2 | two hands about to touch past the runner end | low, just above the floor | v1 moved the runner (redrawn from H4b); set held | PASS |
| S1-H5 | one palm flat, 4 fingers (thumb under, hidden) | forehead to tile, face left | no blood, no bump; brown age spots only (as the sheet) | PASS (watch: spots near the temple) |
| S1-H6 v2 | A's index on the switch, other hand on hip; all feet in chappals | A on his toes on the top step | clothes match the sheet; switch right of the door; v1 had closed-eye laughs + motion marks | PASS |
| S1-H7 v1 | right hand, red sleeve, index just off the button | olive blur lower left | switch = porch ref; v2 (touching) kept in versions as the press key | PASS |
| S1-H8 v2 | each boy two legs, two chappals on the feet (v1: A and C read as three legs, his reject) | clean side-run stride, backs, down the lane | exact porch-old frame, door shut, lamp on, gate ajar | PASS |

## Hook v2 (director/PLAN-hook-v2.md)

| Frame | Hands / feet | Physics | Continuity | Result |
|---|---|---|---|---|
| S1-H1a v2 | far hand on the left armrest: four fingers + thumb; near hand on the right armrest, four fingers over the edge (thumb hidden inside); feet out of frame | phone flat on her lap (y 1130-1230); stool on the floor beside the near armrest | Mummy 68 face, hair, saree, ear studs; door SHUT far upper left; Beta photo = S0-beta7 v3 (gold eye picture left), x 494-720, y 947-1228 | PASS; the photo top sits 33 px above the box top (the frame is taller than the box at this face size); right and bottom edges are inside it. Made from v5a (edit of a layout-guided draft), scaled 0.95, right and bottom strips outpainted and registered (ORB affine) |
| S1-H1a v3 | far hand: four fingers + thumb on the left armrest; near hand: four fingers over the right armrest; knees at the bottom edge, shins out of frame | phone flat on her thighs; stool on the floor beside the chair, top below the armrest | real seated proportions checked side by side with the S0-mummy68 seated pose; full-size chair; door SHUT upper left; photo = S0-beta7 v3 (gold eye picture left) at x 655-825, y 1045-1278 | PASS (v2 rejected: shrunk lap and chair, stool over her lap, from scale + outpaint; v3 is one fresh whole drawing) |
| S1-H1b | far hand four fingers + thumb on the armrest; near hand pressing, thumb + four fingers, elbow up | head forward and lower toward the door; phone on her lap; hips on the seat | edit of H1a v3 (variant a of 2; b zoomed out), registered to the plate, pasted with a body matte (`art/refs/comp_body_matte.py`); outside the matte 0 diff; old-head flyaway ghosts removed | PASS |
| S1-H1c | both arms straight on the armrests, hands where H1a had them, five digits each | hips a hand above the seat (seat front now seen), phone tipping on her lap | same method (variant a of 2; b wrong aspect); chair back slats revealed match H1a's chair; mouth open on "Aa" = the lip-paste base | PASS |
| S1-H2a | hand on the armrest: thumb + four fingers, starting to press; both feet in flip-flops, five toes each | hips on the seat (a hand lower than S1-H2); phone flat on her lap over the thigh, higher than the director's +60 px (that spot is the side of the thigh once she sits; the lap top is where a phone rests) | edit of approved S1-H2, ECC-registered (cc 0.988), body matte (`art/refs/comp_body_ecc.py`), 0 diff outside | PASS. Seated, her thigh covers the seat corner where S1-H2's phone lies, so the builder's patch is `art/hook-v2/S1-H2-nophone.png` (S1-H2 with only the phone removed, 0 diff outside the phone box) |
| S1-H2a v2 | the approved S1-H2 hand and forearm, pixel-identical (polygon diff 0): palm on top of the armrest, fingers over the outer edge, thumb on the left; nothing through the plastic | hips sat down on the seat (the saree behind the front post now rests on the seat, no gap); phone flat on top of her lap, mid-thigh | v1 rejected (hand through the armrest, thumb hanging, body slimmer). v2 = S1-H2-nophone + a Codex edit (phone on lap, hips down), ECC-registered, pasted only in the lap and seat-gap areas; torso, bulk and feet are S1-H2's own pixels | PASS |
| S1-H3a | two feet, two grey flip-flops; left flat (five toes), right mid-swing heel up, cracked heels | right foot in the air with its own floor shadow; runner corner curled a step ahead, untouched | hem, slippers, heels as old H3; runner/corner as S0-hall-old; door shut | drawn (fresh, prompt pins corner a step ahead; Studio v1 note wrongly says "runner edit") |
| S1-H3b | left heel peels off its slipper in place (five toes on sole); right foot planted flat ahead | weight on the right; lifted-foot shadow replaced by plain floor | plate pixel-identical outside feet/hem matte; two stray floor curls inpainted | drawn |
| S1-H3c | LEFT slipper toe jammed under the curled corner, corner bunched over the toes, heel up; right heel lifting | weight ahead of the feet, hem flung forward | plate identical outside the matte (hem flap taken whole, no ghost) | drawn |
| S1-H4-plate | none (empty) | chair empty with phone on seat; stool glass, pills, Beta photo (gold eye picture left, soft); runner corner curled right of centre ~1 m before the chair | same hall objects as S0-hall-old; window wall at dusk; floor lower ~40% open for her | drawn (fresh, 2nd round: tighter long-lens) |
| S1-H4F1 | both palms open, five fingers; right foot planted in its slipper; LEFT slipper toe jammed under the bunched corner | weight over the bent right knee, both feet on the floor, nothing airborne | head:shoulder ~0.6 as H1a v3 (first round 0.85 rejected by me); plate identical outside matte; old curl fringe stub removed | drawn |
| S1-H4F2 | hands thrown down, five fingers; left foot bare (five toes, cracked heel); right in slipper | knees dropping, feet on the floor | empty slipper on the corner (toes/ghost ankle removed by crop edit); corner = F1 spot | drawn |
| S1-H4F3 | both palms flat, five fingers; knees on tile; near right foot in slipper, far left foot bare | weight on hands and knees, arms braced | slipper within 1 px of F2's spot (F3 redrawn from F2 after a 130 px corner jump) | drawn |
| S1-H4F4 | left forearm flat (picture right), right hand on tile, five fingers each; feet as F3 | elbows folding, knees down, forehead near the tile | slipper within 3 px of F2 (F4 redrawn from F3; earlier F4s drifted 55 px); hair trails back | drawn |
| S1-H6a | ringer LEFT index on the round button, others curled, right hand on hip; chubby both hands on knees (five fingers); smallest hand at mouth | ringer on the top step left of the switch; near boys feet on the paving | boys = S0-laneboys v4 (faces, clothes, flip-flops, knee scab); door shut, lamp on, pillar bell untouched; eyes open; output 981x1602 mapped back (1.5% aspect) | drawn; v2 ringer head turned partly over his left shoulder (three-quarter back), shoulders turned a little, hand and plate unchanged; v3 boys = S0-laneboys v5 (lead rendering), all hands checked full size; v4 ringer restaged side-on facing right, right index on the button, left hand on hip, head ~45-50 deg to camera and down, neck straight, two feet on tiptoe |
| S1-H6b | as H6a (hands unchanged places) | heads tilt back, feet unchanged | ringer + plate pixel-identical to H6a (ringer-shaped lock, diff 0) | drawn; rebuilt on H6a v2 (ringer identical); v3 with v5 boys, ringer identical; v4 on H6a v4, ringer identical |
| S1-H6c | fists, arms starting to swing (five fingers) | v2 no swap: chubby left, small right on their H6a spots; small boy first step right (front foot just lifting), glancing up at the door; chubby turns right half a step behind; feet on the paving | ringer + plate pixel-identical to H6a (hand-drawn ringer-silhouette lock, diff 0); chubby's back arm clear of the ringer's slippers | drawn; rebuilt on H6a v2 (ringer identical); v5 with v5 boys, no swap, ringer identical (lock fits the new legs); v6 on H6a v4, ringer identical, step jog by the arm repaired |

## Hook v8 art (2026-12-04, FIX-HOOK-V8-ART-BRIEF + QA jobs; raws and scripts in art/hook-v8/)

| Frame | Hands / feet / eyes | Method | Check |
|---|---|---|---|
| S1-H1a0 | as H1a; eyes down-right to Beta's photo, brows lifted, mouth closed with a tiny softening | edit of H1a, 6 tries; e chosen; eyes/brows/mouth zone only, head locked (diff 0 outside) | at phone size the glance reads "sideways", not clearly "down at the photo" (head locked up-left) |
| S1-H6r1 | ringer: finger on button, left hand on belly (5 fingers), both slippers on the step, eyes open | edit of H6a, ringer zone only | diff 0 outside his matte |
| S1-H6r2 | ringer: finger on button, left hand slapping his thigh (5 fingers), knees bent | edit of H6b, ringer zone (door frame strip kept from base) | diff 0 outside; no seam at full size |
| S1-H6c2 | boys as H6c, moved exactly 140 px left; blue boy's head ends at x ~785 | H6c's own boys over a Codex clean porch plate; ringer kept by art/refs/ringer_lock.npy | the green boy now hides part of the ringer's legs |
| S1-H4F12 | left heel out of the slipper caught under the corner; right foot in its slipper; 5 fingers each | edit of plate, zone = F1 and F2 silhouettes +45 px | diff 0 outside |
| S1-H4F23 | knees reaching the tile, palms just above it; slipper on the corner at F2's spot | same, F2 and F3 | chair untouched |
| S1-H4F34 | elbows giving, head halfway down; slipper patch from F3 (feathered) | same, F3 and F4; tight zone near the chair | first try's chair arm drifted 20 px: redrawn |
| S1-H9f-plate | empty floor, door at the left edge, warm line under it | Codex removal of her from H9fa, registered | matches H9fa outside her within p99 15/255 |
| S1-H9fa | cheek near the tile, wet open eyes on the door, brows up, loose strands; LEFT hand flat (4 fingers seen, thumb hidden far side) | Codex draw-in on the floor plate; whole registered frame is the base | face and hand inside the safe zone (x < 819, y < 1307 at 941 wide) |
| S1-H9fb | hand slid ~50 px toward the light, flat | edit of H9fa, arm zone up to the shoulder | diff 0 outside; no wrist doubling |
| S1-H9fc | fingertips lifted, wrist and palm heel down, at H9fb's spot | edit of H9fb | diff 0 outside |
