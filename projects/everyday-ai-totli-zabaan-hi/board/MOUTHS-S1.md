# Scene 1 lip-flap mouths (2026-11-03)

For the two new Scene 1 edits, which often show HER face under HIS lines. Mouth folders: `video-lip/mouths/<panel>/`.
Crops come from the builder's plates, `build/up/<panel>.png` (3x Real-ESRGAN of `board/ekonte`), or `build/up-clean/` where
one exists (S1-06Rb). So each `box.json` `box` = [x, y, size] in that 3x plate's pixels (= ekonte px x 3).
Scripts: `board/upl/mouths-s1/` (faces.py boxes, build_sheets.py, split.py). Raw ChatGPT returns: `board/chatgpt/mouths-s1/`.

## Which faces get mouths

| Panel | Who | Face in panel (ekonte px) | Why | Mouths |
|---|---|---|---|---|
| S1-05a | Mummy | about 95 px tall (~1/4 width) | her try "Be.. be.." | closed, slight, open, round, ee |
| S1-05b | Mummy | ~95 px | "bai.." (first) | closed, slight, open, round, ee |
| S1-05c | Mummy | ~95 px | "bai.." (second), then waiting | closed, slight, open, round, ee |
| S1-06Ra | Mummy | ~90 px | listening under his line 2 | rest (panel), breath, tremble |
| S1-06Rb | Mummy | ~90 px | listening, pleading reach | rest (panel), breath, tremble, small "be" |
| S1-08a | Mummy | ~85 px | ashamed, eyes down | rest (panel), breath, tremble |
| S1-08b | Mummy | ~85 px | embarrassed glance | rest (panel), breath, tremble |
| S1-13a | Mummy | ~110 px of 939 | eyes to the hall light | rest (panel), breath, tremble |
| S1-13b | Mummy | ~110 px of 939 | small apologetic half smile | rest (panel), breath, tremble |
| S1-03a | Beta | ~45 px (small, master) | "Khana kyun nahi kha rahi ho aap?" | closed, slight, open, round |
| S1-06a | Beta | ~65 px | "Ab kya chahiye aapko? Kya be-be..." | closed, slight, open, round |
| S1-09b | Beta | ~120 px | "Haan bhai, aa raha hoon!" | closed, slight, open, round |
| S1-09M | Beta | ~45 px (small, master) | "Yahan toh roz ka yahi hai." | closed, slight, open, round |
| S1-11b | Beta | ~43 px profile | "Nurse didi aa jayengi." | closed, slight, open, round |

Shared sets (same head, same gaze, alignment search absorbs a few px): **S1-03b uses the S1-03a set** (same master, head
moved 2 px, eyes down in both; "Dawai bhi khaani hai!"); **S1-06b uses the S1-06a set** only if its check.png is clean
(head about 8 px higher, eyes to the phone, so checked separately). Excluded: S1-03a/03b/09M MUMMY (face about 50 px in the
master, droop cannot read), S1-09a Beta (no line on it; exhale only), S1-11a/11c (back of his head), S1-10 (hands), S1-04,
S1-07, S1-12 (no faces).

## Mouth design (reel-expression)

- Mummy (stroke, RIGHT side weak = picture-left): every mouth small and lopsided, the picture-left corner lower, slack and
  barely moving; only her picture-right side shapes the sound; effortful, never a wide shout, dry eyes. open = small
  lopsided "aa" (about a third of a healthy open); round = small "o" pushed out on the good side; ee = lips spread on the
  good side only (the end of "bai"); closed = true closed lips, slack corner with a tiny dark gap. Listening: breath =
  lips barely parted on the good side; tremble = lips pressed, chin pushed up a little.
- Beta: careless, half-listening, not angry: lips loose and flat, no teeth-baring, no scowl (the brows are outside the
  mouth patch anyway). round for "ho / hoon / toh / aapko / dabao".

## Image plan, as run (2026-11-04): 6 images used (M1 to M5 plus the M5 redo), then the Plus cap

Upload sheets are built locally from the plate crops (`build_sheets.py`, `build_sheets2.py`); ChatGPT edits mouths in place.
Lesson: two DIFFERENT faces in one row get unified by ChatGPT (M2 bottom row became 05c three times); one face per row
works (M3, M4). A Beta sheet was reframed twice (zoomed out, hands and phone added), so 06a was rescued by mouth position.

| # | Upload | Cells | Result |
|---|---|---|---|
| M1 | sheet-M1 (4x2) | 05a closed/slight/open/round; 05b same | kept, all 8 |
| M2 | sheet-M2 (4x2) | 05c four; 05a ee, 05b ee, 05c ee, 06Ra breath | 05c four + 05c ee kept; 05a/05b ee came back as the 05c face: their ee is the 05c ee placed by mouth (`rescue_mouth.py`); 06Ra breath rejected (`chatgpt/mouths-s1/rejected/`) |
| M3 | sheet-M3 (3x3) | 06Ra, 06Rb, 08a: breath / tremble / be | kept, all 9 |
| M4 | sheet-M4 (3x3) | 08b, 13a, 13b: breath / tremble / be | kept, all 9 |
| M5 | sheet-M5 (4x2) | 09b four; 06a four | first return reframed (rejected/M5-reframed.png); redo also reframed: 09b registered by template (`register.py`, scores 0.81 to 0.83); 06a mouths placed by mouth position with skin match and the redraw's nostrils painted out |
| M6 | not sent (cap) | 03a four; 09M four; 11b four | **still to draw** |

