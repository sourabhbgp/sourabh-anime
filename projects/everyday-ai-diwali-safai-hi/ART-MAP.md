# Art map: reel six (Diwali safai), S1

Account: ChatGPT bottom left shows "qyg7uh8ij / Plus" (the Plus account in docs/STATE.md), checked 2026-10-21.
Art agent loaded `reel-art` before the first image. Files: `media/art/s1/` (grids, crops, -hd upscales),
`video/assets/img/s1/` (the panels the scene build uses).

## Image plan (count: 5 images)

| # | Item | Full or small | Depends on | Uploads (and why mistake-free) | Packed into |
|---|---|---|---|---|---|
| A | Nani character sheet, 4 views | 4 full | none | none (text only; new face, no cast sheet) | 2x2 grid |
| B | Location sheet: B1 courtyard, B2 courtyard other angle, B3 balcony from above, B4 balcony from door | 4 full | none | `brand/characters/home-location-sheet.png` (style only, character-free) | 2x2 grid |
| C | S1 panels P1, P2, P4, P5 | 4 full | A, B | B3, B2 crops (character-free), A sheet (checked), `brand/characters/mummy-beta-sheet.png` (approved) | 2x2 grid |
| M | Shot 3 tilt, one tall 2:3 image | 1 full | A, B | B1 crop (character-free), A sheet (checked) | single image |
| D | Nani mouths (closed, slightly open, open, wide) + blink (closed, half) from P4 | 6 small | C (P4) | `face-1024.png` from `align_mouths.py crop` of P4, only after P4 passes | 3x2 grid |

A and B in parallel tabs; then C and M in parallel; then D.

## Chats (fresh chat per batch, Plus account)

- A Nani sheet: https://chatgpt.com/c/6ad8ee28-5f54-83e8-91ac-9db4191a721b
- B location sheet: https://chatgpt.com/c/6ad8ee4a-f4bc-83e8-91f9-7d2c281f45c5
- C S1 grid: https://chatgpt.com/c/6ad8ef17-c948-83ee-a81f-ae18e3fbe889
- C2 fix grid: https://chatgpt.com/c/6ad8f01d-52e4-83e8-afe1-7520f12e8c75
- C3 fix grid: https://chatgpt.com/c/6ad8f107-9bac-83ee-8850-18898e7e3572
- M tries 1 to 4: .../6ad8ef1c-5b78-83ee-9693-95645efe4a56, .../6ad8f022-2d2c-83e8-a62e-8a7153786fcd,
  .../6ad8f10c-3994-83e8-a4b5-59e7dc59e7b1, .../6ad8f209-59f8-83e8-8a91-0a2958ba3bee
- D mouths: https://chatgpt.com/c/6ad8f204-a68c-83ec-befb-0113f93e0ae2

Images generated: 10 (A, B, C, C2, C3, M x4, D). No cap message. Uploads were only character-free
backgrounds (B1, B2, B3), the checked Nani sheet, the approved Mummy sheet (round C only), a crop of P2's
arms (hands checked correct) and P4's face crop (P4 passed).

## Sheets

- `media/art/s1/gridA-nani.png` = `brand/characters/nani/nani-sheet.png`: A1 front, A2 seated with phone at
  right ear (picture-left), A3 thumb-in-diya hands, A4 two moods. Hands zoomed, five fingers, PASS.
- `media/art/s1/gridB-loc.png` = `brand/characters/nani/courtyard-balcony-location-sheet.png`:
  B1 courtyard master, B2 courtyard side, B3 balcony from above (bucket, parcel, newspaper unreadable,
  postmark a plain ring), B4 balcony from the door. No people, no text. PASS.

## S1 panels as used (`video/assets/img/s1/`, 9:16 crops of the -hd upscales)

| Shot | File | Source (grid slot) | Crop | Check |
|---|---|---|---|---|
| 1 | `p1.png` | C3 top-right (`c3-p1b-hd.png`) | x 220, 1221x2170 | Right hand from the bottom edge, back to camera, thumb picture-LEFT (zoomed), 5 fingers, fingertips at the phone's lower-left corner, screen clear; left hand on bucket rim, thumb picture-right. One gold bangle per wrist (as the sheet). Phone blank black, square, at about 57 % across after the crop and about 285 px wide on 1080 (smaller than the 330 spec: pin the overlay to the drawn quad). Hand reads near-resting more than clearly hovering. PASS with notes |
| 2 | `p2.png` | C top-right (`p2-hd.png`) | x 110 | Both hands at the water holding a diya (at the surface, not under to the wrists), thumbs correct, parcel unopened right of bucket, phone below-right, railing diyas on newspaper. PASS |
| 3 | `tilt-4x.png` | M try 2 (`m2-tilt.png`, 4x = 4096x6144) | window below | Right hand phone at ear (picture-left), left hand on knee, 5 fingers, plank + basin at bottom. FAILS two specs: eyes look to picture-RIGHT (all four tries did; storyboard wants picture-left) and the storyboard window (576x1024, travel 512) does not fit: eyes at y 555 of 1536, not 340 |
| 4 | `p4.png` | C3 bottom-left (`c3-p4a-hd.png`) | x 110 | Phone in both hands in lap, screen to her, rubber band, closed small smile, eyes down. Plank and basin BESIDE her at picture-right, no foreground strip. Figure head to sack about 56 % of height (about half). She sits cross-legged, not legs-to-one-side (3 tries ignored it). Face about 125 px on 1080 (small flap, accepted trade-off). PASS with notes |
| 5 | `p5.png` | C2 bottom-right (`c2-p5-hd.png`) | x 0 | Right hand from picture-left, thumb pressing near rim, thumbnail visible; left palm cups the diya, thumb toward camera; bare forearms, red bangles, no print; phone on sack at picture-left. PASS |

Rejected (kept locally, not used): C P1 (two left hands, phone off centre), C P4 (plank across the
foreground, cross-legged), C P5 (Mummy's flower sleeve on Nani's arm), C2 P1 a/b (thumb on the wrong
side), C2 P4 (figure 65 %), C3 P1a (hand resting), C3 P4b (figure too small), M tries 1, 3, 4 (figure
too big or eyes too low, all look right).

### Tilt window that fits M try 2 (in the 1024x1536 image; x4 on `tilt-4x.png`)

Window 521x926 (9:16), x 190 to 711. Start y 610 to 1536 (lap, sack, earth, plank, basin; her chin at
the top edge, face hidden). End y 230 to 1156 (eyes at about 35 % from the top, figure about 45 %).
Travel 380 px. This replaces the storyboard's 576x1024 / 512 travel; the checker should confirm.
Open call for the director: eyes look picture-right. Options: accept; mirror the image (then the phone
is at the picture-right ear); or a local pupil nudge.

## Nani mouths (shot 4), `video/assets/img/s1/mouths/p4-nani/`

`face.png` + `box.json` (box 430, 770, 360 in `c3-p4a-hd.png`, so x 320 in `p4.png`), `mouth0..3.png`
(closed, slightly open, open, wide; from grid D cells 1 to 4 via `align_mouths.py cut`, mouth centre
197, 278), `blink.png` and `half.png` (cells 5 and 6, same cut with the ellipse at the eyes, 207, 207).
`check.png` clean: no seams, mouths line up, fits err about 12.

Contact sheet: `media/art/s1/contact-s1.png` (tilt windows drawn: blue start, red end).

---

# SILENT version (STORYBOARD-S1-silent.md), 2026-10-21/22

Files: `media/art/s1/silent/` (grids, crops, -hd), `video/assets/img/s1/silent/` (what the build uses),
patches in `video/assets/img/s1/silent/patches/`. Contact sheet: `media/art/s1/contact-s1-silent.png`.

## Phone-grip error (Sourabh caught it) and the fix

The keypad phone at Nani's ear was BACKWARDS (keys and screen to camera) in sheet panel A2, so it came back
in every tilt (M1 to M4, `m2-tilt`, the old `tilt-4x.png`) and in grid L. All of those are retired; never
upload them. `brand/characters/nani/nani-sheet.png` is rebuilt: its top-right panel is now a crop of the
new tilt `m5-tilt` (plain phone back to camera, screen on her cheek). References uploaded from now on:
A1 front, A3 hands, A4 faces, the M5 face crop. Check added to every full-size review: a phone at an ear
shows its back; a phone being looked at shows its screen to the holder.

## Chats

- E (first balcony grid): https://chatgpt.com/c/6ad8ffe1-dc20-83e8-92be-30e793dbf25e
- L (Nani faces, WRONG phone, retired): https://chatgpt.com/c/6ad8ffe7-35f8-83ee-ad67-1e6b343189db
- M5 tilt (correct grip): https://chatgpt.com/c/6ad90439-dbe4-83e8-93c7-47f463112853
- E2 balcony redo: https://chatgpt.com/c/6ad905c7-bb24-83ee-9afc-c81cf6862db3
- L2 Nani faces (correct grip): https://chatgpt.com/c/6ad905f6-df0c-83e8-86d1-c72943215037
- E3, E4 balcony tries: .../6ad90d15-91c8-83ec-8308-49012d945100, .../6ad90ddd-a820-83e8-8c81-2e409fd99d72
- K Mummy patches: https://chatgpt.com/c/6ad90eea-2c10-83e8-a42f-7b9598e21966
- One garbled send (two tabs' drafts merged by ChatGPT's draft sync) was stopped and discarded.

Images this round: 9 (E, L, M5, E2, L2, E3, E4, K, plus the stopped one).

## Panels as used (`video/assets/img/s1/silent/`, 9:16 crops of -hd)

