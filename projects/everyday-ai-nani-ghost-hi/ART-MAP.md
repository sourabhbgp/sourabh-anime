# Art map: Nani ghost (reel seven), hook test

Hook test only (2026-10-26). If Sourabh likes it, it becomes scene 1.

## The hook (what the art is for)

1. A drawn reel card (our own UI, no logo) plays "Nani's reel": the dark bedroom seen from beside the bed, Nani
   standing in the open doorway, hair over her face. She jump-cuts closer (A2, A3), the room is empty for a flash (A4).
2. The card glitches (our code). Her hand breaks out over the card's top edge (B1), both hands grip the edge (B2),
   her head rises over it (B3), tilts 45 degrees and one eye rolls down to the viewer (B4). Line: "Beta... aa jao" /
   "Beta... Diwali pe aa jaun?"
3. The B panels are cut out and layered over the card (the pop-out trend): one copy clipped inside the card, one
   unclipped above the UI. That is why they are drawn on flat black.

## Ghost Nani (state for every prompt)

- Same woman as `brand/characters/nani/nani-sheet.png`: about 78, off-white cotton saree with a thin maroon border,
  red glass bangles on both wrists, small nose stud.
- CHANGED for the ghost: the pallu has slipped off her head onto her shoulders; her grey hair is loose, long and
  straight, hanging down in front of her whole face (face hidden except where a panel says one eye shows). Skin a
  little pale and grey-blue in the cold light. No blood, no wounds, no gore, no tears, no glowing eyes.
- Light: night, cold blue moonlight, very dim. The hallway behind the open door is black.

## Image plan

| # | Item | Full panel or small part | Depends on | Uploads (why mistake-free) | Packed into |
|---|---|---|---|---|---|
| A1 | Bedroom POV beside the bed, door OPEN, Nani standing still in the doorway, arms hanging, head a little down, hair over face; figure about 40% of panel height | full panel | none | `media/art/hook/uploads/bedroom-dark-empty.png` (character-free crop of home-night-sheet), `brand/characters/nani/nani-sheet.png` (her correct look) | grid A |
| A2 | Same room, same camera; Nani halfway between door and foot of the bed, head tilted hard to one side, one arm hanging limp, the other hand half raised with curled fingers; at most half panel height | full panel | none | same two | grid A |
| A3 | Same room, same camera; Nani at the foot of the bed, leaning forward toward the camera, hair hanging straight down, arms at her sides; about half panel height | full panel | none | same two | grid A |
| A4 | Same room, same camera, door open, NOBODY in the room (empty doorway, black hallway) | full panel | none | bedroom crop only | grid A |
| B1 | On flat pure black: one bony old arm (her RIGHT arm) reaching up and forward toward the viewer from the bottom edge, fingers spread, red glass bangles at the wrist, short off-white sleeve edge at the bottom | full panel | none | nani-sheet (bangles, skin, sleeve) | grid B |
| B2 | On flat pure black: both her hands, fingers curled DOWN over an invisible straight horizontal ledge at about two thirds of the panel height (no ledge drawn), knuckles up, bangles on both wrists, top of her hair-covered head just visible below the hands | full panel | none | nani-sheet | grid B |
| B3 | On flat pure black: head and shoulders rising up, head upright, long grey hair covering the whole face, pallu on the shoulders, both hands at the bottom gripping as in B2 | full panel | none | nani-sheet | grid B |
| B4 | On flat pure black: same as B3 but the head tilted about 45 degrees to her right, the hair parted a little over one eye; that one eye looks DOWN toward the viewer, tired and empty, dark under the eye, mouth slightly open; no glow, no blood | full panel | none | nani-sheet | grid B |

Grids A and B are independent: submit them at the same time in two tabs.

