# Scene 4 art map (one line per frame: source, uploads, who holds what, pass or fail)

Chat: https://chatgpt.com/c/6aeb8917-7798-83ee-a169-04a8ba18bd6b (account qyg7uh8ij, Plus). Plan `DIRECTOR-S4.md` section 9. ChatGPT now returns 941x1672 single images, already 9:16.

| Frame | Source | Uploads | Holds | Result |
|---|---|---|---|---|
| C-A | R1b-C-A.png (R1-C-A rejected: face 47% of width, old, wild hair) | head-mummy, cell3, room-close; retry head-mummy | right arm curled under blanket, left hand under blanket | PASS: face about 26% of width; a white remote-like object on the side table |
| C-B | R2-C-B.png | R1b | left hand at lips, tablet pinched between thumb and first finger | PASS |
| C-C | R3-C-C.png | R1b | no hand near face | PASS: eyes shut even, brows up; throat line faint |
| T-dry | R4b-T-dry.png (R4 rejected: glass and strip stood on the plate, strip low) | tray-strip | no people; glass empty on bare wood, strip with one empty pocket | PASS |
| M-glass | R5f-M-glass.png = R5 + s4_fix_r5.py (tablet moved from the glass foot to her palm, inside of the glass repainted dry) | medium-base | left hand cupped on blanket, tablet in cup; button beside the fingers, not the thumb; glass upright, empty | PASS after local fix |
| M-strain | R7-M-strain.png | R5f | left hand a fist beside the button, tablet hidden; glass upright, empty | PASS |
| N4-05 M-look | no drawing: R5f with R7's fist pasted (coordinator: no R6); eyes are M-glass's | none | fist beside the button | PASS; her eyes stay on the glass line, not past the rail |
| M-call | local: R7 plate, S3-10a head, graded; mouths video-lip/mouths/N4-10-M-call | none | fist beside the button | check at G4 |
| O-night | R8-O-night.png + s4_shoulder.py (blue halo and dark door frame from the lifted patch repainted, night grade) | shoulder-base | left hand cupped palm up, tablet on palm, thumb tip beside the cap; door empty | PASS, G3 ok: thumb reaches the cap with the wrist fixed |
| O-press 1, 2 | R9-O-press.png cells on the O-night plate (s4_shoulder.py) | sheet-press (R8 crop) | fist shut over the tablet, thumb on the cap, then pressing it down | PASS; the button sits about 15 px off between O-night and the poses, under the crossfade |
| Plate-night | R10-Plate-night.png, graded (s4_plate.py) | plate-base, plug-tile x4 | no hands; plug on the tile, cord continuous, charger covers the socket, free cable | PASS |
| F-rest | v3: R11c feet + R11d top band (her head, shoulders, blanket at the chest), graded (s4_feet.py). Upload F-head-mask had the old covered zone greyed. Old in chatgpt/s4-keys/rejects | night-ref; F-head-mask, F-head-ref | bare feet: good left foot picture-right upright, dead right foot picture-left fallen outward; head on pillow, droop picture-left | PASS at phone size |
| F-push | v3: F-rest with only the good foot zone from R12b | R11c | good foot toes curled, heel digging, sheet creased; dead foot and head identical | PASS |
| C-E | R13f-C-E.png = R13 + s4_tear.py; dry twin R13d. ChatGPT's line was too faint for G5, one line drawn on its path; head moved up 72 px, shifted back by ECC | R1b | no hands; eyes to the door, chin dimpled | PASS, G5 reads at zoom 1.30 at phone size |
| C-F | R14-C-F.png, tear line from s4_tear.py | R13f, cell1 | no hands; mouth open with a hint of teeth, sheet covers it | PASS: closed mouth from sheet B baked on the plate, no teeth |
| C-G | R15-C-G.png, tear line from s4_tear.py | R13f | no hands; brows up, softer | PASS |
| C-H | R16-C-H.png, tear line from s4_tear.py | R13f | no hands; eyes wide, lips apart | PASS; eyes lean a touch toward fright at full size |
| C-I | R17-C-I.png, tear line from s4_tear.py | R13f, cell5 | no hands; small closed smile, brows still up, wet | PASS |
| N4-01 | local, s4_night.py: S2-05bF, G, H -> N4-01-day, N4-01-night, N4-01G-, N4-01H- (water out, pocket, hall dark, wedge). Window from pats/window-old, the same drawing with dark glass, so registered by construction, instead of warping S3-07b's panes | none | hands at chest | PASS |
| N4-12 | local, s4_wide.py from S3-07b: phone, wet patch, glass inside, pocket, hall, mouth | none | hand on blanket by the button | PASS at phone size; phone patch is a soft smear at full size |
| Sheet A | RA-sheet-A.png, s4_mouths.py -> video-lip/mouths/N4-11-C-E: closed, press, aa, ee, tremble, blink (eyes only); paste on C-E-dry before 25.60, patches carry no tear | sheet-A (R13d crop x6) | no hands | PASS, strip checked |
| Sheet B+C | RBC-sheet.png -> video-lip/mouths/N4-11-C-F: closed, aa, ee, ai; N4-11-C-G: closed, ee, ai, oo | sheet-BC (R14 with the mouth masked grey, R15) | no hands | PASS, no teeth, crops about 435 px per cell |

