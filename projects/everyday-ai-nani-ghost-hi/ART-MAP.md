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

### Grid L1b: first strike, her in the dark doorway, no diya (2026-10-27)

Sourabh: "make her stand in dark where dia is kept and remove dia from there". New chat
https://chatgpt.com/c/6adfa84f-90f8-83ee-8000-503f53b42118. Uploads: `H4-hd.png` (the empty room with the diya removed
locally, checked at 4x gain: no ghost, no diya) + `uploads/ghost-L2-figure.png` (crop of `L2-hd.png`, her figure only:
hair, one white eye, stained saree, bangles; no diya or flame in the crop).

| # | Item | Full panel or small part | Depends on | Uploads | Packed into |
|---|---|---|---|---|---|
| L1b-1..4 | First strike: she stands inside the dark doorway where the diya was, no diya, four depths | full panel | none | `H4-hd.png`, `uploads/ghost-L2-figure.png` | grid L1b |

The first try asked for 9:16 panels and came back 941x1672 with the camera moved closer and higher (bigger door and
wardrobe, panel 1 feet on the bedroom floor). Kept as `gridL1b-try1.png`, `L1b-1-try1..L1b-4-try1.png`. The one batched
retry asked for 2:3 panels (grid 1024x1536) traced from image 1 at all four edges. Files: `gridL1b.png`, `L1b-1..L1b-4.png`
(about 503x759, trimmed 3 px), `L1b-1-hd..L1b-4-hd.png` (1440 wide, 2166 to 2180 high; L1-hd is 1440x2173).
`L1-hd.png` not touched.

- No diya, candle, flame or warm glow in any panel: warm-pixel count (R > B+40, R > 120) is 0 in all four (the old
  `L1-hd.png` scores 161 on its diya). Her eye is a small white dot, no iris, no glow halo.
- Room: still a redraw, not a trace. The door frame and wardrobe are a little bigger and the camera a little closer
  than H4. Mean difference against `H4-hd.png` is 14.9 to 15.0 of 255 outside the doorway (the old `L1-hd.png` vs H4:
  10.0). A cut from H4 to L1b shows a small jump of the door and wardrobe; the retry did not fix it.
- L1b-1: PASS (story), room jump. At the threshold, faintly lit, the most readable; head to toe about 680 px (31%);
  two hands, five fingers, bangles on both wrists. Her feet sit on the threshold line, in the bedroom light, so she is
  less "in the dark" than asked.
- L1b-2: PASS. One step in, on the next room's floor, darker; about 555 px (26%); both hands and bangles, feet on the
  dark floor; saree and eye read.
- L1b-3: PASS, very dark. Two steps in; about 510 px (23%); only the eye, the saree and faint hands read; at 4x gain
  both hands and bangles are there. May vanish on a phone in a short flash.
- L1b-4: PASS. One step in, half hidden behind the RIGHT jamb of the door frame (the door leaf is on the left, so the
  frame hides her, not the door); about 560 px (26%); one arm with bangles visible, the other hidden.

### Grid K4: the grab at the peek's scale (2026-10-27)

Why: the K3 hand was far bigger than the P3 hand, so the cut K8 to P1 jumped (Sourabh: "keep the size constant").
Chat: the P3 chat https://chatgpt.com/c/6adf8c8d-61bc-83ee-95a8-54e4d6186077. 4x2 grid of square panels (1774x887).
The K3 set is archived as `K1-v3..K8-v3.png`, `K1-hd-v3..K8-hd-v3.png` (`gridK3.png` kept).

- Upload, first try: `cut/P1hand.png` = `P1-hd.png` x 0-300, full height, with the hair beside the hand painted out
  in flat dark (20, 21, 30) along a hand-outline polygon (no hair or head left; five digits, the jamb and three bangles
  intact). Kept as `gridK4-try1.png`, `K1-k4try1..K8-k4try1.png`. Rejected: the jamb came out as a thin post, the hand
  wrapped the panel's left edge, a big draped saree sleeve, and a different, closer room.
- Retry (the one batched retry): `cut/P1hand.png` + `cut/P1room.png` (`P1-hd.png` x 620-1440, the room only, no hair),
  asking for P1's wide jamb, P1's room at its scale and style, a thin bony forearm with only a narrow sleeve edge.
- Files: `gridK4.png`, `K1..K8.png` (432-433 px square; cut at x 2-441, 446-884, 889-1328, 1333-1771 and y 2-441,
  446-885, trimmed 3 px, a white outer border too), `K1-hd..K8-hd.png` (LANCZOS to 1440x1440, as the P and K3 hd files).

- K1: PASS. Fingertips rise low beside the jamb, four fingers, long yellowed nails. They show the nails (backs of the
  fingers), not the palm as asked.
- K2: PASS. The open hand higher, PALM to the viewer, four fingers spread, the thumb at the jamb edge, three red
  bangles, thin forearm.
- K3: PASS. Two fingertips touch the jamb's light face, the hand at the grip height (top nail about y 585 of 1440).
- K4: PASS. The thumb on top of the jamb, two fingers starting to curl round it.
- K5: PASS. The fingers wrap the jamb: thumb on top, three fingers over the light face (as in P1).
- K6: PASS. The full grip, the same as K5 with the knuckles a touch higher.
- K7: PASS. The grip tightens, the forearm and bangles slightly more tensed.
- K8: FAIL on scale, PASS on pose. The grip matches P1 (thumb on top, three fingers on the jamb's light face, three
  bangles, the backs of the fingers to the viewer), but the hand is about 1.13x P1's height and 1.24x its width.
- Every panel: no head, no hair, no face, no body; ash-grey wrinkled skin, long yellowed nails, three red bangles from
  K2 on, no extra digits. Room difference from K1 (x 800 and up) is 0.9 to 2.2 of 255. The top nail stays within
  about y 530-600 from K3 to K8.
