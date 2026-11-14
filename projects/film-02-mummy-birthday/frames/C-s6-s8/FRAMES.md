# Block C frames (S6, S7, S8): final (2026-11-14 16:19)

All kept frames are checked at full size against DETAILS.md and EXPRESSION-ARC.md (feeling named at phone size,
dose, no tears, no smiles after S3-05 except S7-02 at the game, hands counted). Superseded versions are deleted.

| file | cut, what it is | status |
|---|---|---|
| S6-01 | wide, room light on, her back at the switch, barefoot, no ornaments | PASS |
| S6-01-b | same framing, light off (moonlight, warm line under the door) | PASS (framing matches S6-01) |
| S6-02 | wide, lying small in the bed, quiet lonely face, maroon phone by her hand | PASS (edit drifted wider: the door is in frame) |
| S6-03 | pillow height, phone lit, softly sad tender longing, braid, no ornaments, maroon phone | PASS, new per Sourabh's note (inner brows lifted, smooth forehead, soft mouth). One state: the old hope/dip pair is rejected; builder can do a small lid drop if a second state is wanted |
| S6-04-hand | S6-04: her hand holds the maroon phone naturally (thumb on the left edge, four fingers behind), phone small, pillow and dark moonlit room around, lavender sleeve with lace cuff, no jewellery, screen drawn blank (builder warps our 10:45 lock screen with the class 2 photo into it) | PASS (2026-11-14 redo after Sourabh: old phone shots were huge with the thumb across the screen) |
| S6-05-touch | END pose: same shot, only the thumb on the screen (fresh pose edit of the clean S6-04-hand master; Codex drifted the frame a little, so only its hand is used, via S6-05-ib-end-full) | PASS. S6-05-rej / S6-05-b-rej: rejected, do not use |
| S6-05-ib-01..06, S6-05-ib-end-full | the thumb's path from the phone edge to his cheek: pose sheet S6-05-ib-sheet (fresh session, refs = the two clean crops S6-05-ib-start/end), then one in-place thumb edit of the master per in-between (ib/edit-NN, guide ib/guide-NN), all pasted onto S6-04-hand with ONE fixed mask (ib/fixed-mask.npy): the room, phone and wrist never move | PASS, checked at full size (no ghost, no seam at the wrist) |
| S6-06 | close, softly sad, held in, dry eyes, no ornaments | PASS (soft-sad edit of the approved frame) |
| S6-06-fix | S6-06 with the phone back at the bottom edge recoloured from black to her maroon cover (local recolour of those pixels only, nothing else changed) | PASS |
| S6-07 | high wide from the door corner, numb sad face, eyes open, maroon phone dark | PASS |
| S7-01 | over his left shoulder, blank monitor (HTML game), domed thali cover + water tumbler + his phone at left | PASS |
| S7-02 | low, small closed-mouth grin at the game, headphones on, gold eye picture-left | PASS (S7-04 was drawn from the earlier version: paste its eyes and mouth onto S7-02) |
| S7-03 / S7-03-b | top: phone + covered thali + tumbler, finger above / tapping | PASS |
| S7-04 | grin stops, mouth slightly open, eyes still | PASS (shock) |
| S7-05 / -b / -c | side: hands on cups / half down / at the neck, hands on thighs; domed thali + tumbler | PASS (near eye brown, his left eye; -b: far hand hidden behind his head, occluded not missing) |
| S7-06..09 | grey echoes | reuse other blocks (skipped) |
| S7-10 | eyes drop to the covered thali, guilt (inner brows up), dry, two hands, near eye brown | PASS |
| S7-11 | top: his left hand on the domed cover, tumbler, phone | PASS |
| S7-11-b | cover lifted: cold thali, two rotis, dal, sabzi, kheer katori, exactly two kaju katli, tumbler | PASS |
| S7-12 | high front close, guilt (inner brows up and together), dry, eyes down at the food | PASS |
| S7-12-b | swallow, same guilty face | PASS (neck tendons a touch strong; paste mouth/throat only) |
| S7-13 | wider, hands rising, heavy guilt, dry, headphones at neck | PASS (two hands) |
| S7-13-b | both hands on his head, guilt, two hands | PASS on pose. KNOWN: the edit drifted the camera a little vs S7-13 (chair angle); KEY in-betweens need alignment |
| S8-01 | clock dial, no hands (HTML hands at 11:05), warm lamp light from the left | PASS |
| S8-02 | across the dark hall to her door; white box with red string + wilted gajra on the dining table | PASS |
| S8-03 | him in his doorway, eyes screen left, guilt with resolve, headphones at neck; box + gajra behind | PASS |
| S8-03-b | blink | PASS (use the eyes only, pasted on S8-03) |
| S8-04 | HA night drawn from block A's S1-01 framing: empty sofa with a dented cushion, one lamp far left, box + wilted gajra on the table, him barefoot in his blue doorway at the right edge, headphones at neck, looking left | PASS (the rhyme frame matches S1-01) |

