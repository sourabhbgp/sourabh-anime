# Hook (Scene 1) final colour art: image plan and log (2026-11-02)

Source of truth: `board/konte.json`, faces `board/reviews/expressions-s1.md`, final-art notes `check-r4.md`, `check-r5.md`.
Files: `hook-test/art/final/`. Every board frame named below passed checks r4 to r6 and is used as the layout reference only.

## State list (paste the relevant lines into every prompt)

- STYLE: the reels' flat 2D colour cartoon style of the character sheets (clean outlines, soft cel shading). Tall 9:16 portrait, 1024x1536. No text, letters, signs or labels anywhere.
- LIGHT: evening. Inside: one warm bedside lamp (left of the bed head, on the bedside table with medicine bottles and a book), rest of the room dim, cool blue dusk from the window. Outside: cool blue dusk, warm windows, street lamps. Sad and a little dark, never black.
- MUMMY (face from `mummy-saree-sheet.png`, now very ill): thin, pale, sunken cheeks, dark circles, hair loose and thin with grey strands, small bindi, faded pale-blue floral cotton gown with short sleeves, under a pale blanket, propped on two pillows. Head at picture-left of the bed. Stroke on her RIGHT lower face (paste): "the RIGHT side of her lower face is weak: right mouth corner sits lower and slack, the smile line beside it is flat and smooth while the left one shows, right cheek hangs slightly, lips not quite closed at the right corner; forehead and both eyebrows move normally, both eyes open the same, upper eyelids even; right arm curled and still on the blanket." Guard: "eyes dry, no tears, no wet streaks or shine on the cheeks".
- BETA (face and hair from `beta19-kurta-costume-sheet.png`): 19, clean-shaven, messy curly black hair; plain dark teal short-sleeve t-shirt (bare forearms), blue jeans, dark grey college backpack on both shoulders (straps). Phone in his LEFT hand. Careless, never angry.
- ROOM (from S1-03a): bed with a metal side rail on the far side (where he walks), headboard at picture-left; bedside table with lamp, bottles and book behind her head; curtained window on the back wall centre; door open at back right to a lit corridor. Call button: white handset clipped to the rail top with a white coiled cord.
- HOUSE: an independent Bengaluru house, 2 floors plus roof (as board S1-02): coconut palm left of it, compound wall with a two-pillar black gate and two small wall lamps, a scooter left of the gate, first-floor wide window with a balcony rail in front, lit warm and dim; roof: one black water tank and one solar heater. Exactly the same house in A1 and A2.

## Image plan

| # | Item | Full / small | Depends on | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | A1 aerial plate (tall, house centred, window lit) | full | none | board S1-01 (layout, passed r4), board S1-02 (the house, passed r4) | own image, tab 1 |
| 2 | S1-03a room final | full | none | board S1-03a (passed r4/r5), both sheets | own image, tab 2 |
| 3 | INS-plate (insert bg, no hands) | full | none | board S1-04 (layout; hands will not be drawn), board S1-05 (shows rail+clip) | own image, tab 3 |
| 4 | A2 house front (same house, window large, room inside as S1-03a) | full | 1, 2 | A1 final, S1-03a final, board S1-02 | own image |
| 5 | A2-empty-window | full, edit of 4 | 4 | A2 final | edit |
| 6 | S1-03 (her fingers on his two, his mild surprise) | edit of 2 | 2 | S1-03a final, board S1-03 | edit |
| 7 | S1-04 hands into plate | edit of 3 | 3, 6 | INS-plate, board S1-04, S1-03 final crop of hands (if clean) | edit |
| 8 | S1-04b-1 | edit of 7 | 7 | S1-04 final, board S1-04b-1 | edit |
| 9 | S1-04b-2 | edit of 8 | 8 | S1-04b-1 final, board S1-04b-2 | edit |
| 10 | S1-04b-3 | edit of 9 | 9 | S1-04b-2 final, board S1-04b-3 | edit |
| 11 | S1-05 | edit of 10 | 10 | S1-04b-3 final, board S1-05 | edit |
| 12 | S1-06 | edit of 11 | 11 | S1-05 final, board S1-06 | edit |
| 13 | S1-07 base (07a pose) | full | 2 (outfit) | board S1-07a, Beta sheet, S1-03a final (outfit, room) | own image |
| 14 | S1-07b | edit of 13 | 13 | S1-07 final, board S1-07b | edit |
| 15 | Beta head set: 4 mouths (closed, slight, aa, o) + eyes half-closed + eyes closed (blink) | small, 4x2 grid of one head crop | 13 | S1-07 head crop | grid |
| 16 | S1-08a | full | 2 (gown, room) | board S1-08a, Mummy sheet, S1-03a final | own image |
| 17 | S1-08 | edit of 16 | 16 | S1-08a final, board S1-08 | edit |
| 18 | S1-09 | edit of 17 | 17 | S1-08 final, board S1-09 | edit |
| 19 | S1-09-blink | edit of 18 | 18 | S1-09 final | edit |
| 20 | In-betweens 04b-1 -> 04b-2 -> 04b-3 (hand slide-out) | small, 4x2 grid of the insert crop | 8, 9, 10 | the three approved keys | grid |
| 21 | In-betweens 04b-3 -> S1-05 (palm turns down to up, his hand enters) | small, 4x2 grid | 10, 11 | the two approved keys | grid |
| 22 | In-betweens S1-04 thumb stroke (only if budget) | small, 4x2 grid | 7 | S1-04 final | grid |

