# QA: full-v4-less.mp4, hands, arms and held objects only

Render: `out/full-v4-less.mp4` (1080x1920, 30 fps, 4566 frames). Reviewer: independent hands QA, 2026-10-29.
Scratch (crops, 2x/2.5x/3x, gamma 1.6 to 2.2 on night shots):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaH/crops/`
(shortened below as `crops/`).

Method: per-frame luma difference normalised by brightness (catches cuts in the dark night shots that scene-detect
missed) gave 66 shots. First, middle and last frame of every shot at full resolution, plus every 15th frame of the
reel, every hand cropped and upscaled. Every frame of the S8 lever press (2940 to 3030) and release (3117 to 3160).

## Verdict: FAIL (1 major hand issue; 1 incidental anatomy issue outside hands)

The redrawn S8 door lever passes: in every frame the fist is closed round the lever (thumb over the top beside the
rose, fingers curled under), the lever goes down 2,2,3,3,4,4 on twos and springs back 4..8, no pop, the hand moves
with the lever. Every other hand in the reel passes.

## Shots

| # | Time (s) | Frames | Hands visible | Holds | Result |
|---|---|---|---|---|---|
| 0-6 | 0.00-12.13 | 0-363 | none (dark room, door, Nani's shadow on the flash, one eye in the gap) | - | PASS |
| 7-8 | 12.13-13.73 | 364-411 | Beta asleep/waking, arms under blanket | - | PASS |
| 9 | 13.73-14.93 | 412-447 | Beta's right hand reaching to the phone on the pillow, 5 digits | fingertips on the lit then dark phone | PASS |
| 10-12 | 14.93-19.93 | 448-597 | right hand holding phone up (thumb front, fingers behind), left fingers on the blanket | phone, back to camera | PASS |
| 13 | 19.93-23.30 | 598-698 | same phone-up hand, mouth flap | phone | PASS |
| 14 | 23.30-25.50 | 699-764 | POV right hand, fingertips on left edge, thumb behind right edge | phone (Recents / Calling) | PASS |
| 15 | 25.50-28.30 | 765-848 | right hand phone at ear, fingers over the phone back | phone at ear, back to camera | PASS |
| 16 | 28.30-36.17 | 849-1084 | right hand flat on the phone on his chest | phone | PASS |
| 17 | 36.17-40.17 | 1085-1204 | both hands raised hanging fairy lights, each pinches the wire | light string | PASS |
| 18-20 | 40.17-45.73 | 1205-1371 | flash and village dissolve, no hands | - | PASS |
| 21 | 45.73-56.43 | 1372-1692 | both fists gripping the blanket edge at the chin | blanket; phone lies on blanket | PASS |
| 22 | 56.43-62.83 | 1693-1884 | Mummy: right hand cups a diya from below, left fingers on the door edge, bangle | diya | PASS |
| 23-24 | 62.83-63.47 | 1885-1903 | crouching figure in the gap, a hand on the door edge (dim) | door edge | PASS |
| 25-28 | 63.47-74.20 | 1904-2225 | asleep/blanket; POV hand on incoming call (fingertips left, thumb right, cold light); hand on lit phone on chest + fist on blanket | phone, blanket | PASS |
| 29 | 74.20-84.13 | 2226-2523 | right hand phone at ear, left fist on blanket | phone, blanket | PASS |
| **30** | **84.13-84.50** | **2524-2534** | **right hand on the phone on his chest while the screen dims** | **phone** | **FAIL (F1)** |
| 31 | 84.50-89.53 | 2535-2685 | two fists on blanket, dark phone on blanket | blanket | PASS |
| 32-33 | 89.53-94.30 | 2686-2828 | both hands over the ears, fingers spread in the hair, 5 digits | - | PASS |
| 34-35 | 94.30-98.00 | 2829-2939 | sitting up, right hand flat on the mattress (5 digits), dark phone beside it | - | PASS |
| 36 | 98.00-100.97 | 2940-3028 | left hand flat on the door by his face (5 digits); right hand on the lever, pressed frames 3020-3028 | door lever, closed fist | PASS |
| 37 | 100.97-103.90 | 3029-3116 | peek 1 corridor, Nani far, both hands hanging, bangles | - | PASS |
| 38-39 | 103.90-104.57 | 3117-3136 | Preact1: lever springs back 3121-3129, pressed again 3130-3136 | lever, fist | PASS |
| 40 | 104.57-107.50 | 3137-3224 | Nani close in corridor: both hands hanging, bangles, 5 digits each | - | PASS |
| 41-43 | 107.50-109.87 | 3225-3295 | Preact2 backing away: left hand raised spread, right fist on lever | lever | PASS |
| 44 | 109.87-110.77 | 3296-3322 | Preact3 relief: left hand on door, right fist on lever | lever | PASS (see note N1, face) |
| 45-49 | 110.77-114.23 | 3323-3426 | corridor, R8 Nani face, door closing, back to door with both palms flat | - | PASS |
| 50-53 | 114.23-117.50 | 3427-3524 | Nani at the bag: left pinches the zip pull, right holds the bag edge, bangles both wrists | zip pull, bag | PASS |
| 54-57 | 117.50-124.43 | 3525-3732 | Beta pressed to the door (palms flat, thumbs inner side, correct for fingers-down); Nani close, both hands spreading the open bag | bag edges | PASS |
| 58-61 | 124.43-127.50 | 3733-3824 | slides down, collapsed on floor, right hand on floor | - | PASS |
| 62-63 | 127.50-136.67 | 3825-4099 | morning bed (arms under blanket), empty room | - | PASS |
| 64 | 136.67-145.20 | 4100-4355 | bag under the bed, no hands | - | PASS |
| 65 | 145.20-152.20 | 4356-4565 | Nani's right hand holds the FOLLOW KARO card: index and middle over the front, ring and little curled, thumb behind; bangles | card | PASS |

## Fails

### F1. 84.13-84.50 s, frames 2526-2534: the phone-dim mask darkens his fingers (major)

Crops: `crops/FAIL_phone_off_fingers_2526_vs_2534.png` (frame 2526 lit vs 2534 dimmed, 3x),
`crops/n_seg30z.png` (2526, 2530, 2532, 2533, 2534, 2535 in sequence).

What is wrong: when the screen of the phone under his right hand goes dark (the "cut call" dim before the drop), the
dimming mask is a 14 px blurred blob over the screen, so it also darkens the fingers lying on the screen. The index,
middle and ring fingers get a dirty dark band across them and their outlines melt into the black screen: for about
0.3 s the hand reads as sinking into the phone. A frame-stepping viewer sees it.

Fix: `hook-test/v11/render_s67v8.py`, the `SCREEN_C` mask (lines 176-182) and its use (lines 385-388). Keep only
the screen: build the mask from the cold, bright pixels without the 14 px blur that spreads onto the hand, and cut
out his skin: multiply by `(1 - hand)`, where `hand` is the warm skin pixels of N6c-panic in the box x 1060-1320,
y 1960-2220 (for example R minus B > 0 after the grade), dilated by 2 px. Or composite the fingers over the dimmed
screen as a separate layer. Art is fine (N6c-hd), only the code changes. Re-check frames 2524-2535 at 3x.

## Note outside the brief (anatomy, not hands)

N1. 109.87-110.77 s, frames 3296-3322, Preact3 (`media/art/hook11/Preact3-hd.png`, face region about x 850-1000,
y 640-780): the jaw and neck are semi-transparent, the T-shirt collar and shoulder line show through his chin and a
second jaw outline sits below the real one (a ghosted double chin). Crops: `crops/n_seg44neck.png`,
`crops/preact3_face.png` (the source art itself). Severity major for a face. Fix: redraw the face region of
Preact3-hd (or repaste the B8b-fear jaw with an opaque mask) so the chin is solid skin over the collar.

## Good, keep it

- The new lever grip (B8b-lever-1..8) is physically right in every frame and the press/release timing reads.
- Phone holds: the back faces camera at the ear and in the raised hand; the POV shots show a believable right-hand grip.
- Ghost Nani's hands: always two, aged, bangles on both wrists, the zip pull truly pinched, the card truly held.