No mouth sheets: nobody talks on screen in this block.

Nothing left in this block.


## QA-rough1 round (2026-11-14, fresh sessions, clean refs only; self-check = continuity-check Q1 to Q10)

| file | cut, what it is | status |
|---|---|---|
| S6-04-v2 | S6-04 master: closer, phone ~75 % of frame height in her RIGHT hand (thumb on the left edge, fingers behind), lace sleeve, bare wrist, pillow and moonlit room soft behind, screen drawn blank | PASS (Q1-8). Builder warps the posted reel's lettered class 2 photo (class2-photo-lettered.png, from the old reel's make_photo.py) into it |
| S6-05-v2-end, ib2/edit-01..06, S6-05-ib2-01..06, S6-05-ib2-end-full | S6-05: thumb leaves the edge and rests on his cheek; pose sheet ib2/sheet.png (fresh session, refs = clean crops ib2/start, ib2/end), one in-place thumb edit of the master per in-between, all pasted with ONE fixed mask (ib2/fixed-mask.npy) | PASS (Q7, Q9 no ghost after the mask was grown, Q10 outside the mask = master) |
| S7-03-v2, S7-03-v2-tap, S7-03-v2-tap-full | S7-03: BARE forearm (short-sleeve tee), finger over / tapping the phone; tap pasted on the master with one fixed mask | PASS. Refs were a crop with no sleeve + lead-sheet-C |
| S7-04-mid(-full), S7-04-shock(-full) | S7-04 states after the S7-02 grin freezes: hands rising, eyes widening; then eyes wide, mouth open, both hands on the ear cups; edits of S7-02, one fixed mask (S7-04-mask.npy), head registered within 1 px | PASS |
| S7-11-v2, S7-11-v2-lift, S7-11-v2-lift-full | S7-11: BARE forearm, left hand on the knob; lifted: cold thali, two rotis, dal, sabzi, kheer, exactly two kaju katli, tumbler, phone; lift pasted with one fixed mask stopping before the tumbler | PASS |
| S8-03-v3, S8-03-v3-blink | S8-03: eyes level on HER door (screen left), brows UP at the inner ends, lips pressed (EXPRESSION-ARC); blink = eyes only | PASS. v2 rejected (brows pulled down, read stern) |
| S6-02-v2 | S6-02 fresh: same room and camera as S6-01, her lying small in the bed, her maroon phone face up by her hand with a moonlit sheen (readable in the wide), no ornaments; BODY/LEVELS in the prompt | PASS (Q1-8) |
| S8-04-norangoli | S8-04 with the rangoli by the front door removed (in-place edit, only that area pasted back) | PASS |

Superseded by the rows above (do not use): S6-02, S6-04-hand, S6-05-touch, S6-05-ib-*, ib/, S7-03, S7-03-b, S7-04, S7-11, S7-11-b,
S8-03, S8-03-b, S8-03-v2, S8-04, S8-04-fix (raw edit). Kept on disk for the orchestrator to delete or push.