| Shot | File | Source | Check |
|---|---|---|---|
| 1, 3 | `f.png` | E2 top-right (`e2-fb-hd.png`, crop x 0) | Mummy head to peedha about 48 %. Right hand on right knee (thumb + 4), left hand in the bucket, bucket at her left knee (picture-right), phone at picture-left. FLAG: the phone lies low, at about 83 to 88 % of the height (under the y 1480 safe line), small (about 150 px wide on 1080), screen seen at a slant. FLAG: right wrist shows one bangle, left wrist two |
| 2 | `h1.png` | E top-right (`h1-hd.png`, crop x 109) | Right hand on the dupatta, back up, thumb picture-LEFT, 5 fingers, two thin bangles, phone face up, blank. PASS |
| 4 | `f3.png` | E2 bottom-left (`e2-f3-hd.png`, crop x 0) | Both hands in the water holding a diya. FLAG framing: figure about 60 % (over half; four tries never got under 60 % at this angle except the wide). Phone at the bottom-left edge, low. One bangle on the right wrist |
| 5 | `w1.png` | E2 bottom-right (`e2-w1-hd.png`, crop x 109) | From the door, figure about 32 %, phone and parcel at picture-left, phone at 75 to 79 %. One bangle per wrist visible at this size (a local second-bangle paint failed and was discarded) |
| 6, 7 | `tilt-4x.png` | M5 (`m5-tilt.png` x4 = 4096x6144) | Phone back to camera, screen on her cheek, clay on both hands, 5 fingers, damp cloth over the basin rim, looks picture-right. Figure about 40 % of the full image (shot 6 full height, 864x1536 in 1x coords). Shot 7 medium window: 647x1150 at x 120, y 386 (1x coords; x4 on the file), figure about 53 %. The old 521x926 window no longer fits this image |
| 8 | `p4.png` | `c3-p4a-hd.png` with clay painted locally on the hands only (`p4-clay-hd.png`, box x 580 to 810, y 1265 to 1465), crop x 110 | Face untouched, so the P4 mouths and `blink.png` still fit. Phone held to look: its back faces us. PASS |
| 9 | `p5.png` | `c2-p5-hd.png` | unchanged, phone lies on the sack. PASS |

## Patches (crossfade inside the box; `align` = scale/shift fitted on the unchanged surround)

- Nani (on `tilt-4x.png`, box 1240, 2520, 840 in 4x pixels, `patches/nani-box.json`): `hope`, `still`,
  `still-blink`, `hope-blink` from L2. Phone back correct in all. `patches/check.png` clean (no doubled
  edges after the second fit).
- Mummy (`patches/mummy-*`): F box 540, 690, 300 in `f.png`: `glance`, `glance-blink`, `hesitate`,
  `hesitate-blink`, `glance-b`; F3 box 590, 600, 340 in `f3.png`: `guilt`, `f3-blink`; H1 box 651, 1250,
  600 in `h1.png` (760 in `h1-hd.png`): `wipe`. See `patches/mummy-check.png`.

---

# Silent version: final picks and patch map (art round closed 2026-10-22, local checks only, no new images)

Files for the scene build: `video/assets/img/s1/silent/shotN-*.png` (hard links to the panel files, one per shot; shots 1 and 3
share `f.png`, shots 6 and 7 share `tilt-4x.png`). All panels were already the -hd crops, so no new upscale. Patches and boxes:
`video/assets/img/s1/silent/patches/` and `patches/mummy-boxes.json` (box = [x, y, size], top-left, in pixels of the panel file;
paste the RGBA patch at (x, y)). Contact sheet: `media/art/s1/contact-s1-silent.png`.

| Shot | File | Source grid slot | Patches (box in panel px) | Open issue |
|---|---|---|---|---|
| 1 | `shot1-f.png` | E2 top-right `e2-fb-hd.png`, crop x 0 (1221x2170) | `mummy-f-glance`, `-glance-blink`, `-glance-b` at (540, 690, 300) | see F issues |
| 2 | `shot2-h1.png` | E top-right `h1-hd.png`, crop x 109 | `mummy-h1-wipe` at (651, 1250, 600) | none |
| 3 | `shot3-f.png` | same as shot 1 | `mummy-f-hesitate`, `-hesitate-blink` at (540, 690, 300) | see F issues |
| 4 | `shot4-f3.png` | E2 bottom-left `e2-f3-hd.png`, crop x 0 | `mummy-f3-guilt`, `mummy-f3-blink` at (590, 600, 340) | figure about 60 percent; one bangle per wrist; phone low at bottom-left |
| 5 | `shot5-w1.png` | E2 bottom-right `e2-w1-hd.png`, crop x 109 | none | one bangle per wrist at this size; phone at 75 to 79 percent |
| 6, 7 | `shot6-tilt.png`, `shot7-tilt.png` | M5 `m5-tilt-4x.png` (4096x6144) | `hope`, `hope-blink`, `still`, `still-blink` at (1240, 2520, 840) in 4x pixels | none |
| 8 | `shot8-p4.png` | C3 `p4-clay-hd.png` (clay hands), crop x 110 | existing P4 mouths and `blink.png` (unchanged face) | none |
| 9 | `shot9-p5.png` | C2 `c2-p5-hd.png`, crop x 0 | none | none |

F issues (shots 1 and 3): the phone lies at about 83 to 88 percent of the height (under the y 1480 safe line) and small; each
wrist shows ONE gold bangle, not two; the right hand on the knee has no visible thumb.

Patch fixes this round: the F patches `glance-blink`, `glance-b`, `hesitate`, `hesitate-blink` showed the base mouth as a second
mouth beside the new one; realigned with `align_patch.py` (ellipse 158 195 108 116, fit err about 21, same as `glance`), ghost gone.
F3 `guilt` and `f3-blink` had a double jaw line and ghost lips at the right cheek; realigned (ellipse 186 182 125 125, err 17).
H1 `wipe` had ghost fingertips, dark halos and four bangles (the patch wrist sits higher than the base wrist); its alpha was rebuilt
from the patch-minus-base difference, faded out below y 440 to 490 of the box and above y 60 to 80, so the base wrist and bangles
show below. Nani patches were clean and unchanged.

Per-panel grip and hands check (full size): F one hand thumb-not-visible, left in water; H1 right hand back up, thumb picture-LEFT,
five fingers, two bangles, phone screen up and blank; F3 both hands in water; W1 hands small; tilt phone at her ear shows its
back (orange band), keys hidden, clay on both hands, damp cloth on basin rim, red bangles; P4 phone held to look, back to camera,
clay hands; P5 clay hands, phone with rubber band on the sack. Light is early afternoon in all; Nani figures 40 to 56 percent.

---

# Silent version: fix round (2026-10-22): F0 opener, parcel continuity, H1 bangle

Account checked: "qyg7uh8ij / Plus". Uploads (all mistake-free): `up-b4-door.jpg`, `up-b3-balcony.jpg` (character-free
location sheet), `up-mummy-beta-sheet.jpg`, `up-f-mummy-upper.jpg` (f.png head to chest only: the low phone and the
hidden thumb are outside the crop), and for try 3 `up-layout-f0.png` (a colour-block layout guide drawn locally, no text).
All in `media/art/s1/up/`.

| Try | Chat | Result |
|---|---|---|
| 1, 2x2 grid `media/art/s1/silent/gridF0.png` | https://chatgpt.com/c/6ad9161d-ccc4-83ec-b653-8d48bb8f162c | REJECTED: phone at 77 to 97 percent of the height in every variant |
| 2, 2x2 grid `gridF0b.png` (composition bands in words) | https://chatgpt.com/c/6ad916b9-7b38-83ee-8c6a-558079b0aa4f | REJECTED: phone still at 77 to 92 percent, smaller, figure about 70 percent |
| 3, single image `f0-single.png` with the layout guide | https://chatgpt.com/c/6ad91793-6b50-83ec-9eb3-8e4ad49d1400 | USED |

Images this round: 3. No cap message.

## Panels changed (`video/assets/img/s1/silent/`)

