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
