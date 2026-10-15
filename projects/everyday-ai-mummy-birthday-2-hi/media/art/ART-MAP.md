# Art map (Mummy ka birthday, part 2)

Part 1 art (reference only) is in `projects/everyday-ai-mummy-birthday-hi/media/art/` (P1). Every `*-hd.png` and every
mouth set is derived and not in git. Rebuild:

```bash
A=projects/everyday-ai-mummy-birthday-2-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/p2-gridA.png $A p2s1-a-talk p2s1-b-talk p2s1-c-talk p2s1-pillow
$py scripts/crop_grid.py $A/p2-gridB.png $A p2s1-hall-up0 p2s1-hall-up p2s1-sit-dark p2s1-phone-ins   # hall-up0 not kept
scripts/upscale_art.sh $A/p2s1-{a-talk,b-talk,c-talk,pillow,hall-up,sit-dark,phone-ins}.png
# single edits (Version B method, edits/fitpaste.py: fit by mean abs diff on the crop border, feathered paste)
$py $A/edits/fitpaste.py paste $A/p2s1-c-talk-hd.png $A/edits/p2s1-c-drop-raw1.png 450 501 649 $A/p2s1-c-drop-hd.png 9 ellipse 625 745 895 1018
$py $A/edits/fitpaste.py paste $A/p2s1-hall-up-hd.png $A/edits/p2s1-hall-down-raw2.png 440 550 1000 $A/p2s1-hall-down-hd.png 10 poly 720,610 1000,610 1000,800 1090,830 1090,1070 890,1070 860,950 740,880 700,750
# mouths
$py scripts/align_mouths.py crop $A/p2s1-a-talk-hd.png 230 740 380 $A/mouths/p2s1-a-talk
$py scripts/align_mouths.py cut  $A/mouths/p2s1-a-talk $A/mouths/p2s1-a-talk/grid.png 212 256
$py scripts/align_mouths.py crop $A/p2s1-b-talk-hd.png 300 840 340 $A/mouths/p2s1-b-talk
$py scripts/align_mouths.py cut  $A/mouths/p2s1-b-talk $A/mouths/p2s1-b-talk/grid.png 191 242
$py scripts/align_mouths.py crop $A/p2s1-c-talk-hd.png 580 690 340 $A/mouths/p2s1-c-talk
$py scripts/align_mouths.py cut  $A/mouths/p2s1-c-talk $A/mouths/p2s1-c-talk/grid.png 174 242
```

Contact sheet of every new hd panel: `contact-new.jpg`.

## S1 (2026-10-05)

Chats (fresh, Sourabh's Chrome):
- Grid A, the c-drop edit and all three mouth grids: https://chatgpt.com/c/6ac37e1f-bb7c-83e8-a392-1393300669b3
  First message uploaded `brand/characters/mummy-beta-sheet.png`, `home-night-sheet.png`, P1 `s6a-bed-sad.png`,
  `s6a-switch.png`, `s6a-dark.png`, with the S1 storyboard style wrapper (night, her room) verbatim.
- Grid B and the hall-down edit: https://chatgpt.com/c/6ac37f28-6eb8-83e8-846e-33f1f715fd24
  Uploaded `mummy-beta-sheet.png`, `home-night-sheet.png`, P1 `s8a-door.png`, `s7a-freeze.png`, `s6a-dark.png`,
  wrapper with the grid 2 hall line and his look (headphones round the neck).

| Grid slot | Panel | hd size | Notes |
|---|---|---|---|
| A TL | `p2s1-a-talk` (TALKING) | 1440x2552 | sits up against the headboard, phone up at chest in her right hand (dark back to us), polite closed smile, brows a little up; three-quarter from the bed foot, lamp right, wardrobe and door with the warm line behind. She is about 40 percent of the height, face about 28 percent in from the left. White gutter sliver on the RIGHT edge: start pushes at 1.03. A hint of teeth in the closed smile: keep `mouth0` on whenever she is not talking |
| A TR | `p2s1-b-talk` (TALKING) | 1440x2557 | window-side angle, left hand draws the braid forward, phone low in the right hand at the waist (dark back), head tilted, eyes down, small closed smile; door with warm line, wardrobe, window behind. No gutter |
| A BL | `p2s1-c-talk` (TALKING) | 1440x2595 | frontal from the bed foot, phone in both hands in her lap (dark back), amber glow on her face, tender smile, eyes down; window right, lamp left, quilt foreground. Gutter sliver RIGHT edge |
| A BR | `p2s1-pillow` (INSERT) | 1440x2601 | right hand (gold bangles, lavender sleeve) pressing the phone face down on the floral pillow, amber glow leaking at the phone's edges, braid end at the right edge. Four fingers on the phone back, thumb tucked at its side. No gutter |
| B TL | (not kept) | | `p2s1-hall-up0`: he was about 67 percent of the panel height (over half). Deleted |
| B TR | `p2s1-hall-up` | 1440x2557 | KEPT as the hall pose. Side-on down the hall, about 46 percent of the height, full body; loose fist raised at the door, eyes wide; warm line under her door lighting the tiles; his room door glowing blue far behind. Headphones round his neck, one ear visible and normal. Gutter sliver LEFT edge |
| B BL | `p2s1-sit-dark` (SPARE) | 1440x2592 | she sits small in the dark, hands in lap, phone face down on the bed, warm line under the door. No gutter |
| B BR | `p2s1-phone-ins` (SPARE) | 1440x2598 | her hand holds the phone, screen to the viewer, blank pale glow, thumb on the lower screen edge. Gutter sliver LEFT edge |

Single edits (Version B method: square crop of the hd panel resized to 1024 uploaded, edit, fit back, feathered paste;
everything outside the mask is pixel-identical to the base, checked by diff):

| File | From | Notes |
|---|---|---|
| `p2s1-c-drop-hd.png` | `p2s1-c-talk-hd` | Face only: smile gone, lips pressed flat, chin tight, brows up and together, eyes still down on the phone. No tears, no cheek dots (checked at full size). Upload crop 450,500 size 650 (`edits/c-talk-crop-450-500-650.png`); edit `edits/p2s1-c-drop-raw1.png` (first try) fits at 649 px placed 450,501 (mad 3.4). Pasted ellipse 625,745 to 895,1018, blur 9; changed box 606,730 to 908,1033, rest pixel-identical. Mouth changed: c-talk mouth set does not apply (still) |
| `p2s1-hall-down-hd.png` | `p2s1-hall-up-hd` | Raised arm down (hidden behind his body), head lowered, eyes down, sad. Upload crop 440,550 size 1000 (`edits/hall-up-crop-440-550-1000.png`). Try 1 turned his whole body (deleted). Try 2 (`edits/p2s1-hall-down-raw2.png`) fits at 1000 px placed 440,550 (mad 7.4); its legs and near arm also drifted, so only the head, shoulder and raised-arm area is pasted: polygon 720,610 1000,610 1000,800 1090,830 1090,1070 890,1070 860,950 740,880 700,750, blur 10; changed box 681,588 to 1110,1090. Door, warm line, legs, near arm and the whole hall pixel-identical: a 50 percent blend ghosts only the head and the raised arm |
| `p2s1-hall-down-clean-hd.png` | `p2s1-hall-down-hd` | USED in S1 (review 3). The pasted wall strip right of his shirt (hd x 882 to 952, above y 1072) was a few levels lighter than the wall under the paste, with a faint curve at y 1048 to 1065 (a light dash on screen). That strip is blended into the original wall colour (row 1080, same x), smoothstep over y 960 to 1072, 4 px feather off the shirt outline. Then the soft grey sleeve-hem smudge on the wall (hd x 880 to 903, y 1042 to 1062, the reviewer's light dash) cloned over with the wall colour of x 904 to 911 in the same row, 2.5 px feather off the outline. Everything else identical to hall-down. |

Mouth sets (`mouths/<panel>/mouth0..3.png`, RGBA, face-box size; `check.png` checked; box = x y size on the 1440 hd
panel; mouth centre in face.png px). Overlay in a 1080x1920 frame at scale 1: s = 1080/1440 = 0.75,
off = (H*s - 1920)/2, left = x*s, top = y*s - off, size = size*s:

| Panel | Expression kept | Face box (hd) | Mouth centre | H | off | left, top, size (1080x1920) |
|---|---|---|---|---|---|---|
| `p2s1-a-talk` | bright polite smile, sad heavy eyes, brows up | 230 740 380 | 212 256 | 2552 | -3.00 | 172.5, 558.0, 285.0 |
| `p2s1-b-talk` | small closed smile, head tilted, eyes down | 300 840 340 | 191 242 | 2557 | -1.12 | 225.0, 631.1, 255.0 |
| `p2s1-c-talk` | tender mothering smile, eyes down | 580 690 340 | 174 242 | 2595 | 13.12 | 435.0, 504.4, 255.0 |

Note: a-talk and b-talk are slightly shorter than 1920 at s = 0.75 (negative off): the builder's cover fit or the 1.03
start push hides it; place the mouth inside the same `.kb` layer as the panel so it moves with it.

Phone screens: every S1 panel shows the dark back of the phone (no screen to composite) except the spare
`p2s1-phone-ins` (blank pale screen facing the viewer; no mask made). The S1 storyboard's frame 0 uses P1 `s6a-thumb`.

### S1 lie-face redo (talk2, 2026-10-05)

Claude's check: a-talk and b-talk read as a happy, cheeky smile. Redone as a FORCED closed-mouth smile with sad eyes (brows
up in the middle, eyes not crinkled, looking down or away, no tears or shine dots); c-talk tender with the same sad eyes.
Chat (fresh): https://chatgpt.com/c/6ac39964-c260-83e8-a37b-50765d3646c4 (the three face edits, the three mouth grids,
the c-drop2 edit; each message uploaded only its own crop). Version B: outside each ellipse pixel-identical to the base.
Old vs new face crops at full size: `check/p2s1-{a,b,c}-talk2-vs-old.jpg`, `check/p2s1-c-drop2-vs-old.jpg` (old drop,
talk2, new drop).