| Shot | File | Source | Check (full size) |
|---|---|---|---|
| 1 | `f0.png` = `shot1-f0.png` (1215x2160) | `f0-single-hd.png` (upscaled), crop x 141, full height | Low angle, phone LARGE in the foreground, flat, screen up, blank black, port toward camera (top edge toward her). Screen quad in f0.png px: TL 282,1278 TR 614,1277 BR 698,1613 BL 195,1613; in the 1080x1920 frame x 171 to 623, y 1129 to 1444. **FLAG: screen bottom is 44 px under the y 1400 line** (inside the storyboard's 1480 safe line); a tighter crop would cut her head. Anchor any drift or push at the top centre so the phone does not sink lower. Mummy head to peedha about 48 percent, face clear, eyes down on the diyas, mouth closed. Right hand on right knee over the dupatta (four fingers, thumb tucked), left hand in the water holding a diya, one thin gold bangle per wrist, two hands. Parcel string-tied, postmark, beside the bucket in front, right edge at about frame x 1019 (slightly past x 940, at y 1012 to 1225). No face patches exist for f0 yet (the `glance` patches fit f.png only). PASS with flag |
| 1 (old), 3 | `f.png` (`shot1-f.png`, `shot3-f.png`) | parcel added locally: cut from `w1.png` (polygon), 260 px wide, gain 0.88 to match the floor, soft contact shadow to picture-left | Placed at the bucket's front-left, beside its base. Diff vs the original: changes only inside x 725 to 1034, y 1668 to 1881; face patch box (540, 690, 300) untouched. PASS |
| 4 | `f3.png` (`shot4-f3.png`) | same cut, 285 px, gain 0.82 (shaded floor) | At the bucket's front-left base, clear of the toes. Diff: only x 794 to 1132, y 1833 to 2067; patch box (590, 600, 340) untouched. PASS |
| 2 | `h1.png` (`shot2-h1.png`) | lower of the two bangles removed locally (gold mask, filled from the forearm below along the arm's slant) | ONE bangle now, as in f, f3, w1, f0. Diff: only x 662 to 966, y 1898 to 2033, below the `wipe` patch box (ends y 1850), so `mummy-h1-wipe` is unchanged and its faded lower edge shows the single base bangle. Wipe hand checked composited: five fingers, thumb picture-LEFT. PASS |

Note for the director: the reel-art skill bans pasting a visible prop locally (pasted look, 2026-10-07); the parcel paste
in f and f3 was done on the director's instruction and should be judged in motion.

Contact sheet `media/art/s1/contact-s1-silent.png` rebuilt with f0 as shot 1 (blue guides on shot 1: y 900, y 1400,
x 940 of the 1080x1920 frame).

---

# Silent version: fix round 2 (2026-10-22): FC face-size panel, W1 parcel

Account checked: "qyg7uh8ij / Plus". Director's diagnosis: Mummy's face about 120 px in shots 2 and 3, and her eyes
looked picture-right while the phone is at picture-left. Images this round: 5 (FC tries 1 to 3, the W1 edit, the KC face
sheet), plus one send stopped at once (a typed newline sent the first line alone: type prompts as one paragraph). No cap message.

| Item | Chat | Uploads (why mistake-free) | Result |
|---|---|---|---|
| FC tries 1 to 3 | https://chatgpt.com/c/6ad91ed4-d9e8-83e8-95d0-5bcc47abc3cc | `up-layout-fc.png` (colour-block guide drawn locally), `up-b3-balcony.jpg` (character-free), `up-mummy-beta-sheet.jpg`, `up-f-mummy-upper.jpg` (head to chest only) | Try 1 `fc-try1.png`: face right, phone at the bottom (y 1480 to 1800), parcel as wide as the bucket. Try 2: camera too far, face small (not kept). Try 3 `fc-try3.png` (edit of try 1): USED |
| W1 parcel edit | https://chatgpt.com/c/6ad91f14-88cc-83ee-a960-d5eb164d943c | `up-w1-full.jpg` (the whole w1: an in-place edit; only the two parcel boxes of the result are kept, so nothing else from the edit can come back) | `w1-edit1.png` (940x1673, no shift after resize) |
| KC face sheet, 4x2 | https://chatgpt.com/c/6ad9209c-575c-83e8-974d-8b65afcb4da3 | `k-fc/face-1024.png` (FC face box, correct) | `gridKC.png`, cells in `KC/` |

## Panels changed (`video/assets/img/s1/silent/`)

| Shot | File | Source | Check (full size) |
|---|---|---|---|
| 2, 3 | `fc.png` (1215x2160, new; replaces `f.png` and `f3.png`) | `fc-try3-hd.png` (Real-ESRGAN, 1440x2160), crop x 68, full height | Low camera in front of her, head to sandals, railing, plants and city both sides. Face about 300 px of 1215 = **about 267 px on the 1080 frame**. Base: eyes down on the diyas (picture-right), mouth closed, a faint soft smile. Right hand on the right knee over the dupatta, back of the hand up, four fingers, thumb tucked under (not visible); left hand in the water holding a diya, five fingers. One thin gold bangle per wrist. Two arms. Phone flat on the tiles beside the stool's left leg and her right sandal, screen up, blank black: in the 1080x1920 frame phone x 56 to 227, y 1331 to 1475, **screen x 65 to 217, y 1338 to 1450** (small, about 150 px wide: the "Amma" overlay will not read, as before). Parcel at picture-right touching the front of the bucket base: frame x 925 to 1100, y 1421 to 1522: **about half the bucket's width (not a third), its right part off the frame edge and inside the x > 940 button zone**; the bucket's right side is cut too. Phone and parcel sit at opposite edges, so a push must be anchored left of centre (or use the 1440-wide `fc-try3-hd.png` for room). PASS with flags |
| 4 | `w1.png` = `shot5-w1.png` (same inode, updated); original kept as `w1-old.png` | `w1-old.png` + `w1-edit1.png` upscaled to 1222x2173, pasted only inside two boxes (x 283 to 631, y 1581 to 1851: old parcel spot filled with wet tiles; x 691 to 871, y 1573 to 1712: new parcel), 8 px feather | Diff vs `w1-old.png`: changes only at x 273 to 882, y 1568 to 1858 (the two parcel boxes). Parcel now in front of the bucket base at picture-right, about half the bucket's width. Phone, Mummy, bangles, hands untouched. The filled tiles are a touch softer than the rest (the edit was 940 wide). PASS |

## Patches (`patches/fc-*.png`, box [520, 300, 400] in `fc.png`, in `mummy-boxes.json`)

Face crop `media/art/s1/silent/k-fc/` (`align_mouths.py crop`), cells aligned with `scripts/align_patch.py`, ellipse
272 190 100 100 (face px), all at scale 1.01 to 1.015, shift 2,-4 to 2,-6, err 15.5 to 16.0. `patches/fc-check.png`: base
plus all eight composited, no ghost eyes, mouths or double lines.

- `fc-glance`, `fc-glance-blink`: irises in the picture-LEFT corners, looking down-left toward the phone, brows up a little, mouth neutral.
- `fc-glance-b`: stronger glance, eyes wide, irises hard left.
- `fc-hesitate`, `fc-hesitate-blink`: irises left, brows raised in the middle, lips slightly parted.
- `fc-guilt`, `fc-guilt-blink`: eyes lowered, small flick to the picture-left corners, brows pinched, lips pressed.
- `fc-busy-blink`: the base expression blinking.

At phone size (360 px wide) the glance and hesitation read as looking at the phone at lower-left. No tears.

## Continuity (all Mummy panels)

Phone at picture-left and parcel at picture-right in front of the bucket in f0, fc (and every patch, none touch the
floor), w1. Parcel size: fc and w1 about half the bucket's width; **f0's parcel is bigger** (about the bucket's width,
nearer the low camera); not changed. The `mummy-h1-wipe` hand patch belongs to `h1.png` and has no fc version: the wipe
beat needs a new hand patch on fc's right hand if it is kept. `shotN-*.png` links were not changed (shot mapping is the
scene build's call). Contact sheet `media/art/s1/contact-s1-silent.png` rebuilt in the 8-shot order (shot 2 shown as 2a
glance and 2b hesitate; blue guides on 2a: y 1050, y 1450, x 940).

---

# Silent v3 fix round (2026-10-22): STORYBOARD-S1-v3 ART NEEDS

Account checked: "qyg7uh8ij / Plus". Images generated this round: 8 (f0 redraw tries b, c, d = 3, of which f0d was kept but is now UNUSED
per the v3 storyboard; face sheet F (fc/Nani p4 faces, 4x2); Nani tilt sheet NT (4x2); f0 face sheet (3x2, never downloaded, spent
before the v3 stop); Grid M (3x2)). One earlier face-sheet send was garbled by ChatGPT's cross-tab draft sync (two prompts merged) and
discarded: with two tabs, send the first tab BEFORE typing in the second.

## Chats and uploads (all mistake-free)

| Item | Chat | Uploads and why mistake-free |
|---|---|---|
| f0b, f0c, f0d single images | .../6ad9baa1-b700-83ee-b132-8f383fab6dd2, .../6ad9bc48-7a20-83ec-8514-768bf196d83f (f0d); f0b/f0c are the first two | `up-layout-f0b/c/d.png` (colour-block guides drawn locally, smaller phone box each time), `up-b3-balcony.jpg` (character-free), `up-mummy-beta-sheet.jpg`, `up-f-mummy-upper.jpg` (head to chest only). f0 results: f0b phone too small (about 137 px wide in frame), f0c phone too low (y 1544), f0d kept (frame y 1290 to 1344). **Unused by v3** |
| Face sheet F (4x2): fc flat, guilt, guilt blink, irritated, irritated blink, Nani hurt, hurt blink, flat blink | https://chatgpt.com/c/6ad9bb4c-8d90-83ee-980d-a09378619c14 | `up-fc-face-nomouth.png` (fc face crop with the mouth area painted out locally: the faint smile was the mistake), `up-nani-face-nomouth-1024.png` (Nani p4 face, mouth painted out). Cells in `media/art/s1/silent/KD/` |
| Nani tilt sheet NT (4x2): half smile, neutral, sad, sad blink, 3 open mouths, neutral blink | https://chatgpt.com/c/6ad9bc8b-5784-83ee-a08b-145a92bfbc6f | `up-nani-tilt-nomouth.png` (tilt face box 840 with the mouth painted out; phone back, hand correct). Cells in `NT/` |
| f0 face sheet (unused) | https://chatgpt.com/c/6ad9bcfb-3030-83e8-9129-03c2878b86a0 | `up-f0-face.png` (f0d face, flat mouth, no smile) |
| Grid M (3x2): Mummy irk, huff; p5 hand thumb-up; Nani p4 mouths m1 m2 m3 | https://chatgpt.com/c/6ad9be09-c884-83e8-a139-19688d20a96c | `up-fc-face-nomouth.png`, `up-p4-sad-face.png` (p4 face with the flat sad base baked in: mouth closed, correct), `up-p5-hands.png` (p5 hand crop, thumb position is the only thing asked to change). Cells in `M/` |

## Files (`video/assets/img/s1/silent/`)

- **`fc-4x.png` 3456x6144** (Real-ESRGAN x4 of native `fc-try3.png`, cropped x 193 = the `fc.png` framing; `fc-4x-raw.png` is the same before the
  face bake). Flat face baked in (`fc4x-flat`, no smile). **Parcel moved** (local cut from fc-try3's own parcel, scale 0.5, light x0.88,
  soft contact shadow) to the tiles just right of the phone (between phone and her left sandal, behind the phone's edge): frame x 230 to 333,
  y 1401 to 1480 (fc-4x px x 740 to 1050, y 4485 to 4735); the old spot was rebuilt (bucket base curve, outline, shadow, tiles), no seam at
  full size. **Phone screen quad in fc-4x px: TL 345,4287 TR 730,4287 BR 668,4620 BL 185,4620; in the 1080x1920 frame: TL 108,1340 TR 228,1340
  BR 209,1444 BL 58,1444** (about 150 to 170 px wide at 1x, 450 to 510 px at 3x). End window (frame x 0 to 360, y 1071 to 1711 = fc-4x x 0 to 1152,
  y 3427 to 5475) checked at full size: red cover edge, screen corners, tiles, parcel clean.
- Face patches on fc-4x, box [1479, 853, 1138] (ellipse 774 541 284 284, fit err 16 to 21): `fc4x-irk` (eyes down, brows knit, lips tight),
  `fc4x-irk-glance` (eyes to the phone at picture-left), `fc4x-huff` (lids lower, lips thin, nostrils), `fc4x-flat` (already baked). Diff vs base:
  only inside the face region, no ghost mouth or eyes (`patches/fc4x-check.png`). No smile in any.
- Old patches audit: `fc` base (smile) and `fc-busy-blink` (upturned corner) showed a smile; every other `fc-*`, `mummy-f-*` and `mummy-f3-*` patch
  had a flat or open mouth, no smile. All are dropped by v3 anyway; the busy blink is in `media/art/s1/old/`.
- Nani tilt patches at the full 4x box [1240, 2520, 840] (cells upscaled with Real-ESRGAN first; ellipse 570 500 160 130): `nani4x-fading`,
  `nani4x-neutral`, `nani4x-still` (eyes lowered, brows drawn, lips pressed), `nani4x-still-blink`. `nani-smile` = the unpatched `tilt-4x.png` base
  (closed warm smile, eyes bright; phone back to camera). Phone and hand unchanged in all (`patches/nani4x-check.png`).
- p4: `p4-sad.png` = `p4.png` with `patches/p4-sad-base.png` baked at (320, 770): eyes down on the phone, lips closed, brows drawn, no smile, no tears.
  Mouths `p4-sad-m1`, `m2`, `m3` (slightly open, open, wide) at box [320, 770, 360], ellipse 195 292 70 40 (err 12); blink `p4-sad-blink`
  (whole-eye patch from sheet F, matches the sad brows). `patches/p4-sad-check.png` clean.
- All boxes in `patches/mummy-boxes.json`. Contact sheet `media/art/s1/contact-s1-v3.png`.

## Checks

Hands: fc-4x right hand on knee (four fingers, thumb tucked) and left hand holding a diya in the water (five fingers), one bangle per wrist,
two arms; tilt: hand at her ear 5 fingers, phone back to camera (orange band), keys hidden; p4 and p5 hands unchanged.

## Flags

1. **`p5-thumb-up` FAILED**: ChatGPT redrew the whole hand (different finger shape, thumb sticking out), so a 3-frame crossfade would morph the hand
   (`M/thumb.png`, not used). Not retried (no extra image). Options: drop the lifted-thumb frame and use a push plus the existing press; or one more
   image with a tighter instruction (thumb only, hand silhouette copied).
2. `fc-irk-huff` differs from `fc-irk` only by lower lids and thinner lips (nostrils barely read at 1x); it will read as a small change.
3. `nani4x-still` eyes look toward picture-left, slightly down; brows lift only a little in the middle.
4. f0d and `f0-4x.png` exist but are unused; the f0 face sheet was generated but not downloaded.

## Silent v3 fix round, part 2 (orchestrator checks)

- **Parcel in `fc-4x.png` resized** (scale 0.9 of fc-try3's own parcel, body about 500 px wide of 3456, about 0.85 of the phone's slanted length; 1.3x
  would have put it at 780 px, over the sandal and in the caption zone): picture-right of the phone, on the tiles in front of the peedha leg and
  below the sandal toes, floor light x0.88, contact shadow. fc-4x px x 816 to 1300, y 4650 to 4931; frame x 255 to 406, y 1453 to 1541 (**its bottom is
  about 60 px under the y 1480 line**; at the 3x end window it is fully in view, right of the phone screen, not covering it). Diff vs the
  previous fc-4x: only x 718 to 1374, y 4533 to 5000. Phone screen quad unchanged. `fc.png` (1215x2160) re-exported from `fc-4x.png` (flat face baked).
- **`p5-thumb-up.png` (1224x2176) made** (one image, https://chatgpt.com/c/6ad9bf5f-4748-83ec-8cc0-309f4241b2ca; upload `up-p5-full.jpg` = the whole
  p5, hands correct there; ESRGAN x4 then resized to the p5 size; source `media/art/s1/silent/p5-thumbup-4x.png`). Same composition, three red
  bangles, clay hands, phone and basin; the picture-left thumb hovers just above the diya rim, five fingers, thumb side right. The diya sits a little
  left and larger than in `p5.png`: use a **hard cut**, not a crossfade. The earlier Grid M thumb cell (`M/thumb.png`) stays unused.
- Contact sheet `media/art/s1/contact-s1-v3.png` rebuilt (adds p5-thumb-up).

## Silent v3 fix round, part 3 (QA draft 1: smile that never fades, p5 jump)

- **Nani fading / still / still-blink redrawn** (1 image, 3x2 grid `media/art/s1/silent/gridNT2.png`, https://chatgpt.com/c/6ad9c35c-eaa8-83ec-98e1-dee653690c3e). Upload
  `up-nani-tilt-lowerblank.png`: the tilt face with the whole lower face (nose tip, cheeks, mouth, chin) painted flat skin, so no smile, no lifted
  cheeks and no mouth shape can be copied; eyes, brows, phone (back to camera) and hand stay. Prompt asked for dropped cheeks, relaxed lower lids.
  New patches replace the old ones of the same name (box [1240, 2520, 840], ellipse 575 520 185 170, fit err 24 to 25, scale 1.03, shift 8,48):
  `nani4x-fading` (mouth corners level, no smile in the eyes), `nani4x-still` (lips pressed, corners DOWN, inner brows lifted and drawn, eyes
  ahead, no tears; the stronger of the two drawn versions), `nani4x-still-blink` (both eyes closed). Diff vs base: only x 1631 to 1999, y 2872 to 3209
  (the face; hand and phone untouched). `patches/nani4x-check2.png`. `nani4x-neutral` (old) is superseded; do not use. Cells in `NT2/`.
- **p5-thumb-up vs p5 alignment:** one global scale plus shift, searched over the phone, basin, board and sack regions (and separately over the
  diya region, q 0.125 then 0.25): best fit is **scale 1.00, shift 0, 0 for both**, so `p5-thumb-up.png` is already in register (it was resized to the
  p5 frame); no transform applied. Residual: the diya's right and bottom edges match within about 5 px; its left rim shows up to about 70 px more
  and its top rim about 15 px lower, because in `p5.png` the pressed thumb covers the left of the bowl. That is the pose change itself (no part warp
  can fix it), so the hard cut hides it only if the thumb's arrival is carried by the SFX and a short flash or the press frame; the redrawn hand also
  has a more extended index finger.

---

# v5 "Agli Diwali" (STORYBOARD-v5.md section 4), art agent 2026-10-22

Account checked: "qyg7uh8ij / Plus". Files: `media/art/v5/` (`raw/` grids as downloaded, `crops/` cells and -hd,
`up/` uploads and layout guides, `prep/` local work), panels for the build in `video/assets/img/v5/`.

## Image plan (count 12, retry budget 4 = 16 worst case)

| # | Item | Full or small | Depends on | Uploads (and why mistake-free) | Packed into |
|---|---|---|---|---|---|
| F | F1, F3, F4, F5 (the flat 2019) | 4 full | none | `home-location-sheet.png` (character-free), `up-mummy-fc-upper.png` (fc-4x head to waist: no bucket, phone, parcel or smile) | 2x2 |
| I | E, E', D1, D2 inserts | 4 full | none | `up-nani-a1a4.png` (sheet A1 + A4 only: no plank, basin, clay, phone), `guide-I.png` (colour blocks, no text) | 2x2 |
| CF-A | CF-5, CF-1, CF-2, K1a | 4 full | b1-clean | `b1-clean.png` (no props of any year), `up-nani-a1a4.png` | 2x2 |
| CF-B | CF-3, CF-3 spare, CF-4, CF-7 | 4 full | b1-clean | `b1-clean.png`, `up-nani-a1a4.png`, `up-m5-nani-only.png` (head, shoulders, phone hand; clay painted off; CF-4 only) | 2x2 |
| CF-6 | CF-6 | 1 full 2:3 | b1-clean | `b1-clean.png`, `up-nani-a1a4.png` | single |
| S | C1, S24, P1, S26 | 4 full | b1-clean | `b1-clean.png`, `up-nani-a1a4.png`, `guide-S.png` | 2x2 |
| FS1 | N1 hope/smile-dim faces and mouths, X1 hand boxes | 8 small | none | M5 face box, mouth painted out; M5 hand box (no bundle) | 4x2 |
| X2 | K1b | in-place edit | CF-A | K1a panel once passed | single |
| FS2 | F3 Mummy faces and mouths | 7 small | F | F3 face crop | 4x2 |
| FS3 | K1a, K1b faces and mouths | 8 small | CF-A, X2 | K1a, K1b face crops | 4x2 |
| FS4 | S24 faces and mouths | 8 small | S | S24 face crop | 4x2 |
| FS5 | S26 faces and mouths | 8 small | S | S26 face crop | 4x2 |

Order: F and I first (no dependency), b1-clean made locally while they render, then CF-A, CF-B, CF-6, S, then the sheets.

## Local prep (no image)

- `media/art/v5/prep/b1-clean.png` (1440x2559): B1 with the folded sack, the basin + cloth and the diya plank painted out by
  quilting B1's own earth (`tools/make_b1_clean.py`). Diff vs B1: changes only in rows y 1723 to 2395 (the objects' band),
  feathered 45 px top and bottom; no straight seam at full size. Door x 600 to 947, y 819 to 1453 (as the storyboard).
- `up/up-nani-a1a4.png`: sheet A1 (front) + A4 (two faces) only. `up/up-mummy-fc-upper.png`: fc-4x head to waist (no bucket,
  phone, parcel, no smile). `up/up-m5-nani-only.png`: M5 head, shoulder and phone hand, clay painted off the hand (a faint
  smudge remains on the index finger). `up/up-b1-charpai-foot.png`: B1 crop x 0-760, y 850-1720 (no props).
- `up/guide-I.png`, `up/guide-S.png`: colour-block guides (keypad / smartphone blocks, hand blob on the holding side).
- **Templates** (`tools/make_templates.py`): `up/tpl-CFA.png`, `up/tpl-CFB.png` (2x2, each cell = b1-clean fitted by height
  at scale 0.2978, x pad 38 px grey, graded night / dusk / moon / pale), `up/tpl-CF6.png` (b1-clean x 0.6 + 80, moon grade),
  `up/tpl-relight.png` (warm-gold night x2, cold grey day x2, dapple softened). Uploading a template grid and asking ChatGPT to
  "edit it into the finished image, same positions" is what made the clock panels come back near B1's camera; free-prompted
  grids came back square and reframed (CF-A try 1).

## Chats (fresh chat per batch) and results

| # | Image | Chat | Result |
|---|---|---|---|
| 1 | F (F1, F3, F4, F5) `raw/gridF.png` 1087x1447 | https://chatgpt.com/c/6ad9fc16-e4a4-83ec-ad01-1bf2a8da8b41 | F1 KEPT. F3 FAIL (Mummy ~78 % of height). F4, F5 came out square (539x581): replaced |
| 2 | I (E, E', D1, D2) `raw/gridI.png` | https://chatgpt.com/c/6ad9fc60-4df4-83e8-90e4-aec7b40176e9 | all four KEPT |
| 3 | CF-A try 1 `raw/gridCFA.png` (square cells) | https://chatgpt.com/c/6ad9fcdd-47a4-83ee-8ceb-8863ab990991 | REJECTED: reframed square cells, CF-5 pose wrong, K1a keypad FACING camera (backwards phone) |
| 4 | F redo (F3, F3 alt, F4, F5) `raw/gridF2.png` | https://chatgpt.com/c/6ad9fd8f-9e04-83e8-bf69-8446f29bb92b | F3 (cell 1), F4, F5 KEPT; cell 2 spare |
| 5 | CF-A try 2 on `tpl-CFA` `raw/gridCFA2.png` | https://chatgpt.com/c/6ad9fe20-daec-83e8-9956-083b92504bf5 | CF-5, CF-1, CF-2, K1a KEPT (CF-5/CF-1 lighting superseded by #9, see below) |
| 6 | CF-B on `tpl-CFB` `raw/gridCFB.png` | https://chatgpt.com/c/6ad9ff25-5d40-83ec-b628-5213a58bc270 | CF-3, CF-3 spare, CF-4 KEPT; CF-7 breaks the new light rule (warm sun dapple) |
| 7 | S (C1, S24, P1, S26) `raw/gridS.png` | https://chatgpt.com/c/6ad9ff5b-c4bc-83ec-8726-bc1aef572101 | all KEPT; P1 MIRRORED locally (drawn over her right shoulder with the phone in her LEFT hand; the mirror gives over-the-left-shoulder, phone in RIGHT hand, left index tapping) |
| 8 | CF-6 single on `tpl-CF6` `raw/cf6.png` | https://chatgpt.com/c/6ad9ff8c-fd88-83e8-b0d9-1e05ea65ec6c | KEPT |
| 9 | Relight grid (CF-5, CF-1 warm-gold diya night; CF-7 x2 cold grey) on `tpl-relight` | https://chatgpt.com/c/6ada021f-5098-83ec-86ba-2817ca5e727b | (see below) |
| 10 | FS4 S24 faces (4x2) | https://chatgpt.com/c/6ada029c-6d9c-83ee-9b38-5ae307e0bd21 | (see below) |
| 9 | Relight grid `raw/gridRL.png` (Sourabh's "Light dies with the diyas") | https://chatgpt.com/c/6ada021f-5098-83ec-86ba-2817ca5e727b | CF-5 (`cf5c`), CF-1 (`cf1c`) warm-gold diya-only night KEPT (replace cf5b/cf1b); CF-7 cold grey day `cf7b` KEPT (cf7c spare, registers worse) |
| 10 | FS4 S24 faces `raw/gridFS4.png` | https://chatgpt.com/c/6ada029c-6d9c-83ee-9b38-5ae307e0bd21 | all 8 KEPT |
| 11 | FS5 S26 faces `raw/gridFS5.png` | https://chatgpt.com/c/6ada02c8-09ec-83ee-bf5a-62d7d1339f90 | all 8 KEPT |
| 12 | FS2 F3 Mummy faces `raw/gridFS2.png` | https://chatgpt.com/c/6ada03b2-3558-83ee-afb6-aa1788946286 | all 8 KEPT |
| 13 | X2 K1b in-place edit `raw/x2-k1b.png` | https://chatgpt.com/c/6ada0446-b374-83ec-8cfa-8f3caff081d1 | KEPT (box pasted) |
| 14 | FS1 N1 faces + X1 hands `raw/gridFS1.png` | https://chatgpt.com/c/6ada0551-772c-83e8-801c-1b6ae000abda | 6 face cells KEPT; 2 hand cells REJECTED (bundle ran past the 800 px box) |
| 15 | FS3 K1a/K1b faces `raw/gridFS3.png` | https://chatgpt.com/c/6ada05cb-6030-83ee-862d-50c2617fff4e | all 8 KEPT |
| 16 | X1 retry (2 cells, larger 1300 px box) `raw/gridX1b.png` | https://chatgpt.com/c/6ada0662-2674-83e8-80bb-78ad2d030e67 | both KEPT |

**Images generated: 16** (plan 12 + 4 retries: CF-A try 1, F redo, relight for the new light rule, X1 retry). No cap message.
Uploads, all checked mistake-free before sending: location sheets, `up-nani-a1a4`, `up-mummy-fc-upper`, `up-m5-nani-only`
(clay off), `up-b1-charpai-foot`, templates (b1-clean only), guides, `up-f1-room` (F1 passed), mouth-blanked face crops
(`up-*-face-nomouth`, from passed panels), the K1a panel for X2 (passed; only arm/phone/face changed), `up-x1-hand` /
`up-x1b-hand` (M5 crop, hand correct, no bundle).

## v5 panels for the build (`video/assets/img/v5/`, 9:16, from -hd Real-ESRGAN upscales)

Clock panels are `clock-*.png` 1080x1920, already **registered**: each is rendered from its -hd crop through a global
scale+shift fitted to `b1-clean.png` (`tools/register.py`, `tools/reg_frames.py`), common window B1 x 110..1342, y 140..2330.
Door/step edge residual after the fit, frame px (L, R, top, step): see table. **None meets 6 px**: ChatGPT redraws the door
5 to 10 percent wider/narrower than B1, so a global fit leaves the two door edges about +-8 to 14 px apart in opposite
directions (a size difference, not a shift). Across panels the door centre and step line hold within about 10 px, which is
what a hard cut shows. Not redrawn (four retries would not fix ChatGPT's door width); flagged for the director.

| Shot | File | Source | Check (full size) | Reg L/R/top/step |
|---|---|---|---|---|
| N1 | M5 `tilt-4x.png` + `patches/x1-yank`, `x1-rest` at box [1950, 3500, 1300] (4x px), + `patches/hope-m1, hope-m2, hope-blink, smile-dim, smile-dim-m1, smile-dim-m2` at box [1240, 2520, 840] | X1 retry, FS1 | Left hand (picture-right) five fingers, 3 red bangles, clay; bundle indigo, knot on top, tiffin lid, on the sack. Patches fade over 160 px at left/top; in context no seam. Knot at 4x x about 2810 (tilt 1x x 702): director to confirm against the N1 window (knot at frame x 880 or less). Face patches err 20 to 21, phone back to camera in all. | n/a |
| F1 | `f1.png` | F TL | Mummy at the far side about 25 %, phone at right ear, back to camera; two kids (yellow frock, red tee) not like Beta. PASS | |
| F3 | `f3.png` | F2 TL | Mummy head to feet about 55 % (head to knee about 40 %), mattress held with both hands under it, phone at right ear (back), face ~0.2 width, flat mouth. Girl in green tee on sofa arm. PASS | |
| F4 | `f4.png` | F2 BL | Mummy crouched picture-right, lit diya, rangoli; one guest in a saree at left (face cut by top edge), a second guest's legs. PASS (one guest more visible than asked) | |
| F5 | `f5.png` | F2 BR (left aligned) | Bun + green dupatta at picture-left edge (about a quarter), 5 relatives selfie, phone back to camera. PASS | |
| E | `e.png` | I TL | Left hand from picture-right, 3 red bangles, clay dust, five fingers, pushing the indigo bundle under the leaning charpai. PASS | |
| E' | `e2.png` | I TR | Same camera, no hand, bundle grey with dust. **Breaks the new light rule (warm sun dapple): grade cold grey in the scene** | |
| CF-5 | `clock-cf5c.png` | RL TL | Warm-gold diya-only night. Diyas: 5 step, 2 right of door, 4 chaura top, 4 chaura base, 3 left of door = 18 + hers. Her diya and match tip were drawn LIT; both flames painted out locally on the -hd (`crops/cf5c-hd-unlit.png`, diff only x 535..600, y 1424..1484 hd px; a faint speckle stays at the match tip, about 10 frame px) and `clock-cf5c.png` re-rendered: both dark at the cut. Right hand (picture-left) holds the match, left palm under the diya. | -9/+14/-7/-4 |
| CF-1 | `clock-cf1c.png` | RL TR | Same, diya lit at sack's front-right corner, hands in lap. PASS | -10/+13/-8/-3 |
| K1a | `k1a.png` + patches `k-down, k-up, k-proud, k-blink, k-m1, k-m2` at box [188, 700, 380] | CF-A2 BR, FS3 | Phone wedged right ear/shoulder, BACK to camera, orange band; left hand stirring with ladle, right hand on pot rim with cloth; no diyas. Patch err 15 to 16. PASS | |
| K1b | `k1b.png` (k1a + X2 box, diff only x 55..961, y 538..1705) + `k1b-hurt, k1b-look` at box [160, 760, 380] | X2, FS3 | Right hand holds phone in front of face, back of phone (camera lens) to us, back of hand to camera, thumb picture-left, 5 fingers; left hand still on ladle; cloth now lies on the pot rim; wince, no tears. PASS | |
| CF-2 | `clock-cf2b.png` | CF-A2 BL | 10 diyas (3 step right, 2 strip, 4 chaura top, 1 at sack corner). Steel bowl left hand, spoon right. Dusk. PASS | +10/-14/-4/+10 |
| C1 | `c1.png` | S TL | Pallu off head, right hand combing, left hand in lap; smartphone in film + green-circle slip on the sack; 4 diyas; stick. PASS | |
| P1 | `p1.png` | S BL **mirrored** | After the mirror: over her LEFT shoulder, phone in RIGHT hand, LEFT index on the screen, film corner curled, slip with green circle on her knee. Screen dark. Bangles count differs between hands (3 vs 2). PASS with note | |
| S24 | `s24.png` + patches `s24-shy, -ask, -soft, -bright, -linger, -blink, -m1, -m2` at box [210, 680, 380] | S TR, FS4 | Smartphone at right ear, back to camera, thumb picture-left; comb in lap under left hand; 4 diyas; stick. Patch err 14 to 15. PASS | |
| CF-3 | `clock-cf3.png` (spare `clock-cf3s.png`) | CF-B TL (TR) | EXACTLY 4 diyas (2 step right, 2 chaura top), smartphone propped on chaura's left side, she in profile facing it, pallu off head, hands in lap, stick. Moonlit ambient: **the new rule wants only a small pool around her and the phone: grade/vignette in the scene** | -11/+11/-6/+9 |
| D1 / D2 | `d1.png`, `d2.png` | I BL / BR | Over right shoulder, brown shawl; keypad phone with orange band in RIGHT hand, screen up to her, dark; thumb on a key / on the end key, lowered; unlit diya in LEFT hand. PASS | |
| CF-4 | `clock-cf4.png` | CF-B BL | No diyas; shawl over saree, pallu over head; keypad phone at right ear, back to camera, orange band, five fingers; unlit diya in left hand; stick. PASS | -10/+11/-7/+5 |
| S26 | `s26.png` + patches `s26-lift, -part, -decide, -smile, -down, -blink, -m1, -m2` at box [242, 700, 380] | S BR, FS5 | Phone at right ear, back to camera; unlit diya in left hand; no diyas; stick; faint smile, eyes shining, no tears. Patch err 14 to 17. PASS | |
| CF-6 | `cf6-4x.png` (4096x6144) | single | One diya on the step's right corner (unlit), she on the step centre in shawl, LEFT hand match at the wick (matchstick drawn white, unlit), RIGHT hand matchbox in lap, stick, bundle. Registered to b1-clean at the start window: s 0.608 (template 0.600), door residual -9/-8/-2/-4 frame px. Moonlit: **rule wants only face, hands and step lit: do it with the grade + diya glow overlay**. Bundle sits OUTSIDE the charpai (left of its foot), not in the gap | |
| CF-7 | `cf7-4x.png` (2016x3036) and `clock-cf7b.png` | RL BL | Flat cold grey day, no people, no diyas, sack folded at her spot, shawl over the charpai's top rail, stick, grey bundle at the charpai foot. PASS (bundle beside, not deep in the gap) | -7/+13/+11/-2 |

Mummy F3 patches `m-sweep, m-down, m-sincere, m-blink, m-m1, m-m2, m-m3, m-flat` at box [640, 740, 320] in `f3.png` (err about 25, a
little higher: her face sits small; check in motion). All boxes in `video/assets/img/v5/patches/box-*.json`.

**Light rule ("Light dies with the diyas") audit of the made panels:** 2019 night (CF-5, CF-1) redrawn warm-gold diya-only; CF-7
redrawn flat cold grey. Still breaking and left to the scene grade (whole-frame grade + vignette, allowed): CF-3/CF-3 spare (too evenly
moonlit), CF-4 and CF-6 (moonlit, should fall to near black around her), E' (warm sun dapple, should be cold grey). CF-2, K1a/K1b,
C1, S24 are dusk (rule accepts). Faces stay readable in all.

Diya counts: CF-5 18 + hers (asked 19 + hers), CF-1 19, CF-2 10, CF-3 4, CF-4 0, CF-6 1 (unlit), CF-7 0.
Contact sheet: `media/art/v5/contact.png`.

## v5 fixes after review (no new image)

- **Mouth and blink patches recut** with mouth-only / eye-only ellipses (so they stack on any expression patch): `*-m1/-m2/-m3`
  (s24 242,290,70x40; s26 227,280; k1a 244,300,65x38; f3 164,232,42x26; n1 600,598,135x70 in face px), blinks `s24-blink`,
  `s26-blink`, `k-blink`, `m-blink`, `hope-blink` eye-only. Stack: base panel + expression patch + mouth patch. `prep/mouth-check.png`
  clean. `m-blink` is subtle (Mummy's base eyes are already lowered); use it over base, `m-down`, `m-flat` only.
- **Clock-frame mapping (differs from the storyboard):** registered frames use the window B1 x 110..1342, y 140..2330 at
  frame = (B1 - (110, 140)) x 0.8766 (not B1 x 0.75), because ChatGPT drew the courtyard 7 to 15 percent larger than the
  template and B1's outer edges are not in the panels. Converted: door x 429..727, door top y 596, step top y 1150; the S7
  anchor B1 (400, 1651) is frame (254, 1325). `clock-cf7b-2x.png` (2160x3840) is the registered CF-7 for the S7 push.
  CF-6 (`cf6-4x.png`) equivalent inset window in its 1x px: x 156..905, y 78..1410.
- **Safe line:** in the registered frames her sack runs to about y 1700 (CF-1) and 1870 (CF-2); the just-lit diya in CF-1
  (y about 1640), CF-2's sack-corner diya (y about 1860) and CF-4's lap diya (about 1480) sit at or under y 1480. Director: crop-in
  or accept.
- **Bundle continuity break (wide vs insert):** in every clock panel (CF-5, CF-1, CF-2, CF-3, CF-4, CF-6, CF-7) the bundle sits
  on the earth beside the charpai's foot, outside the shadowed gap; E and E' show it deep inside the gap. CF-7 cuts straight to
  E'. Options: accept, darken the gap so it reads as one place, or one more image (budget used: 16).
- P1 is a whole-panel mirror: nose stud, earring side and bangle counts flip (3 on one wrist, 2 on the other).
- Diya counts above are from the full-size registered frames: CF-5 step row 5, strip 2, chaura top 4, base 4 (3 left of door, partly
  behind her) ; CF-2 3 + 2 + 4 + 1 = 10; CF-3 2 + 2 = 4.

---

# v2 (STORYBOARD-v5 "v2 PASS", sections F, J, K, L), 2026-10-22

Account "qyg7uh8ij / Plus". Files `media/art/v5/v2/`; build files in `video/assets/img/v5/` and `patches/`.
**Images: 8** (plan 4, max 6; the extra 2 came from Sourabh's late additions: K's S26 edit and L's freeze cell needed a
retry image anyway because the HK hand boxes failed). No cap message.

| # | Image | Chat | Result |
|---|---|---|---|
| 1 | G1 (N2, N2 spare, L1 step, L1 spare) `gridG1.png` | https://chatgpt.com/c/6ada1905-035c-83ec-9946-f6adf1036248 | N2 + spare KEPT; the step-L1 cells superseded by Sourabh's lying ending (not used) |
| 2 | FA faces `gridFA.png` | https://chatgpt.com/c/6ada1940-10d4-83ec-8a47-5e27c9e7ed19 | all 8 KEPT |
| 3 | Lying ending: L1 x2, diya close, aerial `gridG1b.png` | https://chatgpt.com/c/6ada1a1d-b58c-83ee-ae1c-5d50306d0cbc | all KEPT |
| 4 | J: empty flat charpai night x2 (on `tpl-J`), bag under flat charpai x2 `gridJ.png` | https://chatgpt.com/c/6ada1ab2-155c-83ee-9def-d99a01e495c4 | KEPT (cell 1 and 3) |
| 5 | HK `gridHK.png` | https://chatgpt.com/c/6ada1b7b-cf30-83ec-9220-620366274fde | 6 face cells KEPT; 2 hand cells FAIL as patches (redrawn zoomed, err 40, seams) |
| 6 | FB `gridFB.png` | https://chatgpt.com/c/6ada1bae-4604-83ee-9a02-f193ce89971d | all 8 KEPT (cf2-hurt and cf4-listen fit with scale 1.12 to 1.14) |
| 7 | K: S26 hang-up edit `s26-down-raw.png` | https://chatgpt.com/c/6ada1ca9-3600-83e8-b53c-2d7eec8620a8 | KEPT; one white cheek dot painted out (could read as a tear) |
| 8 | HK retry: hands still/knot/tied + `n2-freeze` `gridHK2.png` | https://chatgpt.com/c/6ada1ce8-e8e4-83ee-9aba-f49954f52c94 | `n2-freeze` KEPT; hands again redrawn ~1.3x zoomed: kept as standalone square CLOSE inserts, not patches |

Uploads (all mistake-free): b1-clean, `up-nani-a1a4`, `up-s26-costume` (s26 shoulders-up, mouth blanked), lower-face-blanked crops
of s26, s24, cf1, cf2, c1, cf4, n2 (drawn smiles removed), `up-hk-hands` (N2 hands, correct), `up-l1-face` (L1, passed),
`tpl-J` (b1-clean moon grade), `up-s26-lowerblank-full` (whole s26, smile blanked).

## Panels (`video/assets/img/v5/`)

| Panel | File | Check (full size) |
|---|---|---|
| N2 | `n2.png` (spare `n2-spare.png`) | Phone wedged right ear/shoulder, BACK to camera, orange band; both hands laying the maroon gold-border saree into the indigo cloth; yellow + green blouses; steel tiffin; plank of diyas at right; warm smile; morning dapple. 5 fingers each. Figure head to knees about 50 %. PASS. Not registered to b1-clean (different camera, as storyboard) |
| N3/N4 hands | `hk-still-sq.png`, `hk-knot-sq.png`, `hk-tied-sq.png` (1440 square) | Two hands, bangles, 5 fingers, saree/cloth continuity. **Not boxes in N2**: ChatGPT zooms them ~1.3x twice; use as close inserts (dissolve), or the builder crops 9:16 from the square |
| S26-down | `s26-down.png` (same size as s26) | Phone lowered in RIGHT hand, screen up, diya in LEFT hand, face fallen, no smile, no tears; background registers with s26 (door, shawl hem, sack match in a 50 % blend), head a little lower |
| L1 (lying) | `l1.png` (spare `l1-spare.png`) | Charpai flat, she lies on her side, head at picture-right on a pillow, shawl to the shoulders, hands under her cheek, nothing hanging; eyes open tired; one lit diya on the earth at the charpai head; dusty bundle under the charpai; dark courtyard, neem above. Not a death-bed look. She is about 20 % of height. **The diya is drawn LIT** (flame overlay must sit on it, or paint out for the strike) |
| L1 diya close | `l1-close.png` | Lit diya sharp, charpai leg + shawl fringe soft behind, the bundle faint in the dark |
| Aerial | `aerial.png` | Village rooftops lit with diyas and lights, two fireworks; her courtyard dark in the middle band (tiled roof, neem, tulsi platform, a charpai). The neem is beside, not over, the courtyard |
| Empty night | `clock-empty-night.png` (registered, door L/R/top/step -8/+13/-7/-11 frame px, same as other clock frames) | Charpai flat and empty at picture-left, bundle under it, stick on the wall, moonlight only |
| Bag night | `bag-night.png` | Bundle under the flat charpai's rope bed, knot intact, tiffin lid, cobwebs, cold moonlight |

## Patches (`video/assets/img/v5/patches/`, boxes in `box-*.json`)

- FA: `s26-listen`, `s26-brave`, `s26-break` (full face), `s26-brave-m1/-m2` (mouth-only), box s26 [242, 700, 380], err 13 to 19;
  `s24-fragile`, `s24-hear`, `s24-after`, box s24 [210, 680, 380], err 21.
- HK: `n2-blink`, `n2-brave`, `n2-fall`, `n2-freeze` (face), `n2-hope-m1/-m2`, `n2-brave-m1` (mouth-only), box n2 [420, 930, 420] in
  `n2.png`, err 16 to 30. Stack mouths on `n2-brave` for "haan haan".
- FB: `cf1-quiet`, `cf1-glance` (box cf1 [213, 883, 220] in `clock-cf1c.png`), `cf2-hurt` ([170, 1078, 220] `clock-cf2b`), `c1-fragile`
  ([319, 793, 300] `c1.png`), `cf4-listen` ([134, 822, 220] `clock-cf4`), `s24-plead` (s24 box), `l1-half`, `l1-closed`
  ([800, 1440, 300] in `l1.png`), err 12 to 35.
- Checks: `media/art/v5/v2/fa-check.png`, `hk-check.png`, `fb-check.png`, `freeze-check.png`. Contact `media/art/v5/contact-v2.png`.

## v2 additions (hk-empty, k1b-pot, cf2-spoon), 3 images

| Item | Chat | Upload (mistake-free) | Result |
|---|---|---|---|
| `hk-empty.png` (1440x2560) | https://chatgpt.com/c/6ada1fae-3580-83ee-8838-966663a2e762 | `up-n2-hkempty-masked.png`: N2 with tiffin, cloth, clothes, forearms/hands and the smile painted grey/flat (no removed prop uploaded) | Bare jute sack, hands in lap (bangles both wrists, 5 fingers), phone in lap under her RIGHT hand, face fallen, no smile. Background registers with N2 (door, charpai, chaura, plank match in a 50 % blend); her figure sits slightly lower/smaller: use a dissolve, not a cut |
| `patches/k1b-pot.png` (+ spare cell) box k1b [160, 760, 380] | https://chatgpt.com/c/6ada200f-eccc-83e8-987b-0d150446673f | `up-k1b-face-nomouth.png` | Eyes down to picture-right, brows drawn, lips pressed, corners down; err 21.5. Same sheet's spoon cells FAILED as patches (old right hand left below the box = three hands) |
| `patches/cf2-spoon.png` box [0, 950, 700] in `clock-cf2b.png` | https://chatgpt.com/c/6ada20b2-7e94-83ee-a619-19418055b2cc | `up-cf2-lap.png`: head to lap crop with the old right arm and mouth painted grey/flat | Right hand (picture-left) spoon at her lips, bangles, 5 fingers; left hand still holds the bowl; two hands only; eyes lowered, no smile. Feathered 40 px top/right, 60 px bottom, old arm area fully covered |
| `patches/cf5-quiet.png`, `cf5-quiet-blink.png` box [245, 870, 230] in `clock-cf5c.png` | https://chatgpt.com/c/6ada2590-3748-83ec-b83d-e6b9e077a67c | `up-cf5-face-nomouth.png` | No smile, eyes low; err 19. Made before CF-5 was cut from the reel: kept, currently unused |

## v3: travel bag, no utensils, hook as full panels (Sourabh's scene 1 notes), 3 images

| Image | Chat | Uploads (mistake-free) | Result |
|---|---|---|---|
| Grid A `media/art/v5/v3/gridA.png` | https://chatgpt.com/c/6ada2dc0-30c0-83ec-a03d-157d0cc1c79a | `up-n2-location.png` (hk-empty with Nani masked grey: no bag, no bundle, no tiffin), `up-nani-a1a4.png` | `hook-a1` placing saree (hopeful), `hook-a2` hand stopped, face freezing, `hook-a3` thin brave smile, `hook-a4` phone on the sack, both hands zipping, eyes down. Phone in RIGHT hand at right ear, back + orange band to camera in a1-a3. Old faded blue-grey zip bag, frayed handles, scuffed patch; maroon/yellow/green clothes; NO utensils. 5 fingers each (zoomed). Same camera as N2/hk-empty (not pixel-registered: dissolves between beats) |
| Grid B `v3/gridB.png` | https://chatgpt.com/c/6ada2dfe-218c-83ee-a3a7-dc41b737873d | `up-nani-a1a4.png`, `up-b1-charpai-foot.png` | `bag-zip` (two hands zipping over the clothes), `bag-push` (LEFT hand from picture-right pushes it under the leaning charpai, day), `bag-night` (replaces the old bundle close: under the FLAT charpai, dusty, cobwebs, moonlit zip pull and handle), B4 prop -> `v3/bag-prop.png` (alpha cut) |
| Hook mouths `v3/gridHookM.png` | https://chatgpt.com/c/6ada2f3f-848c-83ee-82a4-7e9bdb3082af | mouth-blanked crops of hook-a1 and hook-a3 | `hook-a1-m0..m3` (box [330, 650, 400] in hook-a1), `hook-a3-m0..m3` (same box in hook-a3); mouth-only ellipses, err 18 to 22; `check`: `v3/hookM-check.png`. a3 open mouths read a little warmer than the thin smile |

Bag composited locally (`tools/place_bag.py`: B4 prop scaled to cover the bundle, colour-matched to the bundle's pixels, dust desaturation, soft contact shadow, clipped at the charpai leg in CF-1) over the old bundle in `clock-cf1c`, `clock-cf2b`, `clock-cf7b`, `clock-cf7b-2x`, `clock-empty-night`, `l1`, `l1-spare` (originals kept as `v3/orig-*.png`). Not changed: `clock-cf3`, `clock-cf4` (bundle hidden by Nani), `clock-cf5c` (cut), `cf7-4x.png` and `cf6-4x.png` (retired sources), `l1-close` (bundle a soft blur in the background: still a bundle), `e.png`/`e2.png` (replaced by `bag-push` / `bag-night`; there is no daytime-dusty bag close for E'). Old N2/hk patches and hk-empty still show the cloth bundle or tiffin: superseded by grid A. Contact: `media/art/v5/contact-v3.png`.

## v3b: 2022 kheer for everyone (Sourabh's scene 2 notes), 1 image

Grid `media/art/v5/v3/gridK.png`, https://chatgpt.com/c/6ada3176-0948-83ee-b611-2a0b9a2f0ab9. Uploads: `up-cf2-location.png`
(clock-cf2b with Nani masked grey: no spoon, no smile copied), `up-nani-a1a4.png`. Replaces `clock-cf2b` + the `cf2-spoon` patch
(the patch wiped her mouth; do not use `patches/cf2-spoon.png`).

| Panel | File | Check (full size) |
|---|---|---|
| P1 | `cf2-kheer-look.png` | ONE small bowl in LEFT hand, spoon in RIGHT lowered into it, eyes on the pot, mouth drawn (closed, pressed), no smile. Big brass pot full, lid leaning, ladle; five clean empty steel bowls in a row. 5 fingers, bangles |
| P2 | `cf2-kheer-eat.png` | RIGHT hand brings the spoon to her lips, mouth visible at the spoon, eyes lowered, bowl in LEFT hand. PASS |
| P3 | `cf2-kheer-pot.png` | Low insert: full pot + ladle, five empty bowls in a row, her one used bowl apart with a little kheer and the spoon. PASS |
| P4 | `cf2-kheer-stop.png` | Bowl in her lap in both hands, spoon in it, looking at the empty bowls, hurt, no smile, no tears. Camera a little closer than P1/P2 (dissolve, not a cut) |

Notes: no tiffin anywhere. Same courtyard and dusk as CF-2 but redrawn (not pixel-registered to clock-cf2b; door/step shift ~10 to 20 px):
treat as its own setup. The charpai's foot is at the left edge, so the zip bag is not visible in P1/P2/P4. Diyas visible: 2 on the step,
2 on the earth, 4 on the chaura (8; the CF-2 count of 10 included one at her sack corner, now replaced by the pot). The bowl row sits
low across the bottom in front of her knees (a low prop row, not over her body). Contact `media/art/v5/contact-v4.png`.

### v3b fix: empty bowls removed (Sourabh: nobody lays out bowls when no one comes), local only, no image

Originals kept as `cf2-kheer-{look,eat,stop,pot}-bowls.png` (local, until the reel ships).
- `cf2-kheer-look/-eat/-stop.png`: the bowl row sat at the very bottom (y 1970 to 2120 of 2176), so it was removed by a clean **crop**
  (top 1962 rows, centred 9:16 = 1104x1962; still above 1080x1920), no paint, no seam. Framing about 10 % tighter (she stays
  under about half the frame); the right edge of the pot is trimmed a little. Quilted paint-outs were tried first and rejected
  (soft smear, hard seams at the sack edge).
- `cf2-kheer-pot.png`: the row of five bowls painted out by reflecting the ground below it (crisp texture), columns that would
  mirror her used bowl/spoon taken from the clean ground at the right (x scale 0.75), 20 px feathers; checked at full size: no
  ghost rims, no seam. Now: the full brass pot with the ladle, the lid, and her one used bowl with the spoon; nothing else.
`contact-v4.png` rebuilt.

## v4: talking shots as FULL PANELS, no Nani face patches (Sourabh: S24 face broken), 5 images

Rule: no Nani face patches except mouth-only lip flap cut from the same panel. All earlier Nani face patches (k-*, k1b-*, s24-*, s26-*,
n2-*, hope*, smile-dim*, cf*-*, c1-fragile, l1-half/closed, hook-a*-m*) are RETIRED for Nani; `cf2-spoon` retired earlier.
Location refs: each old panel with Nani masked grey (`up-k1a-location`, `up-s24-location`, `up-s26-location`, `up-l1-location`:
no broken face uploaded), plus `up-nani-a1a4`, `up-s26-costume` for 2026.

| Image | Chat | Panels (`video/assets/img/v5/`) | Check (full size) |
|---|---|---|---|
| 2022 `v4/grid22.png` | https://chatgpt.com/c/6ada36cf-3be4-83ee-8cdf-13411afb835b | `call22-ask`, `call22-wince`, `call22-hurt`, `call22-look` | Keypad phone wedged right ear/shoulder, back + orange band to camera; left hand on ladle, right hand on rim with cloth; look: phone in RIGHT hand in front of face, back to camera. Fire light from the chulha. 5 fingers |
| 2024 `v4/grid24.png` | https://chatgpt.com/c/6ada370b-a704-83ec-8c10-45adaed35868 | `call24-ask`, `call24-listen`, `call24-pakka`, `call24-after` | Smartphone back (lens) to camera in RIGHT hand, thumb picture-left; comb under left hand; pallu on shoulders; 4 diyas; dusk, no phone glow. pakka = thin smile not reaching the eyes; after = phone in lap, face fallen |
| 2026 `v4/grid26.png` | https://chatgpt.com/c/6ada375e-4c84-83ee-bedd-0b9c4ae44b79 | `call26-listen`, `call26-decide`, `call26-break`, `call26-lower` | Shawl + pallu, keypad back to camera, unlit diya in LEFT hand, moonlight only, no diyas; lower = phone in lap, face fallen. No tears |
| L1 eyes `v4/gridL1.png` | https://chatgpt.com/c/6ada37b6-f62c-83e8-b4a0-2de4a96796c5 | `lying-half`, `lying-closed` (spares in `v4/l1-*-b.png`) | Bindi present, flat charpai, bag under it, one lit diya at the head, nothing hanging. **Cells came out 3:4**: exported as a right-anchored 9:16 crop (1084x1928): head and diya kept, the shawl's foot end and half the bag cut at the left. Tighter than `l1.png`: use a dissolve |
| Mouths `v4/gridMouths.png` (3x3) | https://chatgpt.com/c/6ada38b3-43d8-83e8-b878-944739cc0dea | `patches/call22-m1..m3` box [300, 820, 460] in call22-ask; `call24-m1..m3` [280, 820, 440] in call24-ask; `call26-m1..m3` [280, 780, 440] in call26-break | Mouth-only ellipses, err 14 to 24; `media/art/v5/v4/check.png` and a full-size composite (`v4/fullcheck.png`): no doubled lines. The drawn base mouth is already slightly open (closed state = base) |

Not registered pixel-for-pixel to the old k1a/s24/s26 (same camera by description): within a year use crossfades between beats.
Contact `media/art/v5/contact-v5.png`.

## v5: subtle mouths + A2 quiet disappointment (Sourabh on the hook), 2 images

| Image | Chat | Result |
|---|---|---|
| A2 x2 `media/art/v5/v5/gridA2.png` (uploads `up-n2-location`, `up-nani-a1a4`) | https://chatgpt.com/c/6ada4207-83c8-83ee-8962-02e2189a23c1 | `hook-a2.png` = cell 2 (eyes lowered, lids heavy, brows drawn, lips pressed: quiet disappointment, no shock), `hook-a2-spare.png` = cell 1 (softer, eyes still open). Left hand flat on the maroon saree in the bag, phone back to camera in RIGHT hand. Cells came 1:3 tall: 9:16 crop from y 500 of each cell; same framing as A1 by description (dissolve) |
| Subtle mouth sheet 5x4 `v5/gridMouthsS.png` (mouth-blanked crops of hook-a1, hook-a3, call22-ask, call24-ask, call26-break) | https://chatgpt.com/c/6ada4249-a928-83e8-b0d2-4f82462e7031 | `patches/{hook-a1,hook-a3,call22,call24,call26}-s0..s3`: closed, barely parted, softly open, small "o"; no teeth, no grin; same boxes as before. Full-size composites `v5/subtle-check.png`: no doubled lines. Errors 19 to 24 (call26 32: darker moonlit skin, reads clean). **Supersedes** `hook-a*-m0..m3` (wide toothy grin) and `call*-m1..m3` (audit: call22/24 m3 open too wide) for lip flap. Use s0 as closed when the drawn base mouth is open |
Contact `media/art/v5/contact-v6.png`.

## v6: family tableau ending (graded to B&W in the scene), 2 images

Uploads (approved sheets / passed crops): `up-mummy-fc-upper`, `brand/characters/family-sheet-papa.png`, `beta19-kurta-costume-sheet.png`,
`home-night-sheet.png`, `up-f1-room`.
| Try | Chat | Result |
|---|---|---|
| 1 `media/art/v5/v6/gridFam.png` | https://chatgpt.com/c/6ada4790-578c-83ee-8712-16f63c099a01 | REJECTED: tear drops on all three faces, figures 80 to 95 % of the height |
| 2 `v6/gridFam2.png` | https://chatgpt.com/c/6ada481c-c3b4-83ec-b669-a55da7d70a91 | KEPT: `end-mummy` (phone in RIGHT hand, back to camera, LEFT hand over mouth), `end-papa` (inside the open door, Diwali lights, shoe pile, arms down, eyes lowered), `end-beta` (mustard kurta on the balcony, phone in both hands, screen to him), `end-mummy-spare` (side angle by the TV). Figures about 40 % (Beta about 50 %), room visible; no tears, no open mouths, no smiles (zoomed). Phone screens blank black for the overlays. Papa's eyes are nearly closed behind his glasses (reads as grief, check in B&W) |
Contact `media/art/v5/contact-v7.png`.

## v7: abandoned house ending (STORYBOARD-v5 section O), 1 image

`media/art/v5/v7/gridAband.png`, https://chatgpt.com/c/6ada4b97-ec7c-83ec-a071-7e60b1035475. Uploads: `b1-clean-1024` (character-free),
`up-k1a-location` (chulha + pot, Nani masked grey). Panels: `empty-lock.png` (door shut, rusted chain and padlock, dry leaves on the step,
leaning charpai), `empty-tulsi.png` (dead tulsi, cracked chaura), `empty-clock.png` (round clock face, tick marks only, NO hands, for the
animated hands; shelf with the keypad phone + orange band and the wooden comb, dust, cobwebs), `empty-chulha.png` (cold chulha full of ash,
brass pot upturned, three small unused diyas). Cold grey daylight, no people, no memorial items. Doubts: the style drifts semi-realistic
(painterly textures, less flat-cartoon than the reel); diyas are three loose ones, not a cobwebbed stack; the clock face centre is empty (place
the hands' pivot at its centre). Contact `media/art/v5/contact-v8.png`.
**v7 redo (flat cartoon style)**: `v7/gridAband2.png`, https://chatgpt.com/c/6ada4c46-ee60-83ec-9c55-24df9b271e9b, upload `b1-clean-1024` only.
Replaces the semi-realistic set: `empty-lock/-tulsi/-clock/-chulha.png` (9:16 crops) plus `empty-*-wide.png` (full 3:4 cells, ChatGPT drew 3:4).
Ink outlines, flat cel shading, palette of b1-clean, cold grey. Clock: tick marks only, no hands. Chulha: diyas stacked under cobwebs, pot
upturned; the 9:16 crop is right-anchored (cuts the chulha's left edge; use the -wide file for a pan). Contact `contact-v8.png` rebuilt.

## v8: lip flap built from each panel's OWN drawn mouth (no redraw), 0 images

Problem (Sourabh, full-v10 0.5 to 2.6 s): redrawn mouth patches sat lower-right and narrower, the original left corner stayed visible
(doubled mouth). Fix `media/art/v5/tools/mouth_open.py`: s0 = the original drawn mouth exactly; s1..s3 open the lips by displacing the
lower lip and chin downward along the drawn mouth line (quadratic fit), displacement 0 at both drawn corners (3 / 6 / 10 px at the
centre, sine taper), the gap filled with mouth-interior colour. Same centre, same width, same corners; nothing else changes.
Patches (box = the panel's face box, RGBA): `patches/{hook-a1,hook-a3,call22,call24,call26}-s0..s3.png` (overwrite the earlier subtle
set), boxes in `patches/box-<name>-mouth.json`. Corners (panel px): hook-a1 523-620, hook-a3 486-607, call22 522-624 (trimmed),
call24 464-572 (trimmed), call26 506-619. Full-size strips (3x): `media/art/v5/mouthcheck-{hook-a1,hook-a3,call22,call24,call26}.png`.
**v8b closed states** (`tools/mouth_close2.py`): call22/24/26 were drawn mid-speech (teeth showing), so `*-c` is a true closed mouth: the drawn
mouth (lips, teeth, interior, corner ticks) inpainted with matched skin, then lips-together drawn along the drawn mouth's own curve from
its own corners (ink colour and a soft lower-lip tint sampled from the panel). Order: c (silence) -> s1 -> s2 -> s0 (= drawn, most open).
hook-a1/a3 are drawn closed, so their `-c` = `-s0`. Strips `media/art/v5/mouthcheck-{call22,call24,call26}-v2.png` (c, s1, s2, s0).
Note: call24-c keeps a faint pink cheek tint under the mouth (from the panel's own shading).
**v8c closed LIPS** (strips `media/art/v5/mouthcheck-{call22,call24,call26}-v3.png`): `call26-c` = drawn upper and lower lips kept, opening
removed by moving the lower lip up (`tools/mouth_close3.py`). `call22-c`, `call24-c` (`tools/mouth_close4.py`): drawn mouth inpainted with
skin, then closed lips drawn on the drawn mouth's own curve and corners: upper-lip band, lower-lip crescent in the colour sampled from the
drawn lower lip, ink line where they meet. call24's pink shading under the lip is now included in the inpaint (smudge gone).

## v9: proper mouth sheet (c, s1, s2, s3) for call22/24/26, 1 image; cf3 cheek streak

`media/art/v5/v8/gridM4.png` (3x4), https://chatgpt.com/c/6ada5553-6b50-83e8-b840-c73ce458e89a, uploads = `faces/call22|24|26/face-1024.png`
(align_mouths crop of the panels, correct). Cells aligned with `scripts/align_patch.py` (mouth-only ellipse, err 14 to 22):
`patches/{call22,call24,call26}-v4-{c,s1,s2,s3}.png`, same face boxes as before. c = closed lips (both lips drawn, no teeth), s1 barely
parted, s2 soft, s3 most open (teeth edge only). Same lip outline in every state. Strips `media/art/v5/mouthcheck-{call22,call24,call26}-v4.png`.
**Use the -v4 set for these three; retire `call2x-c`, `-s0..s3`.** hook-a1/a3 keep their `-s0..s3` (drawn closed).

`clock-cf3.png` and `clock-cf3-blk.png` (the H3 profile): the pale grey streak in front of the ear (read as a tear trail) painted out with
matched skin (box x 283-306, y 1014-1042, feathered); originals `media/art/v5/v8/orig-clock-cf3*.png`.