- Measurements (hd px, 1440 square): hand height from the top nail tip to the lowest bangle edge: K8 530-1250 = 720,
  P1 420-1055 = 635, ratio 1.13 (target within 1.10). Hand width from the fingertip to the bangles' right edge: K8
  60-375 = 315, P1 30-285 = 255, ratio 1.24 (K3's K8 was about 1.65). The jamb's light face: K 152-223 (71 wide) in
  every panel, P1 138-196 (58 wide), ratio 1.22, right edge 27 px further right. The room is the same layout and
  style (wardrobe, dark door with the candle, window and tree, bed foot, lamp) but NOT the same drawing: it is drawn
  about 1.2-1.3x larger (candle to the window's left edge K8 366 px against P1 276; candle at K8 (934, 796) against
  P1 (1064, 626)).
- Single-factor fit (K8-hd scaled about its top-left corner, then shifted, against P1-hd; landmarks: top nail y,
  lowest bangle y, fingertip x, jamb light face left and right x, bangles' right x): best at 0.84 with a shift of
  (-8, -10) px, residuals at most 22 px of 1440 (x -13, 18, 17, -22; y -15, 15). So K4 is one uniform zoom of
  about 1.19x of P1 and lines up with P1 at one render constant; no new image is needed for scale.
- For the builder: show the K panels at 0.84 of P's panel scale (with that shift) and K8 sits on P1. The old KS/PZ values and the
  "K8 = 1.12 x P + (-30, -130)" fit in `hook-test/render_hook.py` were made for K3 and must be re-registered.

## Hook v11: suspense only, then the phone ring (2026-10-28)

Sourabh's new hook (SCENES.md S1): no Nani at all. His bedroom door swings open by itself, wind and the curtain,
lightning shows the empty room and him asleep, a long shadow on the corridor wall, a creep from the doorway to his
sleeping face and the dark phone on his pillow, silence, the phone lights up and rings, hard cut mid-ring to morning.
Style: same as the hook test (E1, H4): dark semi-realistic anime, cold blue night, lightning lit versions.

### His room (state for every prompt, used by the whole reel)
- A 19-year-old's room in a middle-class city flat: SINGLE bed against the left wall (plain dark-grey sheet, one
  pillow, a navy blanket), a study desk on the right wall with a black PC monitor and keyboard, a chair; a window
  with an iron grille above the desk (outside: a dark colony park, trees); a bookshelf; one or two posters; a wooden
  door to the corridor at the back wall, opening INTO the room, hinges on its left. Light curtains on the window.
- BETA asleep: same Beta as `brand/characters/beta19-kurta-costume-sheet.png` (19, clean-shaven, messy curly hair),
  in a plain grey t-shirt, the blanket to his chest. His phone (about a hand long, black) face-up on the pillow.

### Image plan
| # | Item | Full panel or small part | Depends on | Uploads (why mistake-free) | Packed into |
|---|---|---|---|---|---|
| R1 | His room, character-free, night dark blue, wide from the doorway: bed left, desk + monitor + window right | full panel | none | `media/art/hook/H4-hd.png` (character-free empty room, style only) | grid R |
| R2 | His room, character-free, night, reverse: from beside the bed looking at the door, door shut, a thin line of corridor light under it | full panel | none | same | grid R |
| R3 | R1 in morning daylight, curtains half open | full panel | none | same | grid R |
| R4 | The flat's corridor, night, from his doorway: long, narrow, main door at the far end with the chain on | full panel | none | same | grid R |
| N1 | R2 camera: the door ajar a hand's width, black gap | full panel | R2 | R2 | grid N |
| N2 | R2 camera: the door half open, corridor black | full panel | R2 | R2 | grid N |
| N3 | R2 camera: the door wide open, lightning-lit: on the corridor wall a long shadow of someone standing just out of sight (no person visible) | full panel | R2 | R2 | grid N |
| N4 | R1 camera, lightning-lit: Beta asleep in bed, the curtain lifting in the wind | full panel | R1 | R1 + beta19 sheet (face, hair) | grid N |
| S1 | Close (half frame): Beta's sleeping face on the pillow, the phone dark beside it, night blue | full panel | R1 | R1 + beta19 sheet | grid S |
| S2 | Same as S1, the phone screen lit, its white glow on his face, he still asleep | full panel | R1 | same | grid S |
| S3 | R3 camera, morning: Beta jerked up sitting in bed, breathing hard, eyes wide | full panel | R3 | R3 + beta19 sheet | grid S |
| S4 | R1 camera, night: Beta in bed, awake, phone lighting his face (for S5/S6 later) | full panel | R1 | R1 + beta19 sheet | grid S |

Order: grid R first (one tab); then grids N and S at the same time (two tabs).

### Results (2026-10-28, art agent; account qyg7uh8ij Plus; 4 images kept, plus 1 stopped send, see caveat)
Files: `media/art/hook11/` (grids, panels, `-hd` 1440 wide Lanczos, `contact.png`). Uploads: R from `hook/H4-hd.png`
(style only); N and S from R1/R2/R3 hd crops + `hook11/ref/beta19-top.png` (Beta-only top half of the sheet, Mummy cut out).
Chats: grid R https://chatgpt.com/c/6ae20fb7-4a54-83ee-b3cd-fab44d60d06d ; grid N
https://chatgpt.com/c/6ae21158-2e18-83ee-8f18-b79ad58b0bbe ; grid S https://chatgpt.com/c/6ae210a4-0460-83ee-8427-7541c94c99f6 ;
N fix grid https://chatgpt.com/c/6ae211f2-9520-83e8-8128-3ad8dfbfb964
- **Door hinge, as drawn (now the rule):** hinges on the door's RIGHT edge seen from inside (the bed side), handle on the
  left; from the doorway (R1) the open leaf sits at the picture-left edge. Consistent in R1, R2, R3, N1-N4, S3, S4 (the
  room-state line above said "left"; the drawings win).
- R1 pass: night, from doorway; single bed left (pillow far end), desk + monitor (dark) + grille window right, shelf + 2 abstract posters far wall.
- R2 pass: reverse from bed head; door shut, faint line under it; desk/window left, bed corner right.
- R3 pass: R1 in morning, curtains half open, t-shirt on chair, bed rumpled.
- R4 pass: corridor, main door far end with chain on; no people.
- N1 pass (from fix grid): door ajar, clear black gap on the handle side. First-grid N1 failed (gap a sliver, read as shut); deleted.
- N1b pass (extra state): gap two hands wide; optional in-between for the swing.
- N2 pass: half open, corridor black.
- N3 pass (from fix grid): wide open, cold blue-white flash, long stretched shadow with long loose hair, hunched (old woman), no figure.
  First-grid N3 failed (short spiky-haired shadow read as a man / as Beta, not stretched); deleted.
- N3b pass (alt): same shadow with a plain round head, if the hair hints too much.
- N4 pass: R1 camera, flash (bolt in the window), curtain billowing in, Beta asleep small in frame, grey tee, phone dark on pillow; 2 arms, 2 hands.
- S1 pass: close of sleeping face (the planned hook close), pillow + headboard in frame, phone face-up dark beside head, about a hand long; right hand on blanket.
- S2 pass: same, phone lit plain white, glow on pillow and cheek, still asleep. Caveat: redrawn, not pixel-identical to S1 (fine on the hard cut; glow on face is soft, can be lifted in grade).
- S3 pass: R3 morning, jerked upright at pillow end, eyes wide, mouth open, palms on mattress, phone lit on pillow; small in frame.
- S4 pass: R1 night, half-sitting, phone in RIGHT hand at chest, back of phone to camera, glow on face; left hand on blanket.
- Caveat: another session's unsent ChatGPT draft (a 4x2 head-turn grid prompt) leaked into a fresh composer and went out
  prefixed to the first grid N send (chat https://chatgpt.com/c/6ae2109f-893c-83ee-932f-ab63b8902fa4, stopped at 88%, not
  used). Prompts since are cleared and inserted by script and checked before Send.

### Results, fix grid M (2026-10-28, QA `reviews/qa-hook-test-v11.0.md`; 2 images)
Chats: grid M https://chatgpt.com/c/6ae2195d-6f30-83e8-a733-6af22a66194c (uploads R3, R1, beta19-top);
M fix https://chatgpt.com/c/6ae219de-9574-83ee-b357-911d5923b7b3 (uploads M3 as the camera/light master, beta19-top).
- M3 pass (grid M): bright warm sunny room, R3 layout; sitting, shoulders down, right hand on forehead, small embarrassed smile; phone dark on pillow.
- N4c pass (grid M): N4/R1 camera, night, asleep, hands clasped on blanket, phone dark on pillow, curtains hanging still. No flash (N4 has one); grade to match if cut together.
- M1 pass (from fix): mid-jerk, half raised on his left elbow, right hand on blanket, eyes wide, small open-mouth inhale; phone dark. First-grid M1 failed (already near upright, wide cartoon yell); deleted. M1b = alt, head higher.
- M2 pass (from fix): fully upright, both palms on mattress, breathing hard, looking right toward the window; phone dark. First-grid M2 failed (camera moved closer, bed and room shifted vs R3/M1/M3); deleted. M2b = alt, looking toward the door.
- M1, M2, M3 share one camera (verified on contact.png).

### Results, hook v11.2 grids D, P, M2 (2026-10-28; 4 images: D, P, M2 + one batched fix)
Chats: grid D https://chatgpt.com/c/6ae21ce5-dbd4-83ee-981b-9f3b81538f80 (upload N1-hd); grid P
https://chatgpt.com/c/6ae21ced-04b8-83e8-b479-963a5c8804ab (S1-hd, N1-hd, beta19-top; P3 already Sourabh's new
version); grid M2 https://chatgpt.com/c/6ae21d19-a214-83ec-97a2-f8beabc8718c (R3-hd, beta19-top); fix grid
https://chatgpt.com/c/6ae21da6-7704-83e8-afe0-7fb10f8df6a3 (D1, P2, MB: all mistake-free) -> D2, D2b, P3, MA.
- D0 pass: door shut, hair-line at latch side, room very dark, decor near black.
- D1 pass: hand's-width black slit, nothing in it; registered with D0/D3.
- D2 pass (fix): same gap, cold light bar through the slit; flat black shadow of sari hem + two feet inside the bar, nothing lit or standing in the room. First-grid D2 failed (real lit feet and sari hem standing in the room = a visible person); deleted. Caveats: the fix frame sits about 4% left of D1 (re-register in comp); the shadow reads hem-near-door, feet-toward-bed (reads well, not strict physics). D2b = alt, longer thinner shadow.
- D3 pass: same gap, weaker flash, empty light bar.
- P1 pass: pillow level, face left foreground half in shadow, phone dark right, door slit far behind (about a hand wide).
- P2 pass: phone lit cold blue-white, light on cheek/ear/pillow, asleep.
- P3 pass (fix): asleep, brow tight, right hand out on the lit phone about to swipe, faint sweat sheen. First-grid P3 failed (anime tear-shaped sweat drop by the eye: reads as a tear / cartoon); deleted.
- W1 pass: N1-side camera, very dark, door at hand's-width slit, curtain billowing in.
- MA pass (fix + local clean): medium, half frame, snapping awake, sweat on forehead/neck, damp hair, sharp breath, right hand gripping blanket. First-grid MA failed (face-filling close-up). Three small sweat drops on the cheek beside the eye removed locally (read as tears); change confined to x170-191, y316-383.
- MB pass: sitting up slumped, wiping forehead with back of right wrist, left hand on mattress, damp collar, blank stare.
- MC pass: on the bed edge, bare feet down, elbows on knees, hands pushing hair back. New: dark pyjama trousers (also in MD).
- MD pass: half-frame close, phone in right hand, back to camera, left hand on knee, tired and uneasy. Caveat: the phone back has a triple-lens bump (iPhone-like); blur/darken the lenses if brand look matters.
- M2 grid replaces M1/M1b/M2/M2b/M3 (files kept until the coordinator confirms).

### Results, grid ML (2026-10-28; 2 images: ML + PV fix)
Chats: grid ML https://chatgpt.com/c/6ae22099-a38c-83ee-a500-70b81ffe3cc5 (uploads MA-hd, beta19-top); PV fix
https://chatgpt.com/c/6ae22135-9910-83ee-a8a1-0a8c8bc6beac (upload MA-hd).
- ML1 pass (+ local clean): MA's camera and light, lying on his back, phone held above in his LEFT hand (picture-right; asked right, harmless), plain back with one small lens, his right hand on the blanket; sweaty, frightened, reading. Cheek drops beside the eye removed locally (read as tears), box x170-198 y332-404.
- ML2 pass (+ local clean): head and shoulders on the pillow, phone back at top right in hand, brow tight, unease. Cheek drops removed locally, boxes x150-190 y370-468.
- PV pass (fix): POV lying flat, ceiling and round light behind, right arm from bottom-right, thumb on the right edge, fingertips on the left, screen plain light grey. First-grid PV/PV2 failed (showed the far wall, posters and shelf face-on = a sitting view, not lying); deleted.
- PV2 pass (fix): same, screen dark. PVw / PV2w = alts, phone smaller and further.