**Framing exception (deliberate, Sourabh's hook, 2026-10-26):** B3 and B4 are close head shots that end the hook as a
face slam toward the lens. They are the only face-filling shots; everything after the hook keeps the half-frame rule.

## Results

Round 2 (2026-10-26, horror pass from `docs/research/horror-visuals.md`). Chats, account qyg7uh8ij (Plus):
grid A https://chatgpt.com/c/6adf294c-d220-83ee-86d7-4f04f7fce287, grid B
https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. Uploads: A = `uploads/bedroom-door-open-dark.png`
(character-free, door open) + `nani-sheet.png`; B = `nani-sheet.png`. Files in `media/art/hook/`: `gridA.png`,
`gridB.png`, panels `A1..B4.png` (trimmed 3 px all round to remove the gutter and frame line), `A1-hd..B4-hd.png`
(1440 wide), `contact.png`. Round 1 kept as `gridA-v1.png`, `gridB-v1.png`, `A1-v1..A4-v1.png` (rejected as not scary
enough; faces fully covered). No retry was needed in round 2.

- A1 `A1.png`: PASS. In the open doorway, arms hanging, bangles on both wrists, hands complete; one pale eye barely
  visible through the strands; about a third of the panel height. A diya sits on the hallway floor just behind her
  (in A4 it is further down the hallway: small continuity drift).
- A2 `A2.png`: PASS. Halfway, on the moonlit floor; her right hand (picture left) raised at the waist with curled
  fingers and bangles, left arm limp with bangles; head tilted toward her right shoulder (moderate, not hard). Eyes are
  small pale rings at this size: natural on zoom, but they could read as faintly glowing on a phone.
- A3 `A3.png`: PASS (framing exception extended to A3). Leaning in from the waist, she fills from the top quarter
  to below the bottom edge; face visible through thin strands, wide eyes, sad open mouth, no teeth; both hands
  complete at full size with bangles on both wrists.
- A4 `A4.png`: PASS. Empty room, empty doorway, faint diya far down the hallway. Room diff vs A1-A3 outside the
  figure: mean 1 to 4 of 255, so the room matches.
- B1 `B1.png`: PASS. Right arm from the bottom left, palm to the viewer, thumb on picture right (correct for a right
  hand), five digits, three red bangles, off-white sleeve; under-lit; background flat black (top band mean about 1).
- B2 `B2.png`: PASS. Both hands over an undrawn edge, knuckles up, thumbs at the inner sides, bangles on both
  wrists; top of the grey head between them, lit from below. Below the edge there is a near-black strip (values about
  5 to 25) with a faint cyan glow line along the edge: cut at the edge line or keep the strip as the "phone" lip.
- B3 `B3.png`: PASS. Head and shoulders risen, face clearly visible through thin strands (bindi, nose stud, maroon
  border), both eyes wide, mouth open, no teeth; hands as B2, five digits each, bangles on both wrists.
- B4 `B4.png`: PASS with weakness. Head tilted toward her right shoulder about 25 degrees (asked 45), hair opened over
  the face, eyes wide and natural with no glow, but the irises look straight at the viewer, not rolled down with white
  all round. Hands, bangles and edge as B3.

Look: the grid B face is more realistic and older than the cartoon sheet; it still reads as Nani through the bindi,
nose stud, saree border and red bangles, but it is a style step away from the A panels and earlier reels.

### Grid E: firecracker flash (2026-10-26, Sourabh's pick)

Chat: grid A chat https://chatgpt.com/c/6adf294c-d220-83ee-86d7-4f04f7fce287. Uploads: `A4.png` (empty room,
character-free) + `A3.png` (her ghost look, passed every check). Files: `gridE.png`, `E1..E4.png` (trimmed 3 px),
`E1-hd..E4-hd.png`. First try kept as `gridE-v1.png`, `E1-v1..E4-v1.png`: rejected because the flash was soft and
moonlight-like, and E2's raised hand was a shapeless blob at the door with a second clawed hand shape at her waist.
One batched retry (stronger flash plus an E2 two-hands fix) gave the current grid.

- E1 `E1.png`: PASS. Standing still in the open doorway, arms hanging, bangles on both wrists, hands complete,
  about a third of the panel height; her hard shadow falls on the open door to her left (away from the window: correct).
  Diya on the hallway floor behind her, same spot as in E4.
- E2 `E2.png`: PASS. Halfway, head tilted to her right shoulder; exactly two arms: right hand raised at the waist with
  curled fingers and bangles, left arm hanging with bangles. Window light stripes cross the floor at her feet.
- E3 `E3.png`: PASS. Leaning in, about three quarters of the panel height; face visible through thin strands, eyes
  wide (white around the irises), sad open mouth, no teeth; both hands complete with bangles; rim-lit on the window side.
- E4 `E4.png`: PASS. Same flash-lit room, nobody in it, the doorway empty, the diya far down the hallway.
- Room: furniture and camera match across E1-E4 by eye; the top strip differs by about 1.5 of 255 against E4. The flash
  light and shadow pattern on the bed and floor shifts a little between panels (left-strip diff 17 to 35, mostly
  light), so a hard cut will show the lighting flicker slightly, which suits a flash.