Count: 22 images plus redos. Aspect: ChatGPT gives 1024x1536 (2:3); the 9:16 frame is a centre crop 864x1536, so prompts say "nothing important in the outer tenth on either side". Edit rows: only the changed region is pasted back (feathered) onto the parent, then diffed against it. Parallel first wave: 1, 2, 3 (three tabs). Second wave: 4, 6, 13, 16 (all depend only on wave one).
Notes carried from checks: lower-face droop stronger (paste wording); her index and middle fingers in her curl, his ring
and little fingers free, thumb free; bare forearm to the tee sleeve in inserts; her forearm in front of the rail; empty clip
stays on the rail in S1-05/06; S1-07 window (not a picture) on the wall; S1-08/09: no second lamp/table at picture-right,
show the side rail beside her left hand, cord runs toward the far rail.

## Chats and per-frame log

(one line per frame: who holds what, how, pass/fail)
Account: qyg7uh8ij (Plus). Chats:
- A (aerial + house front): https://chatgpt.com/c/6ae876c3-a5b8-83e8-be9a-43e4c28517cd
- R (room S1-03a, S1-03): https://chatgpt.com/c/6ae876e9-47ac-83e8-a5c8-e99a725c2429

- A1 aerial: PASS. House: 2 floors + roof, one tank, one heater, palm left, two-pillar black gate with lamps, scooter left of gate, lit first-floor window behind a balcony rail, lamp and bed visible inside. No people, no text. (Angle is moderately high, not steep; the descent pushes from the top third down to the window.)
- S1-03a: PASS. Beta walks left to right toward the back-right door, phone in LEFT (far) hand, grinning down, right hand hanging at the rail with fingertips on its top; backpack on both shoulders (one strap visible). Mummy head left, brows up both sides, eyes even, mouth open mid-word, no tears; left hand lifted weakly toward his; right arm on the blanket. Lamp, bottles, book behind her head; curtained back window; button clipped on the rail at right. Droop faint (carry the stronger wording into S1-08 to S1-09).
- A2 house front: PASS. Same house as A1 (tank left, heater right, roof lantern right, palm left, jasmine left, bougainvillea right, pillar lamps, scooter left, gate). Window two thirds wide; inside as S1-03a: lamp and bed head left, her left hand lifted, Beta mid-bed walking right to the back-right door, phone left hand, smiling.
- A2-empty-window: PASS. Window region only (box 170,560-905,1035, feathered) pasted from the ChatGPT edit onto A2: warm amber blur, brighter lower left.
- S1-03: PASS. Her left hand from the bed in front of the rail curls around his index and middle fingers, thumb on the back, his ring and little fingers free; his right hand hangs; phone still in his left; he glances back down at the hands, brows level-raised, eyes wide, mouth slightly open (mild surprise). Only his head box and the hands box pasted from the edit onto S1-03a (pixel-stable room).
- INS-plate: PASS. Rail across a little below the middle, handset clipped at right with coiled cord, table with lamp, bottles (blank labels), book at left, blanket edge at bottom, no hands.
- S1-04: PASS. His RIGHT hand hangs from the upper right, back to us, thumb picture-right, teal sleeve at the corner; her LEFT forearm from the lower left in front of the rail, heel on the rail top, thumb across the back of his index and middle fingers, fingers curled under (his ring and little fingers hidden behind her hand). Handset in its clip at right. Kept as the raw ChatGPT frame (pasting onto INS-plate ghosted the handset, which moved a few px), so S1-04 is the insert master; later insert edits are pasted onto it. His hand reads a little mature and veiny.
- Chats: I (insert chain) https://chatgpt.com/c/6ae877fa-7a38-83ee-8a0c-10b44fef0438 ; B (Beta) https://chatgpt.com/c/6ae87908-2968-83ec-9439-aa718121c97b ; Mummy singles continue in chat R.
- S1-04b-1: PASS. His wrist up-right, two fingers still in her curl, her limp hand lifted off the rail by it (a bit higher than "a few cm"). Hands pasted onto S1-04 (boxes 560,0-1024,720 and 0,360-790,1300, handset untouched).
- S1-04b-2 try 1: FAIL (her index finger straightens toward his fingertips = active reach, the r5 break). Redone as an edit of key 1.
- S1-08a: PASS. Head upper left, looks up to picture-right, inner brows up and together, eyes even and dry, mouth closed, right (picture-left) corner low; right arm curled on chest; left palm up on the blanket with the handset, cord to the side rail at right; one table, one lamp (left).
- S1-08: PASS. ChatGPT returned 941x1672 (the stretch of the same frame); stretched back to 1024x1536 and only the head box and hand box pasted onto S1-08a. Eyes down to her hand, lids heavy and even, brows up, lips pressed; fingers loosely closed on the handset.
- S1-07 try 1: figure too big (about 78% of height); try 2: too small and 3 m from the bed (breaks "he was just at the rail"); try 3 asked for the middle.
- S1-04b-2 (try 2): PASS. His fingertips just clear of her curl, up-right; her fingers stay bent in a loose open curl (no straight finger), wrist dropping toward the rail. Hands pasted onto S1-04.
- S1-04b-3: PASS. Her curled hand sunk onto the rail, back of hand to us; his hand gone; a grey cloth edge at the far right sits in the cropped-off outer tenth.
- S1-05: PASS. Her palm up and open on the rail (turned over; the in-between grid shows the roll); his right hand pinches the handset up out of its clip; empty clip on the rail; cord hangs below. Hands, handset and cord pasted onto S1-04.
- S1-06: PASS. His fingers press the handset flat into her open palm; her fingers still open; empty clip on the rail; cord hanging. Pasted onto S1-05.
- S1-07 (try 3): PASS with doubt on size. Beside the bed (blurred rail and blanket lower left), facing us, body angled to the door at right; phone in LEFT hand (back of phone to us), RIGHT hand lazy palm-down flick toward the bed; brows relaxed, one slightly up, lids half lowered, mouth open; not angry. Window (no picture), chair, table with lamp at left (the head-end table, consistent with S1-03a). Figure about 70% of the frame height (asked 55-60).
- S1-07b: PASS. Eyes down on the phone, mouth closed, right hand hanging by his thigh. ChatGPT also moved his head (tilted to the phone), so the 07 mouths do NOT fit 07b: lip flap runs on S1-07; switch to 07b on the last syllable. Figure pasted onto the S1-07 room (diff mask plus three ghost boxes).
- Beta mouths (chat https://chatgpt.com/c/6ae87bf6-c92c-83ee-b4dc-2d44ccdde39f): grid of 8 cells (closed, slight, aa, o, ee, eyes half, blink, blink+slight) in mouths/. Cells 1-4 aligned with scripts/align_mouths.py onto mouths/face.png (S1-07 crop 430,390-710,670) -> mouth-closed/slight/aa/o.png, strip checked: PASS. Cell 5 "ee" shows clenched teeth (reads a bit irritated: use rarely or not at all). Blink cells are a different head scale; eyes need their own aligned patch.
- S1-09: PASS. Lips closed, only her left corner (picture-right) lifts, right corner low; brows up inside; eyes lowered, even lids; dry; reads apologetic, not a smirk. Head box pasted onto S1-08.
- S1-09-blink: PASS. Eyes closed evenly (eye box pasted onto S1-09); brows shift a hair.

## Round 2 (Sourabh via coordinator: half-sleeve tee, no sleeve in the close insert; check every clothing detail)

- His teal sleeve showed at the top right of S1-04, 04b-1, 04b-2, 05, 06 (and a sleeve corner plus a grey cloth strip in 04b-3). Fix, one batched image: the top-right 424 px corner of each raw key with the sleeve painted flat grey (no sleeve uploaded) in a 3x2 grid, ChatGPT filled the holes with bare forearm and wall (chat https://chatgpt.com/c/6ae87f02-5d9c-83e8-b33b-5a3f934295f7, `sleevefix/`). Corner pasted back (feathered) -> `art/final/tmp/*-raw-nosleeve.png`, then the whole insert chain re-composited. Check: zero sleeve-coloured pixels in the top of the 9:16 crop in all six keys. His arm is now bare to the frame edge.
- Also fixed my own compositing bug: feathered boxes that touched the frame border let a 20 px strip of the S1-04 base (sleeve, old arm) bleed into later keys along the top and right edges. Fixed in the helper; all insert keys rebuilt.
- Left as is: a grey cloth strip at the far right of S1-04b-3 (x > 985), outside the 9:16 crop (x 80 to 944). A faint double outline tick on his forearm edge in S1-04 at about (790, 390).
- Clothing continuity, every frame: Beta = dark teal HALF-sleeve tee (sleeve above the elbow in S1-03a/03/07/07b and A2), blue jeans, dark grey backpack on both shoulders, grey sneakers (S1-07 only); bare forearm in all inserts. Mummy = pale-blue floral SHORT-sleeve gown in A2, S1-03a/03, S1-08a to S1-09; bare thin forearm in all inserts; bindi, loose grey-streaked hair throughout. Matching in every cut.
- In-betweens: `inbetween/grid-slideout-04b1-04b3.png` (8 frames key1 -> key2 -> key3, chat https://chatgpt.com/c/6ae87db8-de30-83ee-a66d-2887650dddb0): bare arm, her curl kept, PASS. `inbetween/grid-palmturn-04b3-05.png` (8 frames, chat https://chatgpt.com/c/6ae87dbd-a900-83ee-9485-7e85709372ff): the hand rolls over on the rail, then his hand takes the handset, PASS for the middle frames (it copies the cloth strip at the far right edge and draws the handset a bit higher in cell 8 than the S1-05 key: paste only the hand region; the end key is our S1-05). Key crop box: `inbetween/crop.json`. Thumb-stroke grid (row 22) not made.
- Upscaled: every final frame has a `-hd.png` (1440 wide); the insert frames were re-upscaled after the sleeve fix.
- Clean-up: drafts and rejects deleted; raw ChatGPT frames and composites' sources moved to `art/final/tmp/` (off the live page). S1-09-blink redone with a lids-only box (brows now unchanged). In-between key crops regenerated from the fixed frames. S1-04 forearm tick patched locally with neighbouring skin and wall (faint shading remains). A2-empty-window rail checked: no doubled bars.
- ChatGPT images used this session: 27 (account qyg7uh8ij).

## Round 3: fixes for reviews/art-r1.md (2026-11-02)

Chats: S1-07 https://chatgpt.com/c/6ae884e7-d5f4-83ee-99bf-e229892513af ; Mummy masked grid https://chatgpt.com/c/6ae884eb-0414-83ee-8b8b-90aa167bc7f6 ; 04b-2 https://chatgpt.com/c/6ae88532-48c8-83ec-9841-776447bbc3bb ; S1-06 https://chatgpt.com/c/6ae88703-6d10-83ee-81a3-a84bd79699e9 ; S1-03 eyes https://chatgpt.com/c/6ae88737-e370-83e8-a8c8-071ae0da43ea ; mouths v2 https://chatgpt.com/c/6ae8880d-04dc-83ee-981a-633ac3e89c88. Ten images this round.
1. S1-07/07b: redrawn just behind the far rail, mid-bed, rail and blanket across the bottom ~40%, visible figure (head to thighs) about 40-45% of the frame; window left, open door right to a corridor with a closed far door; no chair, no TV; handset removed from the rail (empty clip, it is in her hand). Face careless (level lazy brows, half lids, mouth open), phone LEFT, palm-down flick RIGHT. 07b: eyes on phone, mouth closed, right hand down; figure pasted onto the 07 room. His head still tilts lower in 07b: use a 3-4 frame dissolve at the swap. 07b brows read slightly tired, not knitted. New mouth set in mouths/v2 (face box 450,470-650,670 of S1-07).
2. S1-04b-2: her hand loose curl, all fingers bent, falling; his fingertips just clear. PASS.
3. Insert keys 04b-1/2/3, 05, 06 re-composited with tight hand (+handset/cord) masks over S1-04; where S1-04's hand was, the clean INS-plate wall is used and the rail is tiled from S1-04. Bottles, lamp, posts: zero difference vs S1-04. No ghosts.
4. S1-06: his fingertips on the white body; orange button uncovered; one coiled cord. PASS.
5. S1-08a/08/09/blink: lower face redrawn through a grey-masked grid (no mistake uploaded): picture-left smile line gone, cheek smooth, corner clearly lower with a small gap; brows and eyes untouched (outside the mask). Cord: the left-end loop replaced by a plain handset end; single coiled cord. Same mouth-region fix carried to 09 and the blink.
6. S1-03: eyes and brows redrawn (masked) in the S1-07 face design, glancing down-left to the hands, brows level-raised.
7. Safe zone S1-08a..09-blink: shifted up 96 px (blanket below the hand stretched to fill), hand now ends at ~78%. Crop windows: S1-03a/S1-03 use x 30-894 (review 9); all others centre x 80-944.
Not done: A1 window figures, hair/blanket colour drift, veined hand smoothing, clip shape (low items).

## Round 4: in-betweens (2026-11-02)

Handset flip fixed: cord now leaves the wrist end in S1-08a/08/09/09-blink (grey-masked hand crops, chat https://chatgpt.com/c/6ae88feb-af7c-83ee-9ecf-086307c6201e; change confined to x 673-1023, y 1047-1270; originals in final/tmp/pre-cordfix/). In-betweens for every moving part are in `art/anim/` (see ANIM-NOTES.md); the old `final/inbetween/` grids are superseded (they no longer matched the re-pasted keys).