## Mouth folders (done)

All in `video-lip/mouths/<panel>/`: `face.png` (plate crop), `box.json` (`box` = [x, y, size] in the 3x plate), one RGBA
PNG per mouth at face.png size (soft ellipse, skin matched), `check.png` (original + every mouth). Composite: alpha-paste
the mouth PNG at (x, y) of the 3x plate (or at box / 3 on board/ekonte scale).

| Panel | Mouths | Notes |
|---|---|---|
| S1-05a | closed, slight, open, round, ee | droop on picture-left in every state; open is small and lopsided |
| S1-05b | closed, slight, open, round, ee | same |
| S1-05c | closed, slight, open, round, ee | the closed has a faint lifted corner (her hope); ee close to slight, still distinct |
| S1-06Ra / 06Rb / 08a / 08b / 13a / 13b | rest (= the panel), breath, tremble, be | for small breaths and trembles under his lines; breath on 06Ra/08a shows a thin upper-teeth edge (tiny) |
| S1-06a | closed, slight, open, round | Beta line 2; rescued set (head redrawn by ChatGPT), check.png clean, no doubled nose |
| S1-06b | closed, slight, open, round | the same 06a mouths placed on 06b's own crop (box 687,480,264) |
| S1-09b | closed, slight, open, round | Beta line 3 "Haan bhai, aa raha hoon!" |
| S1-03a, S1-09M | closed, slight, open, round | M6 drawn 2026-11-04 (`chatgpt/mouths-s1/M6-03a-09M.png`) |
| S1-03b | closed, slight, open, round | own set: the S1-03b plate holds the S1-09M face, not the 03a face, so the 03a set lands off the mouth. 09M cells aligned to 03b's crop (box 806,617,153) |
| S1-11b | none yet | face crop only; not on M6 |

Not done or weak: 13b breath and be lose most of her half smile (tremble keeps a trace): use `rest` or `tremble` on 13b.
S1-03b should reuse the S1-03a set once it exists.

## Still to draw (after the cap resets, about 14:27 on 2026-11-04; same chats)

- **M6** (mouth chat): `upl/mouths-s1/sheet-M6.png` is built (4x2: 03a four, 09M four). Send it with the strict in-place
  wording (the M5 redo prompt) and one face per row. 11b (profile, about 43 px face) goes in a later sheet; until then he
  can speak on 11b with a closed mouth only, or the builder skips the flap there.
- **Extras** (coordinator addendum, extras chat; sheets built in `upl/mouths-s1/sheet-E*.png`, layout in `extras.json`):
  | # | Sheet | What | Status |
  |---|---|---|---|
  | E1 | 4x2 of the S1-10 hand crop | finger release: 10c key, 2 in-betweens, 10d key, 3 in-betweens, 10e key | sent, refused by the cap (prompt is in the extras chat; resend as is) |
  | E2 | 4x2 | press: 10a key, in-betweens, 10b key, 10c key | not sent |
  | E3 | 2x2 portrait | pats: 04c up/down, 12b up/down (hand region only) | not sent |
  | E4 | 2x4 portrait eye crops | blinks half/closed for 06Ra, 08a, 13b, 05b (eyes only, no tears) | not sent |
  Order when the cap resets: E1, M6, E4, E3, E2 (5 images).

## States (lipflap.py, 30 fps = konte fps)

`video-lip/mouths/states/<take>.json` = `{"fps": 30, "states": [...]}`, frame 0 = first sample of the take file.
Take files (the v3f mix / audio-s1-s3 events-A use the same picks): `media/voice/hook-v3/picks/`.

| Line | Take file | Mix start (v3f, events-A) | Panels | States file |
|---|---|---|---|---|
| BETA 1 "Khana kyun... Dawai bhi khaani hai!" | beta-1-khana-D1.wav | 0.50 | S1-03a, S1-03b | states/beta-1-khana-D1.json |
| MUMMY "Be.. be.. bai.. bai.." | mummy-W62c-be-P2d-bai.wav | 4.00 | S1-05a, 05b, 05c | states/mummy-W62c-be-P2d-bai.json + mummy-visemes.json |
| BETA 2 "Ab kya chahiye aapko? ... aa raha!" | beta-2-ab-kya-D1.wav | 7.85 | S1-06a, 06b | states/beta-2-ab-kya-D1.json |
| BETA 3 "Haan bhai, aa raha hoon! Yahan toh..." | beta-3-haan-bhai-D1.wav | 14.40 | S1-09b, S1-09M | states/beta-3-haan-bhai-D1.json |
| BETA 4 "Kuch chahiye toh... Nurse didi aa jayengi." | beta-4-button-D1.wav | 17.46 | S1-11b (second phrase) | states/beta-4-button-D1.json |

State to mouth file (Beta): 0 = closed, 1 = slight, 2 = open, 3 = open; use round instead of open on the frames of "ho / hoon / toh / aapko / dabao" (word times: the line's phrases in the table above). Mummy: use `mummy-visemes.json` (per frame mouth NAME,
take seconds), which never goes wider than her small lopsided open and ends each "bai" on ee.