- Weakness: the flash reads warm-golden, close to low sunset sun through the window, more than a cold-white
  firecracker burst, and it lights the room evenly rather than for "one instant". A cold grade and a brief white frame
  in code would sell it as a flash. Her shadow on the wall behind her is clear only in E1.

### Grid F: upside down, ceiling crawl (2026-10-26, Sourabh's change)

Chat: grid B chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. Uploads: `A4.png` (empty room,
character-free) + `B3.png` (her ghost face and hands, passed every check). F1 was written with Sourabh's placement note
(low camera from the bed looking up, a torch circle on the ceiling, her splayed inside it) in the first prompt, so no
retry was needed. Files: `gridF.png`, `F1..F4.png` (trimmed 3 px), `F1-hd..F4-hd.png`.

- F1 `F1.png`: PASS. Low angle up at the ceiling, wardrobe top, open door with the hallway diya at the bottom; a cold
  torch circle on the ceiling with Nani splayed inside it, her inverted face toward the lens, hair and saree hanging
  DOWN toward the camera, both hands spread with five fingers and bangles on both wrists, her hard shadow on the ceiling
  to the left. The hands read as raised and spread more than pressed flat (seen from below), which still sells it.
- F2 `F2.png`: PASS. Both forearms down from the top edge, palms to the viewer, five digits each, thumbs on the inner
  sides (correct for inverted palms), bangles on both wrists, saree sleeves at the top; background flat black
  (sides and bottom about 1 of 255).
- F3 `F3.png`: PASS. Inverted head and shoulders, eyes wide with white around small irises, mouth open, bindi; hair
  hangs DOWN past the forehead to the bottom; both hands spread at the bottom, five digits, thumbs inner, bangles on
  both wrists; flat black background.
- F4 `F4.png`: PASS with weakness. Inverted face close and slightly tilted, eyes wide, bindi, hair hanging down; the
  face fills the panel so little black shows (fine for the slam). Seen from below, the nostrils are prominent and
  read a little like a snout; the face still reads as hers, but it is the least "Nani" of the four.
- Style: semi-realistic and close to grid B, not the flat cartoon of earlier reels.

### Grid G: ceiling by lightning (2026-10-26, for v5)

Chat: grid B/F chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. First try uploads `A4.png` + `F3.png`;
kept as `gridG-v1.png`, `G1-v1..G4-v1.png`. It was rejected because G3's camera tilted further up (the room sat about 60%
lower in the frame). The one batched retry uploaded `G1-v1.png` (the empty lightning-lit ceiling, character-free, as the
camera reference) + `F3.png`, asking for the same camera in all four and hands pressed flat. Files: `gridG.png`,
`G1..G4.png` (trimmed 3 px), `G1-hd..G4-hd.png`.

- G1 `G1.png`: PASS. Low camera from the bed up at the ceiling; hard window-frame lightning shadows on the ceiling,
  wardrobe top, open door with the hallway diya, window on the right; no torch circle; ceiling empty.
- G2 `G2.png`: PASS with weakness. Splayed upside down on the ceiling, inverted face to the lens, saree and hair hang
  DOWN toward the camera, hard shadow on the ceiling, bangles on both wrists, five fingers each. The hands still show
  their PALMS to the camera (raised, spread) instead of the backs of hands pressed flat; the fix did not take.
- G3 `G3.png`: PASS with weakness. Same camera as G1 (room band differs by about 4 of 255); she is close above the lens,
  inverted head and shoulders, wide eyes, bindi, hair hanging down toward the camera; hands on the ceiling beside her
  shoulders, five digits each, bangles on both wrists, palms toward the camera again (same physics note as G2).
- G4 `G4.png`: PASS. The G2 pose after the flash: almost black, her shape a faint lighter form on the ceiling.
- Room: G1, G2 and G3 match. G4 differs only by darkness. Style: semi-realistic, as in grids B and F.

### Grid H: bedroom by cold lightning (2026-10-26, replaces the E light)

Chat: grid A/E chat https://chatgpt.com/c/6adf294c-d220-83ee-86d7-4f04f7fce287. Uploads: `A4.png` (room and camera,
character-free), `G1.png` (the light to copy, character-free), `A3.png` (her look). No retry. Files: `gridH.png`,
`H1..H4.png` (trimmed 3 px), `H1-hd..H4-hd.png`.

- H1 `H1.png`: PASS. Still in the open doorway, about a third of the panel height, arms hanging, bangles on both
  wrists, hallway diya behind her.