### Results, grids SH and Y (2026-10-28; 2 images, no fixes)
Chats: grid SH https://chatgpt.com/c/6ae2245d-2924-83e8-b2b4-62ab5ea44220 (uploads D1-hd, N3-hd); grid Y
https://chatgpt.com/c/6ae22463-5bd0-83ee-851c-6e0bb360b57e (uploads R3-hd, `ref/beta19-faces.png` = the two front
heads cropped from the beta19 sheet).
- SH1 pass: flash through the slit, tall hunched long-haired shadow from the gap up the wall right of the door, reaching toward the bed; nobody visible.
- SH2 pass: closer, bigger, head and hair over the bed corner, long arm with long fingers reaching along the wall.
- SH3 pass: weak flash, floor and wall empty.
- SH4 pass: dark, a few pale hair-like strands low at the edge of the gap, ambiguous.
- SH caveat: the door leaf is drawn turned further toward camera than D0/D1 (narrower leaf, the slit still a hand wide); SH1-SH4 register with each other, not with D0/D1. Use SH as its own set or re-register in comp.
- Y1 pass: younger boyish face (matches the sheet), lying, eyes snapped open, mildly startled, phone on the pillow.
- Y2 pass: turns to the phone, reaches with his hand onto it, groggy squint.
- Y3 pass: on his back, phone up in his RIGHT hand, plain back to camera, slight frown, left hand on blanket.
- Y4 pass: same, frown a little tighter, uneasy, mild.
- Y caveat: ChatGPT returned 3:4 panels; cropped to 9:16 (offsets Y1 20, Y2 15, Y3/Y4 65 px), phone and face kept. The style is softer and more cartoon than the night panels (closer to the sheet, as asked).

### Results, curtain states on D1 and wake states on Y1 (2026-10-28; 6 single-image edits)
Method: each edit uploads the exact frame padded to 2:3 (`ref/D1-pad23.png`: D1-hd + 103 px mirrored at the bottom;
`ref/Y1-pad23.png`: Y1-hd + 133/134 px mirrored at the sides), so ChatGPT's 1024x1536 output maps back by plain
resize + crop: CB = resize 1440x2160, crop top 1440x2057; Y = resize 1707x2560, crop x 133..1573. Registration
checked against the source (mean abs luma diff outside the edited region about 1.2 for CB, 3.6 to 4.5 for Y).
Chats: CB1 https://chatgpt.com/c/6ae237bd-6dc8-83ec-a7d6-ca0182157a0e ; CB2 https://chatgpt.com/c/6ae237c1-b860-83e8-9d82-c78ce4fcdedf ;
CB3 https://chatgpt.com/c/6ae237c6-1a58-83ee-bed0-0cdbdd9b2680 ; YA https://chatgpt.com/c/6ae23834-65d4-83ee-8b66-09c45560d8c9 ;
YB https://chatgpt.com/c/6ae23839-3898-83ee-ab8c-a21052c9a33d ; YC https://chatgpt.com/c/6ae23840-6480-83ee-be5d-47e17766d6cc . Raw outputs in `hook11/raw/`.
- CB1-hd pass: curtain lifted a little inward, same window. Caveat (all CB): the curtain is lit a bit brighter than D1's; grade it down in the mask.
- CB2-hd pass: strong billow into the room over the desk, attached to the rod.
- CB3-hd pass: falling back, half settled (close to CB1; use as the return).
- Y1 cleaned: the small mark/drip under his eye removed locally (box x760-805, y1270-1305 on Y1-hd, feathered); Y1.png re-saved from it.
- YA-hd pass: asleep, eyes closed, relaxed, mouth closed.
- YB-hd pass: eyes squeezed shut, brow scrunched, head turned a little toward the phone.
- YC-hd pass: eyes half open, groggy, mouth slightly open, head lifted a little off the pillow.
- No tears or marks in YA to YC (checked at full size).

### Results, EG (glimpse in the gap) and SHD (lit shadows) as edits of D1 (2026-10-28; 5 single-image edits)
Same method as CB (upload `ref/D1-pad23.png`, map back: resize 1440x2160, crop top 2057). EG also uploads
`ref/nani-eye-ref.png` (head crop of `hook/P3-hd.png`, eye and hair look only). Raw outputs in `hook11/raw/`.
Chats: EG1 https://chatgpt.com/c/6ae23dcb-cd08-83ee-8b91-58f8d15de098 ; EG2 https://chatgpt.com/c/6ae23dd1-a140-83e8-8d7e-18ad14138c57 ;
SHD0 https://chatgpt.com/c/6ae23e05-e718-83ee-ab81-2a2b06de31d6 ; SHD1 https://chatgpt.com/c/6ae23e0a-7970-83ee-9141-e40c4eceb283 ;
SHD2 https://chatgpt.com/c/6ae23e0e-79b0-83ee-9e06-530b4491282c
- EG1/EG2 first version REJECTED by Sourabh ("she looks like a giant": head about 70 cm, three times real size). Deleted; raw kept in raw/hook11-EG1raw.png / EG2raw.png only as a record, never use.
- SHD0-hd pass: cold light wedge from the gap across the floor and a glow on the wall left of the door; empty.
- SHD1-hd pass: soft-edged grey-blue shadow of a long-haired figure on the wall left of the door, rising from the wedge; not a black cut-out.
- SHD2-hd pass: bigger shadow, head near the ceiling, long-fingered arm reaching toward the window. It reaches into the window/curtain area (that region differs from D1, diff 13.8): mask only the lit wall/floor.
- All shadows sit in the left two-thirds; right third matches D1 (diff 1.5 to 2.3). Note: light through the gap lighting the same wall beside the door is a cheat, but reads well.

### Results, EG redo at real scale (2026-10-28; 2 edits)
Scale check (on EG*-hd, D1 geometry): door opening top y about 425, floor y about 1425 = 1000 px for 2.1 m, so 476 px/m;
a 23 cm head = about 110 px; a 1.5 m eye height = y about 710; the light-switch plate is about 64 px (13 cm). Measured on
the full-size crops with guide lines drawn.
Chats: EG1 https://chatgpt.com/c/6ae23eae-6d84-83e8-b8c4-b2eb1e0ead37 ; EG2 https://chatgpt.com/c/6ae23eb4-1a00-83e8-9138-9c6ce74fc8ef
- EG1-hd pass: thin sliver in the gap, grey hair, one milky eye, cold-lit. Visible head (hair top to chin) about 150 px = 31 cm with hair; eye about 15 px; eye at y about 658 = 1.61 m (a woman about 1.7 m tall: possible, a little tall for Nani).
- EG2-hd pass: dark, faint eye plus a few strands; eye at y about 700 = 1.52 m, about 12 px.
- Caveat: EG1's eye sits about 42 px higher than EG2's; if they cut together, shift EG1's gap content down 42 px in comp or accept.
- Shadow scale check (SHD1/SHD2): a cast shadow from a light just behind her in the corridor projects larger than the person, so SHD1 (about 1.9 m tall from the floor) and SHD2 (head near the ceiling) are physically possible projections, not the figure's size.

### Results, scene S2 grid (Y5 to Y8) and mouth sheet (2026-10-29; 2 images)
Chats: gridS2 https://chatgpt.com/c/6ae24abc-3330-83e8-add9-222794e112fd (uploads Y4-hd, Y3-hd, ref/beta19-faces.png);
mouths https://chatgpt.com/c/6ae24b44-4934-83ec-be08-d6bbf4900590 (uploads mouths/Y8/face-1024.png, mouths/Y7/face-1024.png). Both tabs closed after download.
- gridS2 came back as 3:4 panels again; Y5 to Y8 all cropped to 9:16 with the SAME offset (x 40), so they register with each other.
- Caveat, scale vs Y4: the S2 camera is the same angle but about 1.25x closer than Y4 (ChatGPT matched the 9:16 crop of Y4-hd). Cutting Y4 -> Y5 reads as a small push-in; for an exact match, scale Y4 up 1.25x in comp.
- Y5 pass: on his back, phone at his RIGHT ear (picture-left), right hand, fingers across the plain back, screen on the cheek; eyes up, uneasy.
- Y6 pass: phone face down on his chest under his right hand, staring at the ceiling, mouth closed; left hand on blanket.
- Y7 pass: head turned to picture-left (the door is behind the camera, left), calling out, mouth open mid-word; phone under right hand on chest.
- Y8 pass: Y4's pose (phone above, right hand, back to camera), mouth closed, lips together.
- Checked at full size: right hand in every panel, phone about hand length, no tear-like drops or sweat.
- Mouths: one 4x2 sheet (`mouths/mouthsS2-grid.png`), split into two 2x2 grids and run through `scripts/align_mouths.py cut`.
  Face boxes on the -hd panels (x, y, size): Y8 = 330, 1000, 640, mouth centre in face.png 419, 412; Y7 = 220, 990, 660,
  mouth centre 229, 477. Files: `mouths-Y8-0..3.png`, `mouths-Y7-0..3.png` (RGBA, face.png size; 0 closed lips, 1 small,
  2 open, 3 wide "aa"). Fit error 9.6 to 10.8; check strips `mouths/Y8/check.png`, `mouths/Y7/check.png` look clean (closed states are real closed lips).