Numbers (luma p5, median): N4-01 35, 104; N4-02/05/08 30, 108; N4-10 31, 108; N4-03 55, 91; N4-04 31, 103; N4-06 46, 94; N4-07 96, 112; N4-11 frames 32 to 40, 106 to 107, face median 160 to 167; N4-12 31, 97.
Head in all C frames within 3 px of C-A after alignment (R13 family came back 72 px high, shifted back). Windows: `board/ekonte/N4-C-windows.png`, `build/fall/s4/C-windows.json`.
Bindi: ChatGPT drew it red; turned black on every N4 frame to match Scenes 1 to 3.
C frames: metal headboard with bars behind her and a white remote on the side table are not in the room frames (N4-01, MEDIUM, wide); crossed under the N4-10 to C-B dissolve.

## v5 (DIRECTOR-S4.md section 9, 2026-11-05), same chat, supersedes the rows above where they differ
| Frame | Source | Uploads | Holds | Result |
|---|---|---|---|---|
| N4-PEAK, N4-PEAK-dry | local, s4_peak.py: C-E (+ dry) + tremble. Checked against D3 film 80.50 | none | no hands | PASS |
| Set N4-PEAK | video-lip/mouths/N4-PEAK: closed, press, aa, ee cut to a lips ellipse above y 1290 (jaw zone diff 0.0 on all four); blink, blink-wet, squeeze-wet, smile (C-I mouth 55%), smile-lids (50%), hand | none | | PASS |
| Smile test | local, s4_smile.py -> N4-PEAK-smile | none | | PASS at 1/8: sad first, chin dimple kept; F2 not ordered |
| P-tablet | V1-P-tablet.png, hand layer only (s4_ptablet.py), diff box x 753 to 1403, y 1168 to 1653 | PEAK-dry, hand-cb | left hand at lips, tablet between thumb and first finger | PASS |
| H-glass | V2-H-glass.png, head on M-strain room, M-glass hand (s4_home.py) | head-mask-glass | cupped hand, tablet | PASS; head rolled down, reads at phone size |
| H-start | local, M-glass head on M-strain, fist | none | fist | PASS |
| H-rail | V3b-H-rail.png (V3 rejected: side profile, level, off the pillow) | head-mask-rail x2 | fist | PASS; close to H-glass, eyes low right. Local blink video-lip/blinks/N4-H-rail |
| H-door | V5-H-door.png, F1 ordered: irises alone (N4-H-door test) were limited and the head read toward us. Local mouths video-lip/mouths/N4-H-door: closed, slight, open | head-mask-door | fist | PASS at phone size; face slimmer and younger than the others |
| G-view | V4-G-view.png, rolled 3 degrees, 1.09 scale, graded (s4_local5.py) | strip, tray-blanket | no people; glass empty, strip one empty pocket | PASS, reads empty at phone size; T-dry cut-in not needed |
| N4-02 | local, s4_insert.py: N4-02-adapter, N4-02-out, N4-02-charger; one outlet; charger turned over so its cable hangs as in Plate-night; plug light dark | none | man's hand on S3-05b | PASS |
| N4-15-door | O-night crop, door frame top and left redrawn, blue floor warmed | none | | PASS |
| N4-01-closed-day, -night | H head patches on the corrected plates | none | | PASS |