- H2 `H2.png`: PASS. Halfway, head tilted to her right shoulder; exactly two arms: right hand raised at the waist with
  curled fingers and bangles, left arm hanging with bangles; standing on the window-frame light pattern.
- H3 `H3.png`: PASS. Leaning in, about three quarters of the panel height, face through the strands, wide eyes; both
  hands complete, bangles on both wrists.
- H4 `H4.png`: PASS. Same room, nobody, the doorway empty.
- Light: cool blue, moderate, soft window-frame shadow pattern on the floor, bed and left wall; no shafts, no flare, no
  glare (99th percentile brightness 86 to 112 of 255). Room diff against H4 outside the figure: 1.4 to 11.5 of 255.
- Weakness: her own shadow on the wall behind her barely shows; the window pattern carries the light instead.

### Grid J: fingers around the left screen edge (2026-10-26)

Chat: grid B/F/I chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. Uploads: `I3.png` (the hand and the
idea) + `A4.png` (the room). First try kept as `gridJ-v1.png`, not cropped: J3 had only three fingers, the fingers
were spaced apart and drifted, and a grey bar ran down the left edge. One batched retry (no bar, fingers touching as one
hand, the index fingertip fixed, each new finger added below) gave the current grid. Its gutters are thin and grey, so
it was cut at fixed lines (x 509-513, y 765-770) instead of crop_grid.py, then trimmed 3 px. Files: `gridJ.png`,
`J1..J4.png`, `J1-hd..J4-hd.png`.

- J1 `J1.png`: PASS. One old fingertip curled around the left edge at mid height, nail toward the viewer, nothing else.
- J2 `J2.png`: PASS. Two fingers touching side by side in the same place.
- J3 `J3.png`: PASS. Four fingers touching, smallest at the bottom, thumb hidden, red bangles just showing below.
- J4 `J4.png`: PASS. The same four-finger grip and bangles as J3, plus her face peeking round the edge above the hand:
  one wide eye, bindi, hair strands over the rest.
- The room is the same in all four, and there is no bar on the left edge.
- Weaknesses: the top finger sits about 50 px higher in J3 and J4 than in J1 and J2, so line them up in code (a small
  vertical shift of the hand layer, or a hard cut that hides it). The fingers are thick and very close to the lens, so
  they read big. In J1 the single finger is wide enough to read as a thumb.

### Grid K: the grab, 8 key frames (2026-10-26)

Chat: grid B/F/I/J chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. 4x2 grid of square panels
(1774x887). First try uploads `J3.png` + `F2.png`, kept as `gridK-v1.png` and `K1-v1..K8-v1.png`. Its K1-K5 were
right, but K6-K8 flipped to the back of a fist (knuckles toward the viewer, wrist rising from the bottom), which would
mean she grips from the viewer's side. The one batched retry uploaded `K5-v1.png` (correct pose, mistake-free) +
`F2.png`, asking for K6-K8 to stay fingertip-side. Retry gutters are grey, so it was cut at fixed lines (x 441-445,
884-888, 1328-1332; y 441-445) and trimmed 3 px. Files: `gridK.png`, `K1..K8.png` (about 432 px square),
`K1-hd..K8-hd.png`.

- K1 `K1.png`: PASS. Four straight fingertips just out from behind the left border, nails toward the viewer.
- K2 `K2.png`: PASS. Four straight fingers further out, the hand opening.
- K3 `K3.png`: PASS. Four fingers, the tips touching down, the first joints bending.
- K4 `K4.png`: PASS. Four fingers bending more, starting to wrap.
- K5 `K5.png`: PASS. Four fingers fully curled, gripping, thumb hidden.
- K6 `K6.png`: PASS. Tighter squeeze, joints pale, red bangles just peeking at the left border below the little finger.
- K7 `K7.png`: PASS. The same squeeze dug in a little deeper, bangles more visible.
- K8 `K8.png`: PASS. The pull: the fingers a touch further in and higher, three red bangles clearly at the border.
- Every frame: four fingers, nails toward the viewer, the hand on the left border. The room is identical (difference
  from K1 to the right of the hand about 2 to 3 of 255).
- Weaknesses: the fingers grow a little bigger from K1 to K5 (they read as coming toward the lens, which helps). In K8
  the whole hand sits about 15 px higher than in K7, so the builder may want to align it. A thin dark sliver of the
  wrist shows at the border under the fingers in K8.