| File | From | Notes |
|---|---|---|
| `p2s1-a-talk2-hd.png` | `p2s1-a-talk-hd` | Upload `edits/a-talk-face-150-650-550.png`; edit `edits/p2s1-a-talk2-raw1.png` (first try) fits at 550 placed 150,650 (mad 2.3). Pasted ellipse 255,785 to 565,1100, blur 10; changed box 234,766 to 578,1120. Jaw line redrawn slightly, so the ellipse takes the whole face to the chin |
| `p2s1-b-talk2-hd.png` | `p2s1-b-talk-hd` | Upload `edits/b-talk-face-220-760-500.png`; edit `edits/p2s1-b-talk2-raw1.png` (first try) fits at 487 placed 219,763 (mad 4.7). Pasted ellipse 330,840 to 650,1165 (face, near ear and earring), blur 12; changed box 312,821 to 678,1185. Eyes now open, looking down |
| `p2s1-c-talk2-hd.png` | `p2s1-c-talk-hd` | Upload `edits/c-talk-face-500-600-500.png`; edit `edits/p2s1-c-talk2-raw1.png` (first try) fits at 503 placed 498,602 (mad 4.1). Pasted ellipse 585,712 to 905,1030, blur 10; changed box 569,698 to 926,1048 |
| `p2s1-c-drop2-hd.png` | `p2s1-c-talk2-hd` | REPLACES `p2s1-c-drop` for use with c-talk2 (the old drop has c-talk's head shape, so a swap from c-talk2 would jump the jaw). Upload `edits/c-talk2-crop-450-500-650.png`; edit `edits/p2s1-c-drop2-raw1.png` (first try) fits at 651 placed 449,514 (mad 3.2). Pasted ellipse 590,715 to 900,1030, blur 10; changed box 574,699 to 920,1046. Lips pressed flat, brows up, eyes down, no tears. The old c-drop cheek-softening ellipses in `make_s1.py` were tuned to the old drop: re-check |

```bash
$py $A/edits/fitpaste.py paste $A/p2s1-a-talk-hd.png $A/edits/p2s1-a-talk2-raw1.png 150 650 550 $A/p2s1-a-talk2-hd.png 10 ellipse 255 785 565 1100
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk-hd.png $A/edits/p2s1-b-talk2-raw1.png 219 763 487 $A/p2s1-b-talk2-hd.png 12 ellipse 330 840 650 1165
$py $A/edits/fitpaste.py paste $A/p2s1-c-talk-hd.png $A/edits/p2s1-c-talk2-raw1.png 498 602 503 $A/p2s1-c-talk2-hd.png 10 ellipse 585 712 905 1030
$py $A/edits/fitpaste.py paste $A/p2s1-c-talk2-hd.png $A/edits/p2s1-c-drop2-raw1.png 449 514 651 $A/p2s1-c-drop2-hd.png 10 ellipse 590 715 900 1030
$py scripts/align_mouths.py crop $A/p2s1-a-talk2-hd.png 230 740 380 $A/mouths/p2s1-a-talk2
$py scripts/align_mouths.py cut  $A/mouths/p2s1-a-talk2 $A/mouths/p2s1-a-talk2/grid.png 205 262
$py scripts/align_mouths.py crop $A/p2s1-b-talk2-hd.png 300 840 340 $A/mouths/p2s1-b-talk2
$py scripts/align_mouths.py cut  $A/mouths/p2s1-b-talk2 $A/mouths/p2s1-b-talk2/grid.png 191 249
$py scripts/align_mouths.py crop $A/p2s1-c-talk2-hd.png 580 690 340 $A/mouths/p2s1-c-talk2
$py scripts/align_mouths.py cut  $A/mouths/p2s1-c-talk2 $A/mouths/p2s1-c-talk2/grid.png 170 259
```

Mouth sets `mouths/p2s1-{a,b,c}-talk2/` (each grid: closed forced smile, slightly open, open, wide; eyes kept sad in all
four; `check.png` checked). Face boxes are the SAME as the talk sets, so the 1080x1920 overlay left, top and size are
unchanged (a 172.5, 558.0, 285.0; b 225.0, 631.1, 255.0; c 435.0, 504.4, 255.0). New mouth centres (face px): a 205,262
(was 212,256), b 191,249 (was 191,242), c 170,259 (was 174,242). Cut fit errors: a 6.8 to 8.5, b 8.6 to 9.5, c 11.7 to
12.1. The c-shot mouth remap (2 to 1) and the g-shot "S" tweak in `make_s1.py` need re-checking against these mouths.

## S2 and S3 (2026-10-05)

Contact sheet: `contact-s2s3.jpg`. Every panel 1440 wide. No mouth sets (nobody speaks). Edits use the Version B method
with `edits/fitpaste.py` (outside each mask the result is pixel-identical to its base).

Chats (fresh, Sourabh's Chrome):
- Grid C, C2 and the S2 edits: https://chatgpt.com/c/6ac38737-a510-83ee-879c-0144803b86df . First message uploaded
  `mummy-beta-sheet.png`, `home-night-sheet.png`, P1 `s7a-freeze.png`, `edits/ref-s7a-game-b.png` (P1 `s7a-game-b.png`
  resized to 1672 px for the 10 MB upload limit), P1 `s7b-guilt2.png`, `p2-gridB.png`, with the S2 storyboard style
  wrapper and the grid C wrapper verbatim.
- Grid D, D2 and the S3 edits: https://chatgpt.com/c/6ac38ac6-a528-83ee-858c-5f7ef1c82814 . Uploaded the two sheets,
  P1 `s7a-freeze.png`, `p2-gridB.png` (corridor = its top-right panel).
- Grid E: https://chatgpt.com/c/6ac390c0-a8b0-83ec-ad21-eb3e41e6f80d . Uploaded the two sheets, P1 `s7a-freeze.png`,
  `p2-gridD.png` and `p2-gridD2.png` (almirah and contents to match).

| Grid slot | Panel | hd size | Notes |
|---|---|---|---|
| C TL | `p2s2-walk` | 1440x2554 | just in through his door, head down, about 42 percent tall; monitor pale blue at the right edge (screen mask below). Desk lamp on, warm wall: "low" reads as a small lamp, the room is still dark blue |
| C TR, C BL | (not kept) | | first switch was 72 percent tall; first reflect had his real shoulder filling the left half. Redrawn in C2 |
| C BR | `p2s2-door-look` (edited) | 1440x2601 | stands by the desk, about 50 percent tall. Grid head looked screen-left (away from the door), so a head edit turns it over his left shoulder to the open doorway behind him (see edits). Gutter sliver LEFT |
| C2 TL | `p2s2-switch` | 1440x2549 | bends at the desk without sitting, finger on the round power button of the PC tower, about 45 percent tall; monitor pale blue. Gutter sliver RIGHT |
| C2 BR | `p2s2-reflect` | 1440x2606 | over-shoulder insert: only his hair and a bit of shoulder in the bottom-left corner; black glass with his dim reflection looking back (eyes readable, brows up, lips pressed); desk, CLOSED dome, phone face down. Reflection about a third of the panel. No mask needed: the reflection is drawn |
| C2 TR, C2 BL | (not kept) | | spare versions, deleted |
| D TR | `p2s3-boxes` | 1440x2560 | the two identical maroon boxes with blank slips, his hand on the saree stack at the left, slips fully visible. Gutter sliver LEFT |
| D BR | `p2s3-door-ajar` | 1440x2606 | wide hall from beside her door (her door edge and warm line near right), his door far down almost shut, his hand and a sliver of face in the gap, almirah closed between. Gutter sliver LEFT. Note: the art draws a faint WARM line under his door here; the door-shut edit makes it cool |
| D TL, D BL | (not kept) | | alm-open and take were about 58 percent tall. Redrawn in D2 |
| D2 TL | `p2s3-alm-open` | 1440x2557 | about 39 percent tall, almirah door open toward us, left hand high on the door edge, right hand on the chrome handle, head turned to her door (warm line right). Gutter sliver RIGHT |
| D2 BL | `p2s3-take` (edited) | 1440x2601 | about 43 percent tall, his box against his chest with cards, gift paper, ribbon, pen tin and the phone on the lid; the other box on the bottom shelf. The grid drew a flashlight: edited to his phone (see edits). Gutter slivers RIGHT and TOP |
| D2 TR, D2 BR | (not kept) | | spare versions, deleted |
| E TL | `p2s3-torch` | 1440x2564 | crouched at the open almirah, phone in his right hand with the torch lit at its top edge toward the shelf, left hand on the middle shelf; about 47 percent tall; a warm door line at the far end of the hall at the left |
| E TR | `p2s3-ins-cards` | 1440x2575 | red and gold wedding cards in a rubber band, his fingers lift the corner; no writing (ornament only). Gutter sliver LEFT |
| E BL | `p2s3-ins-paper` | 1440x2583 | flat-pressed flower-pattern gift paper, fingertips slide the top sheet |
| E BR | `p2s3-ins-bags` | 1440x2594 | folded polythene bags in a row (folded wedges rather than neat triangles), his hand pushes past; no print |

Single edits:

| File | From | Notes |
|---|---|---|
| `p2s2-reflect-down-hd.png` | `p2s2-reflect-hd` | Reflected face only: eyes down, head lower, lips pressed. Upload crop 400,450 size 800 (`edits/reflect-crop-400-450-800.png`); edit `edits/p2s2-reflect-down-raw1.png` (first try) fits at 801 px placed 399,450 (mad 2.3). Pasted ellipse 540,620 to 1090,1230, blur 12; changed box 521,606 to 1104,1248. Dome, phone, desk, monitor frame pixel-identical |
| `p2s2-door-look-hd.png` | grid C BR (kept as `edits/p2s2-door-look-orig-hd.png`) | Head turned over his left shoulder toward the open doorway (screen right), brows together, lips parted. Upload crop 250,450 size 700; edit `edits/p2s2-door-look-raw1.png` (first try) fits at 700 px placed 250,459 (mad 4.2). Pasted ellipse 420,590 to 752,905, blur 8 (a smaller oval left a ghost of the old hair) |
| `p2s3-take-hd.png` | grid D2 BL (kept as `edits/p2s3-take-orig-hd.png`) | Flashlight on the lid replaced by his smartphone, dark back up, torch LED lit, same beam. Upload crop 500,750 size 600; edit `edits/p2s3-take-phone-raw1.png` fits at 600 px placed 500,750 (mad 3.1). Pasted polygon 620,955 985,955 995,1080 990,1345 760,1345 745,1080 620,1080, blur 8 |
| `p2s3-alm-palm-hd.png` | `p2s3-alm-open-hd` | Almirah CLOSED, left palm flat on the door, right hand on the handle. Pass 1: upload crop 140,420 size 1300; edit `edits/p2s3-alm-palm-raw1.png` fits at 1301 px placed 139,434 (mad 8.6); pasted almirah polygon 815,480 1090,480 1090,1725 815,1725 plus hands polygon 730,945 870,945 870,1225 730,1225, blur 8 (`edits/p2s3-alm-palm-pass1-hd.png`). The open door's bottom corner stayed below the paste, so pass 2 cleaned the almirah foot: crop of pass 1 at 740,1300 size 500, edit `edits/p2s3-alm-palm-foot-raw2.png` fits at 500 px placed 740,1319, pasted polygon 765,1590 1112,1590 1112,1800 765,1800, blur 8. Face, body, legs, hall, her door and warm line pixel-identical to alm-open: the 0.5 s dissolve ghosts only the almirah door and his hands |
| `p2s3-door-shut-hd.png` | `p2s3-door-ajar-hd` | His far door fully shut, nobody, a thin cool blue line under it. Upload crop 300,450 size 900; edit `edits/p2s3-door-shut-raw1.png` (first try) fits at 901 px placed 299,450 (mad 3.9). Pasted polygon 568,482 842,482 842,1318 568,1318, blur 6; changed box 555,473 to 855,1331. Her door and warm line pixel-identical. The shut door's handle is drawn on the other side (reads as the shut door) |

Screen masks (white = screen, feathered 2 px; convex hull of the pale blue screen pixels; the monitor runs off the
right edge): `screens/p2s2-walk-screen-mask.png` (hd box 1336,977 to 1439,1347) and `screens/p2s2-switch-screen-mask.png`
(hd box 1304,970 to 1439,1359). These REPLACE two earlier masks of the same names (made 16:34, before these panels
existed, 2560 tall, at the wrong place).

Label slips on `p2s3-boxes-hd` (for the builder's "Neha" / "Sourabh" lettering, corners TL TR BR BL in hd px, approx):
left box 540,1445 820,1495 740,1600 448,1540; right box 1018,1548 1298,1615 1240,1730 938,1655.

```bash
$py scripts/crop_grid.py $A/p2-gridC.png  $A p2s2-walk x1 x2 p2s2-door-look   # x1, x2 not kept
$py scripts/crop_grid.py $A/p2-gridC2.png $A p2s2-switch x3 x4 p2s2-reflect
$py scripts/crop_grid.py $A/p2-gridD.png  $A x5 p2s3-boxes x6 p2s3-door-ajar
$py scripts/crop_grid.py $A/p2-gridD2.png $A p2s3-alm-open x7 p2s3-take x8
$py scripts/crop_grid.py $A/p2-gridE.png  $A p2s3-torch p2s3-ins-cards p2s3-ins-paper p2s3-ins-bags
scripts/upscale_art.sh $A/p2s2-{walk,switch,reflect,door-look}.png $A/p2s3-{boxes,door-ajar,alm-open,take,torch,ins-cards,ins-paper,ins-bags}.png
# then the edits above (fitpaste.py paste with the listed placement and masks; door-look and take paste onto their *-orig-hd copies)
```

### Later edits (2026-10-05)

| File | From | Notes |
|---|---|---|
| `p2s2-walk-step-hd.png` | `p2s2-walk-hd` | Legs and feet only, mid-step (front foot flat, five toes; back heel lifted). Chat https://chatgpt.com/c/6ac3977a-1594-83e9-84ec-1f659d5ca0a3 . Upload crop 300,1050 size 800 (`edits/walk-crop-300-1050-800.png`); edit `edits/p2s2-walk-step-raw1.png` (first try) fits at 800 px placed 300,1050 (mad 4.7). Pasted polygon 545,1225 935,1225 950,1830 520,1830, blur 8; changed box 508,1206 to 963,1847. Head, torso, arms above the hem and the room pixel-identical, so the hard swap at 0.80 s moves only the legs |
| `p2s3-ins-bags-hd.png` (REDRAWN) | `p2s3-ins-bags-v1-hd` (the old wedges, kept as the backup) | Bags now flat folded TRIANGLES (white stack, pink, blue, light purple, black; triangle faces to the camera), same shelf, pen tin, ribbon, sarees, gift box, hand and torch light. Chat (fresh): https://chatgpt.com/c/6ac39f87-e598-83ec-ba97-a61f272a65d8 . Tries 1 and 2 edited the top square (`edits/bags-crop-0-0-1440.png`): try 1 (`edits/p2s3-bags-raw1.png`) still tall wedges; try 2 (`edits/p2s3-bags-raw2.png`) right triangles but the shelf geometry moved (mad 18), so no seam-free paste. Try 3: uploaded the WHOLE panel (`edits/bags-v1-941.png`) with "the triangles from your last image"; it came back 934x1684 with the same framing (`edits/p2s3-bags-raw3.png`), upscaled with `scripts/upscale_art.sh` to 1440x2596 (2 px taller than v1). A full redraw, not a masked paste: nothing is pixel-identical to v1 (a separate insert shot, hard cut). Check: `check/p2s3-ins-bags-vs-old.jpg` |
| `p2s3-alm-lift-hd.png` | `p2s3-alm-open-hd` | Lifting the open door on its hinge: upper hand grips the door edge, lower hand cups the chrome handle from UNDERNEATH, palm up, elbow raised. Same chat as the bags. Try 1 (`edits/p2s3-alm-lift-raw1.png`, crop `edits/almopen-crop-600-600-600.png`) cut the door short and added a handle; try 2 (`edits/p2s3-alm-lift-raw2.png`, same crop) had the right pose but the crop bottom (y 1204) cut through his hands and the old handle, leaving a seam. Try 3: wider crop `edits/almopen-crop-480-680-760.png` (480,680 size 760); edit `edits/p2s3-alm-lift-raw3.png` fits at 743 placed 478,694 (mad 8.4). Pasted polygon 708,935 868,935 868,1228 615,1228 615,1100 705,1020 (arms, hands, handle), blur 8; changed box 598,915 to 888,1245. Face, head, body, legs, almirah shelves, her door and the hall pixel-identical to alm-open, so the swap moves only his arms and hands. The handle is drawn a little shorter. Check: `check/p2s3-alm-lift-vs-open.jpg` |
| `p2s2-door-look2-hd.png` (REPLACES `p2s2-door-look-hd` in S2 shot 4, review r2 fault 1) | `p2s2-door-look-hd` | Body redraw: he has turned three-quarter AWAY from camera toward the open doorway in the back wall; back of the t-shirt, curly head from behind, face in side profile looking into the dark doorway, brow knit, lips pressed (not startled). Same spot on the tiles, same height (about 50 percent). Chat (fresh): https://chatgpt.com/c/6ac3db1e-319c-83ee-bad1-1b6c9151b9f5 . Upload crop 0,560 size 1440 (`edits/doorlook2-crop-0-560-1440.png`). Try 1 (`edits/p2s2-door-look2-raw1.png`) turned him but showed only an eye; try 2 in the same chat ("turn his head a little more", `edits/p2s2-door-look2-raw2.png`) gives the profile; fits at 1440 placed 0,560 (mad 6.8). Pasted rectangle 330,600 to 800,1995, blur 10 (`edits/p2s2-door-look2-pass1-hd.png`). Pass 2 (chat https://chatgpt.com/c/6ac3dd76-e48c-83ee-9465-cc0e6a9da090, crop of pass 1 at 250,1600 size 600 `edits/doorlook2-feet-crop-250-1600-600.png`): the old slide below y 2000 removed and the rug edge made straight; edit `edits/p2s2-door-look2-feet-raw2.png` fits at 601 placed 250,1613 (mad 8.0); its rug edge sat about 30 px right of the original below, so it was shifted left by a row-wise horizontal remap (`edits/p2s2-door-look2-feet-raw2-shift.png`, shift 31+0.09*(y-2100) px eased in over rows 1945 to 1990, ramped across x 280 to 495 and tapered back to 0 by x 550) and pasted rectangle 270,1830 to 840,2185, blur 16. Changed box 252,579 to 848,2211; outside it pixel-identical (chair, desk, bed, door, window). Check: `check/p2s2-door-look2-vs-old.jpg` |
| `p2s2-reflect-guilty-hd.png` (REPLACES `p2s2-reflect-hd` as shot 3's first pose, faults 3 and 11) | `p2s2-reflect-hd` | Reflected face only: guilty, not scared: eyes smaller and less round, upper lids lower, brows up and together, lips pressed; eye highlights kept. Chat (fresh): https://chatgpt.com/c/6ac3da9d-8d4c-83e8-b359-b605a072a2bf . Upload `edits/reflect-crop-400-450-800.png`; edit `edits/p2s2-reflect-guilty-raw1.png` (first try) fits at 801 placed 399,450 (mad 4.1). Pasted ellipse 540,620 to 1090,1230, blur 12 (the reflect-down mask); changed box 523,604 to 1108,1248 |
| `p2s2-reflect-blink-hd.png` (4-frame blink between guilty and down, fault 3) | `p2s2-reflect-guilty-hd` | Eyes closed only (soft curved lid lines), brows, nose, lips as guilty. Chat (fresh): https://chatgpt.com/c/6ac3dc49-0990-83ee-9dc7-e0c9f0921946 . Upload `edits/reflect-guilty-crop-400-450-800.png`; edit `edits/p2s2-reflect-blink-raw1.png` (first try) fits at 800 placed 400,450 (mad 1.6). Pasted ellipse 630,870 to 1020,1120, blur 10; changed box 612,854 to 1035,1138, so guilty to blink moves only the eyes. Note: guilty and down differ in the whole face oval (both are edits of reflect-hd), the blink hides that swap. Check (orig, guilty, blink, down): `check/p2s2-reflect-faces.jpg` |
| `p2s2-switch2-hd.png` (fault 9 press, fault 10 chair) | `p2s2-switch-hd` | Chair rolled back from the desk to the open floor at the left, behind him, near the bed (the space under the desk next to his legs is now floor and desk side), and his fingertip pressed into the power button, finger bent. Not the walk/door-look chair spot exactly: there the chair stands out at the desk front, which in this closer angle would stand in front of his legs (try 1 did that and hid them). Chats (fresh): tries 1 and 2 https://chatgpt.com/c/6ac3ddba-a418-83ee-8f8a-cb280e540ee2 (crop `edits/switch-crop-440-1150-1000.png`; try 1 `edits/p2s2-switch2-raw1.png` put the chair in front of his legs; try 2 `edits/p2s2-switch2-raw2.png` cut the chair at the crop's left edge). Try 3 https://chatgpt.com/c/6ac3dfd8-4bfc-83ee-800b-156c02ac2e00 : wider crop `edits/switch-crop-140-1000-1300.png`, edit `edits/p2s2-switch2-raw3.png` fits at 1300 placed 140,1000 (mad 4.8). Pasted polygon 290,1190 600,1190 600,1760 290,1760 (new chair) + polygon 765,1215 1112,1215 1112,1915 765,1915 (old chair spot) + ellipse 975,1535 to 1165,1695 (finger), blur 10; changed box 269,1168 to 1183,1938. Head, torso, monitor, lamp, desk top, bed and rug pixel-identical. A hard swap switch to switch2 would also move the chair, so the builder uses switch2 for the whole shot (there is no unpressed version with the new chair). Check: `check/p2s2-switch2-vs-old.jpg` |

### S1 new order: hall knock, prep faces, stronger lie faces (2026-10-05, evening)

Chats (fresh, Sourabh's Chrome):
- Mummy (a/b-talk3, both mouth grids, four prep faces, the prep-eye arm fix): https://chatgpt.com/c/6ac3c934-f8ec-83e8-98b4-9f6eb595a17a .
  First message uploaded `mummy-beta-sheet.png` plus its crop; later messages uploaded only their own crop.
- Hall (hall-up2, hall-mid, hall-down2, grid F): https://chatgpt.com/c/6ac3d11d-c56c-83e8-9c5a-24dc8a694e18 . First message
  uploaded `mummy-beta-sheet.png`, `home-night-sheet.png` and the face crop; grid F uploaded `edits/ref-hall-up-900.png`
  (hall-up-hd at 900 wide) as the hall reference.

Single edits (Version B, `edits/fitpaste.py`; outside each mask pixel-identical to the base). Face-only edits keep the
base's head and body, so a hard swap moves only the face. All first tries except prep-eye (two passes):

| File | From | Notes |
|---|---|---|
| `p2s1-a-talk3-hd.png` | `p2s1-a-talk2-hd` | Same forced smile, more pain: brows deeply tilted up and in, tense glassy lower lids, no tears. Upload `edits/a-talk2-face-150-650-550.png`; raw `edits/p2s1-a-talk3-raw1.png` fits 550 at 150,650 (mad 2.8); ellipse 255,785 to 565,1100, blur 10; changed box 236,765 to 580,1116 |
| `p2s1-b-talk3-hd.png` | `p2s1-b-talk2-hd` | Same, eyes down. Upload `edits/b-talk2-face-220-760-500.png`; raw `edits/p2s1-b-talk3-raw1.png` fits 501 at 219,763 (mad 4.2); ellipse 330,840 to 650,1165, blur 12; changed box 313,822 to 678,1185 |
| `p2s1-prep-fall-hd.png` | `p2s1-b-talk2-hd` | Face falls at the name: smile gone, lips parted, brows up and in, eyes on the phone. Upload `edits/b-talk2-prep-200-720-700.png` (used for all four prep edits, each from the ORIGINAL b-talk2, never chained); raw `edits/p2s1-prep-fall-raw1.png` fits 701 at 199,724 (mad 3.6); ellipse 330,840 to 650,1165, blur 12 |
| `p2s1-prep-breath-hd.png` | `p2s1-b-talk2-hd` | Eyes closed, lips pressed, brows up: the breath. Raw `edits/p2s1-prep-breath-raw1.png` fits 703 at 199,722 (mad 4.1); same ellipse, blur 12 |
| `p2s1-prep-eye-hd.png` | `p2s1-b-talk2-hd` | Braid hand lets go (braid stays) and the side of her index finger presses under her eye (screen right); five fingers, bangle; lips pressed; no tears or wet marks. Pass 1: raw `edits/p2s1-prep-eye-raw1.png` fits 706 at 187,723 (mad 8.5), face ellipse 330,840 to 650,1165 plus arm polygon 560,960 760,960 800,1150 880,1300 880,1420 700,1420 640,1250 560,1120, blur 12 (`edits/p2s1-prep-eye-pass1-hd.png`). The pasted square ended at y 1429, leaving a double outline and a seam on the forearm, so pass 2: crop of pass 1 at 550,1100 size 500 (`edits/prep-eye-arm-crop-550-1100-500.png`), raw `edits/p2s1-prep-eye-arm-raw2.png` fits 505 at 549,1101 (mad 6.8), polygon 690,1170 850,1150 950,1380 960,1560 790,1560 760,1420 700,1300, blur 8. Head, left hand, phone, room pixel-identical to b-talk2 |
| `p2s1-prep-smile-hd.png` | `p2s1-b-talk2-hd` | The smile switches on (wider closed smile, cheeks up), eyes still sad, brows up. Close to b-talk2 by design (it hands over to the talking shot). Raw `edits/p2s1-prep-smile-raw1.png` fits 703 at 198,723 (mad 4.9); same ellipse, blur 12 |
| `p2s1-hall-up2-hd.png` | `p2s1-hall-up-hd` | Face only: nervous, hopeful, gathering courage (lips pressed, brow a little up). Upload `edits/hall-up-face-660-560-420.png`; raw `edits/p2s1-hall-up2-raw1.png` fits 420 at 660,560 (mad 4.1); ellipse 815,690 to 1015,895, blur 8; changed box 804,678 to 1025,909 |
| `p2s1-hall-mid-hd.png` | `p2s1-hall-up-hd` | In-between: forearm lowered across his chest, hand loose and half open, head starting to drop, eye down, lips parted. Upload `edits/hall-up-crop-440-550-1000.png`; raw `edits/p2s1-hall-mid-raw1.png` fits 1001 at 439,556 (mad 5.4); polygon 710,600 1010,600 1010,800 1090,830 1090,1080 890,1080 860,950 740,880 700,750 (the hall-down region), blur 10; changed box 679,579 to 1111,1099. Legs, near arm, door, warm line and hall pixel-identical to hall-up, hall-up2 and hall-down-clean, so up2, mid, down2 chain with hard swaps. Check: `check/p2s1-hall-mid-between-up2-down.jpg` |
| `p2s1-hall-down2-hd.png` | `p2s1-hall-down-clean-hd` | Face only: stricken, ashamed (brow up and in, eye down, upper lid heavy, lips parted). Upload `edits/hall-downclean-face-680-560-420.png`; raw `edits/p2s1-hall-down2-raw1.png` fits 394 at 680,564 (mad 3.1); ellipse 830,705 to 1025,905, blur 8; changed box 810,688 to 1035,917 |

Grid F (`p2-gridF.png`, 941x1672, new whole panels in one grid, Sourabh's speed rule). Checked against hall-up: same
hall (rug, plant, frames, blue room at the end), same warm line, same clothes. These are NEW drawings, not pixel-identical
to hall-up: use them as cuts, not swaps.

| Grid slot | Panel | hd size | Notes |
|---|---|---|---|
| F TL | `p2s1-knock-close` (INSERT) | 1440x2569 | his knuckles in a loose fist, an inch from her dark door, navy sleeve at the left edge, the handle at the right, the warm line under the door glowing on the tiles at the bottom. Fist checked at full size |
| F TR | `p2s1-hall-turn` | 1440x2569 | same camera as hall-up: turned away from her door toward his blue room, three-quarter back, head down, arms hanging, about 40 percent of the height; her door and warm line right |
| F BL | `p2s1-knock-feet` (SPARE insert) | 1440x2603 | low angle: his slides on the tiles beside her door, the warm line lighting his toes, his hand hanging above. Five toes on the near foot, checked |
| F BR | `p2s1-hall-walk` (SPARE) | 1440x2603 | walking away down the hall toward his blue room, back to us, head down, small; her door and warm line near right |

Mouth sets (face boxes SAME as talk and talk2, so the 1080x1920 overlay left, top and size are unchanged: a 172.5, 558.0,
285.0; b 225.0, 631.1, 255.0). Grids: closed forced smile, slightly open, open, wide; pained eyes in all four;
`check.png` checked. Mouth centres (face px): a 205,262, b 191,249 (same as talk2). Cut fit errors: a 8.4 to 10.5,
b 6.4 to 8.1.

Checks: `check/p2s1-a-talk3-vs-talk2.jpg`, `check/p2s1-b-talk3-vs-talk2.jpg`, `check/p2s1-prep-faces-vs-talk2.jpg`
(b-talk2, fall, breath, eye, smile), `check/p2s1-prep-fall-vs-talk2.jpg`, `check/p2s1-prep-breath-vs-talk2.jpg`,
`check/p2s1-prep-eye-vs-talk2.jpg`, `check/p2s1-hall-up2-vs-old.jpg`, `check/p2s1-hall-down2-vs-old.jpg`,
`check/p2s1-hall-mid-between-up2-down.jpg`, `check/p2s1-gridF-vs-hall-up.jpg`.

```bash
$py $A/edits/fitpaste.py paste $A/p2s1-a-talk2-hd.png $A/edits/p2s1-a-talk3-raw1.png 150 650 550 $A/p2s1-a-talk3-hd.png 10 ellipse 255 785 565 1100
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk2-hd.png $A/edits/p2s1-b-talk3-raw1.png 219 763 501 $A/p2s1-b-talk3-hd.png 12 ellipse 330 840 650 1165
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk2-hd.png $A/edits/p2s1-prep-fall-raw1.png 199 724 701 $A/p2s1-prep-fall-hd.png 12 ellipse 330 840 650 1165
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk2-hd.png $A/edits/p2s1-prep-breath-raw1.png 199 722 703 $A/p2s1-prep-breath-hd.png 12 ellipse 330 840 650 1165
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk2-hd.png $A/edits/p2s1-prep-eye-raw1.png 187 723 706 $A/edits/p2s1-prep-eye-pass1-hd.png 12 ellipse 330 840 650 1165 poly 560,960 760,960 800,1150 880,1300 880,1420 700,1420 640,1250 560,1120
$py $A/edits/fitpaste.py paste $A/edits/p2s1-prep-eye-pass1-hd.png $A/edits/p2s1-prep-eye-arm-raw2.png 549 1101 505 $A/p2s1-prep-eye-hd.png 8 poly 690,1170 850,1150 950,1380 960,1560 790,1560 760,1420 700,1300
$py $A/edits/fitpaste.py paste $A/p2s1-b-talk2-hd.png $A/edits/p2s1-prep-smile-raw1.png 198 723 703 $A/p2s1-prep-smile-hd.png 12 ellipse 330 840 650 1165
$py $A/edits/fitpaste.py paste $A/p2s1-hall-up-hd.png $A/edits/p2s1-hall-up2-raw1.png 660 560 420 $A/p2s1-hall-up2-hd.png 8 ellipse 815 690 1015 895
$py $A/edits/fitpaste.py paste $A/p2s1-hall-up-hd.png $A/edits/p2s1-hall-mid-raw1.png 439 556 1001 $A/p2s1-hall-mid-hd.png 10 poly 710,600 1010,600 1010,800 1090,830 1090,1080 890,1080 860,950 740,880 700,750
$py $A/edits/fitpaste.py paste $A/p2s1-hall-down-clean-hd.png $A/edits/p2s1-hall-down2-raw1.png 680 564 394 $A/p2s1-hall-down2-hd.png 8 ellipse 830 705 1025 905
$py scripts/crop_grid.py $A/p2-gridF.png $A p2s1-knock-close p2s1-hall-turn p2s1-knock-feet p2s1-hall-walk
scripts/upscale_art.sh $A/p2s1-{knock-close,hall-turn,knock-feet,hall-walk}.png
$py scripts/align_mouths.py crop $A/p2s1-a-talk3-hd.png 230 740 380 $A/mouths/p2s1-a-talk3
$py scripts/align_mouths.py cut  $A/mouths/p2s1-a-talk3 $A/mouths/p2s1-a-talk3/grid.png 205 262
$py scripts/align_mouths.py crop $A/p2s1-b-talk3-hd.png 300 840 340 $A/mouths/p2s1-b-talk3
$py scripts/align_mouths.py cut  $A/mouths/p2s1-b-talk3 $A/mouths/p2s1-b-talk3/grid.png 191 249
```

### S3 review r2 faults 2 and 4: the take insert and the door ease (2026-10-05, night)

Chat (fresh, Sourabh's Chrome, both edits): https://chatgpt.com/c/6ac3e238-f828-83ee-8178-6a4dd6e772ed . Both are single
edits (Version B); outside each mask pixel-identical to the base. Checks: `check/p2s3-pull-vs-boxes.jpg`,
`check/p2s3-door-closing-vs-ajar-shut.jpg`.

| File | From | Notes |
|---|---|---|
| `p2s3-pull-hd.png` (1440x2560, fault 2 "he takes his") | `p2s3-boxes-hd` | His hand left the sarees (saree stack drawn whole there) and grips the front of the RIGHT box from below, thumb on top, sliding it toward camera: the box sits forward and a little lower, over the shelf edge, a bit bigger; string and bow kept; slip BLANK. The LEFT box, its slip and the top shelf stay. Pass 1 (first try): upload crop 0,900 size 1440 (`edits/boxes-crop-0-900-1440.png`); raw `edits/p2s3-pull-raw1.png` aligned by the slip area at 1448 px offset -3,-3 (mad 7.0 on the left slip; `edits/p2s3-pull-raw1-aligned.png`), pasted over rect 0,912 to 1439,2328 MINUS the left slip polygon 500,1395 880,1455 790,1650 400,1590 (kept from the base), blur 10 (`edits/p2s3-pull-pass1-hd.png`). The crop cut the wrist at y 2340, so pass 2: crop of pass 1 at 380,1500 size 1060 (`edits/pull-arm-crop-380-1500-1060.png`), raw `edits/p2s3-pull-arm-raw2.png` (forearm continued out of the bottom edge) fits at 1056 placed 382,1501 (mad 11.9), pasted polygon 930,1880 1010,1880 1135,2140 1135,2310 920,2560 430,2560 590,2300 880,1990, blur 8. The left slip is pixel-identical to boxes-hd, so "Neha" uses the SAME quad; the right slip MOVED with its box |
| `p2s3-door-closing-hd.png` (1440x2606, fault 4 in-between) | `p2s3-door-ajar-hd` | His door half way between ajar and shut: wider door leaf, gap about a third of ajar's, a thin cool blue strip in the gap and a cool line under the door, only three fingertips of his hand curled round the door edge (hd about 760,815 to 790,870); the handle sits on the right like door-shut. Upload crop 300,450 size 900 (`edits/doorajar-crop-300-450-900.png`); raw `edits/p2s3-door-closing-raw1.png` (first try) fits at 900 placed 300,450 (mad 4.1). Pasted polygon 568,482 842,482 842,1318 568,1318 (the door-shut mask), blur 6; changed box 558,471 to 854,1332. Her door, warm line and the rest of the hall pixel-identical to ajar and shut, so ajar to closing to shut moves only his door. Note: ajar's under-door line is warm; closing and shut are cool (the dissolve carries it) |

Label slips on `p2s3-pull-hd` (corners TL TR BR BL in hd px, approx): left box "Neha" 538,1446 820,1497 740,1596 448,1539
(same as boxes-hd); right box "Sourabh" 936,1690 1279,1769 1202,1902 846,1806 (moved down and right, about 20 percent
larger; its right corner is at about x 959 on the 1080 frame at scale 1.0, so keep the push origin left as for boxes).

### S3 confusion beat: grid G (2026-10-05, night)

Chat (fresh, Sourabh's Chrome): https://chatgpt.com/c/6ac3e839-d0f8-83ec-9639-2dee9b1cc921 . Both grids uploaded
`p2s3-alm-palm-hd.png` and `brand/characters/mummy-beta-sheet.png`. Grid G (`p2-gridG.png`, try 1) drew him about 52
percent tall and both "lost" heads looking the same way; grid G2 (`p2-gridG2.png`, try 2) pulled back to about 44 percent
and swapped the whisper slot for the hurry (the whisper line was cut: his inner voice runs over S2's end, no lip flap,
no mouth set). Try 3 was a head edit on lost-right. Checked against alm-palm: same hall (almirah, plant and boxes on top,
rug, frames, chest, her door with the warm line, blue room at the end), same clothes, headphones round his neck, slides.
The camera sits a little closer and the almirah a little further left than alm-palm: NEW drawings, use them as cuts, not
swaps (hard swaps work only inside G2: lost-left, lost-right, see-alm share the spot). Check: `check/p2s3-gridG-vs-alm-palm.jpg`.

| Grid slot | Panel | hd size | Notes |
|---|---|---|---|
| G2 TL | `p2s3-lost-left` | 1440x2561 | stands mid-hall a step from the almirah, arms hanging, head and eyes to the right (her door), about 44 percent tall |
| G2 TR | `p2s3-lost-right` (edited) | 1440x2550 | same spot, right hand rubbing the back of his neck, left hand in his pocket. The grid had him glance right again; head edit turns the eyes up and LEFT toward the blue room, brows up, worried (see below). The head itself still points three-quarter left as drawn |
| G2 BL | `p2s3-see-alm` | 1440x2589 | same spot, eyes on the almirah, small hopeful smile, brows up |
| G2 BR | `p2s3-hurry` | 1440x2578 | mid-stride into the almirah, leaning forward, back heel up, right hand grabbing the chrome handle, eyes on the almirah. Hands and feet checked at full size |
| G BR | `p2s3-whisper` (SPARE, not used) | 1440x2581 | at the almirah, hand on the handle, three-quarter to camera, soft closed lips. Different drawing (try 1 camera, him about 52 percent tall). No mouth set |

| File | From | Notes |
|---|---|---|
| `p2s3-lost-right-hd.png` | grid G2 TR (kept as `edits/p2s3-lost-right-orig-hd.png`) | Eyes and brows only: looks up-left toward the blue room, worried. Upload `edits/lost-right-head-380-600-500.png`; raw `edits/p2s3-lost-right-raw1.png` (first try) fits 500 at 380,600 (mad 3.8); ellipse 490,760 to 700,950, blur 8; changed box 475,745 to 713,968. Body, hand and hall pixel-identical to the grid panel. Check: `check/p2s3-lost-right-vs-orig.jpg` |

```bash
$py scripts/crop_grid.py $A/p2-gridG2.png $A p2s3-lost-left p2s3-lost-right p2s3-see-alm p2s3-hurry
$py scripts/crop_grid.py $A/p2-gridG.png  $A x9 x10 x11 p2s3-whisper   # x9..x11 not kept
scripts/upscale_art.sh $A/p2s3-{lost-left,lost-right,see-alm,hurry,whisper}.png
cp $A/p2s3-lost-right-hd.png $A/edits/p2s3-lost-right-orig-hd.png
$py $A/edits/fitpaste.py paste $A/edits/p2s3-lost-right-orig-hd.png $A/edits/p2s3-lost-right-raw1.png 380 600 500 $A/p2s3-lost-right-hd.png 8 ellipse 490 760 700 950
```

### S2 end: the step (2026-10-05, night)

| File | From | Notes |
|---|---|---|
| `p2s2-door-step-hd.png` (1440x2601, S2's last pose) | `p2s2-door-look2-hd` | He takes a step toward the open doorway: body moved a little right and back, front foot planted, near foot heel up behind, arms loose, head still in profile to the doorway; same clothes, headphones round his neck. Chat (fresh): https://chatgpt.com/c/6ac3ea8c-c7c8-83ee-ab5d-c8d8ca6d7025 . Upload `edits/doorlook2-step-crop-0-600-1440.png`; raw `edits/p2s2-door-step-raw1.png` (first try) fits 1440 at 0,600 (mad 6.8). Pasted rectangle 330,615 to 810,2030, blur 10; changed box 308,602 to 832,2037. Chair, desk, bed, rug, door, window and the rest pixel-identical to door-look2, so look2 to step is a hard swap that moves only him (whole body redrawn, head included). Check: `check/p2s2-door-step-vs-look2.jpg` |

```bash
$py $A/edits/fitpaste.py paste $A/p2s2-door-look2-hd.png $A/edits/p2s2-door-step-raw1.png 0 600 1440 $A/p2s2-door-step-hd.png 10 poly 330,615 810,615 810,2030 330,2030
```

## S4: the box, in his room (2026-10-06)

Chats (fresh, Sourabh's Chrome):
- Grid H: https://chatgpt.com/c/6ac3f1fd-aebc-83ec-901d-603465823291 . Uploaded `brand/characters/mummy-beta-sheet.png`,
  `edits/ref-walk-941.png` (p2s2-walk-hd at 941 wide, his room), `edits/ref-take-941.png` (p2s3-take-hd, box and pile),
  `edits/ref-class2-photo-941.png` (`brand/characters/beta-class2-photo.png`, the card drawing), with the S4 storyboard
  style wrapper verbatim. Try 1 drew face and phone at about 65 percent of the frame (deleted); try 2 ("keep 1 and 3,
  pull 2 and 4 back") is `p2-gridH.png`.
- Grid I: https://chatgpt.com/c/6ac3f421-d9b0-83ec-8236-f0691ee55af8 . Uploaded the sheet, `edits/ref-idea-941.png`
  (p2s4-idea-hd), `ref-take-941.png`, `ref-class2-photo-941.png`, wrapper verbatim. First try is `p2-gridI.png`.
- All edits (each message uploaded only its own crop): https://chatgpt.com/c/6ac3f4f4-a248-83e8-857c-6d0e13a4c9d7

Every slip, the print and the card inside are BLANK (text goes in code). No mouth sets (nobody speaks).
Contact sheet: `contact-s4.jpg`.

| Grid slot | Panel | hd size | Notes |
|---|---|---|---|
| H TL | `p2s4-untie` | 1440x2562 | cross-legged on the rug, box lid on and tied, both hands on the bow (five fingers each); pile at his right with phone face down; slides off at the left; shut door, cool line (recoloured, see below). About 40 percent tall. Gutter sliver RIGHT 3 px: start at 1.03 |
| H TR | `p2s4-face` (edited) | 1440x2562 | same spot, closer but whole seated body (about 45 percent tall, bed left, lamp and desk right), box open, lid beside it; the open card front toward us (sun, heart, boy and Mummy, blank band at top), the photo's plain white BACK toward us in his right hand. Grid face was a soft smile: face edit (below). Door bottom hidden behind him. Gutter sliver LEFT 3 px |
| H BL | `p2s4-idea` (line recoloured) | 1440x2572 | head turned to the pile at his right, card and photo in his lap, boat and decorated clay elephant on the rug by the box, slides at left. Gutter sliver RIGHT 3 px. Note: the small photo in his lap shows a dark little picture toward us (not his back) |
| H BR | `p2s4-phone` (edited) | 1440x2572 | shot 5's angle, phone in his right hand (dark back with camera bump toward us, thumb at the side), blue glow on face and hand, card and photo in his lap (photo picture side toward us, small). Grid drew a SECOND phone on the pile: removed (below). Gutter sliver LEFT 3 px |
| I TL | `p2s4-ins-box` (edited) | 1440x2577 | looking down into the open box: decorated grey-brown clay elephant left, its blank slip in front; his right hand lifts the ruled-paper boat. Grid had only the elephant slip: boat slip added (below). Slides, pile, pen tin, ribbon top; knees bottom |
| I TR | `p2s4-ins-photo` | 1440x2571 | both hands hold the print (white border, plain grey inside) over the box; below, the card front through a clear sleeve with a longer blank slip taped on top; boat and elephant on the rug at the lower left |
| I BL | `p2s4-ins-card` | 1440x2577 | card open in both hands, blank yellowed inside, fold down the middle at about x 720; empty sleeve in the box below |
| I BR | `p2s4-ins-glue` | 1440x2571 | left hand holds the glue stick, dried cracked pale yellow top; right hand holds the cap; open pen tin below (pens, pencil); box and pile behind |

Edits (Version B, `edits/fitpaste.py`; outside each mask pixel-identical to its base unless noted):

| File | From | Notes |
|---|---|---|
| `p2s4-face-hd.png` | grid H TR (kept as `edits/p2s4-face-orig-hd.png`) | Face only: brows up and together, eyes down shining, lips pressed flat, no smile, no tears. Upload `edits/face-crop-400-700-500.png`; raw `edits/p2s4-face2-raw1.png` (first try) fits 500 at 400,700 (mad 3.5); ellipse 585,960 to 880,1192, blur 10; changed box 562,944 to 891,1197 |
| `p2s4-face-blink-hd.png` | `p2s4-face-hd` | Eyes closed only. Upload `edits/face2-crop-400-700-500.png`; raw `edits/p2s4-face-blink-raw1.png` (first try) fits 500 at 400,700 (mad 3.3); ellipse 605,1045 to 865,1145, blur 8; changed box 591,1030 to 870,1162 |
| `p2s4-face-mouth-hd.png` | `p2s4-face-hd` | Back of his right hand pressed to his mouth, card and photo in the left hand, eyes shining, no tears. Try 1 (crop 300,750 size 850) redrew his legs (deleted). Try 2: upload `edits/face2-crop-150-650-1150.png`; raw `edits/p2s4-face-mouth-raw2.png` fits 1147 at 151,649 (mad 5.5); polygon 315,790 1105,790 1105,1585 720,1585 700,1650 315,1650, blur 10; changed box 294,769 to 1128,1672. Legs, rug, bed, lamp pixel-identical. The card moves a little (it changes hands): use the 0.5 s dissolve |
| `p2s4-idea-set-hd.png` | `p2s4-idea-hd` | Face only, DETERMINED: brows level and a little lowered, lips a firm line. Try 1 crop missed half the face; try 2 read worried; try 3: upload `edits/idea-crop-440-640-480.png`; raw `edits/p2s4-idea-set-raw3.png` fits 482 at 438,641 (mad 5.0); ellipse 585,765 to 820,1010, blur 8; changed box 567,750 to 833,1026 |
| `p2s4-ins-box-hd.png` | grid I TL (kept as `edits/p2s4-ins-box-orig-hd.png`) | Second blank slip added where the boat sat (right of the elephant slip). Upload `edits/insbox-crop-600-800-700.png`; raw `edits/p2s4-ins-box-slip-raw1.png` (first try) fits 708 at 595,801 (mad 9.2); polygon 805,1160 1012,1136 1138,1362 884,1446 800,1300 798,1215, blur 4; changed box 791,1130 to 1140,1450 |
| `p2s4-ins-elephant-hd.png` | `p2s4-ins-box-hd` | The boat set down behind its slip; his LEFT hand now lifts the elephant from the left. Upload `edits/insbox-crop-0-560-1440.png`; raw `edits/p2s4-ins-elephant-raw1.png` (first try) placed 0,588 size 1432 (aligned on the box and rug below; fitpaste's mad 30 is the changed hand in the border band); polygon 0,600 1440,600 1440,1560 1150,1560 1112,1338 1008,1166 800,1206 722,1210 272,1370 258,1470 0,1470, blur 4; changed box 2,590 to 1429,1570. BOTH SLIPS PIXEL-IDENTICAL to ins-box (checked, 0 px changed), so each "Class" word keeps one quad across the dissolve. The elephant also MOVES (up and left, in the hand) and the hand changes sides: the dissolve carries it. No visible glued-trunk seam (the art draws a painted, decorated clay elephant in every panel) |
| `p2s4-ins-glue-crack-hd.png` | `p2s4-ins-glue-hd` | Top snapped to a jagged stump, a crumbly lump and crumbs in the hollow of the holding hand. Try 1 (`edits/insglue-crop-100-400-900.png`) and try 2 (same crop, "keep the stick where it is") both redrew the stick about 40 px right; try 2 used: raw `edits/p2s4-ins-glue-crack-raw2.png` fits 927 at 93,404 (mad 10.2); polygon 96,700 400,560 470,450 830,450 850,900 830,1328 96,1328 (hand, stick, and the old stick top), blur 10; changed box 95,427 to 875,1328. Cap hand, tin top, box and pile pixel-identical. On the hard swap the stick shifts a little with the snap |
| `p2s4-phone-hd.png` | grid H BR (kept as `edits/p2s4-phone-orig-hd.png`) | The duplicate phone on the pile removed (gift paper top continues). Upload `edits/phone-pile-crop-1040-1500-400.png`; raw `edits/p2s4-phone-pile-raw1.png` (first try) fits 405 at 1035,1505 (mad 15.9, the removed phone); polygon 1118,1745 1270,1698 1437,1705 1437,1875 1118,1875, blur 6; changed box 1103,1685 to 1437,1890 |
| `p2s4-untie-hd.png`, `p2s4-idea-hd.png`, `p2s4-idea-set-hd.png` | grid (warm-line copies `edits/p2s4-{untie,idea}-warmline-hd.png`) | The grid drew a WARM line under his shut door; recoloured cool blue in code, `edits/coolline.py` (deterministic per pixel, so idea and idea-set stay identical outside the face ellipse): untie box 812,1090 to 910,1122; idea and idea-set box 790,928 to 897,962 |

Quads (corners TL TR BR BL, hd px, from a flood fill of the blank paper):
- `p2s4-ins-box` and `p2s4-ins-elephant` (identical): elephant slip "Class 3" 281,1386 719,1223 815,1426 371,1596; boat
  slip "Class 1" 802,1228 996,1178 1104,1346 879,1421.
- `p2s4-ins-photo`: print inside (photo composite) 490,531 892,461 962,938 544,1003; sleeve slip "Sourabh ka pehla card,
  Class 2" 450,1261 955,1145 988,1254 485,1372.
- `p2s4-ins-card`: inside pages 166,640 1299,626 1316,1399 129,1420 (fold at about x 720; write on the left or across).
- Card front lettering band (measured at full size, top edge to the ruled line): `p2s4-face` and `p2s4-face-blink`
  468,1260 828,1257 828,1311 468,1303; `p2s4-face-mouth` 628,1272 912,1258 912,1300 628,1318. Not baked in
  `p2s4-ins-photo` (the sleeve slip covers the band) nor `p2s4-idea`/`p2s4-phone` (card back toward us; lap photo about
  110 frame px, under the 120 px composite floor).
- All S4 text and the photo composite are baked by `video-p2/s4/make_art.py` into `video/assets/img/p2/p2s4-*.png`.

Checks: `check/p2s4-face-poses.jpg` (orig, face, blink, mouth), `check/p2s4-idea-set-vs-idea.jpg`,
`check/p2s4-ins-box-elephant.jpg`, `check/p2s4-ins-glue-crack-vs-glue.jpg`, `check/p2s4-phone-pile-and-doorline.jpg`.
Checked at full size: headphones round the neck (both cups, ears bare) and slides off on the rug in all four HIM panels;
five fingers on every hand; no tears or cheek dots; monitor black, dome closed, no chart paper or white sheet; no text.

```bash
$py scripts/crop_grid.py $A/p2-gridH.png $A p2s4-untie p2s4-face p2s4-idea p2s4-phone
$py scripts/crop_grid.py $A/p2-gridI.png $A p2s4-ins-box p2s4-ins-photo p2s4-ins-card p2s4-ins-glue
scripts/upscale_art.sh $A/p2s4-{untie,face,idea,phone,ins-box,ins-photo,ins-card,ins-glue}.png
for p in face ins-box phone; do cp $A/p2s4-$p-hd.png $A/edits/p2s4-$p-orig-hd.png; done
cp $A/p2s4-untie-hd.png $A/edits/p2s4-untie-warmline-hd.png; cp $A/p2s4-idea-hd.png $A/edits/p2s4-idea-warmline-hd.png
$py $A/edits/fitpaste.py paste $A/edits/p2s4-face-orig-hd.png $A/edits/p2s4-face2-raw1.png 400 700 500 $A/p2s4-face-hd.png 10 ellipse 585 960 880 1192
$py $A/edits/fitpaste.py paste $A/p2s4-face-hd.png $A/edits/p2s4-face-blink-raw1.png 400 700 500 $A/p2s4-face-blink-hd.png 8 ellipse 605 1045 865 1145
$py $A/edits/fitpaste.py paste $A/p2s4-face-hd.png $A/edits/p2s4-face-mouth-raw2.png 151 649 1147 $A/p2s4-face-mouth-hd.png 10 poly 315,790 1105,790 1105,1585 720,1585 700,1650 315,1650
$py $A/edits/fitpaste.py paste $A/edits/p2s4-idea-warmline-hd.png $A/edits/p2s4-idea-set-raw3.png 438 641 482 $A/p2s4-idea-set-hd.png 8 ellipse 585 765 820 1010
$py $A/edits/coolline.py $A/edits/p2s4-untie-warmline-hd.png $A/p2s4-untie-hd.png 812 1090 910 1122
$py $A/edits/coolline.py $A/edits/p2s4-idea-warmline-hd.png $A/p2s4-idea-hd.png 790 928 897 962
$py $A/edits/coolline.py $A/p2s4-idea-set-hd.png $A/p2s4-idea-set-hd.png 790 928 897 962
$py $A/edits/fitpaste.py paste $A/edits/p2s4-ins-box-orig-hd.png $A/edits/p2s4-ins-box-slip-raw1.png 595 801 708 $A/p2s4-ins-box-hd.png 4 poly 805,1160 1012,1136 1138,1362 884,1446 800,1300 798,1215
$py $A/edits/fitpaste.py paste $A/p2s4-ins-box-hd.png $A/edits/p2s4-ins-elephant-raw1.png 0 588 1432 $A/p2s4-ins-elephant-hd.png 4 poly 0,600 1440,600 1440,1560 1150,1560 1112,1338 1008,1166 800,1206 722,1210 272,1370 258,1470 0,1470
$py $A/edits/fitpaste.py paste $A/p2s4-ins-glue-hd.png $A/edits/p2s4-ins-glue-crack-raw2.png 93 404 927 $A/p2s4-ins-glue-crack-hd.png 10 poly 96,700 400,560 470,450 830,450 850,900 830,1328 96,1328
$py $A/edits/fitpaste.py paste $A/edits/p2s4-phone-orig-hd.png $A/edits/p2s4-phone-pile-raw1.png 1035 1505 405 $A/p2s4-phone-hd.png 6 poly 1118,1745 1270,1698 1437,1705 1437,1875 1118,1875
```

### S4 fix: card and photo face HIM, stronger emotion, chest hug (2026-10-06)

Sourabh's fault: the crayon drawing and the photo faced the camera, so he was looking at their backs. Version 2 panels
show only the plain backs toward us (off-white card back with one faint pencil mark top left, white photo back).
Chat (fresh, one message per crop): https://chatgpt.com/c/6ac4023a-9bf8-83ee-9b2c-215f7eb31a54 . All first tries.
Use the `*2` panels and `p2s4-chest-hd`; the old ones stay for the record until S4 is rebuilt.

| File | From | Notes |
|---|---|---|
| `p2s4-face2-hd.png` | `p2s4-face-hd` | Card turned: plain back toward us. Upload `edits/face-cards-crop-380-1150-740.png`; raw `edits/p2s4-face2-card-raw1.png` fits 740 at 380,1150 (mad 7.6); rect 415,1238 to 1050,1590, blur 8 (gives `edits/p2s4-face2-cardonly-hd.png`). Then face pushed (Sourabh): brows high and tight together, eyes down glistening on the lower rims, no falling tears or streaks, lips pressed hard, dimpled trembling chin. Upload `edits/face2b-crop-400-700-500.png`; raw `edits/p2s4-face2-emo-raw1.png` fits 502 at 399,702 (mad 4.2); ellipse 580,950 to 885,1200, blur 10. Changed box vs old face 396,934 to 1064,1608 |
| `p2s4-face-blink2-hd.png` | `p2s4-face2-hd` | Eyes squeezed shut. Upload `edits/face2c-crop-400-700-500.png`; raw `edits/p2s4-face2-blink-raw1.png` fits 502 at 399,702 (mad 3.8); ellipse 600,1025 to 865,1140, blur 8; changed box 586,1007 to 875,1158. Card, photo and hands IDENTICAL to face2: hard swap |
| `p2s4-face-mouth2-hd.png` | `p2s4-face2-hd` | Back of his right hand to his mouth, card and photo (both backs) together in his left hand, eyes glistening. Upload `edits/face2-crop-150-650-1150.png`; raw `edits/p2s4-face2-mouth-raw1.png` (ChatGPT redrew the whole crop slightly smaller) placed by `edits/ringfit.py` (fit on a 40 px ring outside the mask) at 144,679 size 1110 (ring mad 12.0); polygon 330,1170 460,1170 485,900 530,775 905,775 925,1130 1100,1130 1100,1585 720,1585 700,1650 330,1650, blur 12 (avoids the switch plate and door frame). Changed box 299,751 to 1128,1678. The card changes hands: use the 0.5 s dissolve from face2 |
| `p2s4-chest-hd.png` (NEW) | `p2s4-face2-hd` | Card and photo pressed flat to his chest under both hands (only their plain edges show), head bowed, eyes shut, brows up, lips pressed, shoulders drawn in; about 45 percent of the frame, room unchanged. Upload `edits/face2-crop-150-650-1150.png`; raw `edits/p2s4-chest-raw1.png` ringfit at 122,665 size 1127 (ring mad 10.5); polygon 330,1170 460,1170 485,900 530,775 905,775 925,1130 1100,1130 1110,1660 330,1660, blur 12 (full bottom so no ghost of the old photo hand). Changed box 299,751 to 1137,1691. Dissolve from face2 or mouth2 |
| `p2s4-idea2-hd.png`, `p2s4-idea-set2-hd.png` | `p2s4-idea-hd`, `p2s4-idea-set-hd` | Lap photo turned: white back toward us (card was already its plain back). Upload `edits/idea-cards-crop-380-1100-600.png`; raw `edits/p2s4-idea2-photo-raw1.png` fits 605 at 376,1103 (mad 8.0); rect 625,1235 to 860,1475, blur 6, same paste on both, so idea2 and idea-set2 still differ only in the face ellipse (box 567,750 to 833,1026) |
| `p2s4-phone2-hd.png` | `p2s4-phone-hd` | Photo tucked behind the card turned: white back toward us (drawn a little larger). Upload `edits/phone-cards-crop-500-1250-550.png`; raw `edits/p2s4-phone2-photo-raw1.png` fits 553 at 498,1252 (mad 5.6); polygon 530,1490 715,1490 715,1428 925,1428 945,1665 530,1665, blur 6; changed box 517,1415 to 956,1678. Phone and phone hand identical |

No card-front lettering band or photo composite in any version-2 panel (only backs show): `video-p2/s4/make_art.py`
must stop baking the card band into face/blink/mouth when it switches to the `*2` files. Checks:
`check/p2s4-face2-set-vs-old.jpg` (old face, face2, blink2, old mouth, mouth2, chest), `check/p2s4-idea2-phone2-vs-old.jpg`,
`check/p2s4-cards-closeup-old-new.jpg`. Checked at full size: no tears or streaks, five fingers, headphones round the
neck, no seams or ghosts at the mask edges, room pixel-identical outside each changed box.

```bash
$py $A/edits/fitpaste.py paste $A/p2s4-face-hd.png $A/edits/p2s4-face2-card-raw1.png 380 1150 740 $A/edits/p2s4-face2-cardonly-hd.png 8 poly 415,1238 1050,1238 1050,1590 415,1590
$py $A/edits/fitpaste.py paste $A/edits/p2s4-face2-cardonly-hd.png $A/edits/p2s4-face2-emo-raw1.png 399 702 502 $A/p2s4-face2-hd.png 10 ellipse 580 950 885 1200
$py $A/edits/fitpaste.py paste $A/p2s4-face2-hd.png $A/edits/p2s4-face2-blink-raw1.png 399 702 502 $A/p2s4-face-blink2-hd.png 8 ellipse 600 1025 865 1140
$py $A/edits/fitpaste.py paste $A/p2s4-face2-hd.png $A/edits/p2s4-face2-mouth-raw1.png 144 679 1110 $A/p2s4-face-mouth2-hd.png 12 poly 330,1170 460,1170 485,900 530,775 905,775 925,1130 1100,1130 1100,1585 720,1585 700,1650 330,1650
$py $A/edits/fitpaste.py paste $A/p2s4-face2-hd.png $A/edits/p2s4-chest-raw1.png 122 665 1127 $A/p2s4-chest-hd.png 12 poly 330,1170 460,1170 485,900 530,775 905,775 925,1130 1100,1130 1110,1660 330,1660
$py $A/edits/fitpaste.py paste $A/p2s4-idea-hd.png $A/edits/p2s4-idea2-photo-raw1.png 376 1103 605 $A/p2s4-idea2-hd.png 6 poly 625,1235 860,1235 860,1475 625,1475
$py $A/edits/fitpaste.py paste $A/p2s4-idea-set-hd.png $A/edits/p2s4-idea2-photo-raw1.png 376 1103 605 $A/p2s4-idea-set2-hd.png 6 poly 625,1235 860,1235 860,1475 625,1475
$py $A/edits/fitpaste.py paste $A/p2s4-phone-hd.png $A/edits/p2s4-phone2-photo-raw1.png 498 1252 553 $A/p2s4-phone2-hd.png 6 poly 530,1490 715,1490 715,1428 925,1428 945,1665 530,1665
```

## S5 (with the merged S6 card montage): ChatGPT whispered, then the card (2026-10-06)

Chat (fresh, Sourabh's Chrome, all four images and the mouth grid in it): https://chatgpt.com/c/6ac412ce-e5cc-83e8-bd6f-074e0ac8c2ea .
Grid J uploads: `brand/characters/mummy-beta-sheet.png`, `edits/ref-idea2-941.png` (p2s4-idea2-hd), `edits/ref-class2-photo-941.png`;
the S4 wrapper adapted (headphones ON both ears in all four panels). Grid K, L and the cut re-upload `edits/ref-insphoto-941.png`
(p2s4-ins-photo-hd) and the class 2 photo. All first tries. Every card band and inside page is BLANK (text goes in code).
Contact sheet: `check/p2s5-contact.jpg` (whisper listen nod done / cut draw write tie card-hero card-hero2).

| Slot | Panel | hd size | Notes |
|---|---|---|---|
| J TL | `p2s5-whisper` (TALK) | 1440x2568 | headphones on, phone (dark back toward us) in his right hand under his chin, glow on his face, small worried whisper mouth; about 45 percent tall, bed, door, lamp visible. Mouth set below |
| J TR | `p2s5-listen` | 1440x2568 | phone low in his lap (back toward us), left hand on the ear cup, eyes down, small hopeful smile |
| J BL | `p2s5-nod` | 1440x2571 | phone face down on the rug, pulls the red ribbon off the roll, determined small smile, brows set |
| J BR | `p2s5-done` | 1440x2571 | holds the finished card up in both hands, drawing toward HIM: we see a red-and-gold back with the red ribbon and bow; small tired smile; scraps, scissors, pens on the rug. The box is gone in this panel (only the lid at lower left): later beat, a cut hides it |
| K TL | (superseded) | | K cut drew a red inside; replaced by the single cut image below. K draw and K tie had a fully gift-wrapped front, replaced by grid L |
| K BL | `p2s5-write` | 1440x2580 | top-down, folded card open, inside cream and BLANK with a thin red-gold border, his right hand with a black pen at the left page, left hand holding it. Writing quad: left page about x 110 to 700, y 820 to 1600 in hd (measure in scene) |
| L TL | `p2s5-card-hero` (NEW, hero) | 1440x2562 | top-down, the finished card fills most of the frame: off-white with a red-gold border, wobbly copy of the class 2 drawing, a gift-paper strip round the lower part held ONLY by the red ribbon and bow; the old card in its sleeve peeks in top right. BLANK lettering band about x 211 to 1280, y 653 to 915 (for "HAPPY BIRTHDAY MUMMY") |
| L TR | `p2s5-card-hero2` (spare) | 1440x2556 | the same card at a slight angle, the old class 2 card beside it for comparison, elephant and boat top. Blank band at top of the card (tilted; measure in scene) |
| L BL | `p2s5-draw` | 1440x2580 | top-down, the same card, sun, heart and boy done, Mummy outlined, his right hand colouring her saree with a pink pen; the old card propped at the top; blank band on top |
| L BR | `p2s5-tie` | 1440x2575 | top-down, his two hands pulling the bow tight over the gift-paper strip; ribbon roll beside |
| single | `p2s5-cut` | 1440x2559 | top-down, opened wedding card (red outside, off-white inside with red-gold border), red scissors cutting an off-white rectangle out, offcuts beside, elephant and ribbon top. Raw `edits/p2s5-cut2-raw.png` |

Checked at full size: headphones over both ears (no ear showing), five fingers, phone screens face him, no text or
logos, no tears; him at about 45 percent of the frame, room on both sides. Known small mismatch: the hero card's
drawing is only a little wobblier than the child's (the difference reads best in `p2s5-card-hero2` side by side).

Mouths: `mouths/p2s5-whisper/` (closed, slightly open, open, wide; all small whisper shapes), `check/p2s5-whisper-mouths.png`.
The panel's own mouth is slightly open; mouth0 closes it. The phone's top edge is just right of the mouth ellipse.

```bash
$py scripts/crop_grid.py $A/p2-gridJ.png $A p2s5-whisper p2s5-listen p2s5-nod p2s5-done
$py scripts/crop_grid.py $A/p2-gridK.png $A p2s5-cutK p2s5-drawK p2s5-write p2s5-tieK   # only p2s5-write kept
$py scripts/crop_grid.py $A/p2-gridL.png $A p2s5-card-hero p2s5-card-hero2 p2s5-draw p2s5-tie
cp $A/edits/p2s5-cut2-raw.png $A/p2s5-cut.png
scripts/upscale_art.sh $A/p2s5-{whisper,listen,nod,done,write,card-hero,card-hero2,draw,tie,cut}.png
$py scripts/align_mouths.py crop $A/p2s5-whisper-hd.png 610 790 380 $A/mouths/p2s5-whisper
$py scripts/align_mouths.py cut  $A/mouths/p2s5-whisper $A/mouths/p2s5-whisper/grid.png 195 240
```

S5 text quads (hd px TL TR BR BL, flood fill of the blank paper; baked by `video-p2/s5/make_art.py`):
- `p2s5-card-hero` front band 219,675 1228,655 1248,903 210,918; `p2s5-tie` front band 111,753 984,558 1046,783 159,982:
  "HAPPY BIRTHDAY" / "MUMMY" (S4 crayon recipe, seed 7, the same on both). `p2s5-draw` band left blank (not lettered yet).
- `p2s5-write` left page 142,818 683,825 715,1712 238,1753; text quad 170,862 690,868 700,1330 182,1334, THREE lines
  "MUMY" / "I LUV YOU." / "SOURABH 2-B" (his grown-up hand: Patrick Hand OFL, black ink; the child's card in S4 is two
  lines). Written copy `p2s5-write.png`, blank `p2s5-write0.png` (write-on in make_s5.py).

## S7: her door, 11:55 (2026-10-06)

Chats (fresh, Sourabh's Chrome; uploads of `brand/characters/mummy-beta-sheet.png`, `edits/ref-s5r-door-941.png` (P1
s5r-door, ONLY for the dupatta colour), `edits/ref-hall-up-900.png`, `edits/ref-b-talk2-941.png`, `edits/ref-done-941.png`,
`edits/ref-card-front-941.png` (crop 100,450 to 1340,2350 of p2s5-card-hero-hd), plus the S7 panels named below):
- Grid M (three tries in one chat): https://chatgpt.com/c/6ac4c525-b67c-83ec-a57b-a5a5097af562 . Try 1 drew her at 70 to
  80 percent of the height (`edits/p2-gridM-try1.png`, not used); try 2 = `p2-gridM.png`; try 3 (a middle framing for the
  doorway) = `p2-gridM2.png`.
- Grid N + the single `him` redraw: https://chatgpt.com/c/6ac4c6e7-ecc0-83ee-ac6c-999220cddafa (also uploaded `p2s7-door.png`).
  The grid's TL drew Mummy in the doorway behind him (wrong angle, he was 70 percent tall); replaced by a single 9:16
  image `edits/p2s7-him-raw2.png`.
- Grid O + the single `palm` redraw: https://chatgpt.com/c/6ac4c866-c9e8-83ee-81a9-627c9ad3ee9b (uploaded `p2s7-door.png`,
  `edits/p2s7-him-raw2.png`). Grid O TL had them at about 80 percent; replaced by a single 9:16 `edits/p2s7-palm-raw2.png`.
- Every edit and the three mouth grids: https://chatgpt.com/c/6ac4c985-cf7c-83e8-adf0-24db5c590f12

Sourabh (2026-10-06, during the art): at 11:55 she has not slept yet but was about to, so she looks a little SLEEPY
(heavy half-lowered lids, soft drowsy eyes, a little puffy, hair a bit loose, braid a bit messy; awake enough to talk, no
yawn). The grids were drawn before this; `door`, `mum`, `ots` and `palm` got a "sleepy" head edit (below) that is now
their base; the awake versions are kept as `edits/p2s7-{door,mum,ots,palm}-awake-hd.png`. `dupatta` (eyes closed) was
left as drawn. The SPARES (`mum-b`, `palm-b`, `dupatta-b`) are NOT sleepy-edited.

| Slot | Panel | hd size | Notes |
|---|---|---|---|
| M TL | `p2s7-dupatta` | 1440x2568 | sits on the bed edge pulling the mint dupatta on with both hands, eyes closed, small pressed smile; phone (dark, face down) on the sheet by the pillow; lamp low; her door SHUT, no line. About 55 percent of the height (head to feet sitting), room both sides |
| M2 TL | `p2s7-door` (TALK, sleepy) | 1440x2568 | full body in the open doorway (about 62 percent head to feet), right hand on the door edge, lamp-lit room behind, chest of drawers with the domed plate RIGHT of the door, warm spill on the tiles |
| M2 BL | `p2s7-mum` (TALK, sleepy) | 1440x2580 | waist-up in the doorway (face about 26 percent of the width), same doorway angle as `door` but closer; plate at the lower right; hands below the frame |
| M2 BR | `p2s7-ots` (sleepy) | 1440x2580 | over his LEFT shoulder (his hair, ear area and a headphone cup dark at the lower left, about 30 percent of the width); she waist-up in the doorway; plate right |
| M TR | `p2s7-door-wide` (ALTERNATIVE to `door`, awake, no mouth set) | 1440x2568 | the storyboard framing: she in the open doorway from the hall, full body about 45 percent of the height, a lot of dark hall above, chest of drawers with the domed plate fully in frame right. Face small (about 120 px on the 1080 frame). Using it costs one sleepy face edit and one mouth grid |
| M2 TR | `p2s7-mum-b` (SPARE, awake) | 1440x2568 | a closer angle from the right (face about 26 percent of the width, she fills more of the frame) |
| N TR | `p2s7-hand` (INSERT) | 1440x2710 | his two hands hold the card out (red-and-gold BACK, ribbon tied, bow), her bangled right hand takes the top edge; taller than 9:16 (crop at cover) |
| N BL | `p2s7-thumb` (INSERT, POV) | 1440x2570 | her two hands hold the card upright toward her; face BLANK off-white in a red-gold border; flower gift-paper strip + tied ribbon and bow at the bottom; thumbs on the side edges |
| N BR | `p2s7-inside` (INSERT, POV) | 1440x2586 | the card open, both pages BLANK cream in a red-gold border, ribbon loose over her fingers, gift paper loose |
| single | `p2s7-him` (TALK) | 1440x2559 | `edits/p2s7-him-raw2.png`: reverse angle from her doorway (her door frame a warm sliver on both edges), he stands mid-hall head to feet about 55 percent, card corner at his hip behind his back, slides on, headphones on the neck, his room glowing blue at the far end. Face then edited (below) |
| single | `p2s7-palm` (sleepy) | 1440x2559 | `edits/p2s7-palm-raw2.png`: wide two-shot from down the hall, each about 42 percent; her right palm on his LEFT cheek, card held flat to her chest (red-and-gold back out) with the ribbon hanging; his eyes lowered; chest of drawers with the plate right |
| O TR | `p2s7-palm-b` (SPARE, awake) | 1440x2557 | the same moment from behind him, both about 80 percent tall (over the framing rule) |
| O BL | `p2s7-dupatta-b` (SPARE) | 1440x2566 | standing, swinging the dupatta round her shoulders, eyes closed; about 70 percent tall |
| O BR | `p2s7-hall` (SPARE) | 1440x2572 | side-on at her shut door, fist raised, card behind his back (tied ribbon), plate on the chest, warm line under the door |

Single edits (Version B: square crop of the hd panel resized to 1024, edit, fit back with `edits/fitpaste.py` (border
fit; `ringfit.py` tried for mum), feathered paste; outside the mask pixel-identical to the base). Polygons are hd px
(`edits/s7poly.py` converts the 600 px view coordinates used while drawing them):

| File | Base | Upload / raw / placement / mask |
|---|---|---|
| `p2s7-door-hd` (sleepy) | `edits/p2s7-door-awake-hd` | `edits/door-sleepy-crop-470-520-620.png`; raw `edits/p2s7-door-sleepy-raw1.png` at 470,520 size 620 (mad 4.7); poly 573,603 780,551 966,582 1012,727 992,861 961,954 992,975 992,1109 878,1109 858,975 811,933 728,954 635,913 568,830, blur 10 (head, loose hair, upper braid) |
| `p2s7-mum-hd` (sleepy) | `edits/p2s7-mum-awake-hd` | `edits/mum-sleepy-crop-440-560-680.png`; raw `edits/p2s7-mum-sleepy-raw1.png` at 428,582 size 695 (ring mad 13.3: the raw redrew the head a little lower); poly 542,685 780,628 984,673 1058,843 1035,991 1012,1093 1046,1104 1046,1212 922,1212 910,1093 837,1059 723,1070 621,1036 559,934, blur 12 |
| `p2s7-ots-hd` (sleepy) | `edits/p2s7-ots-awake-hd` | `edits/ots-sleepy-crop-540-580-660.png`; raw `edits/p2s7-ots-sleepy-raw1.png` at 541,597 size 661 (mad 12.5); poly 644,723 870,684 1068,734 1134,888 1112,1020 1090,1097 1123,1108 1123,1212 991,1212 980,1130 903,1136 815,1130 727,1075 656,954, blur 12 (neck included: a face-only cut left a double chin line). Also removes a small dark dot the grid drew on her cheek |
| `p2s7-palm-hd` (sleepy) | `edits/p2s7-palm-awake-hd` | `edits/palm-sleepy-crop-800-860-340.png`; raw `edits/p2s7-palm-sleepy-raw1.png` at 799,864 size 342 (mad 8.5); poly 840,917 959,897 1035,951 1041,1047 1021,1109 970,1109 942,1087 885,1078 845,1030, blur 6 |
| `p2s7-him-hd` (ashamed) | `edits/p2s7-him-orig-hd` | The single drew a small sheepish smile and cheek dots; mouth and brows only: lips pressed flat, corners down, no dots. `edits/him-crop-420-560-520.png`; raw `edits/p2s7-him-base-raw1.png` at 420,561 size 520 (mad 3.2); ellipse 545,720 to 755,890, blur 8 |
| `p2s7-ots-hb-hd` | `p2s7-ots-hd` (sleepy) | Smile gone, lips softly pressed, inner brows up, eyes open and shining, drowsy lids. `edits/ots-crop-560-600-620.png`; raw `edits/p2s7-ots-hb-raw1.png` at 560,615 size 621 (mad 9.0); ellipse 735,790 to 1030,1095, blur 12 (face only: hair identical to ots) |
| `p2s7-ots-recog-hd` | `p2s7-ots-hd` | Eyes down at her waist, widened, brows up, lips parted. Same upload; raw `edits/p2s7-ots-recog-raw1.png` at 557,608 size 637 (mad 12.8); the ots sleepy head poly, blur 12 (the raw drew the head a little larger: a face-only ellipse doubled the ear) |
| `p2s7-ots-read-hd` | `p2s7-ots-recog-hd` (deliberately, for the 36.30 HARD swap: read carries recog's hair, so only the face changes) | Eyes closed in the long blink, lips pressed, inner brows up (a faint soft smile remains in the mouth). Upload `edits/ots-crop-560-600-620.png` (the sleepy ots); raw `edits/p2s7-ots-read-raw1.png` at 556,608 size 638 (mad 14.8 vs ots); ellipse 690,770 to 1040,1115, blur 12 (wide enough to take the raw's own ear: a narrower ellipse doubled the earring or ghosted the open eye). recog vs read differ only inside 659,741 to 1071,1143 |
| `p2s7-him-up-hd` | `p2s7-him-hd` (ashamed) | Eyes up, straight at her, brows up and together, lips closed, no smile; the head lifts a touch. `edits/him2-crop-420-560-520.png`; raw `edits/p2s7-him-up-raw1.png` at 420,561 size 520 (mad 5.0); poly 520,621 680,595 788,655 788,777 758,846 719,907 598,907 559,837 528,759, blur 8 (hair and neck included) |
| `p2s7-thumb-on-hd` | `p2s7-thumb-hd` | Her LEFT thumb (image left; her right hand cannot reach the boy) lies on the blank card with its tip on the boy's face point. Upload `edits/thumb-crop-0-560-800-marked.png` (red marker dot at the point, not drawn back); raw `edits/p2s7-thumb-on-raw1.png` at 0,573 size 800 (mad 9.6); poly 53,973 200,926 307,886 427,833 600,846 627,973 507,1146 453,1226 347,1240 267,1200 160,1146 53,1080, blur 4. Changed box 47,829 to 631,1248. A faint join on the gift-paper strip under the thumb root (about 300,1220): the builder's thumb mask should end at the strip's top edge |
| `p2s7-palm2-hd` | `p2s7-palm-hd` (sleepy) | Her thumb one stroke toward his ear, his small shy smile, eyes still low. `edits/palm-crop-560-820-700.png`; raw `edits/p2s7-palm2-raw1.png` at 559,821 size 701 (mad 4.9); poly 612,925 700,913 764,948 770,1042 729,1106 671,1112 630,1053, blur 6 (her face, the card and both bodies pixel-identical) |

Card quads (hd px TL TR BR BL, edge-line fit of the blank paper, `quad` method in the S7 art session):
- `p2s7-thumb` blank front (above the gift strip): 233,421 1121,320 1199,1098 312,1220. `p2s7-thumb-on`: identical
  outside the changed box above.
- `p2s5-card-hero` front, the matching region (off-white face above its gift strip, measured by eye on a 100 px grid):
  213,672 1248,667 1253,1720 208,1720. Mapping it onto the thumb quad puts the drawn BOY's face (hero 525,1350) at
  **559,904** in `p2s7-thumb` hd px (the thumb-on target). The builder re-measures after compositing.
- `p2s7-inside` right page 713,530 1316,407 1270,1283 725,1374; left page about 160,428 720,512 720,1372 172,1292 (by eye;
  re-measure). S5 wrote on the LEFT page.

Mouth sets (`mouths/<panel>/mouth0..3.png`, check.png checked; box = x y size on the hd panel; overlay at scale 1 in a
1080x1920 frame: left = x*0.75, top = y*0.75 - off, size*0.75):

| Panel | Expression kept | Face box (hd) | Mouth centre (face px) | off | left, top, size (1080x1920) |
|---|---|---|---|---|---|
| `p2s7-door` | small warm smile, drowsy kind eyes | 560 640 380 | 211, 227 | 3.0 | 420, 477, 285 |
| `p2s7-mum` | tender smile, drowsy shining eyes | 580 750 380 | 221, 251 | 7.5 | 435, 555, 285 |
| `p2s7-him` | (round 1 face, SUPERSEDED: see round 2) | 515 690 300 | 165, 181 | -0.4 | 386, 518, 225 |

Checked at full size: headphones round his neck (both cups on the neck) in `him`, `him-up`, `palm`, `palm2`, `hall`;
slides on; her bangles, studs, bindi, braid and the same pale mint dupatta with the maroon border in every Mummy panel;
no tears or cheek dots on the used panels; every card face and page blank; card BACK toward the camera in `him`,
`hand`, `palm`; phone face down in `dupatta`; door shut with no line in `dupatta`. Contact sheet:
`video-p2/s7/contact-sheet.jpg`. Known compromises: see the S7 art report (framing of `door`/`mum`, small faces in `him`
and `palm`, ribbon in `palm` drawn still round the card with long loose tails).

```bash
$py scripts/crop_grid.py $A/p2-gridM.png $A p2s7-dupatta p2s7-door-wide x2 x3   # dupatta, and door-wide as the framing alternative
$py scripts/crop_grid.py $A/p2-gridM2.png $A p2s7-door p2s7-mum-b p2s7-mum p2s7-ots
# grid N: crop_grid finds only one column (the two rows' gutters differ); cropped per row: TR 500,0 to 941,830
# (hand), BL 0,835 to 469,1672 (thumb), BR 475,835 to 941,1672 (inside)
$py scripts/crop_grid.py $A/p2-gridO.png $A p2s7-palm-b x p2s7-dupatta-b p2s7-hall
cp $A/edits/p2s7-him-raw2.png $A/p2s7-him.png; cp $A/edits/p2s7-palm-raw2.png $A/p2s7-palm.png
scripts/upscale_art.sh $A/p2s7-{dupatta,door-wide,door,mum,mum-b,ots,him,hand,thumb,inside,palm,palm-b,dupatta-b,hall}.png
for p in door mum ots palm; do cp $A/p2s7-$p-hd.png $A/edits/p2s7-$p-awake-hd.png; done; cp $A/p2s7-him-hd.png $A/edits/p2s7-him-orig-hd.png
$py $A/edits/fitpaste.py paste $A/edits/p2s7-door-awake-hd.png $A/edits/p2s7-door-sleepy-raw1.png 470 520 620 $A/p2s7-door-hd.png 10 poly 573,603 780,551 966,582 1012,727 992,861 961,954 992,975 992,1109 878,1109 858,975 811,933 728,954 635,913 568,830
$py $A/edits/fitpaste.py paste $A/edits/p2s7-mum-awake-hd.png $A/edits/p2s7-mum-sleepy-raw1.png 428 582 695 $A/p2s7-mum-hd.png 12 poly 542,685 780,628 984,673 1058,843 1035,991 1012,1093 1046,1104 1046,1212 922,1212 910,1093 837,1059 723,1070 621,1036 559,934
$py $A/edits/fitpaste.py paste $A/edits/p2s7-ots-awake-hd.png $A/edits/p2s7-ots-sleepy-raw1.png 541 597 661 $A/p2s7-ots-hd.png 12 poly 644,723 870,684 1068,734 1134,888 1112,1020 1090,1097 1123,1108 1123,1212 991,1212 980,1130 903,1136 815,1130 727,1075 656,954
$py $A/edits/fitpaste.py paste $A/edits/p2s7-palm-awake-hd.png $A/edits/p2s7-palm-sleepy-raw1.png 799 864 342 $A/p2s7-palm-hd.png 6 poly 840,917 959,897 1035,951 1041,1047 1021,1109 970,1109 942,1087 885,1078 845,1030
$py $A/edits/fitpaste.py paste $A/edits/p2s7-him-orig-hd.png $A/edits/p2s7-him-base-raw1.png 420 561 520 $A/p2s7-him-hd.png 8 ellipse 545 720 755 890
$py $A/edits/fitpaste.py paste $A/p2s7-ots-hd.png $A/edits/p2s7-ots-hb-raw1.png 560 615 621 $A/p2s7-ots-hb-hd.png 12 ellipse 735 790 1030 1095
$py $A/edits/fitpaste.py paste $A/p2s7-ots-hd.png $A/edits/p2s7-ots-recog-raw1.png 557 608 637 $A/p2s7-ots-recog-hd.png 12 poly 644,723 870,684 1068,734 1134,888 1112,1020 1090,1097 1123,1108 1123,1212 991,1212 980,1130 903,1136 815,1130 727,1075 656,954
$py $A/edits/fitpaste.py paste $A/p2s7-ots-recog-hd.png $A/edits/p2s7-ots-read-raw1.png 556 608 638 $A/p2s7-ots-read-hd.png 12 ellipse 690 770 1040 1115
$py $A/edits/fitpaste.py paste $A/p2s7-him-hd.png $A/edits/p2s7-him-up-raw1.png 420 561 520 $A/p2s7-him-up-hd.png 8 poly 520,621 680,595 788,655 788,777 758,846 719,907 598,907 559,837 528,759
$py $A/edits/fitpaste.py paste $A/p2s7-thumb-hd.png $A/edits/p2s7-thumb-on-raw1.png 0 573 800 $A/p2s7-thumb-on-hd.png 4 poly 53,973 200,926 307,886 427,833 600,846 627,973 507,1146 453,1226 347,1240 267,1200 160,1146 53,1080
$py $A/edits/fitpaste.py paste $A/p2s7-palm-hd.png $A/edits/p2s7-palm2-raw1.png 559 821 701 $A/p2s7-palm2-hd.png 6 poly 612,925 700,913 764,948 770,1042 729,1106 671,1112 630,1053
$py scripts/align_mouths.py crop $A/p2s7-door-hd.png 560 640 380 $A/mouths/p2s7-door
$py scripts/align_mouths.py cut  $A/mouths/p2s7-door $A/mouths/p2s7-door/grid.png 211 227
$py scripts/align_mouths.py crop $A/p2s7-mum-hd.png 580 750 380 $A/mouths/p2s7-mum
$py scripts/align_mouths.py cut  $A/mouths/p2s7-mum $A/mouths/p2s7-mum/grid.png 221 251
$py scripts/align_mouths.py crop $A/p2s7-him-hd.png 515 690 300 $A/mouths/p2s7-him
$py scripts/align_mouths.py cut  $A/mouths/p2s7-him $A/mouths/p2s7-him/grid.png 165 181
```

### S7 round 2 (2026-10-06, after Sourabh's v1 review)

Chat (fresh): https://chatgpt.com/c/6ac4e5c2-0aa0-83ec-81f4-30915d426582 (all round 2 edits, the stepback single and four
mouth grids; two "error on my side" replies were retried once each). Round 1 versions kept for the record:
`edits/p2s7-{palm,palm2,him,him-up}-v1-hd.png`.

| File | Base | What / upload / raw / placement / mask |
|---|---|---|
| `p2s7-knock-back-hd` (NEW) | `p2s1-knock-close-hd` | Fist pulled back about a hand's width from the wood, wrist cocked. Upload `edits/knock-crop-0-400-1200.png`; raw `edits/p2s7-knock-back-raw1.png` at 0,400 size 1200 (mad 13.1); poly 200,900 236,580 320,430 600,416 1184,416 1184,860 880,1070 630,1584 0,1584 0,1170, blur 8. Door, handle, sleeve edge, the warm line (below y 1600) pixel-identical. The pasted door inside the polygon is the raw's redraw (same planks; a faint softer shadow where the old fist was) |
| `p2s7-knock-hit-hd` (NEW) | `p2s1-knock-close-hd` | Knuckles ON the wood (fist a touch further in and higher, arm straighter). Raw `edits/p2s7-knock-hit-raw1.png` at 0,405 size 1227 (mad 11.0). The raw's door planks sit a few px off the base's, so a plain paste ghosted plank lines; built with `edits/armswap.py` instead: the base arm is erased by per-column vertical interpolation of the door (grooves stay exactly where they are), then only the raw's arm (skin plus a thin outline) is laid on. `armswap.py base raw 0 405 1227 out 200,900 236,580 360,412 1180,412 1180,860 880,1070 630,1600 0,1600 0,1170` (OLDGROW 20, NEWGROW 8). Sequence: knock-close (raised) -> knock-back -> knock-hit by hard swaps |
| `p2s7-palm-hd` (v2) | `edits/p2s7-palm-v1-hd` | Ribbon UNTIED (no bow, hangs straight from her fingers) and her palm moved up onto his cheek (fingers on the cheek, thumb toward the cheekbone). Upload `edits/palm-r2-crop-560-820-700.png`; raw `edits/p2s7-palm-r2-raw1.png` at 560,824 size 700 (mad 7.4); two polys: hand 636,966 723,948 747,1042 723,1106 822,1164 799,1211 671,1135 648,1077 and card/ribbon 834,1137 978,1137 989,1281 951,1479 849,1479 838,1287, blur 6. Both faces pixel-identical to v1 |
| `p2s7-palm2-hd` (v2) | `p2s7-palm-hd` (v2) | Rebuilt from the NEW palm (not palm2 v1), because the hand moved: a palm2 built on its old base would jump hands across the 0.4 s dissolve. Thumb one stroke toward his ear, his small shy smile. Upload `edits/palm-r2b-crop-560-820-700.png`; raw `edits/p2s7-palm2-r2-raw1.png` at 561,819 size 709 (mad 10.8); poly 612,925 700,908 764,942 776,1048 735,1112 671,1118 630,1053, blur 6. Ribbon and her face identical to palm |
| `p2s7-him-hd` (v2) | `edits/p2s7-him-orig-hd` | ASHAMED: heavy lowered lids (no white above the iris), eyes down, brows drawn together and up, lips pressed flat. Upload `edits/him-crop-420-560-520.png`; raw `edits/p2s7-him-r2-raw1.png` at 420,561 size 520 (mad 5.1); poly 520,621 680,595 788,655 788,777 758,846 719,907 598,907 559,837 528,759, blur 8 |
| `p2s7-him-up-hd` (v2) | `p2s7-him-hd` (v2) | Eyes up to her, lids still heavy, brows up and together, lips pressed. Upload `edits/him3-crop-420-560-520.png`; raw `edits/p2s7-him-up-raw1.png` -> `edits/p2s7-him-up-r2-raw1.png` at 420,565 size 521 (mad 5.6); same poly, blur 8 |
| `p2s7-stepback-hd` (NEW single) | | From the hall side (her door RIGHT, shut, warm line under it; chest of drawers with the domed plate right of it; hanging plant, prints, rug, his room glowing blue far behind): he stands a step back from her door, side-on, card behind his back (a red edge at his hip), headphones round the neck, slides on; head to feet about 48 percent of the height. Uploads `mummy-beta-sheet.png`, `edits/ref-hall-up-900.png`, `p2s7-hall.png`, `edits/p2s7-him-raw2.png`; raw `edits/p2s7-stepback-raw1.png` cropped 18,30 to 923,1639 (drops warm frame strips the raw drew on both edges) to `p2s7-stepback.png`, upscaled. Face then edited to anxious-ashamed (the raw had wide eyes, a little smile, a cheek dot): base kept as `edits/p2s7-stepback-orig-hd.png`; upload `edits/stepback-face-480-600-360.png`; raw `edits/p2s7-stepback-face-raw2.png` (try 1 errored) at 481,600 size 362 (mad 4.3); poly 600,690 732,684 792,750 780,828 750,870 678,876 636,828 612,768, blur 6 |
| `p2s7-dooropen-hd` (NEW) | `p2s7-stepback-hd` | Her door opened inward a hand's width at the handle side, a warm wedge of lamp light across the tiles toward him, her dark shape barely visible in the gap (no face). Upload `edits/stepback-full-905.png` (the whole panel); raw `edits/p2s7-dooropen-raw2.png` (try 1 errored), fitted full-frame with `edits/fullfit.py` (scale 1.025, dx 16, dy 32, mad 7.1); poly 980,0 1262,0 1262,1990 1100,2240 900,2560 420,2560 640,1880 985,1760, blur 14. He, the hall, the chest and the plate are pixel-identical outside the door and the floor wedge. The spill reaches his feet but not his body (the raw drew almost no light on him) |
| `p2s7-door-concern-hd` (NEW) | `p2s7-door-hd` | Soft worried eyes on him, still sleepy, concerned brows, lips closed, no smile. Upload `edits/door-crop-470-520-620.png`; raw `edits/p2s7-door-concern-raw1.png` at 470,520 size 620 (fit 469,520 622, mad 4.0); ellipse 600,640 to 860,900, blur 10 |
| `p2s7-door-tease-hd` (NEW) | `p2s7-door-hd` | Brighter playful eyes (less sleepy), brows lifted, warm teasing closed smile, head tilted a little more. Same upload; raw `edits/p2s7-door-tease-raw1.png` at 468,531 size 631 (mad 12.9: the raw redrew the head tilted and a little lower); poly 585,610 780,560 960,590 1005,727 985,861 950,960 905,1000 800,960 728,950 640,905 580,830, blur 12 (head only, above the dupatta) |

New mouth sets (the old `p2s7-door` set does NOT fit door-tease or door-concern; the old him set was replaced):

| Panel | Expression kept | Face box (hd) | Mouth centre (face px) | off | left, top, size (1080x1920) |
|---|---|---|---|---|---|
| `p2s7-door-tease` | playful bright eyes, teasing smile (mouth3 = the soft laugh) | 560 650 380 | 200, 190 | 3.0 | 420, 485, 285 |
| `p2s7-door-concern` | worried, no smile | 560 640 380 | 200, 218 | 3.0 | 420, 477, 285 |
| `p2s7-him` (v2 face) | ashamed, lids heavy, small hesitant shapes | 515 690 300 | 142, 161 | -0.4 | 386, 518, 225 |

```bash
$py $A/edits/fitpaste.py paste $A/p2s1-knock-close-hd.png $A/edits/p2s7-knock-back-raw1.png 0 400 1200 $A/p2s7-knock-back-hd.png 8 poly 200,900 236,580 320,430 600,416 1184,416 1184,860 880,1070 630,1584 0,1584 0,1170
$py $A/edits/armswap.py $A/p2s1-knock-close-hd.png $A/edits/p2s7-knock-hit-raw1.png 0 405 1227 $A/p2s7-knock-hit-hd.png 200,900 236,580 360,412 1180,412 1180,860 880,1070 630,1600 0,1600 0,1170
$py $A/edits/fitpaste.py paste $A/edits/p2s7-palm-v1-hd.png $A/edits/p2s7-palm-r2-raw1.png 560 824 700 $A/p2s7-palm-hd.png 6 poly 636,966 723,948 747,1042 723,1106 822,1164 799,1211 671,1135 648,1077 poly 834,1137 978,1137 989,1281 951,1479 849,1479 838,1287
$py $A/edits/fitpaste.py paste $A/p2s7-palm-hd.png $A/edits/p2s7-palm2-r2-raw1.png 561 819 709 $A/p2s7-palm2-hd.png 6 poly 612,925 700,908 764,942 776,1048 735,1112 671,1118 630,1053
$py $A/edits/fitpaste.py paste $A/edits/p2s7-him-orig-hd.png $A/edits/p2s7-him-r2-raw1.png 420 561 520 $A/p2s7-him-hd.png 8 poly 520,621 680,595 788,655 788,777 758,846 719,907 598,907 559,837 528,759
$py $A/edits/fitpaste.py paste $A/p2s7-him-hd.png $A/edits/p2s7-him-up-r2-raw1.png 420 565 521 $A/p2s7-him-up-hd.png 8 poly 520,621 680,595 788,655 788,777 758,846 719,907 598,907 559,837 528,759
$py -c "from PIL import Image; Image.open('$A/edits/p2s7-stepback-raw1.png').convert('RGB').crop((18,30,923,1639)).save('$A/p2s7-stepback.png')"; scripts/upscale_art.sh $A/p2s7-stepback.png; cp $A/p2s7-stepback-hd.png $A/edits/p2s7-stepback-orig-hd.png
$py $A/edits/fitpaste.py paste $A/edits/p2s7-stepback-orig-hd.png $A/edits/p2s7-stepback-face-raw2.png 481 600 362 $A/p2s7-stepback-hd.png 6 poly 600,690 732,684 792,750 780,828 750,870 678,876 636,828 612,768
$py $A/edits/fullfit.py $A/p2s7-stepback-hd.png $A/edits/p2s7-dooropen-raw2.png $A/p2s7-dooropen-hd.png 14 980,0 1262,0 1262,1990 1100,2240 900,2560 420,2560 640,1880 985,1760
$py $A/edits/fitpaste.py paste $A/p2s7-door-hd.png $A/edits/p2s7-door-concern-raw1.png 470 520 620 $A/p2s7-door-concern-hd.png 10 ellipse 600 640 860 900
$py $A/edits/fitpaste.py paste $A/p2s7-door-hd.png $A/edits/p2s7-door-tease-raw1.png 468 531 631 $A/p2s7-door-tease-hd.png 12 poly 585,610 780,560 960,590 1005,727 985,861 950,960 905,1000 800,960 728,950 640,905 580,830
$py scripts/align_mouths.py crop $A/p2s7-door-tease-hd.png 560 650 380 $A/mouths/p2s7-door-tease
$py scripts/align_mouths.py cut  $A/mouths/p2s7-door-tease $A/mouths/p2s7-door-tease/grid.png 200 190
$py scripts/align_mouths.py crop $A/p2s7-door-concern-hd.png 560 640 380 $A/mouths/p2s7-door-concern
$py scripts/align_mouths.py cut  $A/mouths/p2s7-door-concern $A/mouths/p2s7-door-concern/grid.png 200 218
$py scripts/align_mouths.py crop $A/p2s7-him-hd.png 515 690 300 $A/mouths/p2s7-him
$py scripts/align_mouths.py cut  $A/mouths/p2s7-him $A/mouths/p2s7-him/grid.png 142 161
```

### S7 v3 (2026-10-06, STORYBOARD-v3 art list; PARTIAL: the ChatGPT image limit was reached)

Chats (fresh, Sourabh's Chrome). Uploads for both art chats: `mummy-beta-sheet.png`, `edits/ref-hall-up-900.png`,
`edits/ref-s5r-door-941.png`, `edits/ref-done-941.png`, `edits/ref-card-front-941.png`, and new 941 px copies
`edits/ref-s7door-941.png`, `edits/ref-s7palm-941.png`, `edits/ref-s7ots-941.png` (Grid Q also got
`edits/p2s7-two-give-raw1.png` as the "moment before"). The storyboard style wrapper was used verbatim.
- Grid P + singles: https://chatgpt.com/c/6ac50410-52d8-83ee-b7c4-f819410b4b9b . `p2-gridP.png` drew everyone at 70 to
  80 percent of the height and the hide insert from BEHIND him: no panel kept. Each panel redrawn as a single 9:16.
- Grid Q + singles: https://chatgpt.com/c/6ac5078c-92bc-83e8-b147-67a00aad2669 . `p2-gridQ.png`: BR kept (`pov-open`);
  TL/TR drew her head-to-waist at 75 percent (redrawn as singles); BL (`pov-front`) kept first, then redrawn because its
  blank face was 1.31:1 (S5's lettered face is square: a 24 percent squash of the drawing); the grid BL is kept as
  `edits/p2s7-pov-front-grid-hd.png`.
- Edits and the mouth grid: https://chatgpt.com/c/6ac50a67-e044-83ec-9c73-d798fee78f47

| Panel | Source | hd size | Notes |
|---|---|---|---|
| `p2s7-two-step` | single `edits/p2s7-two-step-raw1.png` | 1440x2559 | side-on from the hall, him LEFT with the card (tied, back up) low in both hands, her RIGHT on the threshold, LEFT hand on the door edge, braid screen right; chest of drawers with the domed plate right, rug left, his blue room far left. Head to feet about 45 percent. He has a hint of a smile (small at frame size); the card reads a little thick |
| `p2s7-two-give` | single `edits/p2s7-two-give-raw1.png` | 1440x2559 | same axis, closer (bottom edge at their knees, heads at about 32 percent from the top; head to waist about 40 percent): four hands on the tied card at waist height; his eyes down, lips pressed; her warm closed smile, shining eyes, slightly worried brows (the hidden hurt) |
| `p2s7-palm-close` | single `edits/p2s7-palm-close-raw1.png` | 1440x2559 | same camera and scale as two-give: her right palm on his cheek (fingers toward his mouth, thumb hidden), left hand holds the closed card at her chest, ribbon UNTIED hanging; her small true smile; his eyes lowered, hands at his sides |
| `p2s7-hide` | single `edits/p2s7-hide-raw1.png` | 1440x2559 | insert from the FRONT, chest to knees: the card's red-gold corner and tied bow peek past his right hip (screen left), his fingers on its edge; his hand reads as half behind him rather than pressed to his back |
| `p2s7-ots2` (TALK) | single `edits/p2s7-ots2-raw1.png` (kept as `edits/p2s7-ots2-orig-hd.png`), then a BRIGHT face edit | 1440x2559 | over his shoulder (curly head, ear, headphone cup on the neck, navy shoulder at the LEFT third); she stands on the threshold head to feet (head-to-waist about 36 percent, whole figure about 70 percent), closed tied card upright at lower chest in both hands, back to us. Bright edit: upload `edits/ots2face-crop-560-560-600.png`; raw `edits/p2s7-ots2-bright-raw1.png` at 560,560 size 600 (mad 3.5); ellipse 680,750 to 1000,1060, blur 12 |
| `p2s7-ots2-offer` | single `edits/p2s7-ots2-offer-raw1.png` | 1440x2559 | the same camera (background identical in layout): his two hands reach in from the lower left holding the tied card at her waist height; her hands at her sides (right hand hidden behind the card); soft tired small smile |
| `p2s7-pov-front` | single `edits/p2s7-pov-front-raw2.png` | 1440x2559 | her standing view: card upright at chest, BLANK face (square-ish) in the red-gold border, gift strip with the tied bow, thumbs on the side edges at strip height; his navy t-shirt, headphones and hands beyond, a thin dupatta strip at the bottom |
| `p2s7-pov-open` | Grid Q BR | 1440x2588 | the card open, both pages blank cream, ribbon loose over her fingers, gift strip pieces loose; his torso and slides beyond. The bottom edge has a big fold of mint dupatta (reads a little like a lap) |

Card quads (hd px TL TR BR BL, edge-line fit of the paper, scratchpad `quad.py`):
- `p2s7-pov-front` blank face (above the gift strip): **348,675 1079,662 1103,1355 341,1366** (about 735 x 690; S5's face
  is 1040 x 1050: a 7 percent squash). Mapping `HERO_Q` onto it puts the drawn BOY's face (hero 525,1350) at
  **571,1114** hd (the `pov-thumb` target; marked on `edits/povthumb-crop-150-900-700-marked.png`).
- `p2s7-pov-open` left page about 154,578 705,654 710,1530 97,1240; right page about 708,652 1295,566 1338,1290 718,1533;
  the fold at x 708 (y 700) to 713 (y 1350). By flood fill, the gift-strip pieces cover the lower outer corners: re-measure.

Single edits (Version B; outside the mask pixel-identical; changed boxes from `fitpaste.py`):

| File | Base | Upload / raw / placement / mask |
|---|---|---|
| `p2s7-door-notice-hd` | `p2s7-door-tease-hd` | Eyes down-left, lids a little lowered. Upload `edits/doortease-crop-470-520-620.png`; raw `edits/p2s7-door-notice-raw1.png` at 470,525 size 620 (mad 4.9); poly 610,690 700,630 860,625 945,680 945,760 880,790 760,795 745,828 640,830 605,780, blur 5. Changed box 595,616 to 953,842; rows from 840 down max diff 2. BUT the door-tease mouth sprites reach up over her lower (screen-left) eye (alpha up to 255 at about hd 700 to 735, 795 to 820), so the tease set would paint the old eye back: a NEW set `mouths/p2s7-door-notice/` = the tease mouths with their RGB replaced by door-notice pixels wherever the panel changed (same box 560 650 380, same mouth centre 200,190, same overlay 420, 485, 285); `check.png` clean |
| `p2s7-mum-hand-hd` | `p2s7-mum-hd` | Her LEFT forearm rising beside the braid, hand on the door edge, bangles, lavender sleeve. Try 1 (`edits/p2s7-mum-hand-raw1.png`, crop 700,1000,740) drew the arm crossing her body and redrew the drape: not used. Upload `edits/mumhand-crop-700-1150-740.png`; raw `edits/p2s7-mum-hand-raw2.png` at 699,1153 size 741 (mad 5.9); poly 1068,1316 1191,1308 1198,1520 1134,1563 1134,1686 1076,1674 1060,1520, blur 5. Changed box 1052,1301 to 1204,1695; face box (580,750,380) diff 0, so the `mum` mouth set fits |
| `p2s7-dooropen-braid-hd` | `p2s7-dooropen-hd` | Head silhouette with the braid down over the shoulder (no bun) in the lit gap. Try 1 (`edits/p2s7-dooropen-braid-raw1.png`, crop 760,560,680) cut the head off: not used. Upload `edits/dooropen-crop-800-330-640.png`; raw `edits/p2s7-dooropen-braid-raw2.png`; fit said 796,331 size 620 (mad 10.1) but the raw's gap sat 11 px right, so placed at **785**,331 size 620; poly 1182,430 1214,430 1214,880 1182,880 (the gap only), blur 2. Changed box 1178,426 to 1218,884 |
| `p2s7-ots2-offer-hb-hd` | `p2s7-ots2-offer-hd` | Moved: inner brows up, eyes wide and shining, lips softly pressed (a trace of the smile stays). Upload `edits/offerface-crop-560-560-600.png`; raw `edits/p2s7-ots2-offer-hb-raw1.png` at 560,568 size 600 (mad 5.3); ellipse 680,750 to 1000,1065, blur 12 |
| `p2s7-ots2-down-hd` | `p2s7-ots2-hd` | Eyes down on the card, tender small smile, inner brows a little up. Upload `edits/ots2face2-crop-560-560-600.png` (from the bright ots2); raw `edits/p2s7-ots2-down-raw1.png` at 559,568 size 603 (mad 6.6); ellipse 680,750 to 1000,1065, blur 12 |
| `p2s7-ots2-recog-hd` | `p2s7-ots2-hd` | Eyes widened (looking down-forward), brows up, lips parted, no smile. Same upload; raw `edits/p2s7-ots2-recog-raw1.png` at 555,565 size 607 (mad 6.5); ellipse 680,750 to 1000,1065, blur 12 |

NOT MADE (image limit): `p2s7-ots2-untie`, `p2s7-ots2-press`, `p2s7-ots2-press-up`, `p2s7-pov-thumb`, `p2s7-palm-close2`.
Their uploads are ready: `edits/ots2full2-crop-440-600-1000.png` (untie and press, from the bright ots2),
`edits/povthumb-crop-150-900-700-marked.png` (red dot at the boy point 571,1114), `edits/palmclose-crop-300-800-600.png`.

Mouth set (`mouths/p2s7-ots2/`, check.png clean; the BRIGHT smiling shapes: closed smile, slightly open, open, a
little more open):

| Panel | Expression kept | Face box (hd) | Mouth centre (face px) | off | left, top, size (1080x1920) |
|---|---|---|---|---|---|
| `p2s7-ots2` | bright warm smile, smiling shining eyes, arched brows | 640 700 400 | 182, 268 | (builder: as the v2 sets) | 480, 525 - off, 300 |
| `p2s7-door-notice` | the tease mouths with notice's eyes (derived, see above) | 560 650 380 | 200, 190 | 3.0 | 420, 485, 285 |

```bash
$py scripts/crop_grid.py $A/p2-gridQ.png <tmp> x x x p2s7-pov-open   # gridQ BR only
for p in two-step two-give palm-close hide ots2 ots2-offer; do cp $A/edits/p2s7-$p-raw1.png $A/p2s7-$p.png; done
cp $A/edits/p2s7-pov-front-raw2.png $A/p2s7-pov-front.png
scripts/upscale_art.sh $A/p2s7-{two-step,two-give,palm-close,hide,ots2,ots2-offer,pov-front,pov-open}.png
cp $A/p2s7-ots2-hd.png $A/edits/p2s7-ots2-orig-hd.png
$py $A/edits/fitpaste.py paste $A/edits/p2s7-ots2-orig-hd.png $A/edits/p2s7-ots2-bright-raw1.png 560 560 600 $A/p2s7-ots2-hd.png 12 ellipse 680 750 1000 1060
$py $A/edits/fitpaste.py paste $A/p2s7-door-tease-hd.png $A/edits/p2s7-door-notice-raw1.png 470 525 620 $A/p2s7-door-notice-hd.png 5 poly 610,690 700,630 860,625 945,680 945,760 880,790 760,795 745,828 640,830 605,780
$py $A/edits/fitpaste.py paste $A/p2s7-mum-hd.png $A/edits/p2s7-mum-hand-raw2.png 699 1153 741 $A/p2s7-mum-hand-hd.png 5 poly 1068,1316 1191,1308 1198,1520 1134,1563 1134,1686 1076,1674 1060,1520
$py $A/edits/fitpaste.py paste $A/p2s7-dooropen-hd.png $A/edits/p2s7-dooropen-braid-raw2.png 785 331 620 $A/p2s7-dooropen-braid-hd.png 2 poly 1182,430 1214,430 1214,880 1182,880
$py $A/edits/fitpaste.py paste $A/p2s7-ots2-offer-hd.png $A/edits/p2s7-ots2-offer-hb-raw1.png 560 568 600 $A/p2s7-ots2-offer-hb-hd.png 12 ellipse 680 750 1000 1065
$py $A/edits/fitpaste.py paste $A/p2s7-ots2-hd.png $A/edits/p2s7-ots2-down-raw1.png 559 568 603 $A/p2s7-ots2-down-hd.png 12 ellipse 680 750 1000 1065
$py $A/edits/fitpaste.py paste $A/p2s7-ots2-hd.png $A/edits/p2s7-ots2-recog-raw1.png 555 565 607 $A/p2s7-ots2-recog-hd.png 12 ellipse 680 750 1000 1065
$py scripts/align_mouths.py crop $A/p2s7-ots2-hd.png 640 700 400 $A/mouths/p2s7-ots2
$py scripts/align_mouths.py cut  $A/mouths/p2s7-ots2 $A/mouths/p2s7-ots2/grid.png 182 268
# door-notice mouths: tease mouths, RGB replaced by door-notice pixels where |notice - tease| > 0 (weight min(1, diff/12))
```
Contact sheet: `video-p2/s7/snap/v3-art-sheet.jpg`; face and hand crops: `video-p2/s7/snap/v3-art-faces.jpg`.

### S7 v3 framing fix by CROP (me, 2026-10-06, after checking the art at full size)
The `ots2` family (ots2, ots2-down, ots2-offer, ots2-offer-hb, ots2-recog, and the edits still to make on them) was
drawn with her full body a few metres beyond his shoulder: the exact v2 "far apart" break. Fix without new images: the
builder crops every ots2-family panel to the SAME box, x 160, y 470, width 900 to 960, 9:16 (her head to hips, card at
her chest, his hair, ear and headphone cup at the left edge), then pushes as planned. `two-step`: crop x 240, y 620,
width 960, 9:16 (both head to feet, gap closing, closer than `him`). Test: `video-p2/s7/snap/v3-croptest.jpg`.
Mouth boxes for `ots2` must be offset by the crop (the builder applies the crop after the flap composite, or shifts the box).
Builder (v3 build, 2026-10-06): width **920** used (box 160,470 920x1636; two-step 240,620 960x1707), each crop resized to
1440x2560 by `video-p2/s7/make_art.py` (boxes in `make_s7.py` CROP); the ots2 mouth box is shifted by the crop in
`make_s7.py`. `mouths/p2s7-door-notice/box.json` written (same box and centre as door-tease). pov-open left page used for
the inside words: 140,584 704,650 704,1496 92,1450 (cap 47 frame px at scale 1.0).

### S7 v3, the last five edits (2026-10-06, after the plan upgrade)

Chats: https://chatgpt.com/c/6ac517a7-d34c-83e8-8be6-e9dbb429cd44 (pov-thumb tries 1 and 2, the untie and press HANDS,
two face tries that redrew the head tilt and were not used) and https://chatgpt.com/c/6ac50a67-e044-83ec-9c73-d798fee78f47
(the earlier edits chat, where "image A" is the bright ots2 face: the untie/press/press-up faces, pov-thumb try 3,
palm-close2). The ots2 edits are split into a HANDS-AND-CARD paste and a FACE paste, both on the uncropped bright
`p2s7-ots2-hd`; every changed pixel lies inside the coordinator's crop box (x 160 to 1080, y 470 to 2106).

| File | Base | Upload / raw / placement / mask |
|---|---|---|
| `p2s7-pov-thumb-hd` | `p2s7-pov-front-hd` | Her LEFT thumb lifted off the border onto the blank face. Try 1 (`edits/p2s7-pov-thumb-raw1.png`, crop 150,900,700) drew the whole hand bigger: not used. Upload `edits/povthumb-crop-0-880-1120-marked.png` (red dot at the boy point 571,1114); try 2 `edits/p2s7-pov-thumb-raw2.png` used (try 3 `-raw3` drew the thumb on the border edge, not used). Placed at **-9**,863 size 1145 (fit said 0,863; the raw's card border sat 9 px right); poly 0,1130 286,1121 630,1130 658,1197 630,1321 572,1378 477,1436 410,2008 0,2008, blur 5. The raw also redrew her wrist and bangles about 120 px higher, so rows 1998 to 2162 left of x 250 are rebuilt by `edits/forearmfix.py` (vertical interpolation of skin, outline and background between the raw forearm above and the base forearm below). Changed box 0,1111 to 657,2162. Thumb tip at about **592,1166**, nail centre about 560,1180: about 50 px BELOW the computed boy point 571,1114 (the thumb lands on the boy's chin/neck rather than his face; the builder checks it on the composite). A faint shading step on the forearm at y about 2000 (soft, lower left) |
| `p2s7-ots2-untie-hd` | `p2s7-ots2-hd` (bright) | Hands: upload `edits/ots2hands-crop-500-1080-640.png`; raw `edits/p2s7-ots2-untie-hands-raw1.png` at 500,1080 size 639 (mad 21: the raw redrew the dupatta folds slightly; the polygon keeps to hands, card and ribbon) poly 532,1208 692,1192 980,1213 1039,1347 1039,1533 969,1549 729,1555 719,1693 644,1693 633,1555 564,1539 527,1432, blur 6 (kept as `edits/p2s7-ots2-untie-handsonly-hd.png`). Her right fingers pull the ribbon end, bow undone, one long end hanging past the card; left hand on the card's right edge. Face: raw `edits/p2s7-ots2-untie-face-raw3.png` at 557,562 size 612 (mad 7.0), ellipse 680,750 to 1000,1065, blur 12: eyes down, lips parted, inner brows up, no smile. Face tries 1 and 2 (`-raw1`, `-raw2`) redrew the head upright: not used. Changed box 514,734 to 1052,1704 |
| `p2s7-ots2-press-hd` | `p2s7-ots2-hd` (bright) | Hands: same upload; raw `edits/p2s7-ots2-press-hands-raw1.png` at 502,1090 size 634 (mad 20) poly 617,1181 959,1171 1017,1293 1028,1533 948,1555 873,1565 868,1699 697,1699 708,1555 623,1555 591,1432 596,1293, blur 6 (kept as `edits/p2s7-ots2-press-handsonly-hd.png`): card closed, pressed flat to her upper chest under both spread hands, ribbon untied hanging down her front. Face: raw `edits/p2s7-ots2-press-face-raw3.png` (a second pass on `-raw2` that flattened the mouth) at 555,563 size 606 (mad 8.8), ellipse 680,750 to 1000,1065, blur 12: lids low, inner brows up, lips pressed flat with the corners down, chin tight, no smile, no tears. Face try 1 (`-raw1`, upright head) not used. Changed box 578,734 to 1038,1712 |
| `p2s7-ots2-press-up-hd` | `p2s7-ots2-press-hd` | Eyes lift to him, lids still heavy, lips still pressed. Raw `edits/p2s7-ots2-press-up-raw1.png` (an edit of the press face raw3) at 557,562 size 612 (mad 7.7); ellipse 665,760 to 1005,950 (eyes and brows only), blur 8. Changed box 664,751 to 1019,962 |
| `p2s7-palm-close-hd` (REPLACED, hand fix) | `edits/p2s7-palm-close-grid-hd.png` (the old single) | Her palm now flat on his cheek, thumb toward his cheekbone, fingers back toward his ear, nothing near his mouth. Upload `edits/palmclose-crop-300-800-600.png`; raw `edits/p2s7-palm-close2-raw2.png` at 296,801 size 605 (mad 7.5); poly 402,977 538,967 614,1003 629,1068 598,1134 573,1194 629,1245 674,1275 679,1366 598,1371 518,1285 483,1235 457,1184 417,1104, blur 6 (his face, her hand and forearm). Try `-raw1` (crop 300,800,600) drifted the whole arm and head: not used |
| `p2s7-palm-close2-hd` | `p2s7-palm-close-hd` (the replaced one) | Thumb one stroke up onto his cheekbone. Upload `edits/palmclose-v2-crop-300-800-600.png`; raw `edits/p2s7-palm-close2-raw3.png` at 297,802 size 604 (mad 7.7); poly 403,978 539,968 614,1003 629,1069 599,1134 580,1150 520,1158 465,1145 418,1104, blur 5 (above the bangles: a lower edge doubled them). Changed box 398,966 to 633,1166. His shy smile is NOT visible: her palm covers his mouth in this profile (the cheek blush also fades a little) |

Contact sheet of these: `video-p2/s7/snap/v3-art-sheet-5.jpg` (ots2 items shown in the crop box); full-size crops
`video-p2/s7/snap/v3-art-faces-5.jpg`.
Builder (v4 build): the card-front drawing on pov-front AND pov-thumb slides **30 hd px down** inside the blank face
(`make_art.py` CARD_DY; the drawn blank paper shows as top margin, the grass slips under the gift strip), so the boy's
face lands at 571,1144 and the edit's thumb (tip about 592,1166) rests on his mouth and cheek, eyes visible. pov-thumb =
that composite with the edit's whole changed hand laid on top (diff over 20 in the changed box, biggest piece; over the
card face no dilation, 1 px feather).

### S3 face fixes (2026-10-07, Sourabh flagged: he read HAPPY, he is guilty and in a hurry)

Chat: https://chatgpt.com/c/6ac5473a-1a08-83ec-993f-a76a879702e5 (the S7 card-rework edits chat). Originals kept as
`edits/p2s3-see-alm-orig-hd.png`, `edits/p2s3-hurry-orig-hd.png`. Face only, first tries; no smile, brows up and
together, eyes a little wide and urgent; headphones on the neck unchanged. Diff: changed boxes below, rest identical.

| File | Upload / raw / placement / mask |
|---|---|
| `p2s3-see-alm-hd` | `edits/cr-seealm-crop-490-560-420.png`; raw `edits/cr-p2s3-see-alm-raw1.png` at 490,566 size 420 (mad 5.1); ellipse 655,715 to 805,905, blur 6; changed box 645,709 to 803,909. Lips pressed, a worried flicker of hope |
| `p2s3-hurry-hd` | `edits/cr-hurry-crop-490-660-420.png`; raw `edits/cr-p2s3-hurry-raw1.png` at 489,666 size 422 (mad 4.7); ellipse 675,805 to 815,970, blur 6; changed box 670,804 to 814,977. Lips slightly parted |

Sheet: `video-p2/s3/snap/cr-art-sheet.jpg` (old and new side by side).

## Card rework (2026-10-06 night to 10-07; CARD-ASSETS.md, S4 v5, S5 v2, S7 v4)

### Shared card assets (code: `video-p2/card/make_card.py`, out `media/art/card/`, LETTER=1)

```bash
LETTER=1 .venv-parler/bin/python projects/everyday-ai-mummy-birthday-2-hi/video-p2/card/make_card.py old    # card-old*, hand-mask
LETTER=1 .venv-parler/bin/python projects/everyday-ai-mummy-birthday-2-hi/video-p2/card/make_card.py print  # print-front, print-back
LETTER=1 .venv-parler/bin/python projects/everyday-ai-mummy-birthday-2-hi/video-p2/card/make_card.py new    # card-new*, parts (needs card-new-raw.png + .box)
```

- The card in `beta-class2-photo.png` is BENT (its top edge curves from slope 0.2 at the left to flat at the right), so
  the rectification is a Coons patch over the measured outline, not a homography. Corners (hd photo px): TL 264,1086,
  TR 1349,1207, BR 1256,2221, BL 87,2085 (the plan's BR/BL were estimates); top and bottom edge points are in the script.
  Inset 6 px inside the outline. Measured aspect about 1.12; output is the plan's 1380 x 1200 (1.15), a 3 percent stretch.
- `card-old-blank.png` (from beta-class2, no words) and `card-old.png` (the SAME warp of P1 `s6-photo.png`: P1's crayon
  "Happy Birthday Mummy" pixel for pixel). The boy's two hands (left and right edge strips) are repainted: mask = skin or
  dark in the outer 170 px strips, largest edge blobs, dilated 24 px (`card/hand-mask.png`); fill = a 2nd-order fit of the
  nearby paper plus synthesized grain at the card's own grain level. Checked with boosted contrast: no hand ghost.
- `card-old-aged.png` (RGBA): yellowed toward the edges, 22 px rounded corners, one soft crease lower left.
- `print-front.png` 1600 x 2400 (2:3 outer), 64 px white border, picture = s6-photo crop y 140 to 2362, saturation
  -15 percent, warm tint, faint sheen. `print-back.png` same size: off-white paper, yellowed edge, "Mera Sourabh, Class 2." /
  "Pehla card." Gaegu 700, ball-pen blue #23367A at 92 percent multiply, 2 degree tilt, per-letter jitter (seeds 31, 32).
- `card-new.png`: the ONE asset edit (edits chat https://chatgpt.com/c/6ac53997-1bfc-83e8-99d3-c27af4e24110), upload
  `card-old-blank.png` (unlettered, so the art stays blank and the words stay a code toggle). Try 1 (`card/cr-card-new-raw1.png`)
  moved the sun up into the lettering band (about 5 percent off). Try 2 (`card/cr-card-new-raw2.png` = `card-new-raw.png`,
  box 0 0 1344 1170) asked for traced positions and an empty band: every element within about 2 percent of the old card,
  smooth felt-tip lines, cream page, the pencil band line kept. Levels matched to the old paper (`card-new-nolet.png`),
  then the words in his sketch-pen hand (`marker_letters`: same layout and tilt as the old card's letters, more jitter,
  solid red #D6222C). Gate: overlay at 50 percent `card-old` vs `card-new` (checked: a visible copy, marker not crayon).
- Part layers for the S5 montage (RGBA, 1380 x 1200, ink only, soft 1.5 px edge): `card-new-sun` (sun + the words band),
  `-heart`, `-boy` (boy + left grass, split at x 712: the held hands are one ink blob), `-mummy`. The faint pencil guide
  lines are left out of every part. Two tiny grey pencil dashes beside the boy remain in `-boy` (a few px).

### Chats (fresh per batch, Sourabh's Chrome)
- Grid R (3 tries): https://chatgpt.com/c/6ac53bd5-0fb8-83e8-a97e-dc47053b689b . Uploads `mummy-beta-sheet.png`,
  `beta-class2-photo.png`, `mummy-saree-sheet.png`, the plan wrapper verbatim.
- Grid S: https://chatgpt.com/c/6ac53d80-8b74-83ec-9c5a-e35bf575ee7c . Uploads `edits/ref-hall-up-900.png`,
  `edits/ref-insphoto-941.png` (941 px p2s4-ins-photo), `edits/ref-cut-941.png` (941 px p2s5-cut).
- S4/S5 edits: https://chatgpt.com/c/6ac53e39-0414-83ee-83d7-826e142222e8
- Grid U, U2 and the palm single: https://chatgpt.com/c/6ac5458e-c6d4-83ee-afb7-5b0f9a41e2ab . Uploads
  `mummy-beta-sheet.png`, `edits/ref-hall-up-900.png`, `edits/ref-ots2-941.png`, `edits/ref-him-941.png`,
  `edits/ref-twostep-941.png`, `edits/ref-class2-photo-941.png`; plan wrapper with the card and shawl sentences.
- S7 edits (and the two S3 faces): https://chatgpt.com/c/6ac5473a-1a08-83ec-993f-a76a879702e5

### Grid slots

| Slot | Panel | hd | Notes |
|---|---|---|---|
| R TL, TR, BL | (not kept) | | people 65 to 100 percent of the height, the card face toward us |
| R BR | `mummy-young-sheet` | 1440x2784 | young Mummy full body, pink saree, low bun, bindi, sindoor, mangalsutra, bangles. Copied to `brand/characters/mummy-young-sheet.png` (+ README line). Likeness to `p2s7-door`: same bindi, brows, eyes; rounder and fuller face (asked "fuller cheeks"), reads younger but only moderately like the same woman |
| R2 TL | `p2s4-fb-hold` | 1440x2565 | both head to feet, about 45 percent tall, card edge-on toward her, she crouches with the camera at her eye (her eyes closed as she aims) |
| R2 TR, BL, BR | (not kept) | | she stood upright at 65 percent |
| R3 TL | `p2s4-fb-take` | 1440x2565 | she kneels at his height, holds the card (back to us), moved smile, camera on her wrist strap; he grins, hands behind his back; about 53 percent |
| R3 TR | spare `p2s4-fb-take-up` | 1440x2565 | the same, her eyes lifted to him |
| R3 BL | spare `p2s4-fb-hug-close` | 1440x2572 | the hug a step closer, 68 percent (over half) |
| R3 BR | `p2s4-fb-hug` | 1440x2572 | the hug at the take's distance, about 53 percent: card flat to her chest (back out), eyes closed, warm smile, hand in his curls, camera hanging. No tears |
| S TL | `p2s4-print` | 1440x2569 | blank grey print with a white border in his two hands, the box below. The print is about 55 percent of the width (asked 80) and about 0.73 wide-to-tall (2:3 is 0.67) |
| S TR | `p2s4-print-back` | 1440x2563 | blank back, thumbs on the lower corners, 0.67 |
| S BL | grid copy kept as `edits/p2s5-copy-grid-hd.png` | 1440x2572 | the cream card lies on the open wedding card (its red-gold border round it); the pen tip was at the upper RIGHT and a small orange mark sat on the card: fixed by the copy edit below |
| S BR | `p2s5-side` | 1440x2566 | two blank cards side by side (white left, cream right), pens, scissors, cut pieces. Cards read about 1.37 wide-to-tall (looking down: perspective) |
| U TR | `p2s7-pov-card` | 1440x2566 | blank landscape front, her thumbs on the side edges, his slides beyond, the dupatta at the bottom. Card quad (hd, TL TR BR BL): **160,1112 1267,1054 1284,1760 178,1806** |
| U TL, BL, BR | (not kept) | | pov-him and pov-grin filled 80 percent; the palm put her hand over his near cheek and turned his face away |
| U2 TL | `p2s7-pov-him` | 1440x2563 | her doorway view down the hall, him head to feet (about 70 percent tall, full body, hall all round), blank card at his chest. Face: shining eyes, a small closed smile more than "ashamed" |
| U2 TR | `p2s7-pov-grin` | 1440x2563 | the SAME camera, his head and card in the same place (checked side by side), the shy toothy grin; her two hands reach in at the bottom edge but do not touch the card |
| U2 BL, BR | (not kept) | | the palm again on his near cheek |
| single | `p2s7-palm-v4` | 1440x2559 | raw `edits/cr-p2s7-palm-v4-raw1.png`. Him LEFT turned toward us, eyes low, ashamed, face visible; her right hand at his FAR temple and cheek; landscape red-gold card at her chest; both head to feet, about 75 percent tall (the hall all round) |

### Single edits (Version B: square crop, edit, `fitpaste.py` back, feathered; outside the mask identical to the base)

| File | Base | Upload / raw / placement / mask / notes |
|---|---|---|
| `p2s4-ins-photo-noslip-hd` | `p2s4-ins-photo-hd` | `edits/cr-insphoto-crop-270-850-1000.png`; raw `edits/cr-p2s4-noslip-raw1.png` at 270,850 size 1000 (mad 6.0); poly 420,1140 1160,1140 1160,1400 420,1400, blur 8; changed 401,1120 to 1179,1419. Slip gone, sleeve continues |
| `p2s5-hpon-hd` | `p2s5-whisper-hd` | `edits/cr-whisper-crop-100-560-1300.png`; raw `edits/cr-p2s5-hpon-raw1.png` at 96,572 size 1304 (mad 13.5); poly 170,600 1280,600 1280,1830 170,1830, blur 10. Both hands at the cups, cups already over the ears (pressing them on, not mid-lift), phone face down in his lap, eyes down. The mask is the whole figure box, so bits of the bed, desk and rug inside it are the raw's redraw (changed 145,575 to 1305,1855) |
| `p2s5-cut-land-hd` | `p2s5-cut-hd` | CODE (`edits/cutland.py`): both ChatGPT tries (`edits/cr-p2s5-cut-land-raw1.png`, `-raw2.png`, upload `edits/cr-cut-crop-300-900-1000.png`) drew two stacked rectangles and moved the hands (fit mad 24), not used. The portrait outline and its tone are replaced by a fitted page colour; one landscape rectangle TL 436,1062, TR 846,968, BR 900,1300, BL 478,1388 is drawn under the blade. A faint lighter tone of the old piece is still visible near its old top-left edge |
| `p2s5-copy-hd`, `p2s5-copy-b-hd` | grid S BL (`edits/p2s5-copy-grid-hd.png`) | BUILT AS A PAIR by `edits/copypair.py`. The first versions (crop 0,800: `-yel-raw1`, `-b-raw1..3`) cut his hand flat at the crop top and left the old yellow hand in copy-b: replaced. New upload `edits/cr-copy-crop-0-560-1440.png` (reaches above the pens); raws `edits/cr-p2s5-copy-yel-raw2.png` (yellow tip at the cream card's upper LEFT) and `edits/cr-p2s5-copy-b-raw4.png` (yellow hand gone, PINK tip at the cream card's lower right; his left hand at the lower edge as before). Both raws line up with each other (mad 6.3) but not with the grid panel (mad 43: the rug was repainted), so copy = the whole yel-raw2 square laid on the grid panel (30 px feather at y 560 and 2000) and copy-b = copy with only the right-hand region (poly 700,0 1440,0 1440,950 1180,950 1000,700 700,430 in square px) from raw4: a hard swap changes only the hands. Seam: the pen caps above the pile double slightly at y 560 to 590 (rug area, top of the frame); the cream card is a little larger than in the grid panel (both copy panels agree) |
| `p2s7-door-v4-hd` | `p2s7-door-hd` | uploads `edits/cr-door-crop-200-860-1240.png` + `edits/cr-ots2ref-crop-160-470-920.png`; raw `edits/cr-p2s7-door-v4-raw1.png` at 199,860 size 1241 (mad 4.7); poly 560,920 910,900 910,1300 990,1310 1000,1960 560,1980 540,1400, blur 8; changed 524,884 to 1011,1997. Shawl round both shoulders, both ends down her front; face and the hand on the door outside the mask |
| `p2s7-mum-hand-v4-hd` | `p2s7-mum-hand-hd` | try 1 (with door-v4 as reference) moved her a quarter of the frame (mad 39), not used. Try 2 `edits/cr-p2s7-mum-hand-v4-raw2.png` from `edits/cr-mumhand-crop-300-700-1140.png` at 302,712 size 1133 (mad 13.9); poly 560,1200 1420,1200 1420,1840 560,1840, blur 8 (below the face box, so the `mum` mouth set fits). Her left hand on the door frame edge at chest height, other hand down. The door LEAF itself is not drawn (frame edge only) |
| `p2s7-two-step-v4-hd` | `p2s7-two-step-hd` | `edits/cr-twostep-crop-100-800-1200.png`; raw `edits/cr-p2s7-two-step-v4-raw1.png` at 99,803 size 1202 (mad 11.8); poly 360,1130 780,1130 780,2050 360,2050, blur 8. Card at his chest, red-gold back nearly edge-on, back heel lifting; he looks down at the card |
| `p2s7-ots2-offer-v4-hd` | `p2s7-ots2-offer-hd` | `edits/cr-offer-crop-300-1100-1000.png`; raw `edits/cr-p2s7-ots2-offer-v4-raw1.png` at 298,1101 size 1003 (mad 8.3); poly 455,1470 920,1470 920,2100 455,2100, blur 6. His hands and card gone. A sliver of his old forearm stays at about y 2140, below the ots2 crop box (ends 2106) |
| `p2s7-ots2-take-hd` | `p2s7-ots2-offer-v4-hd` | try 1 (`edits/cr-offerv4-crop-250-650-1190.png`, raw `-take-raw1`) cut his forearm flat at the crop bottom (y 1844) and left her old side hand below it: replaced. Try 2: upload `edits/cr-offerv4-crop-0-700-1440.png`; raw `edits/cr-p2s7-ots2-take-raw2.png` at 0,702 size 1440 (mad 11.5); poly 380,1250 1300,1250 1300,2140 300,2140 300,1700 + ellipse 680,750 to 1000,1065, blur 8; changed 285,734 to 1320,2139. Four hands on the landscape card, his forearms from his own shoulder, her warm closed smile |
| `p2s7-ots2-v4-hd` | `p2s7-ots2-hd` | `edits/cr-ots2hands-crop-360-900-900.png`; raw `edits/cr-p2s7-ots2-v4-raw1.png` at 358,902 size 903 (mad 6.3); poly 600,1180 1030,1180 1030,1600 600,1600, blur 6; face box untouched |
| `p2s7-ots2-recog-soft-hd` | `p2s7-ots2-v4-hd` | `edits/cr-ots2face-crop-560-560-600.png` (the face is the same on ots2 and ots2-v4); try 1 redrew the head tilt (mad 24), not used; try 2 `edits/cr-p2s7-ots2-recog-soft-raw2.png` at 565,565 size 627 (mad 18.3); ellipse 680,750 to 1000,1065, blur 12. No smile, brows up, lips parted, eyes down-left. Check the ellipse edge at the hairline on screen |
| `p2s7-ots2-press-v4-hd` | `p2s7-ots2-press-hd` | `edits/cr-press-crop-400-950-1000.png`; raw `edits/cr-p2s7-ots2-press-v4-raw1.png` at 398,953 size 973 (mad 6.9); poly 600,1110 1070,1110 1070,1900 600,1900, blur 6. Landscape card flat to her chest, no ribbon; face above the mask (the `press-up` eyes re-lay as before) |
| `p2s7-hide-v4-hd` | `p2s7-hide-hd` | `edits/cr-hide-crop-0-600-1100.png`; raw `edits/cr-p2s7-hide-v4-raw1.png` at 0,608 size 1100 (mad 5.4); poly 0,620 540,620 540,1690 0,1690, blur 8. One red-gold corner at his hip, fingers over it. The rug is gone only inside the crop: the rug strip BELOW y 1690 at the left edge is still there (crop it in the build or one more edit) |
| `p2s7-pov-thumb-hd` | `p2s7-pov-card-hd` | the composite first: `card-new.png` warped into the quad above (`edits/p2s7-pov-card-composite-marked.png`, the drawn boy's face at **552,1529**, red dot); upload `edits/cr-povthumb-crop-0-800-1440-marked.png`; raw `edits/cr-p2s7-pov-thumb-raw1.png` at 0,801 size 1440 (mad 11.0); pasted onto the BLANK pov-card by poly 0,1380 100,1405 160,1392 168,1400 290,1400 290,1530 380,1528 500,1513 556,1514 576,1540 562,1580 470,1602 342,1652 330,1720 350,1780 300,1900 300,2240 0,2240, blur 3, then specks of the raw's drawing round the tip cleared. Thumb tip at about 560,1540 (on the boy's face when the card is composited). Inside the quad the pasted area has the raw's slightly lighter paper (covered by the composite); a few px of drawing specks may remain above the tip: lay only the skin |
| `p2s7-palm-v4b-hd` | `p2s7-palm-v4-hd` | `edits/cr-palmv4-crop-200-450-800.png`; raw `edits/cr-p2s7-palm-v4b-raw1.png` at 199,451 size 801 (mad 7.8); poly 330,600 620,560 700,640 700,900 600,930 380,920 320,780, blur 6. Her hand slid down on his cheek (it is on his NEAR side here), his small shy smile, eyes still low |
| `p2s7-palm-v4c-hd` | `p2s7-palm-v4b-hd` | `edits/cr-palmv4b-crop-150-450-1000.png`; raw `edits/cr-p2s7-palm-v4c-raw1.png` at 150,448 size 1000 (mad 24: her face was redrawn, kept out of the mask); poly 420,640 780,640 1140,860 1140,1300 420,1300 (wide enough to remove v4b's card at her chest) + ellipse 330,620 to 600,900, blur 8. Four hands on the card between them, his eyes up to her. A soft seam crosses her braid at about y 1300 |

NOT MADE: the `pov-him` mouth grid (DECIDED fallback: the whole "Happy birthday... Mummy" line plays on her face; pov-him
holds his breath only, no flap).

Sheets: `video-p2/s4/snap/cr-art-sheet.jpg`, `video-p2/s5/snap/cr-art-sheet.jpg`, `video-p2/s7/snap/cr-art-sheet.jpg`; 1:1 hand crops `video-p2/s5/snap/cr-art-hands.jpg` (S4 and S5 hands), `video-p2/s7/snap/cr-art-hands.jpg`.

Lesson for the art chat: ChatGPT does NOT keep the framing when hands move inside a crop that cuts the hand (copy-b zoomed twice, take cut the arm): crop so the whole hand and arm fit inside the square, and pair edits that must swap (make both from the same crop, then lay one region of the second on the first).

```bash
A=projects/everyday-ai-mummy-birthday-2-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/p2-gridR.png <tmp> x x x mummy-young-sheet
$py scripts/crop_grid.py $A/p2-gridR2.png <tmp> p2s4-fb-hold x x x
$py scripts/crop_grid.py $A/p2-gridR3.png <tmp> p2s4-fb-take p2s4-fb-take-up p2s4-fb-hug-close p2s4-fb-hug
$py scripts/crop_grid.py $A/p2-gridS.png <tmp> p2s4-print p2s4-print-back p2s5-copy p2s5-side
$py scripts/crop_grid.py $A/p2-gridU.png <tmp> x p2s7-pov-card x x
$py scripts/crop_grid.py $A/p2-gridU2.png <tmp> p2s7-pov-him p2s7-pov-grin x x
cp $A/edits/cr-p2s7-palm-v4-raw1.png $A/p2s7-palm-v4.png   # then scripts/upscale_art.sh on each
# edits: fitpaste.py paste <base> <raw> <px> <py> <size> <out> <blur> <masks> with the numbers in the table
$py $A/edits/cutland.py        # p2s5-cut-land
```

## S9: the song (2026-10-07, STORYBOARD v2 art list)

Uploads with each grid: `brand/characters/mummy-beta-sheet.png`, `edits/ref-hall-up-900.png`, 941 px copies
`edits/s9ref-ots2v4-941.png`, `edits/s9ref-povgrin-941.png`, `edits/s9ref-twostepv4-941.png`, `edits/s9ref-doorv4-941.png`,
and (grid V only) `edits/s9ref-cover-941.png` (P1 s7b-cover-closed). Wrapper = the S7 v4 wrapper plus the S9 sentence.
Generated in parallel in up to three ChatGPT tabs (no rate limit hit).

Chats:
- Grid V + singles `mic`, `panic`: https://chatgpt.com/c/6ac56d48-2b50-83ec-ad19-dfc051c315e8
- Grid W + singles `kneel`, `pull` (2 tries), `low` (2 tries), `ears`: https://chatgpt.com/c/6ac56ede-9c4c-83ec-b2bf-3fca0e88d740
- Edits A (ots2-well, ots2-up, panic-look, mic-ahem, spoon-up, sing-strain, sing-caught, pull-b, low-brow try 2): https://chatgpt.com/c/6ac57041-c94c-83ee-b06c-9b945c303f5a
- Edits B (low-glance, low-twitch, low-brow try 1, low-break): https://chatgpt.com/c/6ac57374-a4b8-83e8-8232-d49038db6334
- Mouth grids: sing https://chatgpt.com/c/6ac575b9-a20c-83ec-b0be-435175550bdb , kneel https://chatgpt.com/c/6ac57751-bed4-83e8-88d9-5f7929c258e2 , ears https://chatgpt.com/c/6ac577ec-2130-83e8-8c83-9ae58a89f0cc

### Panels

| Source | Panel | hd | Notes |
|---|---|---|---|
| V TR | `p2s9-spoon` (INSERT) | 1440x2364 | his RIGHT hand in from the left closes on the spoon on the plate rim, handle left, closed dome; the top reads as plain wood |
| V BR | `p2s9-sing` (TALK) | 1440x2781 | her view down at him on his RIGHT knee, face up, eyes shut, mouth open; spoon in his right hand (screen left) bowl under the chin, left palm on heart; headphones on the neck; lavender hem and dupatta at the bottom edge; figure about 40 percent tall. Bottom row of grid V is taller than 9:16: crop in the build |
| V TL, BL | (not kept) | | panic and mic at 70 to 80 percent: redrawn as singles |
| single | `p2s9-mic` | 1440x2561 | `edits/p2s9-mic-raw1.png`. The S7 hall camera, him head to slides about 30 percent tall, eyes shut, chin up, spoon right hand under the chin, left palm on heart. Smaller than `pov-grin`: **builder crop 83,113 1203x2139 (scale 1.197) matches pov-grin's body within a few percent** (checked by overlay) |
| single | `p2s9-panic` | 1440x2559 | `edits/p2s9-panic-raw1.png`: SAME camera and background as `mic` (overlay identical), hands empty at his sides, small panic face. Use the same crop box as `mic` |
| W (all four) | (not kept) | | `edits/p2-gridW-try1.png` = `p2-gridW.png`. TL had the spoon in his LEFT hand; TR/BL drew her about 85 percent tall and did not match each other; BR card in her left hand |
| single | `p2s9-kneel` (TALK) | 1440x2559 | `edits/p2s9-kneel-raw1.png`. Side two-shot as two-step: him LEFT on his right knee, chest toward us, spoon in his RIGHT hand (screen left) bowl under the chin, left palm on heart, eyes shut, mouth open (reads joyful more than agony); her RIGHT about 50 percent tall, confused, card in her right hand, braid screen right; no spoon on the plate. His face is small (about 150 hd px wide) |
| single | `p2s9-pull` | 1440x2559 | `edits/p2s9-pull-raw1.png` (try 1 of 2; try 2 `-raw2` drew the card arm crossing her body, not used). Same camera as `kneel` (overlay matches). Both laughing, she pinches his near ear; spoon lowered in his right hand. **Card in her LEFT hand, pinch with her RIGHT** (both tries mirrored the plan) |
| single | `p2s9-low` | 1440x2561 | `edits/p2s9-low-raw2.png` (try 2). Low camera behind his kneeling head (lower left), she ON the threshold, head to below the knees about 75 percent tall (try 1 `-raw1` = full body 50 percent but face about 60 px and off the threshold, kept as the framing alternative, no edits on it). Card in her right hand at the waist (screen left), braid screen right, plate right. Face worried-confused |
| single | `p2s9-ears` (TALK) | 1440x2561 | `edits/p2s9-ears-raw1.png`: same camera and background as `low` (her head about 3 percent right). Card flat on her RIGHT ear (screen left), bare LEFT palm on her left ear, laughing, no tears, bangles |

### Single edits (Version B: square crop, edit, `fitpaste.py` back, feathered; outside the mask identical to the base)

| File | Base | Upload / raw / placement / mask / changed box |
|---|---|---|
| `p2s9-ots2-well-hd` | `p2s7-ots2-v4-hd` | `edits/cr-ots2face-crop-560-560-600.png`; raw `edits/p2s9-ots2-well-raw1.png` at 560,560 size 600 (mad 3.1); ellipse 680,750 to 1000,1065, blur 12; changed 668,734 to 1019,1076. Eyes down, welling, inner brows up, lips pressed, chin tight, no drops |
| `p2s9-ots2-up-hd` | `p2s7-ots2-v4-hd` | `edits/s9-ots2up-crop-390-650-1050.png`; raw `edits/p2s9-ots2-up-raw1.png` at 388,658 size 1052 (mad 12.3: head redrawn upright); pasted by `edits/s9_upfix.py` (poly over head, both arms and card, blur 14, plus a 95 px vertical ramp at the bottom); changed 485,669 to 1285,1704 (inside the ots2 crop box except x over 1080 at the dupatta edge). Looks up puzzled, left fingertip at the outer corner of her left eye (screen right), right hand alone holds the card. A soft blend of two dupatta borders at about y 1640 to 1700, x 1060 |
| `p2s9-panic-look-hd` | `p2s9-panic-hd` | `edits/s9-panic-crop-450-500-520.png`; raw `edits/p2s9-panic-look-raw1.png` at 450,501 size 520 (mad 2.9); ellipse 605,725 to 805,855, blur 8; changed 607,721 to 816,866. **Eyes dart to screen RIGHT** (the plan said left): the domed plate is drawn at screen right in every POV panel (pov-grin, panic, mic), so his look lands on the visible plate. A left-look needs one more edit |
| `p2s9-mic-ahem-hd` | `p2s9-mic-hd` | `edits/s9-mic-crop-400-460-580.png`; raw `edits/p2s9-mic-ahem-raw1.png` at 395,466 size 604 (mad 7.6); ellipse 585,615 to 845,900, blur 8; changed 570,601 to 843,917. Cheeks puffed, lips pressed, chin tucked, eyes shut; spoon unchanged |
| `p2s9-spoon-up-hd` | `p2s9-spoon-hd` | `edits/s9-spoon-crop-0-400-1440.png`; raw `edits/p2s9-spoon-up-raw1.png` at 0,390 size 1440 (mad 24 from the moved hand); poly 0,1050 700,1080 1200,1300 1220,1740 0,1760 + poly 30,392 1000,392 1000,720 30,720, blur 10; changed 2,392 to 1236,1770. Spoon lifted to the top left in his hand, rim empty |
| `p2s9-sing-strain-hd` | `p2s9-sing-hd` | `edits/s9-sing-crop-200-200-1200.png`; raw `edits/p2s9-sing-strain-raw1.png` at 199,206 size 1202 (mad 9.2); ellipse 470,330 to 910,830 + poly 520,680 810,680 810,1230 520,1230, blur 10; changed 460,311 to 927,1250. Eyes squeezed, teeth bared, brows knotted, fist clenched; spoon a little higher, still under the chin |
| `p2s9-sing-caught-hd` | `p2s9-sing-hd` | same upload; raw `edits/p2s9-sing-caught-raw1.png` at 198,208 size 1203 (mad 11.3); ellipse 470,330 to 910,830 + poly 240,640 880,640 880,1400 240,1400, blur 8; changed 226,314 to 921,1408. Eyes open, sheepish frozen grin, spoon lowered to mid chest. A faint soft edge at the elbow (y about 1400) |
| `p2s9-low-glance-hd` | `p2s9-low-hd` | `edits/s9-low-crop-480-430-700.png` (one crop for all four low edits); raw `edits/p2s9-low-glance-raw1.png` at 480,430 size 700 (mad 3.0); ellipse 660,590 to 960,885, blur 10; changed 646,586 to 960,898. Eyes down-left to the card, small pressed smile |
| `p2s9-low-twitch-hd` | `p2s9-low-hd` | raw `edits/p2s9-low-twitch-raw1.png` at 480,432 size 701 (mad 5.9); same ellipse; changed 646,579 to 970,904. Eyes narrowed, one mouth corner pulling up |
| `p2s9-low-brow-hd` | `p2s9-low-hd` | try 1 (`-raw1`, edits B) too subtle, not used; try 2 `edits/p2s9-low-brow-raw2.png` (edits A) at 479,432 size 725 (mad 6.9); ellipse 655,585 to 965,890, blur 10; changed 645,573 to 981,908. Her left brow (screen right) arched high, the other low, lips pressed sideways |
| `p2s9-low-break-hd` | `p2s9-low-hd` | raw `edits/p2s9-low-break-raw1.png` at 480,430 size 702 (mad 11.5); ellipse 630,560 to 990,900 + poly 540,820 1160,820 1160,1100 540,1100, blur 12; changed 517,550 to 1163,1125. Eyes crinkled shut, lips clamped in a smile, cheeks up, shoulders lifted; card hand untouched |
| `p2s9-pull-b-hd` | `p2s9-pull-hd` | `edits/s9-pull-crop-180-500-1050.png`; raw `edits/p2s9-pull-b-raw1.png` at 179,500 size 1052 (mad 20); poly 290,870 690,860 850,585 1172,575 1172,912 900,930 720,1060 700,1265 290,1265, blur 8; changed 277,565 to 1188,1281. His head tips toward her hand, both laughing harder. Soft seams on her right shoulder and sleeve (dupatta) |

### Mouth sets (`mouths/<panel>/mouth0..3.png`, check.png checked: mouth0 closed covers the base's open mouth in all three)

| Panel | Grid order (mouth0..3) | Face box (hd x y size) | Mouth centre (face px) |
|---|---|---|---|
| `p2s9-sing` | closed, open, wide "aa", rounded "oo" | 380 380 500 | 320, 290 |
| `p2s9-kneel` | closed, slightly open, open, wide "aa" | 350 950 300 | 174, 195 |
| `p2s9-ears` | closed smile, slightly open, open, wide laugh | 690 540 380 | 152, 285 |

Sheets: `video-p2/s9/snap/art-sheet.jpg` (ots2 items in the S7 crop box), `video-p2/s9/snap/art-faces.jpg` (full-res face and hand crops).

```bash
A=projects/everyday-ai-mummy-birthday-2-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/p2-gridV.png <tmp> x p2s9-spoon x p2s9-sing
cp $A/edits/p2s9-mic-raw1.png $A/p2s9-mic.png; cp $A/edits/p2s9-panic-raw1.png $A/p2s9-panic.png
cp $A/edits/p2s9-kneel-raw1.png $A/p2s9-kneel.png; cp $A/edits/p2s9-pull-raw1.png $A/p2s9-pull.png
cp $A/edits/p2s9-low-raw2.png $A/p2s9-low.png; cp $A/edits/p2s9-ears-raw1.png $A/p2s9-ears.png
scripts/upscale_art.sh $A/p2s9-{spoon,sing,mic,panic,kneel,pull,low,ears}.png
# edits: fitpaste.py paste <base> <raw> <px> <py> <size> <out> <blur> <masks> with the numbers above; ots2-up: $py $A/edits/s9_upfix.py
$py scripts/align_mouths.py crop $A/p2s9-sing-hd.png 380 380 500 $A/mouths/p2s9-sing && $py scripts/align_mouths.py cut $A/mouths/p2s9-sing $A/mouths/p2s9-sing/grid.png 320 290
$py scripts/align_mouths.py crop $A/p2s9-kneel-hd.png 350 950 300 $A/mouths/p2s9-kneel && $py scripts/align_mouths.py cut $A/mouths/p2s9-kneel $A/mouths/p2s9-kneel/grid.png 174 195
$py scripts/align_mouths.py crop $A/p2s9-ears-hd.png 690 540 380 $A/mouths/p2s9-ears && $py scripts/align_mouths.py cut $A/mouths/p2s9-ears $A/mouths/p2s9-ears/grid.png 152 285
```

## S9 v3: his face changes while he sings (2026-10-07, STORYBOARD v3 art list)

11 new images, all first or second try. Uploads for both panels (one message each): `brand/characters/mummy-beta-sheet.png`,
`edits/ref-hall-up-900.png`, `edits/s9ref-ots2v4-941.png`, `edits/s9ref-povgrin-941.png`, `edits/s9ref-twostepv4-941.png`,
`edits/s9ref-doorv4-941.png`, NEW `edits/s9ref-kneel-941.png` (941 px of `p2s9-kneel-hd`) and `edits/s9ref-sing-941.png`
(941 px of `p2s9-sing-hd`). Wrapper + S9 sentence + single-image line verbatim, then the plan's panel text. Three tabs in
parallel, no rate limit.

Chats:
- `hero` (2 tries): https://chatgpt.com/c/6ac58171-dfd4-83ee-b1b1-df95b70ac763
- `side`: https://chatgpt.com/c/6ac5818e-b038-83ec-beac-49e8af1970dd
- `sing-pop`, `sing-peek` try 1: https://chatgpt.com/c/6ac581ca-6f88-83ee-9fdb-3550da2b4d19 ; `sing-peek` try 2: https://chatgpt.com/c/6ac584fe-62a8-83e8-a18f-e47bdd1f5b5d
- `hero-wink`: https://chatgpt.com/c/6ac5834d-fbc4-83ec-8f72-f5b41b0b4668 ; `side-wince`: https://chatgpt.com/c/6ac58357-c0bc-83e8-956c-f06ac93d7bc5
- Mouth grids: side https://chatgpt.com/c/6ac584fc-f8a0-83ee-bb61-e5f3d91c890c , hero-wink https://chatgpt.com/c/6ac58628-0dc8-83ee-9f47-79d9717067ef ,
  sing-pop https://chatgpt.com/c/6ac586cf-898c-83ee-ba06-d78fd38d6f6d , side-wince https://chatgpt.com/c/6ac586d0-b760-83ee-9132-77f242b88d98 ,
  hero (link not recorded, a fresh chat)

### Panels (singles, 941x1672 raw, `upscale_art.sh` to 1440x2559)

| Panel | Raw | Notes |
|---|---|---|
| `p2s9-hero` (TALK) | `edits/p2s9-hero-raw1.png` (try 1 of 2) | Low angle up from her threshold (her lavender hem and dupatta ends across the bottom edge), hall ceiling, prints and his blue room behind. Right knee down, left foot forward (as `kneel`); spoon in his RIGHT hand on the panel's LEFT, bowl under the chin, left palm on heart; eyes shut, brows up, chin up, big open mouth. **He is about 63 percent of the height (head to knee), more than the plan's half**: try 2 (`-raw2`, asked 45 percent) drew him at about 33 percent with a face too small for flap and the hero feel gone, not used. A dark cabinet edge at the far left (no plate). Head top about 17 percent from the top |
| `p2s9-side` (TALK) | `edits/p2s9-side-raw1.png` | Him LEFT on his right knee facing RIGHT, a three-quarter profile (not a pure profile), about 56 percent tall; spoon under the chin in his RIGHT (near) hand, LEFT arm reaching across and pointing at the card; wide eyes, proud open grin. Her at the right edge from the shoulders down, red-gold card back out at waist height, bangles; chest of drawers with the covered plate, no spoon. **Prompt change:** the plan's "RIGHT hand (the FAR hand) / LEFT hand (the NEAR hand)" is impossible when he faces right from this side (his right side faces us), so the near/far words were dropped and the hands kept (spoon RIGHT, point LEFT) |

### Single edits (Version B; outside the mask identical to the base)

| File | Base | Upload / raw / placement / mask / changed box |
|---|---|---|
| `p2s9-sing-pop-hd` | `p2s9-sing-hd` | `edits/s9-sing-crop-200-200-1200.png`; raw `edits/p2s9-sing-pop-raw1.png` at 200,200 size 1200 (mad 3.6); ellipse 470,330 to 910,830, blur 12; changed 448,301 to 936,853. Eyes popped wide looking up at us, brows high, huge open proud grin |
| `p2s9-sing-peek-hd` | `p2s9-sing-hd` | try 1 (`-raw1`) zoomed out and repainted the pants navy (fit mad 30), not used. Try 2 (asked "do not zoom out") raw `edits/p2s9-sing-peek-raw2.png` at 200,200 size 1200; same ellipse, blur 12; changed 452,303 to 936,855. Right eye (screen left) squeezed, left eye (screen right) open glancing up and sideways, that brow cocked, wobbly open "aa" with teeth |
| `p2s9-hero-wink-hd` | `p2s9-hero-hd` | `edits/s9-hero-crop-300-250-800.png`; raw `edits/p2s9-hero-wink-raw1.png` at 301,251 size 799 (mad 3.3); ellipse 545,425 to 900,750, blur 10; changed 527,403 to 909,775. His left eye (screen right) winked, the other open with a sly side look, one brow up, open grin |
| `p2s9-side-wince-hd` | `p2s9-side-hd` | `edits/s9-side-crop-200-450-1000.png`; raw `edits/p2s9-side-wince-raw1.png` at 200,450 size 1000 (mad 6.5); poly 280,560 730,540 950,720 1150,880 1150,1050 1040,1200 1010,1300 820,1310 730,1260 715,1010 600,1000 420,990 290,900, blur 8 (covers the old pointing arm down to the elbow: a first, smaller mask left a ghost forearm); changed 265,525 to 1169,1325. Left hand scratching the top-side of his head (elbow up, five fingers in the hair, more the side than the back), squinted sideways glance toward the card, clenched-teeth "eek" grin, brows up in the middle; spoon hand, her and the card untouched |

### Mouth sets (check.png checked: mouth0 covers the base's open mouth in all five)

| Panel | Grid order (mouth0..3) | Face box (hd x y size) | Mouth centre (face px) |
|---|---|---|---|
| `p2s9-hero` | closed, slightly open, open, wide "aa" | 520 420 400 | 205, 225 |
| `p2s9-hero-wink` | closed sly grin, slightly open, open, wide "aa" | 520 420 400 | 200, 230 |
| `p2s9-side` | closed proud grin, slightly open, open, rounded "oo" | 430 650 400 | 200, 245 |
| `p2s9-side-wince` | closed teeth grin, slightly open, open, rounded "oo" | 400 640 420 | 205, 245 |
| `p2s9-sing-pop` | closed proud grin, open, wide "aa", rounded "oo" | 380 380 500 | 315, 280 |

The `side` closed mouth softens the jaw line a little at the profile edge (fine at phone size). Sheet:
`video-p2/s9/snap/v3-art-sheet.jpg` (six panels, then the five mouth check strips).

```bash
A=projects/everyday-ai-mummy-birthday-2-hi/media/art; py=.venv-parler/bin/python
cp $A/edits/p2s9-hero-raw1.png $A/p2s9-hero.png; cp $A/edits/p2s9-side-raw1.png $A/p2s9-side.png
scripts/upscale_art.sh $A/p2s9-hero.png $A/p2s9-side.png
# edits: $py $A/edits/fitpaste.py paste <base> <raw> <px> <py> <size> <out> <blur> <shapes> with the numbers above
$py scripts/align_mouths.py crop $A/p2s9-hero-hd.png 520 420 400 $A/mouths/p2s9-hero && $py scripts/align_mouths.py cut $A/mouths/p2s9-hero $A/mouths/p2s9-hero/grid.png 205 225
$py scripts/align_mouths.py crop $A/p2s9-hero-wink-hd.png 520 420 400 $A/mouths/p2s9-hero-wink && $py scripts/align_mouths.py cut $A/mouths/p2s9-hero-wink $A/mouths/p2s9-hero-wink/grid.png 200 230
$py scripts/align_mouths.py crop $A/p2s9-side-hd.png 430 650 400 $A/mouths/p2s9-side && $py scripts/align_mouths.py cut $A/mouths/p2s9-side $A/mouths/p2s9-side/grid.png 200 245
$py scripts/align_mouths.py crop $A/p2s9-side-wince-hd.png 400 640 420 $A/mouths/p2s9-side-wince && $py scripts/align_mouths.py cut $A/mouths/p2s9-side-wince $A/mouths/p2s9-side-wince/grid.png 205 245
$py scripts/align_mouths.py crop $A/p2s9-sing-pop-hd.png 380 380 500 $A/mouths/p2s9-sing-pop && $py scripts/align_mouths.py cut $A/mouths/p2s9-sing-pop $A/mouths/p2s9-sing-pop/grid.png 315 280
```

## S1 v13 hook and S6/S7/S8 (2026-10-07, art agent, three parallel ChatGPT tabs)

Storyboards: `video-p2/s1v13/STORYBOARD.md` and `video-p2/s6s8/STORYBOARD.md` (ART LIST prompts used verbatim). No rate
limit; one "error on my side" on v13 Grid B (resent "Please try again" in the same chat, worked). Reference uploads were
downsized copies in `edits/`: `ref-home-night-1672.png`, `ref-mummy-beta-1672.png` (the two sheets), `v13ref-bedsad-941.png`
(P1 `s6a-bed-sad-hd`), `v13ref-ctalk2-941.png`, `v13ref-sitdark-941.png`, `s6ref-s7-stepback-941.png`,
`s6ref-s2-switch2-941.png`, `s6ref-s9-spoon-941.png`, `s6ref-s7-door-v4-941.png`, `s6ref-s7-two-step-v4-941.png`.
Contact sheets: `contact-v13.jpg`, `contact-s6s8.jpg`.

### Grids

| Grid | Chat | Uploads | Tries | Slots (TL TR BL BR) |
|---|---|---|---|---|
| `p2v13-gridA.png` | https://chatgpt.com/c/6ac601f1-e3d8-83ec-af65-4646211fba21 | sheets, bedsad, ctalk2 | 1 | `p2s1v13-room-wide`, `-window`, `-bed-foot`, `-bed-side` |
| `p2v13-gridB.png` | https://chatgpt.com/c/6ac60242-6dfc-83ec-95f1-78ac5b92a3e2 | sheets, bedsad, ctalk2, sitdark | 1 (plus one server error resend) | `p2s1v13-sit-talk` (TALKING), `-sit-front`, `-door-dark`, `-sit-wide` |
| `p2s6-gridA.png` | https://chatgpt.com/c/6ac60258-a53c-83ec-aea7-8d6e639eee40 | sheets, stepback, switch2, spoon | 2 | `p2s6-desk` (via the desk edit below; raw panel kept as `edits/p2s6-desk-orig*.png`), `p2s6-tiptoe`, `p2s6-knock`, `p2s6-setdown` |
| `p2s6-gridB.png` | https://chatgpt.com/c/6ac602d1-3ce8-83ec-b9fc-9b9cfac5716d | sheets, spoon, door-v4 | 2 | `p2s6-bump`, `p2s6-open`, `p2s6-floor-dome`, `p2s6-recover` |
| `p2s6-gridC.png` | https://chatgpt.com/c/6ac60321-4778-83ee-af31-7316cad6d84b | sheets, two-step-v4, spoon, door-v4 | 2 | `p2s8-take`, `p2s8-bite`, `p2s8-feed`, `p2s8-laugh` |

Retry notes (the try-1 grids were deleted; the files above are the kept try):
- s6 A try 1: desk panel had two domes and him at about 56 percent; knock panel him at about 80 percent and the chest beside,
  not near. Try 2 ("one plate only, camera further back, him about half"): knock about 45 percent, chest with dome at his
  right side. The desk panel STILL drew a second dome at the desk's right end: removed with a single edit (below).
- s6 B try 1: everything warm orange, comic motion lines, floor dome right side up. Try 2: cool blue for panels 1 to 3,
  warm only at the door strip in 2 and in panel 4, dome upside down (hollow up) on the tiles, no motion lines.
- s6 C try 1: both full body at about 75 to 80 percent of the height. Try 2 ("camera much further back, each about half"):
  about 47 percent. C1 (insert) unchanged: the kaju katli are drawn as flat squares, not diamonds.

```bash
A=projects/everyday-ai-mummy-birthday-2-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/p2v13-gridA.png $A p2s1v13-room-wide p2s1v13-window p2s1v13-bed-foot p2s1v13-bed-side
$py scripts/crop_grid.py $A/p2v13-gridB.png $A p2s1v13-sit-talk p2s1v13-sit-front p2s1v13-door-dark p2s1v13-sit-wide
$py scripts/crop_grid.py $A/p2s6-gridA.png $A p2s6-desk0 p2s6-tiptoe p2s6-knock p2s6-setdown   # desk0 -> edits/p2s6-desk-orig
$py scripts/crop_grid.py $A/p2s6-gridB.png $A p2s6-bump p2s6-open p2s6-floor-dome p2s6-recover
$py scripts/crop_grid.py $A/p2s6-gridC.png $A p2s8-take p2s8-bite p2s8-feed p2s8-laugh
scripts/upscale_art.sh $A/p2s1v13-*.png $A/p2s6-{desk0,tiptoe,knock,setdown,bump,open,floor-dome,recover}.png $A/p2s8-{take,bite,feed,laugh}.png
```

Panel notes (hd 1440 wide; framing checked at full size: every character at or under about half the height, room visible):
- `p2s1v13-bed-side` 1440x2598: she fills about half the width, face upper middle, one hand under the chin (four fingers
  and thumb read), bangles; door shut right. Her face is lit warm by the moonlight band (reads skin tone, not a lamp).
- `p2s1v13-sit-talk` 1440x2561: she is about 40 percent of the height, worried, mouth closed, turned right to the door.
- Gutter slivers: `p2s6-desk` (right and bottom edge), `p2s6-setdown` (left and top), faint on `p2s6-open`; start pushes
  at 1.03. `p2s6-tiptoe` is 2508 tall (1881 at 1080 wide): needs at least a 1.03 push to cover 1920.
- No phone in any v13 panel; lamp off; no light under her door; no tears anywhere. Headphones round his neck in all s6/s8.

### Single edits (Version B: `edits/fitpaste.py`, outside the mask pixel-identical to the base)

Each edit in a fresh chat with only its crop (s6 E3 and E2 also uploaded `p2s6-open`/`p2s6-floor-dome` 900 px refs).

| File | Base | Chat | Upload crop (x,y,size) | Raw / fit | Mask, blur |
|---|---|---|---|---|---|
| `p2s1v13-bed-half-hd` (E1) | `p2s1v13-bed-side-hd` | https://chatgpt.com/c/6ac603ab-00f8-83e8-81eb-594fff202aa9 | `edits/v13-bedside-face-180-820-640.png` | `edits/p2s1v13-bed-half-raw1.png` 640 at 180,820 (mad 3.4) | ellipse 250 940 710 1300, 12 |
| `p2s1v13-bed-closed-hd` (E2) | same | https://chatgpt.com/c/6ac604a2-d508-83e8-aba0-ecef27d413c7 | same crop | `-raw1` 640 at 180,820 (mad 3.5) | ellipse 250 940 710 1300, 12 (a smaller ellipse left the pillow-side eye open) |
| `p2s1v13-bed-wet-hd` (E3) | same | https://chatgpt.com/c/6ac6051c-b7cc-83e8-b6de-6bf27d914c66 | `edits/v13-bedside-facehands-120-820-800.png` | `-raw1` 800 at 120,820 (mad 6.1) | ellipse 250 940 710 1300 + poly 260,1260 760,1260 780,1580 240,1580, 12. Both hands pull the blanket under the chin, glassy eyes, no tears |
| `p2s1v13-bed-startle-hd` (E4) | same | https://chatgpt.com/c/6ac604a6-d10c-83e8-9c98-b92b369cfc40 | face crop | `-raw1` 640 at 180,820 (mad 6.8) | ellipse 215 880 720 1320, 14 (whole face: the raw moved the brows and bindi; a small ellipse ghosted). Jaw slightly different from bed-side: fine on a hard swap |
| `p2s1v13-bed-startle-wet-hd` (E4 on E3, local, 2026-10-07) | `p2s1v13-bed-wet-hd` | none (local paste, review 1 B2) | `p2s1v13-bed-startle-hd` | `video-p2/s1v13/make_startle_wet.py` | ellipse 215 880 720 1320 MINUS the E3 hands polygon 260,1260 760,1260 780,1580 240,1580, blur 14: the startle face over the wet panel, so the clutching hands and blanket carry through the clang swap. Used in S1 v13 shot 11 |
| `p2s6-desk-hd` | `edits/p2s6-desk-orig-hd.png` | https://chatgpt.com/c/6ac60520-f86c-83ec-a902-047ac8b39392 | `edits/s6-desk0-crop-940-1100-500.png` | `edits/p2s6-desk-raw1.png` 500 at 940,1100 (mad 7.2) | poly 1170,1270 1440,1270 1440,1510 1170,1510, 8. Second dome removed |
| `p2s7-door-v4-open-hd` (s6 E3) | `p2s7-door-v4-hd` | https://chatgpt.com/c/6ac605c5-29dc-83e8-9f1b-07a36cab9434 | `edits/s7-doorv4-chest-940-1200-500.png` (+ `edits/s6ref-open-1000.png`) | try 2 `edits/p2s7-door-v4-open-raw2.png` placed 500 at 940,**1225** (fit said 1200; shifted 25 px down so its chest edge meets the base) | poly 985,1375 1385,1375 1385,1700 985,1700, 8. Try 1 drew the plate higher and ghosted the old rim |
| `p2s7-door-worry-hd` (E4) | `p2s7-door-v4-open-hd` | https://chatgpt.com/c/6ac608d0-b6c8-83ee-a6b1-943b3997fb23 | `edits/s7-doorv4open-face-450-550-700.png` | `-raw1` 700 at 450,550 (mad 4.4) | ellipse 600 640 910 940 + poly 560,900 1010,900 1010,1190 560,1190, 10. Eyes wide, brows up, lips parted, near dupatta end slipped off the shoulder |
| `p2s7-door-down-hd` (E5) | `p2s7-door-worry-hd` | https://chatgpt.com/c/6ac609f5-a658-83ee-b8d2-7992fa55a0f2 | `edits/s7-doorworry-face-550-600-450.png` | `-raw1` 450 at 550,600 (mad 2.2) | ellipse 610 680 900 880, 10 |
| `p2s6-knock-mid-hd` (E1) | `p2s6-knock-hd` | https://chatgpt.com/c/6ac606cb-3a84-83ee-83b0-51f1dce6e690 | `edits/s6-knock-crop-640-650-700.png` | `-raw1` 700 at 640,650 (mad 6.8) | poly 680,670 1250,670 1250,1095 1080,1095 1080,1325 958,1325 958,1262 680,1262, 6 (ends at the waist: the legs below stay the base's). Fist down, eyes down; the card hand's elbow points back, AWAY from the dome (the dome is in front of him in this camera) |
| `p2s6-freeze-hd` (E2) | `p2s6-knock-mid-hd` | https://chatgpt.com/c/6ac608bf-5f84-83ec-9a46-b9ce454e26ed | `edits/s6-knockmid-crop-140-650-1300.png` (+ open, floor-dome refs) | `-raw1` 1300 at 140,650 (mad 6.4) | poly 680,670 1100,670 1100,1325 958,1325 958,1262 680,1262 + poly 1090,1050 1385,1050 1385,1280 1090,1280 + poly 955,1610 1185,1610 1185,1835 955,1835, 8. Eyes squeezed, plate uncovered, dome hollow-up on the tiles by his feet |
| `p2s8-take-b-hd` (E7) | `p2s8-take-hd` | https://chatgpt.com/c/6ac606cf-f5e8-83ee-9956-cad40ff13338 | `edits/s8-take-crop-0-600-1440.png` | `-raw1` 1440 at 0,600 (mad 11.8, hands redrawn) | poly 0,700 1180,700 1300,900 1440,900 1440,1950 0,1950, 16. Dome down over the plate, right hand on the knob, katli in the left fingers; her hands and card above are the base's |

### Mouth set

| Panel | Grid order (mouth0..3) | Face box (hd x y size) | Mouth centre | Chat | 1080x1920 overlay at scale 1 (H 2561, off 0.375) |
|---|---|---|---|---|---|
| `p2s1v13-sit-talk` | closed worried, slightly open, open "o", wide "aa" | 540 860 400 | 200, 240 | https://chatgpt.com/c/6ac607e9-0130-83ec-85c8-e77c7f791d00 | left 405.0, top 644.6, size 300.0 |

`check.png` checked: mouth0 matches the panel's closed mouth.

```bash
$py scripts/align_mouths.py crop $A/p2s1v13-sit-talk-hd.png 540 860 400 $A/mouths/p2s1v13-sit-talk && $py scripts/align_mouths.py cut $A/mouths/p2s1v13-sit-talk $A/mouths/p2s1v13-sit-talk/grid.png 200 240
```

### Fixes after review (2026-10-07): kaju katli shape, gutter strips

Kaju katli made diamond (silver-white) by Version B region edits; each chat uploaded its crop plus `edits/s6ref-open-900.png`
as the diamond reference. The pre-fix panels are kept as `edits/p2s8-{take,take-b,bite}-squares-hd.png` (bases for the pastes).

| File | Chat | Upload crop | Raw / placement | Mask, blur |
|---|---|---|---|---|
| `p2s8-take-b-hd` | https://chatgpt.com/c/6ac60bfd-1148-83ee-8749-374a285b537a | `edits/katli-p2s8-take-b-150-850-450.png` | `edits/p2s8-take-b-katli-raw1.png` 450 at 150,850 (mad 2.2) | poly 265,1015 485,1015 485,1175 265,1175, 6. Held piece now a diamond |
| `p2s8-take-hd` | https://chatgpt.com/c/6ac60bf8-6cfc-83ee-a322-0760bec9039a | `edits/katli-p2s8-take-350-1300-550.png` | `edits/p2s8-take-katli-raw1.png` 550 at 350,1300 (mad 3.2) | poly 500,1425 700,1425 700,1580 640,1600 500,1600, 5. Held piece diamond; **the piece lying on the plate is still a rectangle** (the redo hit the image cap) |
| `p2s8-bite-hd` | https://chatgpt.com/c/6ac60c01-d958-83ee-b81c-313b71c85c0a | `edits/katli-p2s8-bite-760-880-360.png` | `edits/p2s8-bite-katli-raw1.png` 360 at 760,880 (mad 4.0) | poly 880,1010 990,1010 990,1090 880,1090, 5. Piece at her lips now angled with a silver top (reads as katli; tiny on screen) |
| `p2s8-feed-hd` | https://chatgpt.com/c/6ac60cc3-f748-83ee-b7ff-5efb16b1aa7b | `edits/katli-p2s8-feed-560-720-360.png` | NOT MADE: image cap | unchanged (small white rounded piece at his lips) |

ChatGPT limit: "You're out of image creations for now. Try again at 9:16 PM." (2026-10-07, after about 40 images today).
Open after the cap: the plate piece in `p2s8-take` and the piece in `p2s8-feed`.

Gutter strips trimmed (then resized back to 1440 wide): `p2s6-desk-hd` crop 0,0 to 1433,2518 (was 5 px right, 9 px bottom
white) now 1440x2530; `p2s6-setdown-hd` crop 6,10 to 1440,2615 (was 4 px left, 8 px top) now 1440x2616. The desk paste
coordinates above refer to the untrimmed panel: rebuild = paste, then trim.

## Free account batch (2026-10-07 evening, ChatGPT "TheGetch Jobs / Free", other Chrome profile)

Six images, no cap message. Downloads in the new profile were blocked after the first until Sourabh allowed them.

| Image | Chat | Uploads | Result |
|---|---|---|---|
| `p2v13-gridC.png` (hook redraw) | https://chatgpt.com/c/6ac61790-0ff0-83ee-9077-83d083dd3c18 | `edits/v13ref-{bed-side,room-wide,door-dark}-1000.png`, `edits/v13ref-bedsad-941.png` | TL `p2s1v13-sit-talk` (NEW, mouth closed, leaning to the door), TR `p2s1v13-rise-mid` (on one forearm, mouth slightly open, hand gripping the blanket), BL `p2s1v13-head-lift`, BR `p2s1v13-sit-front` (NEW spare). Bed-side camera axis: wardrobe and door behind her right, window right, lamp off, braid on her left shoulder, gold-trim neckline. rise-mid shows a bangle on each wrist. The old sit-talk/sit-front and their mouth set are in `edits/p2s1v13-sit-{talk,front}-old*.png`, `mouths/p2s1v13-sit-talk-old/` |
| mouth grid | https://chatgpt.com/c/6ac6186d-86ac-83ee-8dd7-9f10c7eb936d | `mouths/p2s1v13-sit-talk/face-1024.png` | `mouths/p2s1v13-sit-talk/` box 590 710 360, mouth centre 165,243; check.png good. Overlay at 1080 (H 2570): left 442.5, top 529.1, size 270 |
| feed edit (old plan) | https://chatgpt.com/c/6ac61a8a-4038-83ee-8f3a-5344bc44d8c7 | `edits/s8-bite-941.png`, S7 two-step, open | `p2s8-feed-hd` replaced by a full redraw from bite's camera (raw `edits/p2s8-feed2-raw1.png`, upscaled; old in `edits/p2s8-feed-old*`): she feeds him, card landscape. Superseded by gridD below |
| `p2s8-gridD.png` (S8 beat) | https://chatgpt.com/c/6ac61b23-0128-83ee-ba17-1c3be54ea3bf | `edits/ref8-{p2s8-bite,p2s7-two-step-v4,p2s6-open,p2s9-spoon}-1000.png` | `p2s8-two-take`, `p2s8-two-bite`, `p2s8-two-feed`, `p2s8-two-laugh`: one camera for all four, lid off beside the plate. WEAK: both about 60 percent of the height (over half); card portrait in take/bite, landscape only in feed; plate katli read square at full size |
| `p2s6-gridE.png` (crash fixes, try 2 in the same chat) | https://chatgpt.com/c/6ac61bc9-cd44-83ec-aaf9-576955af8274 | `edits/ref9-{p2s6-floor-dome,p2s6-setdown,p2s7-door-v4}-1000.png`, `edits/ref8-p2s6-open-1000.png` | `p2s6-floor-dome` (NEW: rounded dome upside down, slides at left, door closed with the blue line; old in `edits/p2s6-floor-dome-old*`), `p2s6-floor-pov` (door open, warm light over the tiles), `p2s6-setdown2` (cool blue, fingers at and under the rim), `p2s6-setdown2-spare`. Try 1 drew a straight-sided pot |

```bash
$py scripts/crop_grid.py $A/p2v13-gridC.png $A p2s1v13-sit-talk p2s1v13-rise-mid p2s1v13-head-lift p2s1v13-sit-front
$py scripts/crop_grid.py $A/p2s8-gridD.png $A p2s8-two-take p2s8-two-bite p2s8-two-feed p2s8-two-laugh
$py scripts/crop_grid.py $A/p2s6-gridE.png $A p2s6-floor-dome p2s6-floor-pov p2s6-setdown2 p2s6-setdown2-spare
scripts/upscale_art.sh <those pngs>
$py scripts/align_mouths.py crop $A/p2s1v13-sit-talk-hd.png 590 710 360 $A/mouths/p2s1v13-sit-talk && $py scripts/align_mouths.py cut $A/mouths/p2s1v13-sit-talk $A/mouths/p2s1v13-sit-talk/grid.png 165 243
```

### Free account, round 2 (2 images, packed; no cap)

| Image | Chat | Result |
|---|---|---|
| `p2s8-gridF.png` (S8 redo; gridD moved to `edits/p2s8-gridD-old.png`) | https://chatgpt.com/c/6ac61da8-1e94-83e8-927c-351e5d72944b | `p2s8-two-{take,bite,feed,laugh}` re-cropped from F: one camera pulled back (about 54 percent tall), card LANDSCAPE red-gold in all four, far room dark, diamond katli, lid off. Uploads `edits/ref8-*-1000.png` |
| `edits/pack1-out.png` (3x2 small fixes from `edits/pack1-in.png`, cells 496 px at x 0/520/1040, y 0/528) | https://chatgpt.com/c/6ac61eab-c718-83ee-913e-33b15b107f40 | cells cut to `edits/pack1-<name>.png`, pasted back (Version B; pre-fix bases kept as `edits/<panel>-pre-pack-hd.png`) as below |

| Cell | Into | Placement (x y size) | Mask, blur |
|---|---|---|---|
| take-plate | `p2s8-take-hd` | 380 1380 480 | poly 480,1575 745,1575 745,1710 480,1710 + poly 690,1405 860,1405 860,1565 690,1565, 8. Diamond katli (two on the plate plus the one in his fingers), cashews in the kheer |
| take-card | `p2s8-take-hd`, `p2s8-take-b-hd` | 960 80 480 (fit mad 31: hands redrawn) | poly 1010,110 1440,110 1440,545 1010,545, 14. Card landscape; a soft blur where her lower hand meets the mask edge |
| tiptoe-room | `p2s6-tiptoe-hd` | 60 760 400 | poly 250,1000 440,1000 440,1190 250,1190, 8. Far-room monitor off |
| knock-room | `p2s6-knock-hd`, `p2s6-knock-mid-hd`, `p2s6-freeze-hd` | 339 880 481 | poly 470,1050 660,1050 660,1210 470,1210, 8 |
| risemid-wrist | `p2s1v13-rise-mid-hd` | 99 1300 480 | poly 245,1485 365,1485 365,1615 245,1615, 6. Bangle removed (one bangle left) |
| sittalk-be | NEW `p2s1v13-sit-talk-be-hd` (from sit-talk) | 558 680 421 | ellipse 680 890 830 1010, 8. Mouth parted on "Be-" |

## Free account, round 3 (2026-10-07 night): S3 search, S6 hands, dome-off, S4 slips, S9 seam, S5 rebuild

Account checked: "TheGetch Jobs / Free". 9 images, no cap (two "error on my side" resends, not counted). Rule kept: the
panel being fixed was never uploaded as a reference (crops of it are only the edit input).

| Image | Chat | Result |
|---|---|---|
| `p2s3-gridS.png` | https://chatgpt.com/c/6ac62b1b-9e94-83ee-8506-5c2cbb292bae | `p2s3-search-bed` (phone torch under the bed), `-mattress`, `-desk`, `-lost`. Refs: desk-fixed, p2s2 switch2/walk/door-look2 |
| `p2s6-gridH.png` | https://chatgpt.com/c/6ac62b67-404c-83ee-94a2-1a7562df4145 | `p2s6-tiptoe`, `p2s6-desk` (FINAL), spares `-tiptoe-b`, `-desk-b`. One flat hand under the plate, card hand behind. Old ones `edits/p2s6-{tiptoe,desk}-prehands-hd.png` |
| `edits/pack2/out0.png` (in0, 4x2, 368 px cells) | https://chatgpt.com/c/6ac63770-dfe4-83ec-94f7-d23e042d92fc | dome off: two-step-v4, door, ots2, ots2-v4, low, side, pull-b (mum cell rejected: zoomed) |
| `edits/pack2/out1.png` (in1) | https://chatgpt.com/c/6ac63771-d304-83ee-8a9e-40b58f27a0dc | pull-b neck cell used once, then superseded; S8 cells rejected (zoomed, mad 40) |
| `edits/pack2/out2.png` (in2, 3x2, 496 px) | https://chatgpt.com/c/6ac637ea-fca8-83ee-aa82-050f92929963 | `p2s3-search-lost` tidied (blanket on bed, drawers closed, floor clear); spoon and slips cells rejected |
| `edits/pack2/out3.png` (in3, 4x2) | https://chatgpt.com/c/6ac63be7-e540-83ee-8d91-f1fa87e8606d | dome off: mum-hand-v4, panic, kneel, ears, spoon, spoon-up, side-wince; `p2s4-ins-box` slips removed |
| `edits/pack2/out4.png` (in4, 3x2) | https://chatgpt.com/c/6ac63bed-81a8-83e8-9b16-b3ef63820f24 | p2s8-two-take/-bite/-feed/-laugh: side dome removed, ONE katli on the plate; `p2s4-ins-elephant` slips removed; ear-tug cell -> new `p2s9-pull-b` |
| `p2s5-gridA.png` | https://chatgpt.com/c/6ac63c3b-8148-83ee-abe9-bce7c8ffd303 | `p2s5-cut2`, `p2s5-draw-a`, `p2s5-draw-b`, `p2s5-side2` (DOCTOR (f) Grid S5-A prompt verbatim) |
| `p2s5-gridB.png` (resend after a server error) | https://chatgpt.com/c/6ac63e3c-8fe4-83ee-93cf-b7f52218da3b | `p2s5-camfeed`, `p2s5-pov-hand`, `p2s5-listen2`, `p2s5-listen2-smile`. Refs: whisper, camera-things (layout), cut (rug); NOT the old listen |
| `edits/pack2/out5.png` (in5, 3x2) | https://chatgpt.com/c/6ac63ea1-63f8-83ec-99c7-7538794e9d32 | things on the rug in `p2s5-hpon` and `p2s5-whisper` (wedding card, six pens, white card); NEW `p2s5-hpon-lift`, NEW `p2s5-whisper-plead` |

Paste-back: `edits/pack2/pastecells.py <out> <layout> name[:box]` (cells in `edits/pack2/cells.py`): finds each cell, auto
diff mask limited to the box, feathered; outside the mask pixel-identical; every pre-edit panel kept as
`edits/<panel>-pre-pack2-hd.png`. Shared-camera panels got the SAME pixels by copying the changed mask: door ->
door-tease, door-notice; door-v4-open -> door-v4 (now dome-off), door-concern-v4, door-tease-v4, door-notice-v4 (bases from
`video/assets/img/p2/`); ots2-v4 -> ots2-recog-soft; low -> low-glance/-twitch/-brow/-break; pull-b's chest -> pull.
`p2s9-pull-b` is now p2s9-pull plus only the ear-tug region (420,670 to 1114,1284): the old head paste and neck edge are gone.
S9 seam check at full size: pull-b fixed; spoon, spoon-up, low (+edits), side, side-wince, panic, kneel, ears, pull: no seams.
`p2s9-mic`: fixed in "Last fixes" below.

### Physics / hands check (one line per panel; who holds what, how, works?)
- p2s3-search-bed: R hand phone (grip), L palm on floor. OK. -mattress: both hands lift the corner. OK. -desk: L hand on desk edge, R on knee. OK. -lost: arms loose. OK.
- p2s6-desk: L palm flat under the plate, R behind back with card. OK (was: lid knob). -desk-b same. OK.
- p2s6-tiptoe: L palm under the plate at chest, R behind back with card. OK (was: plate floating). -tiptoe-b same. OK.
- p2s6-knock / knock-mid / freeze: plate on the chest, L fist / arm, R behind back with card. OK.
- p2s6-setdown2: fingers at and under the rim, thumb on top. OK. p2s6-bump: elbow against the dome. OK. floor-dome / floor-pov: no hands. OK.
- p2s7-door(-tease/-notice), door-v4 family, mum-hand-v4: her hand on the door edge or at her side; plate uncovered on the chest. OK.
- p2s7-ots2 / ots2-v4 / recog-soft: card in both her hands. OK. two-step-v4: card in his hands. OK. palm-v4b/c: her palm on his cheek, card in her other hand. OK.
- p2s7-knock-back / knock-hit: fist only; dome still on (BEFORE the crash). OK.
- p2s8-two-take: he pinches one katli; her card in one hand. OK. -bite: he holds the katli at her mouth. OK. -feed: her fingers at his mouth. OK. -laugh: his hand over mouth. OK.
- p2s8-take / take-b (close-ups): R hand on the dome knob lifting, L fingers pinch a katli. OK (lid lifted by its knob is correct).
- p2s9-spoon / spoon-up: his hand holds the spoon by the handle; plate uncovered. OK. low / side / side-wince / kneel / panic / ears / pull / pull-b: spoon in his right hand, card in her hand, pinch at the ear. OK.
- p2s5-pov-hand: R hand, thumb on the left edge, fingers behind. OK. listen2(-smile): one palm on the ear cup, phone in the other hand over the lap (mirrored from the plan, physically fine). OK. cut2: R scissors blades in the paper, L flat. OK. draw-a/-b: R pen, L fingertips on the card. OK. side2: R fingertips leaving the card. OK. hpon-lift: both hands on the cups at the jaw. OK.

Weak: S5 listen2 rug shows only the card/pens (no box, lid, boat, elephant as in hpon/whisper); side2's two cards differ slightly in size; S5-A draw panels show the old card flat, not propped. Card faces stay code (DOCTOR "Card faces"), so no outline-stage art was drawn.

### Last fixes (no new ChatGPT images)
- `p2s5-listen2`, `p2s5-listen2-smile`: the rug now matches `p2s5-whisper` exactly (same camera): whisper's pixels pasted
  under a shape mask (rug below y 1880, the open box incl. its top edge poly 350,1712 800,1700 1110,1745 1110,1880 350,1880,
  slides strip 0..330 x 1820..1880, right strip 1110..1440 x 1690..1880), blur 5; him unchanged. Bases `edits/p2s5-listen2*-pre-rug-hd.png`.
- `p2s9-mic`: panic's dome-off patch aligned by context (offset 0,+1, mad 3.3) and pasted, mask dilated 9 / blur 6. Base `edits/p2s9-mic-pre-pack2-hd.png`.

### Polish (2026-10-07 late): S4 seam, S5 card consistency (3 images)
- `p2s4-ins-box`, `p2s4-ins-elephant`: the 1 px white vertical line (hd x 221 / x 1158) interpolated out; the slip-removal patch
  tone-matched to the box floor (`edits/pack2/tonematch.py`, ring band, pale slip pixels excluded) and the leftover pale smudge
  flattened to the floor plane. Bases `edits/<panel>-pre-seam-hd.png`.
- `p2s5-gridD.png` (try 2 in the same chat; try 1 kept as `edits/p2s5-gridD-try1.png`): https://chatgpt.com/c/6ac643aa-4d88-83ee-a7f0-b56570a0d82e .
  NEW `p2s5-camfeed` (wedding card now the thick red gold-flower frame, whole), `p2s5-draw-a`, `p2s5-side2`; old v1 panels in
  `edits/p2s5-{camfeed,draw-a,draw-b,side2}-v1*`. White old card and cream new piece the same size, about 1.45:1, in every panel;
  draw-a/side2 share the layout (box TL, elephant TR, wedding card with its hole, white card above the cream card, pens left).
- `p2s5-draw-b`: built FROM draw-a so the layout cannot jump at 18.75: edit https://chatgpt.com/c/6ac644d8-6138-83ee-861b-557edc7b3483 of
  `edits/s5-drawa-crop-0-1100-1440.png` -> `edits/p2s5-drawb-raw1.png` (fit 1440 at 0,1100, mad 10.5), pasted poly 0,1430 470,1430
  470,1700 560,1700 560,1525 955,1520 955,1400 1440,1380 1440,2588 0,2588, blur 8. Above that line (box, elephant, wedding card,
  white card, cream card top) pixel-identical to draw-a. Pink pen tip at the cream card's right edge; row red, blue, green, yellow
  (capped). The grid's own draw-b is kept as `edits/p2s5-draw-b-v2gen-hd.png`.
- cut2 keeps its thick floral frame (now matches camfeed, draw-a, side2).

### Seam audit (2026-10-07 late)
Every panel with an `edits/<panel>-pre-(pack|pack2|seam|rug)-hd.png` was diffed against it: all changed pixels lie inside the
intended region (chest top, plate, rug strip, ear-tug, slips). Fixed during the audit: `p2s9-spoon` and `p2s9-spoon-up` (paste
reached the cell's top edge at y 600: re-pasted with the mask limited to the plate area), `p2s5-listen2(-smile)` (bottom 5 rows
were black: whisper is 5 px shorter; filled), edge columns/rows copied from the pasted cell edge on hpon, whisper, listen2(-smile),
door, door-tease, door-notice, two-bite, two-laugh, pull, pull-b, take, take-b (1 to 6 px). After the fix no row or column spike
above 8 inside any panel.
NOT from today's patches: `p2s7-mum-hand-v4` has a hard horizontal seam at y 1842 across her body from the 2026-10-06 v4 pose
edit (poly bottom edge 1840, blur 8); her left hand below the bangle was cut off by it. Needs a generated fix (open, see REDRAW).

### Doorway arms + mum-hand seam (2026-10-07 night, free account)
- `edits/pack2/out6.png` (in6, 3 cells; https://chatgpt.com/c/6ac65113-fb5c-83ee-9db4-3a2651ac40cc): door-side arm now runs from her
  door-side shoulder (sleeve continuous) to the hand on the door edge; the other arm hangs at her side with a full hand.
  Pasted into `p2s7-door`, `p2s7-door-v4`, `p2s7-mum-hand-v4` (bases `edits/<panel>-pre-arms-hd.png`), and the same pixels into the
  face-edit siblings `door-tease`, `door-notice` (region diff 0.02) and `door-concern-v4`, `door-tease-v4`, `door-notice-v4` (1.1 to 1.3).
  `mum-hand-v4`: the y 1842 seam band force-pasted from the cell (rows 1770 to 1920, blur 14): seam gone, full left hand back
  (the repainted hand is slightly soft). Audit: changes only inside x 480-1249, y 882-2030 (no face, no plate); no row/col spike above 4.3.
  NOTE: in6 was built from crops of the panels being fixed, uploaded before the creator's "never upload the mistake" rule arrived.
- Tiptoe/desk: grid K (side view, one arm hidden: still ambiguous) and grid L (both arms clear but he is about 65 percent tall and the
  room/hall differ) REJECTED (`edits/p2s6-gridK-rejected.png`, `edits/p2s6-gridL-tooBig.png`). Clean character-free backgrounds made:
  `edits/bg-empty-hall.png`, `edits/bg-empty-room.png` (https://chatgpt.com/c/6ac65288-ffb0-83ee-92d1-52ac48b3d44d). Grid M (both hands
  under the plate, card tucked, him at most half height, on those backgrounds) was SENT but not collected: the browser link dropped.

### Local-only fixes (2026-10-07 night, no ChatGPT; bases `edits/<panel>-pre-local-hd.png`)
- Monitors dark (`edits/local/darkmon.py` and a shape-filtered pass): p2s3-search-bed/-mattress/-desk/-lost (desk monitor), far-room
  monitors in p2s6-tiptoe, -tiptoe-b, p2s7-two-step-v4, p2s7-him (+him-up has none), p2s9-side, -side-wince, -kneel, -panic, -mic, -pull, -pull-b.
  p2s6-knock/-mid/-freeze: no lit screen found (unchanged). search-lost also got its old y 1146 paste edge softened (80 px ramp).
- p2s7-him, p2s7-him-up: the covered plate on the far chest removed (pot mirrored, chest top filled). WEAK: the filled chest top is soft/flat.
- Fallen dome (`edits/local/putdome.py`, sprite `edits/local/dome-sprite.png` cut from p2s6-floor-dome, warm-tinted, soft contact
  shadow): door, door-tease, door-notice, door-v4, door-concern-v4, door-tease-v4, door-notice-v4 (cx 860, bottom 2470, w 210);
  p2s8-two-take/-bite/-feed/-laugh (760, 2300, 220); p2s9-kneel/-pull/-pull-b (1060, 2300, 210); p2s9-panic/-mic (1080, 2380, 200);
  p2s9-side/-side-wince (1180, 2470, 230). mum-hand-v4 and p2s9-low show no floor (skipped). Not added: p2s7-two-step-v4.
- Spoon insert: NOT done locally. spoon-up's resting spoon covers plate floor that no other panel shows clean (harmonic fill left a
  dark smudge, reverted), and the two panels' plates are drawn about 12,14 px apart with different detail. Needs one generated edit.
Audit: every change lies inside its intended box; no row/col spike above 2.3.
- Fallen dome also in `p2s7-door-v4-open` and `p2s7-door-worry` (same sprite, tint, shadow, cx 860 bottom 2470 w 210; floor identical
  to door-v4 there, diff 0.0). Audit: change box 756,2291 to 968,2496 only, row spike 1.9, col spike 0.9. Bases `edits/<panel>-pre-local-hd.png`.

## Plus batch (2026-10-07 ~9:20 PM, account "qyg7uh8ij / Plus" confirmed), 3 images, no cap
Uploads: only `edits/pack2/in7.png` (crops of the current reflection panel, no mistake), `edits/bg-empty-hall.png`,
`edits/bg-empty-room.png` and the character sheet. No mistake panel uploaded.
| Image | Chat | Result |
|---|---|---|
| `edits/pack2/out7.png` (4x2 faces) | https://chatgpt.com/c/6ac66a84-3174-83ec-b11a-820f85bb2a9c | `p2s2-refl-e1..e8-hd.png` = `p2s2-reflect-guilty-hd` + face only (crop 520,760 size 600, cell fit mad 2.6 to 2.7, ellipse 620,805 to 1020,1315 blur 14). e1 numb, e2 worried, e3 blink, e4 eyes down, e5 knit, e6 lips pressed, e7 glassy (no tears), e8 gaze right. Faces slightly softer than the base (368 px cells) |
| `p2s6-gridN.png` | https://chatgpt.com/c/6ac66ae3-27b4-83e8-9441-b69d6da376ea | NEW `p2s6-tiptoe` (TL) and `p2s6-tiptoe-b` (BL): toward camera down the empty hall, BOTH palms under the rim, thumbs on top, card tucked (red edge at the hip), about 45 percent tall; NEW `p2s6-desk` (TR): both hands under the plate at the desk. `p2s6-desk-b` (BR) is a back-three-quarter turn with one hand hidden: spare only. Old ones `edits/p2s6-*-pre-gridN-hd.png` |
| `p2s79-gridNear.png` | https://chatgpt.com/c/6ac66ae9-0b6c-83ee-820c-0a9c20670f35 | CANDIDATES (not swapped in): `p2s7-him-near`, `p2s7-him-up-near`, `p2s9-panic-near`, `p2s9-mic-near`, him about 1 m from her door on the empty hall. WEAK: he is head-to-knee about 80 percent of the frame (over half) and drawn with light stubble (face drift) |
- Mummy doorway (item 3): no new image (her panels all contain the old arm, so none could be uploaded). The arms were already redrawn in the
  free round (ART-MAP "Doorway arms"); tonight the cell edges were feathered (door family rows 1620-1700, mum-hand-v4 columns 480-560).
  A faint double hem of the dupatta remains near y 1650 to 1700 in the door family.

## Plus round 2 (2026-10-07 ~9:40 PM, "qyg7uh8ij / Plus"), 5 images, no cap
Uploads: character sheet only (him), `edits/door-v4-masked-1000.png` (door-v4 with her painted out grey: no character), the
head-only crop `edits/local/mum-head-ref.png` (no arms), and `edits/pack2/in8.png` (crops of the NEW base face).
| Image | Chat | Use |
|---|---|---|
| `edits/local/him-alone.png` | https://chatgpt.com/c/6ac66d34-0550-83ec-b405-827536de2dfd | him alone on grey, clean-shaven, 4 poses -> keyed (`edits/local/keyput.py`) onto `edits/local/bghall-hd.png` (bg-empty-hall upscaled), feet at x 760 y 2380, height 1300 px (= half of 2607), warm tint, contact shadow |
| `edits/local/doorway-empty.png` | https://chatgpt.com/c/6ac66d39-80a8-83ee-86c8-5c3309ee1aa4 | door-v4 with her removed (empty lit doorway, dome on the floor) -> `edits/local/bgdoor-hd.png` |
| `edits/local/mum-alone.png` | https://chatgpt.com/c/6ac66d3f-5fa8-83ec-955d-ec3d944151fe | rejected (face/body off-model) |
| `edits/local/mum-alone2.png` | https://chatgpt.com/c/6ac66ec6-2160-83ec-928f-65791f9b9c6a | her alone on grey from the head ref; cell 1 keyed onto bgdoor (`edits/local/mumcomp.py`: feet x 745 y 2200, height 1605, warm tint) = `edits/local/mum-door-base.png` |
| `edits/pack2/out8.png` (3x2 faces of the new base) | https://chatgpt.com/c/6ac66fd8-5128-83ee-b59e-3735925ae328 | concern, tease, notice, worry, down; face ellipse 582,660 to 812,905 blur 12 |
New panels (old ones `edits/<panel>-pre-near-hd.png` / `-pre-recomp-hd.png`):
- `p2s7-him`, `p2s7-him-up`, `p2s9-panic`, `p2s9-mic` (1440x2607): him about 1 m from her door, half the frame height, hall both sides.
  Face centres for the builder: him (736,1291), him-up (732,1262), panic (758,1253), mic (730,1275). Old FACE/MICC boxes in make_s7v7/make_s9 no longer match.
- `p2s7-door-v4`, `p2s7-door`, `p2s7-door-v4-open` = new base (warm put-on smile); `p2s7-door-concern-v4`, `-tease-v4`, `-notice-v4`,
  `-tease`, `-notice`, `p2s7-door-worry`, `p2s7-door-down` = base + face edit. All 1440x2569. Her bindi now at (697,720), face centre about (697,790):
  the old `door` mouth set and FACE["door"] (750,830) no longer match. Arms: right hand full below the bangles at her thigh; left arm from
  her shoulder, sleeve continuous, hand on the door edge. Worry no longer has the slipped dupatta.
- `p2s7-mum-hand-v4` NOT redone (different, closer camera): still the feathered arm fix.
- `p2s6-desk`, `p2s6-desk-b`: were 2463/2490 tall (short of 1920 at 1080 wide, the black strip): centre-cropped to 9:16 and rescaled to 1440x2565.
Seam scan: after filling the 4 upscale edge rows/cols, no full-width row or column spike in any new panel.

## Plus round 3 (2026-10-07 ~10 PM, "qyg7uh8ij / Plus"), 4 images, no cap
- Him shirt: the four "him near" panels re-keyed from `edits/local/him-a{1..4}-navy-hd.png` (shirt pixels scaled to the two-step navy,
  now about RGB 35,43,67 vs 31,39,65). Trousers (grey, white side stripe) and slides (black, white straps) already match.
- Fallen dome added to `p2s7-him`, `-him-up`, `p2s9-panic`, `-mic` (foreground floor by her door: cx 1130, bottom 2560, w 270).
- Mummy re-drawn alone with the S8 costume (`edits/local/mum-costume-ref.png`, crop of p2s8-two-take: correct costume, no arm
  mistake) + head ref: https://chatgpt.com/c/6ac67189-8600-83ee-a6f4-b4cb2df0a002 (`edits/local/mum-alone3.png`, cell 1). Dupatta now
  diagonal over her left shoulder to the right hip, red border visible, stronger lavender, border hem. Door hand = her LEFT hand on
  the picture's RIGHT, the same side as the old doorway panels (no side switch). Recomposited (`mumcomp.py`) = new
  `edits/local/mum-door-base.png`; faces re-made on it: https://chatgpt.com/c/6ac67235-1da4-83ee-baad-847e44f259f8 (`out9`), ellipse 560,660 to 800,910.
  Written: door-v4, door, door-v4-open (base face); concern-v4, tease-v4, notice-v4, tease, notice, worry, down. Her bindi now (650,722),
  face centre about (680,790).
- `p2s7-him` mouth set (old set to `mouths/p2s7-him-old`): https://chatgpt.com/c/6ac6731f-9248-83ee-9151-6ef45af541ef (`out10`, cells 1-4
  assembled to `mouths/p2s7-him/grid.png`); box 610 1160 260, mouth centre 147,170; check.png good. Cells 5-6 of that image came back
  as his face (wrong), so panic-look / mic-ahem were redone in https://chatgpt.com/c/6ac6743a-8d80-83e8-8abb-15cc274e0b23 (`out11`):
  `p2s9-panic-look-hd` (eyes darted right; ellipse 665,1150 to 855,1330) and `p2s9-mic-ahem-hd` (cheeks puffed, eyes shut; ellipse
  630,1150 to 830,1400) on the NEW panic/mic. Old ones in `edits/*-pre-near-hd.png`.
Weak: a few pale fringe pixels from the grey key remain on the top edge of his hair and hers (visible only at full size).
- Nightie tone matched to S7/S8 (lavender mask in her area scaled 0.89/0.88/0.90: now RGB about 184,117,145, the same as
  p2s8-two-take 183,114,144 and two-step 169,102,134; hue ratio b/r 0.80 vs 0.79) in all ten new doorway panels.
- Doorway mouth sets (1 image, 3 faces x 4 states packed): https://chatgpt.com/c/6ac67ac2-99d0-83ee-b654-d8b1dafa4515 (`edits/pack2/out12.png`,
  rows split into 2x2 grids). `mouths/p2s7-door` (on p2s7-door-v4), `mouths/p2s7-door-tease` (on -tease-v4), `mouths/p2s7-door-notice`
  (on -notice-v4); all box 490 610 380; mouth centres 211,223 / 211,217 / 217,211; check.png good. Old sets in `mouths/*-old`.
  BUILDER: make_s7v7.py MOUTH0 boxes must change to (490, 610, 380) for door, tease and notice (the box.json check fails otherwise).

### Doorway, combined method (2026-10-07 late, Plus)
- New method (creator): ChatGPT gets the character-free background + the costume/head references in one message and places her itself.
  https://chatgpt.com/c/6ac67fa0-d0a8-83ee-a7ef-86efec64289a : uploads `edits/local/doorway-empty.png`, `edits/local/mum-shawl-ref.png`
  (p2s7-mum-hand-v4 chest crop, no hands), `edits/local/mum-head-ref.png`. Result `edits/local/mum-indoor.png` -> upscaled
  `edits/local/doorbase2-hd.png` = `edits/local/mum-door-base.png`. Wide shawl over both shoulders, red border diagonal to the right
  hip, drape at the left of the picture (matches mum-hand-v4); left hand on the door edge from her left shoulder; right hand full below
  the bangle; about half the frame; ChatGPT's own light and floor shadow. (The local sash/shawl composites are superseded:
  `edits/local/mum-door-base-sash.png`, `mum-shawl.png`.)
- Faces on it: https://chatgpt.com/c/6ac68074-88d0-83ec-9fca-a6d73affeabf (`out14`, crop 490,630 size 360, ellipse 585,700 to 780,915 blur 11).
  Written: door-v4, door, door-v4-open (base face); concern-v4, tease-v4, notice-v4, tease, notice, worry, down. Face centre about (670,800).
- MOUTH SETS: NOT made for the new faces. The packed 3x4 mouth sheet (`edits/pack2/in15.png`, crop 490,630 size 360) was uploaded but the
  tab was lost and the browser came back on the FREE account. The previous sets (made on the sash faces) are moved to
  `mouths/p2s7-door*-sash` and do not match: no flap on door/tease/notice until the sheet is run (one image, then cut each row with
  align_mouths.py, box 490 630 360).
- Doorway mouth sets DONE on the combined-method faces: https://chatgpt.com/c/6ac6821e-fef8-83ee-8dc5-7a35b6d952ee (`edits/pack2/out15.png`).
  `mouths/p2s7-door` (on p2s7-door-v4), `-door-tease` (on -tease-v4), `-door-notice` (on -notice-v4): box 490 630 360, mouth centres
  206,217 / 206,217 / 200,212; check.png good (closed mouth matches, eyes/brows keep each face). BUILDER: MOUTH0 boxes = (490, 630, 360).

### Image plan (2026-10-07 23:10, reel-art skill)
| # | Item | Full/small | Depends on | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | p2s7-mum-hand-v4 redraw | full | none | mumhand-masked-1000 (she is greyed out), mum-shawl-ref (chest only, no hands), mum-head-ref (head only) | A (tab 1) |
| 2 | p2s9-spoon + spoon-up, one spoon | full (2 panels) | none | spoon-masked-900 (both spoons and the hand greyed out) | B (tab 2) |
| 3 | mum-hand-v4 mouth set | small | 1 | crop of the new #1 face | C (after A) |
- #1 `p2s7-mum-hand-v4` (combined method): https://chatgpt.com/c/6ac6841d-aeb0-83ee-9ccb-754bff596d5d (`edits/local/mumhand-new.png`,
  upscaled 1440x2580; old in `edits/p2s7-mum-hand-v4-pre-combined-hd.png`). Check: left hand on the door edge, arm from her left shoulder,
  sleeve continuous; right hand full below the bangle; shawl over both shoulders, red border diagonal (matches the doorway set); plate
  with kheer, two katli, spoon on the rim (pre-S8 state). Same close framing as the old panel (she is bigger than half: unchanged camera).
- #3 `mouths/p2s7-mum` (old to `mouths/p2s7-mum-old`): https://chatgpt.com/c/6ac684e4-7de4-83ec-93bc-7b234445f70b (`out16`); box 570 640 380,
  mouth centre 205,226; check.png good. BUILDER: MOUTH0 "mum" box = (570, 640, 380).
- #2 `p2s9-spoon`, `p2s9-spoon-up` (combined method on the masked panel): https://chatgpt.com/c/6ac68422-b02c-83ee-9aa4-069bec312a5f
  (`edits/local/spoon-new.png`, 2 panels, upscaled 1440x2562; old in `edits/*-pre-combined-hd.png`). ONE spoon: in spoon his hand pinches
  it on the plate rim; in spoon-up he holds it up and the plate has no spoon. Plate, bowl, katli in the same place in both (same image).
  Note: only ONE katli on this plate (as the old panels).

### Image plan (2026-10-07 23:25): him near, redo as generated images
| # | Item | Full/small | Depends on | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | p2s7-him, -him-up, p2s9-panic, -mic (2x2) | full | none | edits/bg-empty-hall.png (no character), edits/local/him-ref-twostep.png (him only from p2s7-two-step-v4, correct outfit) | A |
| 2 | panic-look, mic-ahem, him mouth set (6 cells) | small | 1 | crops of the new A panels | B |
| 3 | p2s5-hpon (neck start), -hpon-lift (cups at cheeks, band behind neck), -hpon-on (on), spare | full | none | edits/local/ref-whisper-1000.png (p2s5-whisper: headphones correctly ON both ears, same room/rug) | C (parallel) |
S5 headband check (full size): hpon = on (band over head, cups on ears, hands on cups) OK; hpon-lift BROKEN (band over head, cups at neck);
whisper, whisper-plead, listen2, listen2-smile = on, OK; pov-hand, camfeed, cut2, draw-a/-b, side2 = no head.
- A (him near, generated in the hall, no compositing): https://chatgpt.com/c/6ac68900-65e8-83e8-a54f-8ec2e92e8190, try 2 (try 1 he was about
  70 percent tall: `edits/p2s79-gridHim-try1-toobig.png`). `p2s7-him`, `-him-up`, `p2s9-panic`, `-mic` (1440x2578/2581) from
  `p2s79-gridHim2.png`; old in `edits/*-pre-gen-hd.png`. About 43 percent tall; ChatGPT drew the upturned dome on the floor by his feet and
  the warm spill. Hands: him/him-up both behind the back (red card edge at the hip in him), panic arms at sides, mic right hand spoon at the
  mouth + left palm on chest. PASS. He now stands a few metres down the hall (half-frame rule wins over "1 m").
- B (small items): him mouth set from https://chatgpt.com/c/6ac68a2c-d58c-83ee-8781-79203f3ab730 (`out17`, cells 1-4): `mouths/p2s7-him`,
  box 650 740 260, mouth centre 128,180, check.png good (small face: flap reads small). Cells 5-6 came back wrong (copied his face), so
  panic-look / mic-ahem were redone in https://chatgpt.com/c/6ac68a9f-42ec-83ee-a127-da2671ef65a2 (`out18`): `p2s9-panic-look-hd` (eyes darted
  right, ellipse 660,670 to 825,835) and `p2s9-mic-ahem-hd` (cheeks puffed, eyes shut; ellipse 610,690 to 775,855). BUILDER: MOUTH0 "him" = (650, 740, 260).
- C (S5 headphones, parallel tab): https://chatgpt.com/c/6ac68b63-a980-83ee-9657-7016e85d07fe (`p2s5-gridH.png`). `p2s5-hpon` = neck start
  (band behind the neck, both hands on both cups), `p2s5-hpon-lift` = cups at the cheeks, band still behind the neck, `p2s5-hpon-on` = band
  over the head, cups on both ears, hands leaving; spare `p2s5-hpon-on-b` (hands in lap). Old in `edits/p2s5-hpon*-pre-band-hd.png`. PASS.
  Note: this grid's camera is a little wider than p2s5-whisper (more rug, room); same room, rug and props.

### Him near at adult scale + card section (2026-10-07/08, Plus, reel-art skill)
- Him near, try 3 in https://chatgpt.com/c/6ac68900-65e8-83e8-a54f-8ec2e92e8190 (`p2s79-gridHim3.png`): adult scale (top of the chest of drawers at
  his hip, head well up the door), about half the frame by camera distance, blue ambient + warm spill on his front, ChatGPT-drawn dome
  by his feet. `p2s7-him`, `-him-up`, `p2s9-panic`, `-mic`; previous (grid 2) set kept in `edits/gridHim2-set/`. Hands PASS.
- Card image A (2x2, parallel with B): https://chatgpt.com/c/6ac68d9d-2868-83ec-84f6-3779123b5960 (`p2card-gridA.png`). Uploads: two-step-v4 and
  two-laugh (camera refs, costumes correct, dome on floor), him-ref-twostep, mum-shawl-ref (no hands). `p2s7-give-v8` (card out, both hands on
  the card edges), `p2s7-give-v8b` (her hands rising) [both centre-cropped to 9:16, 1440x2564/2565], `p2s8-two-quiet` (her card at waist, he rubs
  his neck with his right hand), `p2s8-two-spoon` (spoon in her right hand handle toward him, card in her left; he looks down). Dome on the
  floor in all four; plate kheer + katli; spoon off the plate in two-spoon. Hands PASS (count 2+2 each).
- Card image B (4x2 small, parallel): https://chatgpt.com/c/6ac68da1-b24c-83ec-858c-605c5f3cfd64 (`edits/pack2/in19.png` -> `out19.png`):
  `p2s7-hug-v8` / `-hug-v8b` (eyes closed, moved, no tears) on p2s7-ots2-press-v4 (cell placed 500,620 size 520, face polygon mask, blur 10;
  a faint soft patch below her right earring), the new `mouths/p2s7-him` (box 690 640 260, centre 120,175, check good), `p2s9-panic-look`
  (eyes right), `p2s9-mic-ahem` (cheeks puffed) on the new panels.
- Card image C (after A): https://chatgpt.com/c/6ac68f6f-0e38-83ee-8efd-e121b56c928b (`out20`): `mouths/p2s7-give-v8` box 330 620 260, mouth
  centre 150,180, check good (profile, small face); spares (blink, look down) in `edits/pack2/give-spare1/2.png`.
- Local fix: dome removed from the plate in `p2s7-ots2-take` and `p2s7-ots2-press-v4` (pasted from ots2-v4, same camera; changes only in
  x 1124-1440, y 1494-2005); bases `edits/*-pre-card-hd.png`.
BUILDER mouth boxes: give (330, 620, 260), him (690, 640, 260).

### Image plan (2026-10-08 card fixes)
| # | Item | Full/small | Depends | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | p2s7-hug-v8 (eyes closed) + -v8b (opening), full panels | full | none | ref p2s7-ots2-press-v4 (camera, costume; open eyes are not the fault), mum-head-ref | A |
| 2 | p2s8-two-pick, -two-offer (talk), -two-look, -two-idea | full | none | ref p2s8-two-quiet, p2s8-two-spoon (correct camera, card, lid, katli) | B |
| 3 | p2s7-pov-thumb regenerate | full | none | ref p2s7-pov-card (no thumb, blank card) | C |
| 4 | mouth set on p2s8-two-offer (her) | small | 2 | crop of the new panel | D |
- 1 Hug (full panels, no face paste): https://chatgpt.com/c/6ac6988f-2638-83ee-b6dc-d55bfbf6b6ce, try 2 (try 1 came out as two over-tall panels):
  `edits/local/hug-new2.png` -> `p2s7-hug-v8` (eyes closed), `p2s7-hug-v8b` (eyes opening) [centre-cropped to 9:16], spares `-v8c` (head
  bowed more), `-v8d` (bigger smile). Over-shoulder camera, card hugged with both hands, red back to us, plate with 2 katli + spoon, no lid on
  the plate, no tears. Old edits in `edits/p2s7-hug-v8*-pre-regen-hd.png`. NOTE: a new drawing of press-v4's camera, not identical: the
  press-v4 -> hug change is now a cut, not a face-only dissolve.
- 2 Spoon beats: https://chatgpt.com/c/6ac698cb-216c-83ee-9b97-4bc640588ce7 (`edits/local/spoonbeats.png`): `p2s8-two-pick` (she lifts the spoon),
  `p2s8-two-offer` (spoon out, handle first, mouth open: TALK), `p2s8-two-look` (he holds and looks at the spoon), `p2s8-two-idea` (he looks up,
  mischief arriving; she puzzled). Card in her left hand in all four, lid on the floor, one katli. PASS.
- 3 `p2s7-pov-thumb`: https://chatgpt.com/c/6ac698d4-9884-83ee-b3d7-cc773e24be6c (edit of pov-card): her left thumb on the card's lower-left front,
  card blank (drawing composited in code). NOTE: the card is drawn larger and lower than in pov-card: re-measure the card quad.
- 4 `mouths/p2s8-two-offer`: https://chatgpt.com/c/6ac699f3-5504-83ec-91e7-32fcf4a7ec61 (`out21`): box 880 400 280, mouth centre 105,210;
  mouth0 closed soft smile (the panel's drawn mouth is open: keep mouth0 on when she is silent). check.png good.
| 5 | p2s8-two-mic, -two-ahem, -two-yekya, spare | full | none | ref p2s8-two-idea (correct: camera, card, lid, katli) | E |
- 5 Mic beats in the two-shot (fixes the distance jump to p2s9-mic): https://chatgpt.com/c/6ac69f6e-bc3c-83ee-b831-8cdbd5d612a1 (`edits/local/micbeats.png`,
  upload ref p2s8-two-idea): `p2s8-two-mic` (spoon at his mouth, eyes shut, palm on chest; she puzzled), `p2s8-two-ahem` (cheeks puffed),
  `p2s8-two-yekya` (her brows up, confused amused smile), spare `p2s8-two-sing` (his mouth open). Card in her left hand, lid on the floor,
  one katli. Hands PASS (2+2). Same camera as two-look/-idea.

### Prop-uniqueness fix + scan (2026-10-08)
- Duplicate plate on the far hall chest in `p2s9-side`, `p2s9-side-wince`: plate area greyed in crops (`edits/pack2/in22.png`, mistake not uploaded),
  chest top refilled by ChatGPT https://chatgpt.com/c/6ac6a39d-7c24-83ee-b9a1-7a50b7e71aa3, pasted back under the ellipse (arm/finger kept):
  changes only in x 824-1100, y 838-1007. Bases `edits/*-pre-prop-hd.png`.
- Scan of all 47 S7/S8/S9 panels at full size (one plate on the chest beside her door, one lid on the floor after the crash, one card, one
  spoon): found a SECOND spoon lying on the plate while he holds the spoon in `p2s9-kneel`, `p2s9-pull`, `p2s9-pull-b`, `p2s9-ears`, `p2s9-low`
  (+ low-glance/-twitch/-brow/-break, same pixels). Spoon greyed (`in23.png`), plate refilled by ChatGPT
  https://chatgpt.com/c/6ac6a472-8720-83ec-bccd-d9078d163e15, pasted under the spoon ellipse only (each change box about 150 x 50 px).
- Everything else consistent: plate only beside her door; lid on the floor in every post-crash wide; card his until the take, hers after;
  S8 two-* plates have no spoon after she lifts it; hero/sing/mic singles show no plate. Not used but noted: p2s9-spoon/-spoon-up insert
  (spoon on/in hand, fine), old far panels p2s9-mic/-panic (no plate).
| 6 | p2s7-hug-v8/-v8b wider (2 panels) | full | none | ref p2s7-door-v4 (correct doorway, costume, arms), ref p2s7-hug-v8 (pose only; the crop is the fault, not in the pose) | F |
- 6 Hug, wider: https://chatgpt.com/c/6ac6a817-1d04-83ee-ac5a-4cc707daf79f (`edits/local/hug-wide.png`): `p2s7-hug-v8` (eyes closed), `-v8b` (opening),
  spares `-v8c`, `-v8d`. Her whole figure to the feet, headroom about 1/10, centred in the lit doorway, about 50 percent tall, braid/arms/shawl
  inside the frame; plate with kheer + one katli, no lid; card red back to us, both hands. His shoulder is a soft dark edge on the left (about
  1/5 of the width, was 1/3). Old (cropped) ones in `edits/p2s7-hug-v8*-pre-wide-hd.png`.
- 7 Hug MEDIUM (creator exception to the half-frame rule): https://chatgpt.com/c/6ac6a8f8-5b04-83e8-8ee2-0600ffaf7fd0 try 2 (`edits/local/hug-med2.png`;
  try 1 `hug-med.png` too close, shawl cut at the right). `p2s7-hug-v8` (eyes closed), `-v8b` (opening), spares `-v8c`, `-v8d`. Headroom about
  1/5, she spans head to shins (about 62 percent of the height above mid-thigh), shawl and braid inside both edges, lamp and room behind,
  his soft head and shoulder lower left, plate on the chest at the right edge. Wide versions kept in `edits/p2s7-hug-v8*-pre-medium-hd.png`.

### Image plan (2026-10-08): `him-near` (S7 stalled sorry, him nearer her door; Sourabh approved)
Framing resolution: "1 to 1.5 m from her door" + "at most about half the frame" + "bigger face" cannot hold head to feet
(gridNear 80 percent and gridHim try 1 70 percent were rejected). So a MEDIUM framing like the hug-medium exception: frame
cuts at about the knees, his visible figure about 50 to 55 percent of the height, head top about a third down (hall
ceiling, hanging plant, prints above), about 35 to 40 percent of the width, hall and doors visible both sides. No plate in
this shot (the chest with the plate is beside her door, behind the camera; the approved `him` shows none). Lid: the
upturned steel lid's rim at the bottom right foreground if the frame shows floor there, else out of frame (stated).
| # | Item | Full/small | Depends on | Uploads (why mistake-free) | Image |
|---|---|---|---|---|---|
| 1 | `p2s7-him-near` (eyes down) + fallback eyes-up + 2 spares, 2x2 | full | none | `edits/bg-empty-hall.png` (no character), `brand/characters/mummy-beta-sheet.png`, `edits/local/him-near-ref-crop.png` (crop 560,560 to 1080,1760 of `p2s7-him-hd`: him only, costume, headphones, card at his right hip behind the back all correct; the far position is the frame, outside the crop) | A |
| 2 | mouth0..3 (closed, slightly open, open, wide) + eyes-up caught face + 3 spares on the A face crop, 4x2 | small | 1 | crop of the new A face | B |
`him-near-up` = A base + the eyes-up face pasted (same pixels outside the face: the hard swap keeps the room still).
`himeye` in make_s7v9 is only a zoom centre on `him`, not a separate face: no eye-down face needed.
- Account "qyg7uh8ij / Plus" confirmed. 3 images, no cap.
- A, grid: https://chatgpt.com/c/6ac748c3-5f84-83ec-938d-974ed50a9234 . Try 1 (`edits/p2s7-gridHimMed-try1-toobig.png`) drew him
  head to shins about 85 percent tall: not kept. Try 2 = `p2s7-gridHimMed.png` (TL/BL full body about 58 percent, face no bigger
  than the old `him`: spares `edits/p2s7-him-med-full.png`; TR/BR medium). KEPT TR = `p2s7-him-med` (hd 1440x2574, left 4 gutter
  columns and bottom 4 rows trimmed, rescaled); BR spare `edits/p2s7-him-med-b.png` (head bowed more).
  Named `-med` because `p2s7-him-near(-hd)` already exist (the 2026-10-07 gridNear candidates; `p2s7-him-near-hd.png` was
  overwritten by mistake for a moment and rebuilt with upscale_art.sh from its unchanged `p2s7-him-near.png`).
| Panel | Check (full size) |
|---|---|
| `p2s7-him-med` | PASS. Medium: frame cuts at the upper thighs, head top 44 percent down, figure about 56 percent of the height, about 40 percent of the width; hall ceiling, prints, hanging plant, both chests, his blue room far end visible. Both arms from their own shoulders, both hands behind the back; red card corner past his RIGHT hip (picture left). Navy tee, grey track pants white stripes, headphones round the neck (both cups), clean-shaven, faint blush, no dots, no tears. Eyes down, lips pressed, guilty, no smile. Warm spill on his front and the right floor. No plate (behind the camera), lid below the frame (not visible). Face about 18 percent of the width (old `him` about 12). Row 2093 / col 367 spikes are the rug edge and the far door edge (drawn) |
| `p2s7-him-med-up` | PASS. = `him-med` + eyes up (cell 5 of B): `edits/p2s7-him-med-c5-raw1.png` at 558,1197 size 386 (mad 15.9), ellipse 690,1350 to 940,1475 blur 8; changed box 670,1333 to 941,1495 only. Eyes straight at her, brows up and together, lips pressed (base mouth) |
- B, faces 4x2: https://chatgpt.com/c/6ac74a5d-30f0-83ec-ab2b-f13eb5cb7b7d (upload `mouths/p2s7-him-med/face-1024.png` = crop
  560,1180 size 420 of the new base). `edits/pack2/out24-him-med.png`: cells 1-4 mouths -> `mouths/p2s7-him-med/grid.png` (2x2 assembled);
  cell 5 eyes up (used), cells 6 (eyes up, lips parted), 7 (blink), 8 (eyes down, lips parted) saved as `edits/p2s7-him-med-c{6,7,8}-raw1.png`
  (spares; paste with the same placement 558 1197 386).
- `mouths/p2s7-him-med`: box 560 1180 420, mouth centre 243,334. Cut with a SMALLER mouth ellipse (rx 0.085 W, ry 0.055 W instead of
  0.2/0.135: the default ellipse reached his chin and doubled the jaw line, the chin sits just under the mouth here) and a
  low-frequency skin-tone match (gaussian 8 px, mouth hole excluded) that removed a light oval patch. Both saved as `edits/local/align_mouths_small.py` (a copy of
  `scripts/align_mouths.py` with the rx/ry line changed) and `edits/local/tonefix.py <dir> 243 334`; check.png good (jaw intact, no patch). The set fits `him-med-up` too
  (the up edit ends above the mouth ellipse).
BUILDER: him-med face centre about (800, 1460) hd, eyes (805, 1425) for "himeye"; MOUTH0 "him" = (560, 1180, 420) on `p2s7-him-med`
(1080 frame: left 420, top 885, size 315 at scale 0.75). Assets: `video/assets/img/p2/p2s7-him-med.png`, `p2s7-him-med-up.png`.
