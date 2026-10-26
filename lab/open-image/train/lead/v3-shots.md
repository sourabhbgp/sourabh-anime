# Lead LoRA v3: right-hand close-ups for the keyhole mark (ChatGPT, 2026-10-23)

Why: v2 did not learn the keyhole (too small and too rare in the set). v3 = the 52 v2 images + these close-ups,
where the mark is LARGE (about a quarter of the width of the back of the hand) and the hand fills a big part of the frame.

Each image generated ALONE at full size, vertical 2:3 (grid panels are too small to train on). Rules text for the
first message of every chat: `v2-rules.txt` plus the v3 addendum below.

Uploads (all three in every chat, each checked mistake-free):
1. `v3-refs/head-only.png`: `master-face.png` cut at the chin, collar lines painted out, so the old collared shirt is NOT in it.
2. `v3-refs/fit-40.png`: v2 image 40 (left profile), locked tee fit; only his LEFT hand shows, so it has no mark at all.
   (Image 39 is NOT used: its mark is small, crisp and sticker-like, the mistake v3 fixes.)
3. `v3-refs/birthmark-ref.png`: corrected mark ref: back of the right hand, thumb on picture-LEFT, round top toward the fingers.

v3 addendum (add to the rules message):
- These are CLOSE-UPS of his right hand. The back of his RIGHT hand faces the viewer and fills a large part of the image.
- The keyhole birthmark is drawn exactly like attached image 3: in the middle of the back of the hand, between the
  knuckles and the wrist, about a quarter of the hand's width, round top toward the FINGERS, tapered stem toward the
  WRIST. It is skin: soft edges, warm brown about 25 percent darker than his skin, following the curve and shading
  of the hand. NOT a tattoo, NOT a sticker, NOT crisp, NOT glowing, NOT on the palm.
- Right hand anatomy: when the back of his right hand faces us with the fingers up, the THUMB is on the LEFT of the
  picture. Knuckles and fingernails visible (we see the back, never the palm).

| # | Tab | Shot |
|---|---|---|
| 60 | A | chest-up, holding his phone upright in his right hand at chest height, looking down at the screen, back of the hand to the viewer, fingers wrapped round the phone's edge; his bedroom, warm lamp, evening |
| 61 | A | chest-up, holding a steel glass of chai in his right hand near his chin, fingers round the glass, back of the hand to the viewer, blowing on it; Indian kitchen, morning sun |
| 62 | A | chest-up, right hand at his chin, thinking, fingers curled under the chin, back of the hand to the viewer; study desk with a laptop, daylight from a window |
| 63 | A | chest-up, straightening the mustard collar of his tee with his right hand, back of the hand to the viewer, small smile; plain warm beige background |
| 64 | B | close-up from over his right shoulder: his right hand resting flat on a wooden table, back of the hand up, fingers pointing away from the viewer (thumb on picture-LEFT), the mark large and clear; his navy sleeve with mustard cuff at the bottom of the frame; warm daylight |
| 65 | B | chest-up, gripping the strap of a backpack on his right shoulder with his right hand, back of the hand forward; Indian street, afternoon |
| 66 | B | chest-up, rubbing the side of his neck with his right hand, sheepish smile, back of the hand to the viewer; his bedroom, daytime |
| 67 | B | chest-up, standing in a home corridor facing the viewer, his right hand on the edge of a wooden doorframe beside his face, fingers up curled round the frame, back of the hand to the viewer, curious look; daylight |
| 68 | C | chest-up at night, dark room lit only by the phone screen, holding the phone in his right hand, back of the hand to the viewer lit by the screen glow; tired face |
| 69 | C | chest-up, side view facing the RIGHT of the picture, leaning on a balcony railing, right arm nearest the viewer, right hand flat on top of the rail, fingers pointing to the RIGHT of the picture, back of the hand up toward the camera (mark turned sideways with the hand, round top toward the fingers); city evening |
| 70 | C | waist-up seen slightly from above, typing on a laptop, right hand on the keyboard, back of the hand up, fingers pointing toward the viewer (mark upside down on screen: round top toward the fingers); desk, night lamp |
| 71 | C | chest-up, right fist raised beside his face in a quiet "let's go" pose, back of the hand and knuckles toward the viewer, determined smile; rooftop, sunrise |

Shots 69 and 70 (mark turned with the hand) go LAST in tab C, at most two tries each; the mark's orientation is
THE gate for them. v3 can ship with one of them if the other will not come.

## Round 2 (after the fresh review, 2026-10-23)

- Review: only 64 passed; ChatGPT drew the other marks as flat hard-edged stickers. Fix: the marks in 60-63, 65, 66, 69,
  71 were softened locally (edge blur ~1.3% of the mark size, multiplied into the inpainted skin so the hand's shading
  shows; originals in `v3-new/orig/`), and the blush hatching on 66's cheeks was smoothed out. 68 dropped (near-copy of
  60, wrong light, eye close to glowing).
- New mark reference for every later prompt: `v3-refs/mark-ref-64.png` (crop of 64, the one soft mark).
- Redo: 67 (fingers must WRAP behind the doorframe edge, gripping it), 70 (mark at least a quarter of the hand's width,
  mid-hand; camera from his right side so the keyboard and laptop make sense), and new 72:
  full body from the knees up, standing in a living room, right arm hanging relaxed at his side, back of the right hand
  toward the viewer, fingers pointing DOWN, so the mark is upside down on screen (round top toward the fingers, stem
  toward the wrist); calm look.

Gate per image (full size, zoom on the hand): thumb side right for a RIGHT hand seen from the back; five fingers;
nails and knuckles visible; mark on the back of the RIGHT hand only, large, round top toward the fingers, soft edges,
not glowing; if the face is in frame: gold eye picture-left, brown picture-right, reads 19, no text or stickers;
tee navy with mustard collar and cuffs, no collared shirt.