### Grid L: more ghost, one white eye (2026-10-26)

Chat: grid A/E/H chat https://chatgpt.com/c/6adf294c-d220-83ee-86d7-4f04f7fce287. Uploads: `H4.png` (room, camera,
cold lightning, character-free), `cut/Jroom.png` (the darkened room, character-free, for L4), `nani-sheet.png`
(saree, bangles and nose stud only; the face replaced by the ghost look). No retry. Files: `gridL.png`, `L1..L4.png`
(trimmed 3 px), `L1-hd..L4-hd.png`.

- L1 `L1.png`: PASS. Still in the doorway, about a third of the panel height, a curtain of hair over the whole face,
  one pale eye in the gap (at this size only a small white speck), arms hanging, bangles on both wrists.
- L2 `L2.png`: PASS. Halfway, head tilted to her right shoulder, arms limp, bangles on both wrists; one milky white
  eye, no iris, no glow, no dark lids.
- L3 `L3.png`: PASS. Leaning in, about three quarters of the panel height, almost all hair; one milky white eye with no
  iris through a gap; bangles on both wrists, hands complete. A soft grey shadow in the eye socket around the eye (not
  black lids or eye shadow).
- L4 `L4.png`: PASS. The darkened room; her head peeks round the left edge, hair hanging down, one milky white eye at
  the viewer, no hand, nothing drawn along the edge.
- Room: L1-L3 are the same room and lightning as H (window-frame light on bed and floor, cold blue). Difference
  against H4 is 7 to 16 of 255, mostly light and the resize.
- No gore, no glow, no tears. The face is nearly invisible, so she reads as a ghost first, as Nani only through the
  saree and bangles.

### Grids L2 and K2: ghost body and ghost hand (2026-10-26)

Old files kept: the grid L set as `gridL-v1.png`, `L1-v1..L4-v1.png`, `L1-hd-v1..L4-hd-v1.png`; the grid K set as
`gridK-v1.png`, `K1-v1..K8-v1.png`, `K1-hd-v1..K8-hd-v1.png`. The rejected first grid K try moved to `gridK-v0.png`,
`K1-v0..K8-v0.png`. The current `L1..L4`, `K1..K8` and their `-hd` files are now the ghost versions below.

**L2** (grid A/E/H/L chat https://chatgpt.com/c/6adf294c-d220-83ee-86d7-4f04f7fce287; uploads `H4.png`, `L3.png` from
grid L, `cut/Jroom.png`; no retry). Files: `gridL2.png`, `L1..L4.png` (trimmed 3 px), `L1-hd..L4-hd.png`.

- L1: PASS. Doorway, about a third of the panel height, torn and stained saree hem, grey feet, one white eye speck.
- L2: PASS. Halfway, head tilted; yellowed grey saree with a faded border, the hem torn in strips and muddy at the bottom;
  thin grey legs, dirty bare feet with long toes (flat on the floor, not hovering); bony hands with long dark nails,
  bangles on both wrists; one milky white eye.
- L3: PASS. Leaning in at about three quarters of the panel height; one milky white eye with no iris through the hair;
  bony ash hands with dark veins and long yellowed nails, five fingers each, bangles on both wrists; the old stained
  saree.
- L4: PASS. The head peeks round the left edge of the dark room, one milky white eye, no hand.
- Room L1-L3: difference against L1 is 1.5 to 7 of 255. No gore, no blood, no glow.

**K2** (grid B/F/I/J/K chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e). The first try used uploads
`K1.png` + `K6.png` (the accepted grid K) and is kept as `gridK2-try1.png`, `K1-k2try1..K8-k2try1.png`. It was rejected:
from frame 5 on only the top finger showed a nail, the other three showed the backs of curled fingers, K8 twisted
toward a fist, and the ghost look was mild. The one batched retry used uploads `K1-v1.png`, `K6-v1.png`, `K8-v1.png`
(correct orientation) and asked for all four nails toward the viewer plus a clearly ghostly hand. Grey gutters, so it
was cut at fixed lines and trimmed 3 px. Files: `gridK2.png`, `K1..K8.png` (about 432 px square), `K1-hd..K8-hd.png`.

- K1-K8: PASS. Exactly four fingers in every frame, the nails of all four toward the viewer, the thumb hidden, the hand
  from behind the left border in the same place. Ghost hand: ash-grey skin, dark blue-grey veins, cracked yellowed
  nails with dirt. The red bangles peek in from K6 and are clearly visible (three) in K8. The order of the grab is
  right. Room difference from K1 is 1.3 to 2.0 of 255.
