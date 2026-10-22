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