### Results, S3 and S4 (2026-10-29; 3 images: S3a, grid C, C2 edit)
Chats: S3a https://chatgpt.com/c/6ae252d5-300c-83e8-ae13-4558e0f1348e (uploads R3-hd, Y4-hd, ref/beta19-faces.png);
grid C https://chatgpt.com/c/6ae252da-2db0-83ee-ba9d-42fd1b81fc5d (uploads ref/r6-96, r6-100, r6-112);
C2 edit https://chatgpt.com/c/6ae2534c-2ed0-83ec-a085-20044c150149 (uploads ref/C1-pad23.png = C1 at 1440 wide + 149 px mirrored, r6-96). All tabs closed.
- S3a-hd pass (1440x2563, 9:16): R3's camera in warm afternoon light; Beta (young face) standing on the desk chair at the window, both hands up looping the unlit jhalar over the grille, white earbuds, eyes closed nodding with a small smile; about 40% of frame height. Phone face up on the bed, screen dark, about hand size.
- S3b-hd pass: S3a with ONLY the phone screen lit, done locally (cold white screen polygon + soft blue glow on the blanket); everything else pixel-identical.
- C1-hd pass: dusk, low by the charpai leg (reel six's blanket and leg), the same clay diya cold with a burnt wick, dust, dry leaves. Diya about 1.8x the leg's width, same ratio as r6-96.
- C2-hd pass (edit of C1): the diya lit, small warm flame and glow. Caveat: the edit drifted a few px overall (mean diff 5); for a clean cut, composite only the diya and glow region onto C1.
- C3-hd pass: under the charpai at dusk (r6-112's camera): bag gone, a darker clean rectangle in the dust, torn cobwebs hanging from the frame.
- Grid C panels came out 0.716 wide; C1, C2, C1b, C3, C3b were cropped to 9:16 (x 150/155, w 1131 at 1440-wide scale) and resized to 1440x2560. C1b/C3b = spare takes.

### Results, S5 (N5a to N5e) and mouths (2026-10-29; 7 images: N5a, N5e, N5b, N5c v1, N5d, N5c v2, mouth sheet)
Method: N5a = edit of `ref/D0-pad23.png` + Y8-hd (boy into the foreground, light strip under the door); N5b/N5c/N5d
= edits of N5a (`ref/N5a-pad23.png`), N5c v2 = edit of N5d; all mapped back by resize 1440x2160, crop top 2057.
Chats: N5a https://chatgpt.com/c/6ae257ed-9c8c-83ee-adf4-91b02d23d348 ; N5e https://chatgpt.com/c/6ae257f3-ed0c-83ee-8fee-6330ece808de ;
N5b https://chatgpt.com/c/6ae2586c-1b18-83ec-950b-99c0dce3106d ; N5c v1 https://chatgpt.com/c/6ae25873-178c-83ee-af5a-457c26246b64 ;
N5d https://chatgpt.com/c/6ae25879-9ed4-83ee-807f-10cdab154504 ; N5c v2 https://chatgpt.com/c/6ae2591d-0b54-83ee-9b8c-4216ea4ed195 ;
mouths https://chatgpt.com/c/6ae25924-3c4c-83e8-93d3-824370e4886f . All tabs closed.
- N5a-hd pass: D0's room and shut door (diff vs D0 1.7 outside the new parts), warm strip under the door, Beta in the near foreground at picture right, phone in his RIGHT hand above his face, back to camera, blue-white light on him; about a third of frame.
- N5b-hd pass: two foot shadows break the strip. Boy region drifted a little (diff 5.7): composite only the strip region onto N5a.
- N5c-hd pass (v2, from N5d): hand's-width gap, warm corridor, dark silhouette with a bun and a hand on the door edge, nothing readable; same height and size as N5d. N5c v1 rejected (silhouette's head about 1.75 m up, too tall and male-looking; deleted).
- N5d-hd pass: door open about 30 cm, Mummy (sheet face: round, bindi, low bun) sleepy in a pale floral nightie with the green dupatta, left hand on the door edge, warm lit. Scale: door opening 1000 px for 2.1 m; her head about 125 px = 26 cm (about 1/8 of the door), eyes at about 1.4 m: right for a 1.55 m woman. Caveat: the boy and phone drifted (diff 14.3): composite only the door/doorway region onto N5a.
- N5e-hd pass (1440x2560): close on Beta at night, phone in his RIGHT hand, back to camera, cold glow, eyes half closed, relief, mouth closed; no tears or sweat.
- Mouths: sheet `mouths/mouthsS5-grid.png`, cut with `scripts/align_mouths.py`. Face boxes on -hd (x, y, size): N5e = 380, 1000, 560, mouth centre in face.png 366, 421 (fit err 8.2 to 10.2); N5d = 752, 698, 150, mouth 67, 103 (fit err 12.4 to 12.7). Files `mouths-N5e-0..3.png`, `mouths-N5d-0..3.png` (0 closed lips, 1 small, 2 open, 3 wide). Caveat: Mummy's face is only 150 px wide at 1440, so her flap reads small unless the camera pushes in on the gap.

### Results, S5 redo (N5g to N5k) and mouths (2026-10-29; 6 images)
All N5g/h/i edits of `ref/N5a-pad23.png`; N5j = edit of N5i (`ref/N5i-pad23.png`) + `ref/mummy-top.png`; N5k = edit of
N5e (`ref/N5e-pad23.png`, mirrored 133/134 px sides; back: resize 1707x2559, crop x 133..1573). All tabs closed.
Chats: N5g https://chatgpt.com/c/6ae25c85-25e0-83ee-b9b8-b8a2e88f8c9a ; N5h https://chatgpt.com/c/6ae25c8a-bb08-83e8-aabe-a6c07b562101 ;
N5i https://chatgpt.com/c/6ae25c90-8c1c-83ee-8367-f513af53d0b4 ; N5k https://chatgpt.com/c/6ae25c96-61b0-83ec-b05a-5b4cbde873d7 ;
N5j https://chatgpt.com/c/6ae25d21-40a4-83ec-a291-a73ef964250f ; mouths https://chatgpt.com/c/6ae25d7b-34bc-83e8-8a1d-5712eca58500
- N5g-hd pass: N5a's camera, room dark (no strip, no phone light), phone face down dark on his chest, blanket gripped at his chin in both hands, eyes wide toward the door, mouth closed.
- N5h-hd pass: door shut, only a small uneven warm glow under it with two feet shadows. The boy still has the lit phone (from N5a): composite only the under-door strip onto N5g if the room must stay dark.
- N5i-hd pass: hand's-width gap, dark corridor, her face lit only from below by the diya at chest height, hair loose, half in shadow, eyes catching the flame; recognisably the sheet's Mummy (bindi, round face, normal skin). Scale: head about 130 px = 27 cm, eyes about 1.54 m. Caveat: reads more "peeking mother" than frightening; grade darker / hold the first frames shorter.
- N5j-hd pass: door about 25 cm open, she leans in, diya in her RIGHT hand at chest height, LEFT hand on the door edge, hair loose, green dupatta, pale floral nightie, sleepy and ordinary. Scale: head about 150 px incl. hair (32 cm), eyes about 1.52 m. Two small specks under her eyes removed locally (boxes x797-810 y729-742, x870-884 y716-730).
- N5k-hd pass: close, dark, phone screen off, eyes closed in relief, mouth closed.
- Mouths `mouths-N5k-0..3.png` (box 300, 900, 640; mouth centre in face.png 450, 500; err 8.8 to 9.3) and `mouths-N5j-0..3.png` (box 760, 620, 180; mouth 86, 135; err 10.1 to 10.5). Check strips clean, closed states real closed lips. Mummy's face is 180 px wide: lip flap needs a push-in to read.
- N5k2-hd pass (replaces N5k, which broke continuity): close, dark, N5g's pose: phone face down and dark on his chest under his RIGHT hand, left hand holding the blanket at his chest, eyes closed in relief, mouth closed, warm diya light on the picture-left side of his face. Chat https://chatgpt.com/c/6ae25ea1-6770-83ec-a357-fa680249a2ef (uploads N5g-hd, N5k-hd). Caveat: blanket sits at upper chest, not quite the chin.
- Mouths `mouths-N5k2-0..3.png`: box 430, 1000, 600; mouth centre in face.png 422, 404; err 5.4 to 6.0; chat https://chatgpt.com/c/6ae25f03-9f6c-83ee-a430-a361be462612 . Tab closed.

### Results, N5m / N5n / N5g-r (2026-10-29; 5 images)
Chats: N5m v1 https://chatgpt.com/c/6ae26294-4814-83ec-ab80-369005724a9e ; N5m fix https://chatgpt.com/c/6ae2630e-e038-83ec-a0ff-a93c1e276d64 ;
N5n https://chatgpt.com/c/6ae26299-d390-83ee-8e9f-0d220e61ed02 ; N5g-r https://chatgpt.com/c/6ae2636d-5b34-83ee-a866-6907b5ac68e9 ;
mouths https://chatgpt.com/c/6ae263db-fdb4-83e8-ad93-5b0ecdf50611 . All tabs closed.
- N5m-hd pass (fix of v1, edit of N5j): Mummy crouched in the gap, RIGHT hand setting the small lit diya on the floor at the threshold, LEFT hand on the door edge, warm light on the tiles. Scale: crouched head about 95 px incl. hair (20 cm), head top about 0.74 m up; diya about 11 cm. v1 failed (her head about 39 cm, 1.4x too big; kept only as raw/N5m-v1-too-big.png, never use).
- N5n-hd pass (edit of N5g): door shut, small steady warm diya glow under it, no feet; room dark; boy as N5g.
- N5g base cleaned: a tear-like streak under his picture-left eye (x1192-1203, y1690-1720) and a dot under the other eye (x1287-1298, y1683-1692) interpolated out; original kept as raw/N5g-hd-before-clean.png.
- N5g-r-hd pass (face-only edit of cleaned N5g): relief, brows relaxed, eyes half closed, mouth closed, warm diya light on the picture-left side of his face; hands, blanket and phone unchanged. Composite only the face region (head angle shifted a few degrees).
- Mouths `mouths-N5g-r-0..3.png`: face box on N5g-r-hd (x, y, size) = 1110, 1570, 300; mouth centre in face.png 108, 173; fit err 11.2 to 11.5; closed state is real closed lips.

### Results, outpainted extensions (2026-10-29; 3 images, all tabs closed)
Method: original on a grey canvas (2:3), ChatGPT outpaints the grey; result resized to the canvas, then the ORIGINAL pixels pasted back over their area with a 24 px feathered inner edge (Gaussian 10), so only the new extension is ChatGPT's.
- N5g-ext-hd.png (1944x2571): N5g-hd (cleaned) sits at offset (0, 0), size 1440x2057; extension +504 px right (35%), +514 px bottom (25%): rest of the bed, pillow, blanket over his legs, dark right wall. Works for N5g-r too (paste its face region on top). Chat https://chatgpt.com/c/6ae26756-183c-83e8-adc7-bca58b8a9800 . Seams checked at full size: clean.
- Y6-ext-hd.png and Y7-ext-hd.png (1690x2760 each): original Y6-hd / Y7-hd at offset (0, 0), size 1440x2560; extension +250 px right, +200 px bottom, SAME for both: rest of the pillow, blanket, his hand, the morning room's right side (curtain, desk). Chats Y6 https://chatgpt.com/c/6ae267ce-6be0-83e8-9e10-f990ccf454c3 , Y7 https://chatgpt.com/c/6ae267d3-f448-83ec-9514-b491d4773392 . Seams at the right edge (his left hand on the blanket crosses it) and bottom checked at full size: clean. The two extensions are separate drawings, so the bottom-right blanket folds differ slightly between Y6 and Y7 (fine on a cut).

### Results, S6/S7 edits of the N5g-ext master (2026-10-29; 5 images, all my tabs closed)
Method: master `N5g-ext-hd.png` padded to 2:3 (`ref/N5gext-pad23.png`, +345 px mirrored bottom); outputs mapped back by resize 1944x2916, crop top 2571. Door/room region matches the master (mean diff 1.2 to 1.4); paste back only the boy's head/arms/phone region.
Chats: N6a https://chatgpt.com/c/6ae269d3-f574-83e8-a91e-250c2a47d1b6 ; N6b https://chatgpt.com/c/6ae269e1-2e4c-83ee-be9e-826b23e4982b ;
N6c https://chatgpt.com/c/6ae269bb-3d5c-83ec-9f15-a9fb64a5e662 ; PVn https://chatgpt.com/c/6ae269c5-d938-83ee-aeb0-420197d48793 ;
mouths https://chatgpt.com/c/6ae26a69-56a8-83ee-8ca4-3bf0341d787d
- N6a-hd pass: phone turned over on his chest, screen up, lit cold blue-white (blank glow), held in his RIGHT hand (picture-left), left hand on the blanket at his chest; light on chin/face; frightened, mouth closed.
- N6b-hd pass: phone at his RIGHT ear (picture-left), RIGHT hand, back of phone to camera, fingers across the back, faint edge glow; eyes wide toward the door; left hand on the blanket.
- N6c-hd pass: phone lowered on his chest under his RIGHT hand, screen faintly lit; head turned to picture-left (the door), mouth open "Mumm...".
- PVn-hd pass (1440x2160, edit of PV-hd + N5g-ext for the night look): his right hand from bottom-right, same grip as PV (thumb on the phone's right edge, fingertips on the left), plain flat light-grey screen, dark ceiling, faint blue on the fingers.
- Checked at full size: right hand in all, thumb side as PV, no tear-like marks.
- Mouths: `mouths-N6b-0..3.png` (box on N6b-hd 1140, 1580, 300; mouth centre in face.png 155, 165; err 4.8 to 5.3) and `mouths-N6c-0..3.png` (box on N6c-hd 1080, 1570, 300; mouth 104, 176; err 4.3 to 4.9). 0 closed lips, 1 small, 2 open, 3 wide. Check strips clean.
- N5o-hd pass (edit of N5m, `ref/N5m-pad23.png`): same door and gap, Mummy gone, the lit diya alone at the threshold (same spot and size as N5m, checked side by side at full size), corridor dark, warm pool only. Diff vs N5m outside the door 1.1 (left) / 3.4 (boy corner): composite the door region. Chat https://chatgpt.com/c/6ae26ed6-df04-83e8-ba7c-c447b1ab6fd3 (generation stalled at 98% once; the retry delivered). Tab closed.

### Results, S8 (P8 peeks, R8 reveal, B8) + N6b face states (2026-10-29; 13 images, all my tabs closed)
Nani look = the FIRST hook's Nani (Sourabh): refs `ref/hooknani-face.png` (top of hook/P3-hd), `ref/hooknani-fig.png` (L3 crop), `ref/hooknani-fig2.png` (L2 crop): very long loose grey hair over the face, one milky white eye, grey skin, faded off-white saree with maroon border, red bangles.
Chats: P8 master https://chatgpt.com/c/6ae277ef-bc4c-83ec-87a6-e6dd41d98ef1 ; P8a https://chatgpt.com/c/6ae27951-6420-83ee-98ed-16d6e722a5de ; P8b https://chatgpt.com/c/6ae2795b-56a4-83e8-b3b8-74eede57d4a3 ; P8c https://chatgpt.com/c/6ae27884-8ff8-83ee-a28e-9d83cebef26b ; R8 https://chatgpt.com/c/6ae27965-14ac-83e8-b444-dbdf149c3c1b ; B8 https://chatgpt.com/c/6ae277fb-f298-83ec-b269-8f211e6ff96b ; N6b-door https://chatgpt.com/c/6ae2796c-4d6c-83e8-b4fb-959c279f0cf6 ; N6b-swallow https://chatgpt.com/c/6ae279a4-d948-83e8-97d7-58dbb5c7b4c9 ; N6b-blink https://chatgpt.com/c/6ae27979-1634-83e8-b1f7-0d63a928906b ; B8 mouths https://chatgpt.com/c/6ae27a0b-c5e8-83ee-95d1-be8d62dedefb
- P8-hd (master, 1440x2559): POV through the crack, door edge black on the left third, R4's corridor at night, faint cold far window, dead diya with a smoke wisp at the threshold. P8a/b/c are edits of `ref/P8-pad23.png` (sides mirrored 133/134; back: resize 1707x2559, crop x 133..1573); door-edge region matches P8 (diff 0.7 to 3.3).
- P8a-hd pass: hook-Nani at the far front door, about 3/4 of that door's height, hair over face, one white eye, unclear.
- P8b-hd pass (Sourabh's refinement: only a little closer): about a third of the way from the far door, about the far door's height (perspective check: horizon about 1.6 m eye line; she reads about 1.6 to 1.7 m at that depth). v1 at halfway and both sheet-look v1s kept only in raw/ (never use).
- P8c-hd pass: corridor empty, slightly darker.
- R8-hd pass (1440x2559): Beta against the shut door (left), hook-Nani close on the right, head and shoulders large, hair over the face, one milky white eye, grey skin, bangles; no gore, no teeth. Two light strokes under Beta's eye (read as a tear) removed locally (x328-371, y792-815); original raw/R8-hd-before-clean.png. Earlier sheet-look R8 moved to raw/R8-v1-sheetlook.png.
- B8-hd pass (1440x2054, crop to 9:16 as needed, e.g. x 285..1440): Beta at his shut door from inside (D1 room), RIGHT hand on the handle, left hand flat on the door, face turned in profile, terrified, whispering; real scale vs the 2.1 m door. Face is small (170 px box).
- Mouths `mouths-B8-0..3.png`: box on B8-hd (x, y, size) = 860, 650, 170; mouth centre in face.png 95, 96; err 12.1 to 12.3; closed state verified closed.
- N6b-door-hd / N6b-swallow-hd / N6b-blink-hd pass (edits of `ref/N6b-pad23.png`, mapped like N6a): eyes slid toward the door; tight swallow with pressed lips; eyes squeezed shut. Head, hands and phone match N6b: paste the face region only.
- R8v2-hd pass (1440x2559, replaces R8 and the two-shot): POV full-face close-up of the hook's Nani, whole face front-on, both milky white eyes at camera, long grey hair around and over the face, grey-blue skin, blank still expression, mouth closed, no teeth/gore; dark room barely visible. Chat https://chatgpt.com/c/6ae27c80-41ec-83e8-a385-2773820ebf1c (refs hooknani-face, hooknani-face2 = top of hook/P4-hd, hooknani-fig). The interim two-shot (chat https://chatgpt.com/c/6ae27bb0-f688-83ee-a2a8-cf5964e8b45f) is dropped, kept only as raw/R8v2-twoshot-dropped.png. Tab closed.
- R8d-hd pass (1440x2559): his POV pushing the door shut, inner face of the dark door almost closed filling about two-thirds (right), handle visible, thin black gap, dark strip of room and wall switch on the left. Chat https://chatgpt.com/c/6ae27f91-dd58-83ee-a861-3d559914b90a (image 1 of 2 used; uploads P8c-hd, D1-hd).
- R8v3-hd pass (edit of R8d via `ref/R8d-pad23.png`, back: resize 1707x2559, crop x 133..1573): hook-Nani stepped out from behind the door edge on his side, head and shoulders about 75-80% of frame, wet stringy grey hair over the face with ONE milky white eye showing through strands, head slightly tilted, grey skin, saree at the shoulder; door and handle still visible right, wall switch left; very dark, no teeth/gore/glow. Chat https://chatgpt.com/c/6ae27ff1-3ed4-83ec-9dc9-5fa9c6eb2a84 . Replaces R8v2 as the reveal (R8v2 kept). Tabs closed.
- QA fix (reviews/qa-s8-v1.md): P8b-hd redone as an EDIT of P8a (`ref/P8a-pad23.png`): she is off the end door, feet on the tiles in front of it, about 35-40% of the way toward camera, about 1.5x P8a's height (220 px vs 145 px at 405-wide preview), still unclear. Chat https://chatgpt.com/c/6ae28117-8954-83e8-97e2-9fb72d8612b0 . P8c-hd redone as an EDIT of P8a with only her removed (door-edge diff 0.5, floor 1.3). Chat https://chatgpt.com/c/6ae2811d-034c-83ec-8506-e6b52d6aadd4 . Old versions in raw/ (P8b-v2-too-far, P8c-v1).
- Darker grade applied identically to P8, P8a, P8b, P8c (out = (in^1.12) x 0.85; mean luma about 17 -> 11); pre-grade copies raw/P8*-hd-predark.png. Tabs closed.
- N6d-hd pass (edit of `ref/N5gext-pad23.png`, mapped like N6a; room/door diff 1.3): Beta sitting on the bed edge, blanket pushed off, bare feet down on the tiles, phone face down dark on the bed, hands on the mattress/bed edge (right hand at his hip), face turned to the door, terrified; real scale. A tiny bright dot under his eye removed locally (x1162-1178, y1352-1368). Chat https://chatgpt.com/c/6ae2f66e-14b0-83ee-892f-c9904c6796db . Tab closed.
- B8b-hd (edit of `ref/B8-pad23.png`; back: resize 1440x2160, crop top 2054): the floating hand replaced by an arm clearly attached to the NEAR shoulder, elbow bent, palm flat on the door below/right of his face, fingers spread, back of hand to camera; the far hand grips the handle (fist). Face region matches B8 within 1 px (offset search), so mouths-B8 still fit. CAVEAT (anatomy, checked twice at full size): he faces picture-right, so the near shoulder is his RIGHT; ChatGPT drew it consistently as a RIGHT hand on the door (thumb on the left of a back view) and his LEFT hand on the handle, i.e. hands swapped vs the brief, but both attached and correct, two hands, five fingers. v1 (same swap) kept as raw/B8b-v1.png. Chats https://chatgpt.com/c/6ae30226-e3b4-83e8-9f61-b6aaa84b5dfa , https://chatgpt.com/c/6ae302bf-0db0-83ee-9805-0814b65b5aba .
- N5p-hd pass (edit of `ref/N5gext-pad23.png`, mapped like N6a): Beta asleep on his side, curled, back to the door, blanket over his shoulder, phone dark on the pillow; room darker; small faint diya glow under the shut door; curtain stirring inward. No marks. Chat https://chatgpt.com/c/6ae302cb-aae0-83e8-a310-aaceb5c1e772 . Tabs closed.

### Results, S9 + S10 (2026-10-29; 10 images, all my tabs closed)
Chats: M9 https://chatgpt.com/c/6ae30568-7c88-83e8-8250-ad72c766b877 ; M9a https://chatgpt.com/c/6ae30671-fe6c-83ee-ae5a-0f80b790d560 ; M9b https://chatgpt.com/c/6ae3067b-861c-83ec-9867-680f1ffcb64d ; M9-flash https://chatgpt.com/c/6ae30685-2f78-83e8-8fb3-034461a83d3a ; F9 https://chatgpt.com/c/6ae30570-a73c-83ec-8d79-a3b749d7bfd8 ; F9b https://chatgpt.com/c/6ae3068b-8cc4-83ec-8868-37b8e8cdcd31 ; F9 mouths https://chatgpt.com/c/6ae30691-6a20-83ec-a2b9-b65dfb7ec1e0 ; S10b https://chatgpt.com/c/6ae30579-64bc-83e8-bf07-dcaa14b9894b ; S10c https://chatgpt.com/c/6ae305a2-a2c0-83ee-84db-456696ea0b1d
- M9-hd (master, 1440x2160, 2:3; crop to 9:16 in comp, e.g. x 112..1327): edit of R1 (`ref/R1-23.png`, the doorway camera: bed left, window right) darker, rain on the window; hook-Nani sitting on the bed edge, the dusty faded blue zip bag (`ref/bag-ref.png` from r6-112) on her lap, both hands at the zip, head bowed, hair over face, bangles, bare feet; real scale (seated, head below the posters).
- M9a-hd pass (edit of M9, room diff 1.7): zip half open, hands pulling the slider, bag mouth dark.
- M9b-hd pass (edit of M9 + hooknani-face): head lifted toward camera, one milky white eye through the hair; no teeth.
- M9-flash-hd (edit of M9): cold window flash; the light reads mild, so grade it brighter in comp if needed.
- F9-hd (1440x2057): edit of `ref/D1-pad23.png` + B8b look: Beta with his back pressed to the shut door, facing camera, palms on the door at his sides, terrified, mouth slightly open; head below the door top (real scale). A 2-3 px white frame ChatGPT drew at the edges was trimmed (crop 4,3..1436,2051, resized back).
- F9b-hd pass (edit of `ref/F9-pad23.png`): collapsed on the floor at the foot of the door, eyes closed; body length about the door's height.
- Mouths `mouths-F9-0..3.png`: box on F9-hd (x, y, size) = 870, 580, 170; mouth centre in face.png 81, 117; err 9.3 to 10.5; closed state verified closed.
- S10a: no new art. Use the existing morning bed frames YA (asleep) -> YC (eyes half open, groggy) -> Y1 (eyes open); they show the bright room and his bed. For "confused" hold on Y1/YC; the door is not in those frames (S10b shows it).
- S10b-hd pass (edit of `ref/R3-23.png`, 1440x2160): empty bright morning room, blanket pushed back, the door leaf at the left edge swinging shut (motion blur).
- S10c-hd pass (1440x2560): low floor camera under his bed (navy blanket edge hanging at top), the dusty blue zip bag in the shadow, a bright strip of sunlit floor beyond; bag about 45 cm under a bed frame about 40 cm high.
- Mouths `mouths-Y1-0..3.png` (for "Haan, aata hoon Mummy."): box on Y1-hd (x, y, size) = 470, 1060, 520; mouth centre in face.png 325, 331; err 6.9 to 7.9; closed state is real closed lips. Chat https://chatgpt.com/c/6ae30cb1-8adc-83ec-91a8-94bc55cc38f2 .
- M9c-hd pass (edit of M9a, 1440x2160): zip fully open, her hands pulling the sides apart, folded faded saree and a small cloth bundle inside. Chat https://chatgpt.com/c/6ae30cb9-50c0-83e8-9a71-765c3cb7a70d . Tabs closed.

### Results, Beta terror pass + S9 zip in-betweens + S10c-open + CTA (2026-10-29; 20 images; all my tabs closed)
Method A (face-only states): one 2x2 grid per base crop (`hook11/faces/<base>-crop.png`, boxes in `faces/boxes.json`), pasted back on the full frame with a small feathered face ellipse after a scale/shift search (script kept in the session scratchpad, pasteback2.py). Method B (pose changes, and every face state whose paste ghosted): full-frame edit of the padded master (registers to diff 1-2). Ghosted paste-backs were rejected and moved to `faces/rejected/`.
Grids: G1 https://chatgpt.com/c/6ae30e98-3030-83e8-b47e-452b04a06d04 , G2 https://chatgpt.com/c/6ae30ebf-83a8-83ee-848c-b2ceda4d5b02 , G3 https://chatgpt.com/c/6ae30ea2-a5b8-83ee-8762-9cba74580e3a , G4 https://chatgpt.com/c/6ae30ea7-f2c8-83e8-b6d4-5ca57e9cce48 , G5 https://chatgpt.com/c/6ae31044-1b8c-83e8-8e27-927b9e6416ce , G7 (zip grid, unused) https://chatgpt.com/c/6ae3104f-a914-83ec-a9ac-b38f319f77ef .
Full-frame edits: F9-laugh https://chatgpt.com/c/6ae3104a-1fcc-83ee-8b62-0ae18a556b2b ; S10c-open https://chatgpt.com/c/6ae31057-f460-83ee-82e3-7c630ffe8c9e ; S7a https://chatgpt.com/c/6ae31145-ad58-83ee-bf64-54acbd68ff1d ; S7c https://chatgpt.com/c/6ae3114d-4120-83ec-9eb9-e832ff98cb5e ; Preact2 https://chatgpt.com/c/6ae31154-29dc-83ec-8c8e-99d17852f979 ; CTA-C1 https://chatgpt.com/c/6ae3115a-772c-83ec-853a-d33cb6e96e58 ; S7b https://chatgpt.com/c/6ae31357-7034-83ee-8ca8-17546ce33c75 ; S7d1 https://chatgpt.com/c/6ae3135e-bbf8-83e8-964f-141c468e8e96 ; Preact1 https://chatgpt.com/c/6ae31366-5fd8-83ec-9d3b-4d780a9fe768 ; F9-terror https://chatgpt.com/c/6ae3136d-81ec-83ee-82d3-8138af2e69fa ; F9-drain https://chatgpt.com/c/6ae313e6-b96c-83ee-b28e-2454d56962a4 ; M9z1 https://chatgpt.com/c/6ae313eb-1d10-83ec-8107-1fef8c83bfbe ; M9z3 https://chatgpt.com/c/6ae313f0-d860-83e8-9690-9b5973b5cb94 .
Delivered (all on their master's exact canvas):
- S5 on N5g-ext: `N5g-dart-hd` (eyes to the door), `N5g-hold-hd` (lips pressed, breath held), `N5g-flinch-hd` (eyes wider, brows up). [A]
- S6: `N6a-disbelief-hd` (mouth falling open), `N6b-fear-hd` and `N6b-fear2-hd` (brows up and pinched, glassy, lips trembling), `N6c-panic-hd`. [A]
- S7 on N5g-ext: `S7a-hd` flinch (eyes squeezed, shoulders up) [B], `S7b-hd` terrified, hands at chin [B], `S7c-hd` hands over ears, face turned away [B], `S7d1-hd` eyes half open, frozen [B], S7d2 = use `N5g-hold-hd` (eyes open, frozen, lips pressed).
- S8 on B8b: `B8b-fear-hd` (brows pinched up, lips trembling) [A; mouths-B8 no longer fit exactly: re-sheet if he speaks on it], `Preact1-hd` sharp breath [B], `Preact2-hd` backing away [B; CAVEAT: ChatGPT reframed it wider (full figure, door smaller), so it is its own shot, not a paste], `Preact3-hd` relief, breath out [A].
- S9 on F9: `F9-terror-hd` (mouth wide, eyes huge; a sweat drop on the cheek removed locally) [B], `F9-drain-hd` (eyes rolled up white, mouth slack; reads possessed, maybe too strong) [B], `F9-laugh-hd` (knees buckling, sliding down the door) [B].
- S9 zip on M9 (head lift cancelled per Sourabh): `M9z1-hd` (quarter), M9a (half), `M9z3-hd` (three quarters), M9c (full).
- S10 on Y1: `Y1-confusedL-hd`, `Y1-confusedR-hd` (confused frown, eyes left / right) [A; check the face edge before use].
- `S10c-open-hd`: bag under the bed, zip half open, a fold of the maroon-bordered saree showing (edit of S10c, 1440x2560).
- `CTA-C1-hd` (1440x2559): near-black, hook-Nani's face emerging, about 60% of height, centred, hair over the mouth, one milky eye.
No tears anywhere (checked at full size); sweat only on foreheads.
- Mouths `mouths-B8b-fear-0..3.png` (for "Mummy...? ...Mummy..."): box on B8b-fear-hd (x, y, size) = 860, 650, 170; mouth centre in face.png 95, 96; err 9.6 to 11.0; closed state real closed lips. Chat https://chatgpt.com/c/6ae3152c-eec8-83ec-bdd8-ed1cca09b17c . Tab closed.
- F9-drain dropped (white eyes read as possessed): moved to faces/rejected/.

### Results, S4 tilt plate and the CTA under the bed (2026-10-29; 7 images; my tabs closed)
- `S4T-hd.png` (1440x4224) tall tilt-down plate, built in two parts: top = a front-on wall with Nani's framed photo (alive, from nani-sheet) and a DRIED marigold haar, red-ochre band below, the charpai's rope top at the bottom (chat https://chatgpt.com/c/6ae31ca5-1728-83e8-85fb-22d0d3490439); bottom = outpaint downward from the last 896 px of the top (chat https://chatgpt.com/c/6ae31d27-21d4-83ee-803a-390e21db2bb6): charpai legs, the dusty blue zip bag under it with cobwebs, the cold clay diya beside it, dry leaves. Join: the top owns y 0..~2400, feathered (60 px blur) into the outpaint (overlap diff 4.8); seam checked at full size: clean. Look ref was a wide dusk plate (raw/hook11-S4bot.png, chat https://chatgpt.com/c/6ae31c11-6594-83ee-bc73-56f708ea4005) built from r6-112, r6-100, C1, the location sheet. Light reads as warm last-sun dusk.
- `S4T-b-hd.png` (same size): only the region below y about 2364 replaced, feathered: diya LIT (small warm flame), bag GONE (clean darker rectangle in the dust, cobwebs torn). Chat https://chatgpt.com/c/6ae31ddf-7010-83ec-aaec-b93ab80f0e14 .
- `CTA1-hd.png` (1440x2560, edit of S10c-open): under the bed darker, hook-Nani's head low behind the bag, hair over the face, ONE milky eye at camera. Caveat: the edit nudged the bag about 7% right/larger and darkened the frame; for the freeze-then-appear, dissolve S10c-open (darkened) into CTA1 rather than a hard swap. Chat https://chatgpt.com/c/6ae31db9-9908-83ec-a5fd-1a9e8cd0ef79 .
- `CTA2-hd.png` (edit of CTA1): her grey hand with red bangles holds up a blank plain brown torn cardboard (about postcard size) beside the bag, toward camera. Chat https://chatgpt.com/c/6ae31e20-8470-83ee-a563-806913530863 .
- `CTA3-hd.png` (edit of CTA1): her grey hand with bangles reaches past the bag's right end, one finger pointing to the right side of the frame. Chat https://chatgpt.com/c/6ae31e4e-e484-83e8-82f5-721f4c9c1df0 .

### Fix, S8 handle grip (2026-10-29; 2 images; my tabs closed)
Problem (Sourabh): the hand on the door's lever handle did not grip it (lever passed through or floated past the fingers) in B8b-fear, Preact1, Preact3 (same framing) and Preact2.
Method: the master edited with the bad hand and lever ERASED (flat door-colour patch) so the mistake was not uploaded: `ref/B8bfear-noHand-pad23.png` (erase x860-1000, y915-1010), `ref/Preact2-noHand-pad23.png` (erase x880-990, y925-1002). Prompt: modern horizontal lever on a tall back plate, his LEFT hand wraps it from above, fingers curled around it, lever continuous, tip past the little finger. Back: resize 1440x2160, crop top 2054, offset search on a ring around the box (best dx 1, dy 0 for both), pasted with a feathered rounded box (Gaussian 7).
Chats: B8b-fear https://chatgpt.com/c/6ae36dbb-3f30-83ec-8624-d094021aa02a ; Preact2 https://chatgpt.com/c/6ae36dbe-a870-83ec-ae5e-3cffcb1ae0b7 . Raws `raw/hook11-handB8bfear-v1raw.png`, `raw/hook11-handPreact2-v1raw.png`; originals kept as `raw/<name>-hd-v1.png`.
- B8b-fear-hd pass: paste box 835,895 to 1025,1080 (pixels changed only in 841-1018 x 899-1074). Left hand in a fist around the lever near its base, lever passes inside the curled fingers, tip out past the fist, the grey-blue shape seen inside the fist is the lever between the thumb (lying over it) and the curled fingers below; plate now taller with a keyhole, which matches the D1 room master (old shorter plate fully replaced inside the box). Two hands; fist shows thumb plus curled fingers (a side-on fist, not all five countable), attached to the left arm. Brightened 3x: no seam (also checked on Preact1).
- Preact1-hd pass, Preact3-hd pass: same corrected region pasted with the same box (Preact1 handle region aligned to B8b-fear at offset 0,0, residual diff 1.9 from its own redraw; Preact3 identical to B8b-fear there).
- Preact2-hd pass: own fix, paste box 860,905 to 1010,1050 (changed 864-1002 x 914-1038). Hand over the lever from above, fingers wrapped behind it (door side), fingertips showing below, lever straight with tip past the hand, base on the plate, keyhole plate.

### Lever press animation on B8b-fear (2026-10-29; 1 image; tab closed)
- Upload `ref/B8b-lever-key1.png` = the corrected B8b-fear-hd crop x810..1050, y860..1180 (no mistake: the fixed grip), 3.2x. One 4x2 grid of 8 panels (rest, 12, 25, 38 deg down, held, 25, 10, rest). Chat https://chatgpt.com/c/6ae36f60-ec40-83ec-a147-21613bfe25e2 . Raw `raw/hook11-levergrid-v1raw.png`.
- Panels cut on the white gutters, each scaled (about 0.55) and offset-fit to the original crop on the back plate (top part and keyhole part), colour-matched, pasted into the original crop with a feathered box (30,78 to 188,200 inside the crop, blur 6). Frames 1 and 8 are the static B8b-fear crop itself, so the cut in and out does not jump.
- Files `lever/B8b-lever-1..8.png` (240x320 each) + `lever/box.json` (paste at x 810, y 860, w 240, h 320 on B8b-fear-hd; outside the hand area each frame equals the still). Plate edges measured per frame: left/right within 2 px, top/bottom identical. The generated plate in frames 2-7 is about 2 px wider than in the still (not visible at speed). Hand: thumb plus curled fingers around the lever in every frame, lever continuous, pivots at the plate; frame 4 about 35 deg down.

### Plan, S10 normal wake (2026-10-30; 2 images, independent, two tabs at once)
| # | Item | Full panel or small part | Depends on | Uploads (why mistake-free) | Packed into image |
|---|---|---|---|---|---|
| 1 | `Y1-normal-hd`: Y1 with ONLY the face calm, ordinary just-woken (relaxed lids, level brows, lips closed) | face edit of master (Method B: full-frame edit, paste back face only) | none | `ref/Y1-pad23.png` (Y1-hd padded to 2:3; a correct awake face, no mark) | own image |
| 2 | `S10b-sit-hd`: Beta sitting on the bed edge in S10b, feet on floor, hands on the mattress edge, calm, about to stand | character placed into scene (edit of S10b) | none | `S10b-hd.png` (character-free room), `ref/beta-Y2-top.png` (Y2-hd x230-1440 y830-1620: head and grey tee only, his hand and phone outside the crop; calm face) | own image |
| 3 | `mouths-Y1n-0..3`: new 4-state mouth sheet for Y1-normal (old mouths-Y1 are the startled set: closed state turned down, open states read shocked on the calm face) | small part, one 2x2 grid | 1 | `mouths/Y1n/face-1024-nomouth.png` (face crop of Y1-normal-hd with the mouth painted out locally, so ChatGPT cannot copy the down-turned line) | own image |

### Results, S10 normal wake (2026-10-30; 3 images, no retries; all my tabs closed)
Chats: Y1-normal https://chatgpt.com/c/6ae3a553-22ec-83ee-827a-5ab787618466 ; S10b-sit https://chatgpt.com/c/6ae3a557-8b64-83ee-9612-edb249465513 ; mouths Y1n https://chatgpt.com/c/6ae3a6a0-10f0-83ec-9a28-86ab894991a2 . Raw outputs `raw/hook11-Y1normal-raw.png`, `raw/hook11-S10bsit-raw.png`, grid `mouths/mouthsY1n-grid.png`.
- `Y1-normal-hd.png` (1440x2560) pass: Method B (edit of `ref/Y1-pad23.png`, mapped back resize 1707x2560, crop x 133..1573; offset search scale 1.0, shift 0,0, err 3.4 on hair/pillow/shoulders). Only a feathered face ellipse pasted (centre 735,1280, radii 190x230, blur 18): changed pixels x 519-942, y 1062-1433; outside it pixel-identical to Y1-hd (diff 0.0). Face: relaxed lids, level brows, eyes up as before, no marks. Face sits at the same place as Y1-hd, so the mouth box 470,1060,520 is unchanged.
- mouths-Y1 on Y1-normal: they line up, but do NOT suit it: state 0 is a down-turned line (reads glum) and states 2/3 are the startled open shapes. New sheet made.
- `mouths-Y1n-0..3.png` (box on Y1-normal-hd 470, 1060, 520 = same as mouths-Y1): calm set, 0 closed lips with level corners, 1 slightly open, 2 open "a", 3 relaxed "aa". Mouth centre in face.png 340, 332; fit scale 0.935, shift -24,-10, err 18.4 to 19.5 (higher than the old sheet because the grid face drifted a little, but the paste is clean at full size: no ghost line, no ring). Closed state 0 verified truly closed. State 0 is also baked into `Y1-normal-hd.png` as its resting mouth (the ChatGPT face had a slightly down-turned line), so the plain frame and the flap match. Final Y1-normal-hd changed region x 519-942, y 1062-1434; mean diff outside it 0.001.
- `S10b-sit-hd.png` (1440x2160) pass: ChatGPT edit of S10b-hd + `ref/beta-Y2-top.png`; it redrew the door sharp, so only the boy + bed region was pasted onto S10b-hd (polygon (250,790)-(720,790)-(760,1000)-(1000,1300)-(1010,1720)-(900,1990)-(250,1990), blur 14; fit scale 1.0, shift 0,0, err 3.9 on the desk side). Changed pixels x 236-1018, y 778-1994; outside pixel-identical (door motion blur, window, desk kept). Beta sits on the near side of the bed near the foot, body toward the desk, head turned to camera, calm sleepy eyes, lips closed; grey tee, navy track pants, barefoot (5 toes on the near foot, far foot correct); RIGHT hand on the mattress edge in front of his thigh, back of the hand to camera, four fingers curled over the edge, thumb hidden behind (correct for that grip); left hand hidden behind his body on the bed. Blanket pushed toward the foot, pillow at the head. Scale: seated head top just below the paintings, figure about 45% of the frame height. No marks on the face (checked at full size).

### Plan, S10 shaken wake (2026-10-30; 3 images, independent, three tabs at once; a 4th only if mouths-Y1 do not fit B)
Owner note: "he can't look normal" after the ghost night; the calm faces (Y1-normal, S10b-sit) are replaced.
| # | Item | Full panel or small part | Depends on | Uploads (why mistake-free) | Packed into image |
|---|---|---|---|---|---|
| 1 | `Y1-shaken-hd`: Y1 face only: jolted awake, terrified, eyes wide, small pupils, brows up and pinched, lips parted, tense | face edit of master (Method B, paste face only) | none | `ref/Y1-pad23.png` (Y1-hd padded; no physical mistake, only the expression changes) | own image |
| 2 | `Y1-uneasy-hd`: Y1 face only: still shaken, worried pinched brows, eyes wide-ish glancing picture-left (door side), lips CLOSED | face edit of master (Method B), face must stay at offset 0,0 for the mouth box 470,1060,520 | none | `ref/Y1-pad23.png` (same) | own image (not packed with 1: a pack would redraw the frame smaller and lose registration) |
| 3 | `S10b-sit-uneasy-hd`: S10b-sit face only (head turn at most): uneasy, worried brows, eyes glancing back to the pillow/bed beside him, lips closed | face edit of master, paste head region only | none | `S10b-sit-hd.png` (1440x2160 = 2:3 already; hands, feet and pose correct, checked in the S10 normal pass) | own image |
| 4 | `mouths-Y1u-0..3` (only if mouths-Y1 0/2 do not suit the uneasy face) | small part, one 2x2 grid | 2 | face crop of Y1-uneasy-hd with the mouth painted out | own image |

### Results, S10 shaken wake (2026-10-30; 5 images: A 2, B 1, C 3; no mouth sheet needed)
Chats: A https://chatgpt.com/c/6ae3ab55-a4bc-83ee-a154-d2cc00959305 ; B https://chatgpt.com/c/6ae3ab88-cbe0-83ec-adb8-6bf04f6fed4d ; C v1/v2 https://chatgpt.com/c/6ae3ab5b-2f28-83ee-a010-e91b9650a776 ; C v3 (used) https://chatgpt.com/c/6ae3ac9e-efdc-83e8-a766-62966884857e . Raw `raw/hook11-Y1shaken-raw.png` (used), `-v2raw` (stronger but registered at scale 1.01 shift 0,-8 err 12.8, rejected), `raw/hook11-Y1uneasy-raw.png`, `raw/hook11-S10bsituneasy-raw.png` + `-v2raw` (eyes looked picture-RIGHT, toward the desk, twice), `-flipraw` (used).
- `Y1-shaken-hd.png` (1440x2560) pass: Method B as Y1-normal (resize 1707x2560, crop x 133..1573; offset search scale 1.0 shift 0,0, ring err 5.0); feathered face ellipse (735,1280, 190x230, blur 18). Changed x 518-954, y 1039-1478; outside 0.0. Face: eyes wide, white around the iris, small pupils, brows up and pinched, lips parted in a gasp. No tears/sweat/marks.
- `Y1-uneasy-hd.png` (1440x2560) pass: same method, shift 0,0, ring err 4.5. Worried pinched brows, eyes glancing picture-left (door side), lips closed. Face at offset 0,0, so the mouth box 470,1060,520 holds. mouths-Y1 (the startled set) FIT this face: state 0 (tense down-turned closed line) suits it and covers the generated mouth with no ghost; 1-3 read as a shaky worried answer. State 0 baked in as the resting mouth. Use `mouths-Y1-0..3` on Y1-uneasy-hd (no Y1u sheet made). Changed x 509-952, y 1035-1478; outside 0.009.
- `S10b-sit-uneasy-hd.png` (1440x2160) pass: ChatGPT drew the eyes toward the desk twice, so the master was MIRRORED (`ref/S10b-sit-flip.png`), asked for a glance to picture-RIGHT, output mirrored back and resized 1440x2160. Offset search on a ring round the head: scale 1.0 shift 0,0, err 2.65. Pasted a feathered ellipse (505,925, 140x140, blur 10) = head and hair only. Changed x 377-654, y 804-1077; outside 0.0. Worried pinched brows, eyes to picture-left toward the pillow, lips closed, head turned a touch left; hair whole, no ghost curls, collar continuous (checked brightened at full size).