- Weaknesses: the hand reads grey and veined rather than skeletal thin; the nails are dirty and yellowed but not very
  long. As in grid K, K8 sits a little higher than K7.

### Grid P: the peek drawn with the hand (2026-10-26)

Chat: grid B/F/I/J/K chat https://chatgpt.com/c/6adf29d8-8af0-83ec-b075-8db5df6d6a3e. Uploads `K8.png` (the ghost hand,
room and crop) + `L4.png` (the ghost head). 2x2 grid of square panels (1254 px). First try kept as `gridP-v1.png`,
`P1-v1..P4-v1.png`. It was rejected because the head was still too small: about 200-250 px wide against a hand about
280 px tall, and tucked behind the hand. The one batched retry used the same two uploads and asked for the head about
1.5 times the hand's height, above the hand, with the face as long as the hand. Files: `gridP.png`, `P1..P4.png`
(about 618 px square, trimmed 3 px), `P1-hd..P4-hd.png`.

- P1: PASS. A wide mass of grey hair at the left border above the hand; the hand's grip and bangles as in K8.
- P2: PASS. More hair and the top of the head; the milky white eye just reaching the border.
- P3: PASS. Half of her face out: a big head about as wide as the hand is tall, one milky white eye with no iris on the
  viewer, wrinkled grey skin round it (no black lids), hair hanging down past the hand.
- P4: PASS. The same with the head tilted toward the hand; the head is now wider than the hand is tall.
- Hand: the same hand in all four P panels (the lower hand area differs from P1 by 2 to 3 of 255; the room by about 1).
  It is a redraw of K8, not a pixel copy: against K8 the hand area differs by about 27 of 255 (a small shift and
  scale), and in P3/P4 the top finger sits a little higher than in P1/P2. If the cut goes K8 into P1, expect a slight
  jump of the hand. Covering it with a flicker or a hard cut is the builder's call.
- Weaknesses: the white eye is bright (not glowing, but the brightest thing in the frame). The head is wider than
  before but still a little under the asked 1.5 times the hand's height in P3.

### Grids K3 and P3: she grips from INSIDE, door-frame peek (2026-10-26)

New chats: K3 https://chatgpt.com/c/6adf8c86-9260-83ec-be46-0f5bd7a33999, P3
https://chatgpt.com/c/6adf8c8d-61bc-83ee-95a8-54e4d6186077. Uploads for both: `cut/Jroom.png` + `L3.png`. The prompts
included Sourabh's line "like a person inside a dark room holding the edge of a door frame and leaning out to peek at
someone outside". Previous K2/P files are archived as `K*-v2`, `K*-hd-v2`, `gridK2-v2.png`, `P*-v2`, `P*-hd-v2`,
`gridP-v2.png`. No retry was spent (see the conflict below). Files: `gridK3.png`, `K1..K8.png` (about 433 px square,
trimmed), `K1-hd..K8-hd.png`; `gridP3.png`, `P1..P4.png` (about 617 px), `P1-hd..P4-hd.png`.

- K1-K2: PASS. Her open hand rises inside the room by the left edge, PALM toward the viewer, five fingers spread,
  long nails, bangles on the wrist, the stained saree sleeve.
- K3: PASS. The fingertips touch the edge, side view.
- K4-K8: the grip reads right as a door-frame grab (fingers round the edge, thumb on top, bangles, the forearm pulling in
  K8), BUT it shows the BACKS of the fingers and the knuckles, not the palm. This is the brief's conflict: a hand inside
  the room gripping an edge that faces the viewer always shows the backs of its fingers from the viewer's side; the palm
  is only visible before the grip (K1-K2).
- K3 drift: the hand moves from up-centre (K1-K2) to the edge at mid height (K4-K8), so it is not the same place across
  frames. ChatGPT drew a slim dark door-jamb strip about 20-30 px inside the left border, which the fingers wrap round.
- P1-P4: PASS as a peek. The same hand on the jamb in all four (back of the fingers, as in K5), five digits including
  the thumb, three red bangles; her head rises right beside the hand inside the room, natural adult size (the face about
  as long as the hand), the curtain of hair, one milky white eye with no iris, no dark lids; P4 tilted toward the hand.
  The same dark jamb strip runs along the left border.
- Room: Jroom's dark blue room in all panels. No gore, no glow.
