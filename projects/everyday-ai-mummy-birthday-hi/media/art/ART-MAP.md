# Art map (Mummy ka birthday, part 1)

Art chat for this reel (fresh chat, brand/characters/README.md): https://chatgpt.com/c/6abe9f07-c184-83ee-9edd-8ec03d343660
References uploaded first: brand/characters/mummy-beta-sheet.png, home-location-sheet.png. Sheets made here and
copied to brand/characters/ for reuse: 00-sh1-mummy-saree.png (mummy-saree-sheet.png), 00-sh2-night-locations.png
(home-night-sheet.png). Prompts: storyboard.md, section 1 (ART LIST).

`video/assets/img/` and every `*-hd.png` are derived and not in git. Rebuild:

```bash
A=projects/everyday-ai-mummy-birthday-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/00-sh3-props.png $A p09 sh3-ref p14 p22
$py scripts/crop_grid.py $A/00-sh2-night-locations.png $A loc-hall loc-hall-rev loc-bed loc-bed-dark
$py scripts/crop_grid.py $A/grid01.png $A p01 p03 p04 p06
$py scripts/crop_grid.py $A/grid02.png $A p02 p05 p10 p11
$py scripts/crop_grid.py $A/grid03.png $A p07 p08 p28 p29
$py scripts/crop_grid.py $A/grid04.png $A p12 p13 p15 p16
$py scripts/crop_grid.py $A/grid05.png $A p17 p18 p19 p20
$py scripts/crop_grid.py $A/grid06.png $A p21 p23 p24 p25
$py scripts/crop_grid.py $A/grid07.png $A p26 p27 p31 p32
scripts/upscale_art.sh $A/p??.png $A/loc-*.png
```

Notes from the contact sheet: p19 (crooked fold) already shows the pink paper on the front; p25's tiny scribble is
covered by an overlay; p02 and p05 faces are small for lip flap (see mouths/).

## v8 S3 and S4 (2026-10-02, art chat above, sheets re-uploaded with each grid)

Prompts: storyboard.md style wrapper (LATE MORNING; Beta with a white wireless earbud, no cable), panel lines
per the S3/S4 plan. Panels picked across grids; superseded panels deleted.

| Grid | Panels kept | Notes |
|---|---|---|
| `v8-gridH.png` | H3 `s3h-hands` | H1, H2 too big (80 % of frame); H4 had him with the phone at his ear |
| `v8-gridH2.png` | H2-1 `s3h-give` (talking), H2-2 `s3h-wave` (talking) | pulled back to about half the frame |
| `v8-gridI.png` | I1 `s4i-photo` (copied to `brand/characters/beta-class2-photo.png`) | I2 phone at ear, I3 too big, I4 light too flat: redone in grid J. Photo is for S6 and part 2 only (not shown in S4) |
| `v8-gridJ.png` | J1 `s4i-ots`, J2 `s4i-look`, J3 `s4i-pillow`, J4 `s3h-hurt` | fix grid: phone low, earbud visible, her smaller, orange late-afternoon light, wilted gajra |

Mouths (`mouths/<panel>/`, face box x y size on the 1440 hd panel; mouth centre in face.png px):
s3h-give 270 880 330, mouth 260 218 (happy smile); s3h-wave 945 845 290, mouth 182 175 (mouth0 is a CLOSED
smile, while the art has a toothy grin: keep a mouth overlay on at all times in that shot).

```bash
$py scripts/crop_grid.py $A/v8-gridH.png $A s3h-give0 s3h-wave0 s3h-hands s3h-hurt0   # keep s3h-hands only
$py scripts/crop_grid.py $A/v8-gridH2.png $A s3h-give s3h-wave s3h-hands2 s3h-hurt2   # keep give, wave
$py scripts/crop_grid.py $A/v8-gridI.png $A s4i-photo s4i-ots0 s4i-look0 s4i-pillow0  # keep s4i-photo
$py scripts/crop_grid.py $A/v8-gridJ.png $A s4i-ots s4i-look s4i-pillow s3h-hurt
scripts/upscale_art.sh $A/s3h-*.png $A/s4i-*.png
```

## v8 S5 and S6 (2026-10-02)

Chats: grids K and L and the game image in the old art chat above; from grid M on (S5 kitchen, S6, s3h-busy, mouth
grids) a NEW art chat, the chat for S5 onward: https://chatgpt.com/c/6abfa151-7884-83e8-b06c-b8c0af17f39c (old chat
got too long). Its first message uploaded the five sheets (mummy-beta, mummy-saree, home-location, home-night, kitchen)
plus `s5r-door.png` for her S5 look, and restated the style wrapper.

Looks fixed for S5 (copy these words into any later prompt):
- Mummy, evening: pale mint-green cotton saree with a thin maroon border, plain, no buttis, pallu over the left
  shoulder, matching mint blouse, a few thin glass bangles, small gold stud earrings, red bindi, neat low bun, no gajra.
- Beta in his room: navy t-shirt, grey track pants, black over-ear headphones HALF ON (left cup on his left ear, right
  cup pushed back off his right ear, right ear bare), no microphone. S7 should keep this (he slides them off).
- His room: bed with a plain blue sheet on the left under a window (dusk sky), open door to the lit hall in the back
  wall, wooden desk on the right with one PC monitor (blank pale blue screen), desk lamp, pen cup, two posters with
  abstract shapes, patterned rug.
- S6: pale lavender cotton nightie, long soft braid over one shoulder, bangles, studs; her bedroom from home-night-sheet.

| Grid | Panels kept | Notes |
|---|---|---|
| `v8-gridK.png` | none | Mummy stood in his doorway during the scold, he was too big, headphones fully on |
| `v8-gridK2.png` | K1 `s5r-angry` (talking), K2 `s5r-glance` | K3, K4 superseded by grid L |
| `v8-gridL.png` | L1 `s5r-ots` (big monitor), L2 `s5r-hand`, L3 `s5r-plate`, L4 `s5r-door` (talking) | |
| `s5-game.png` (1672x941, single) | `s5-game`, `s5-game-hd` (1920x1080, Real-ESRGAN 2x) | our own battle-royale scene, no HUD; builders composite it on the monitor and draw the HUD |
| `v8-gridM.png` | M1 (replaced by edit), M2 `s5k-spoon`, M3 `s5k-cook` | M1 eyes looked at the window and she was 64 % tall; M4 showed her smiling face big |
| `s5k-call.png` (single, edit of M1 in two passes) | `s5k-call` (talking) | pulled back to about 42 % height, eyes to the doorway on the left |
| `mouths/s5k-call/grid.png` | mouth set for `s5k-call` (her hopeful smile kept) | own new chat 2026-10-02: https://chatgpt.com/c/6abfbfb9-b6d4-83e8-a482-f03934cf40b3 |
| `s5k-cover.png` (single) | `s5k-cover` | hands only, domed steel cover over the thali (kheer, two kaju katli) |
| `v8-gridN.png` | N1 `s6a-switch`, N2 `s6a-bed`, N3 `s6a-thumb`, N4 `s6a-dark` | |
| `s6a-bed-sad-raw.png` (single, edit of s6a-bed-hd) | `s6a-bed-sad`, `s6a-bed-sad-hd` (replaces s6a-bed in S6) | Sourabh 2026-10-02: no tears, very sad face at the photo. Own new chat https://chatgpt.com/c/6abfc872-faf4-83ee-ab01-2851b4ba3f4c (uploaded s6a-bed-hd + mummy-saree-sheet; first try kept). Room drifted slightly, so only her face was pasted onto s6a-bed-hd (raw scaled x1.5287, shifted dx 1 dy -2, ellipse 105,1150 to 395,1410, blur 18) and a small white cheek dot by her outer eye at (318,1263) painted out so nothing reads as a tear |
| `s3h-busy.png` (single, edit of s3h-wave) | `s3h-busy` | S3 fix: hand down, eyes on the phone, closed grin; room regenerated, about 5 % larger than s3h-wave |

Screen masks (white = blank screen, feathered) in `screens/<panel>-screen-mask.png` for the his-room panels and
s6a-thumb: composite the game or the class 2 photo through the mask so heads, the pen cup and her thumb stay in front.

```bash
$py scripts/crop_grid.py $A/v8-gridK2.png $A s5r-angry s5r-glance s5r-plate0 s5r-door0   # keep angry, glance
$py scripts/crop_grid.py $A/v8-gridL.png $A s5r-ots s5r-hand s5r-plate s5r-door
$py scripts/crop_grid.py $A/v8-gridM.png $A s5k-call0 s5k-spoon s5k-cook s5k-cover0      # keep spoon, cook
$py scripts/crop_grid.py $A/v8-gridN.png $A s6a-switch s6a-bed s6a-thumb s6a-dark
scripts/upscale_art.sh $A/s5r-*.png $A/s5k-*.png $A/s6a-*.png $A/s3h-busy.png
~/tools/realesrgan/realesrgan-ncnn-vulkan -i $A/s5-game.png -o /tmp/g.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 2   # then resize to 1920x1080: s5-game-hd.png
```

## v8 S7 and S8 (2026-10-02)

New art chat for S7 onward: https://chatgpt.com/c/6abfc549-1410-83ee-95d9-83a0dfd5ecd6. First message uploaded
mummy-beta-sheet, home-location-sheet, home-night-sheet plus `s5r-ots.png`, `s5r-angry.png` (his room and look) and
`s5k-cover.png` (the domed cover, kheer, two kaju katli), with the style wrapper set to NIGHT (about 11 pm, ceiling
light off, desk lamp and blue monitor glow, dark window, dark hall) and the covered thali left on his desk.
Both grids came out right first time (no redos).

| Grid | Panels | Notes |
|---|---|---|
| `v8-gridO.png` | O1 `s7a-game`, O2 `s7a-phone`, O3 `s7a-freeze`, O4 `s7b-cover` | game: leaning in, scowl, chin on hand, headphones half on, dark phone and covered thali on the desk; phone: insert, lit blank screen, hand reaching; freeze: eyes wide, hands sliding the headphones down to his neck; cover: hands lift the dome, kheer and two kaju katli |
| `v8-gridP.png` | P1 `s7b-guilt`, P2 `s8a-door`, P3 `s8a-clock`, P4 `s7b-guilt2` | guilt: headphones round his neck, both hands in his hair, wet eyes with a tear, thali uncovered; door: from his doorway, dark hall, her shut door far right with a warm line under it; clock: round wall clock, BLANK face, dark hall; guilt2: wider variant from the bed side, head bowed |

Monitors in the his-room panels sit at the right edge, only about 130 to 180 px of screen showing on the hd panel.
Screen masks (as before, white = blank screen, feathered) and corner points (hd px, extreme points of the mask; the
monitor's right side runs off the panel edge):
- `screens/s7a-game-screen-mask.png` TL 1342,926 TR 1436,914 BR 1438,1346 BL 1329,1307
- `screens/s7a-freeze-screen-mask.png` TL 1262,829 TR 1436,803 BR 1438,1267 BL 1254,1211
- `screens/s7a-phone-screen-mask.png` (phone, tilted) top corners 309,1291 and 659,1197, bottom 1013,1694 and 624,1793
- `screens/s7b-guilt-screen-mask.png` TL 1308,846 TR 1436,828 BR 1438,1306 BL 1301,1257
- `screens/s7b-guilt2-screen-mask.png` TL 1308,850 TR 1436,830 BR 1438,1228 BL 1303,1188
Clock face on `s8a-clock-hd` (1440x2592): centre 806,843, radius about 300 (bbox 505,535 to 1107,1153).
Thin white gutter slivers (3 to 4 px) on: s7b-guilt right, s7b-guilt2 left, s8a-door left, s8a-clock right: start pushes at 1.03.

```bash
$py scripts/crop_grid.py $A/v8-gridO.png $A s7a-game s7a-phone s7a-freeze s7b-cover
$py scripts/crop_grid.py $A/v8-gridP.png $A s7b-guilt s8a-door s8a-clock s7b-guilt2
scripts/upscale_art.sh $A/s7a-{game,phone,freeze}.png $A/s7b-{cover,guilt,guilt2}.png $A/s8a-{door,clock}.png
```

S7 cover lift (2026-10-02, reviewer note: show the lift, real kaju katli). Fresh chat
https://chatgpt.com/c/6abfcda3-f528-83e8-b79b-72c1f38c378d, uploaded `s7b-cover-hd.png`, two single-image edits (one
attempt each, no redos): (a) `s7b-cover-closed` the same shot with the dome still closed on the thali, his hand on the
knob; (b) `s7b-cover-lifted` the original lifted pose with the sweets redrawn as two thin diamond kaju katli with silver
varq. Both are 934x1685 full frames from the same chat and match each other closely (thali, desk, lamp, keyboard), so no
paste-back was needed. Upscaled with `scripts/upscale_art.sh` to 1440x2598. `s7b-cover` (O4, thick white blocks) is no
longer used.

## Cover poster (2026-10-02)

Fresh chat https://chatgpt.com/c/6abfd8c2-34d8-83ee-8b3a-3f1ef005dfb5, uploaded `brand/characters/mummy-beta-sheet.png`,
`s6a-bed-sad.png`, `s7a-game.png`. One attempt (of 3 allowed), kept: `cover-poster.png` (941x1672, single image, no
text): same night, two rooms split by one centre wall; Mummy in bed lit amber by her phone (left), Sourabh at his
desk lit blue by the monitor (right); dark top third for the title. Used by `cover/cover.html` (Cinzel and Great
Vibes, OFL, in `video/assets/fonts/`).

```bash
scripts/upscale_art.sh $A/cover-poster.png
```

## Cover poster 2 (2026-10-02, replaces cover-poster in cover/cover.html)

Sourabh's top/bottom idea. Fresh chat https://chatgpt.com/c/6abfdc9e-8e3c-83ee-bbc9-667097b6a19d, uploaded
`brand/characters/mummy-beta-sheet.png`, `home-location-sheet.png`, `home-night-sheet.png`, `s1a-wide.png`,
`s6a-bed-sad.png`. One attempt (of 3 allowed), kept: `cover-poster2.png` (941x1672, single image, no text): TOP the
hall in the evening, Sourabh sprawled on the olive sofa, black over-ear headphones, phone up, blue glow, happy;
a dark seam at about 45 to 55 % height (title band); BOTTOM her dark room, light off, Mummy in bed in the lavender
nightie and braid, amber phone glow, very sad, no tears. Used by `cover/cover.html` (Cinzel, Great Vibes, Playfair
800 italic for the hook "Sabko yaad tha... bete ko nahi.").

```bash
scripts/upscale_art.sh $A/cover-poster2.png
```

## Version B (2026-10-03)

Art chat (fresh): https://chatgpt.com/c/6ac01028-4b3c-83ee-8c24-fadf7a8f4f7b. Method for every fix: upload a square
crop of the hd panel (resized to 1024), ask for an edit that changes only the fault, align the edit back onto the
panel (best fit by mean abs diff), and paste only a feathered ellipse, so everything outside it is pixel-identical to
the original. Raw edits kept as `*-raw1.png` (`s7a-game-b-raw2.png` for s7a).

| File | From | Notes |
|---|---|---|
| `s5r-angry-b.png` (1440x2552) | `s5r-angry` hd | Sourabh: "two ears". Near cup now sits ON his near ear (no skin ear on that side), headband over the head, far cup still pushed back. Upload crop 700,750 size 700; edit (1254 px) fits at scale 1.0, offset 0. Pasted ellipse 812,885 to 1014,1178, blur 10. Mouth area (overlays `mouths/s5r-angry/`, alpha box 1005,1127 to 1139,1217) unchanged (max diff 1), so the lip-flap set still fits. |
| `s5k-hurt.png` (1440x2557) | `s5k-call` hd | Her face only: smile gone, brows up and drawn together, eyes wide, lips parted, eyes still to the doorway. Upload crop 500,640 size 560; edit fits at 561 px placed 499,643. Pasted face ellipse 712,838 to 874,1004, blur 9. Small white cheek dot at about 822,948 painted out (blurred cheek patch) so nothing reads as a tear. Mouth changed, so the s5k-call mouth set does NOT fit: use it as a still (no lip flap). |
| `s7a-game-b.png` (1440x2554) | `s7a-game` hd | Same two-ear fault, fixed the same way. Upload crop 650,700 size 700; first edit left the old cup behind the new one (two cups), so a second edit removed it (`s7a-game-b-raw2.png`, kept). Fits at 738 px placed 651,703. Pasted ellipse 745,862 to 968,1165, blur 10. Face outside the ellipse untouched; screen mask still fits (screen area unchanged). |
| `s5r-ots-b.png` (1440x2552) | `s5r-ots` hd | Back view: skin ear showed beside the cup; now the cup sits on the ear and hides it, right edge of the cup unchanged. Upload crop 250,1000 size 700; edit fits at 704 px placed 249,1001 (lower desk area drifted, so not pasted). Pasted ellipse 515,1270 to 700,1535, blur 10, multiplied by the inverse of the screen mask (dilated 9 px), so the screen area is pixel-identical (max diff 0) and `screens/s5r-ots-screen-mask.png` still fits. |

Zoom check of the other his-room headphone panels (2026-10-03): `s5r-glance` has the same fault (bare near ear with the
cup behind it) (not used now, left as is); `s5r-ots` (back view, ear beside the cup) is fixed as `s5r-ots-b` above.
`s7a-freeze`, `s7b-guilt2`: headphones round the neck, fine. `s7b-guilt`: headphones fine, but it has a tear drop and streak
under his near eye (no-tears rule); it is not used in the current compositions (only s7b-guilt2 is).

### Hook v3 set: s5k-mid-phone, s5k-mid-look, s5k-mid-hurt (2026-10-03)

The panel came from the version B chat above (uploads: `s5k-call.png` + `mummy-saree-sheet.png`). Sourabh then asked for a
new session, so the look and hurt edits came from a FRESH chat: https://chatgpt.com/c/6ac0214b-9658-83ee-bd4e-4044a87e3516.
All three are 1440x2556 and pixel-identical outside the face oval (changed box 583,887 to 881,1193).

| File | Notes |
|---|---|
| `s5k-mid-phone.png` | Try 1 was full body again, try 2 too close; try 3 (`s5k-mid-phone-raw3.png`) framing kept: head top at about 32 %, frame cut at mid-shins, face about 1.5x s5k-call (hairline to chin 270 px vs 180), doorway frame on the left edge, stove and pot on the right. Sourabh: no one holds a phone screen-out, so an edit of raw3 (`-raw4.png`) turned the phone round: she holds it at chest height, screen toward HER, we see the plain dark back (camera lens, no logo), four fingers wrapped round it, thumb hidden behind. Upscaled with `scripts/upscale_art.sh`. Her eyes then looked past the phone, so a face edit (`s5k-mid-phone-gaze-raw.png`, of hd crop 420,820 size 640) put her eyes down on the phone; pasted at 641 px placed 420,820, ellipse 615,945 to 860,1175, blur 9. No screen mask (dropped: wish cards are an overlay beside her). |
| `s5k-mid-look.png` | Face only, on s5k-mid-phone: looked up toward the doorway on the left, brows lifted, hopeful closed smile. ChatGPT kept turning the face, so the crop was uploaded MIRRORED with "look right" and the result mirrored back (`s5k-mid-look-raw3.png`). Pasted at 641 px placed 420,820, ellipse 598,900 to 866,1182, blur 8 (a smaller oval left a ghost of the old brow). |
| `s5k-mid-hurt.png` | Face only, same mirror trick (`s5k-mid-hurt-raw1.png`): brows up and together, eyes wide toward the doorway, lips parted. No tears, no cheek dots. Fit 641 px placed 420,821, same ellipse. No mouth sets made for this set (stills). |

Hook v3 dropped (Sourabh, 2026-10-03): the s5k-mid set above is not used in any cut, and `s5k-mid-hurt2` and
`s5r-angry-tight` (with its mouth set) were cancelled before any art was saved.

## Hook C (2026-10-03)

Art chat (fresh): https://chatgpt.com/c/6ac0e1ca-3634-83ee-acac-57b391d8d530. First message uploaded
`brand/characters/mummy-beta-sheet.png` (the saree sheet is the pink silk look, so not used), `s5k-call.png`,
`s5k-spoon.png`, and the style wrapper rewritten for EVENING in that kitchen, her everyday sage-green saree with the thin
red-maroon border and the bangles as in the kitchen panels (thin gold and green glass, not plain gold). The half-frame line
was kept for the medium-wide panel only. Edits use the Version B method (square crop, edit, fit back, feathered paste).

| File | Notes |
|---|---|
| `hk-grid1.png` | One try. TL `hk-grip`, TR (release, not used: pot and camera shifted), BL `hk-floor`, BR `hk-still`. |
| `hk-grip-hd.png` (1440x2568) | Right hand (four fingers wrapped, thumb behind) on a steel ladle with a loop handle, in a steel pot of kheer with nuts, steam, blue flame. |
| `hk-open-hd.png` | Edit of hk-grip: hand open, palm down, no spoon anywhere. Four fingertips, the thumb only peeks behind the index (back of the right hand toward camera). Tiny feather smudge on the top edge of the bangles at about 320,730. Upload crop 100,420 size 1340; edit (`hk-open-raw1.png`) fits at 1334 px placed 102,424. Pasted hand ellipse 300,540 to 990,1170, spoon band polygon 560,900 / 800,880 / 1000,1440 / 840,1480 and pot ellipse 760,1360 to 1280,1700, blur 14. Outside those, pixel-identical to hk-grip. |
| `hk-release-hd.png` | hk-open plus `hk-spoon-cut-alpha` composited (scale 0.72, rotated 30 deg, loop just under her fingertips at about 790,1080, bowl in front of the pot). Built here because ChatGPT's release edit re-framed the pot. Layout reference only: the bowl overlaps the pot front and reads as leaning, so the slow-motion fall should be hk-spoon-cut-alpha animated over hk-open, not a cut to this still. |
| `hk-spoon-cut.png` (1254 sq) | The ladle alone on flat #00FF00 (corners 3,250,4), no shadow. `hk-spoon-cut-alpha.png` (1157x1124) is it keyed and despilled (loop hole transparent). |
| `hk-floor-hd.png` (1440x2571) | Low floor shot: ladle and kheer splash on cream tiles, her bare feet (left foot five toes, right foot cut by the frame) and the red-bordered hem, jute mat behind. |
| `hk-floor-empty-hd.png` | Edit of hk-floor without spoon and kheer. First edit zoomed out (deleted); second (`hk-floor-empty-raw2.png`, crop 80,1120 size 980, told not to re-frame) fits by edge match at 974 px placed 78,1120. Pasted polygon round the spoon and splash (x 100 to 1030, y 1190 to 2030), blur 14. Drops right of the crop filled by blurred-surround fill, and one tile line the edit drew was continued to the tile junction by copying its own band. Feet, hem, mat and everything above y 1168 pixel-identical. |
| `hk-still-hd.png` (1440x2571) | Medium-wide, three-quarter back view, head lowered, arms down, on the jute mat; she is about half the frame height. |
| `s5k-hurt-hd.png` (= `s5k-hurt.png`, 1440x2557) | Face edit of s5k-call-hd (upload crop 500,640 size 560, `s5k-hurt-raw1.png`): smile gone, brows up and together, eyes wide, lips parted, same gaze as s5k-call. Fits at 560 px placed 500,644; pasted ellipse 705,830 to 880,1010, blur 10; changed box 683,807 to 894,1033. No tears, no cheek dots. Mouth changed, so the s5k-call mouth set does not fit (still only). |

```bash
$py scripts/crop_grid.py $A/hk-grid1.png $A hk-grip hk-release hk-floor hk-still   # hk-release crop not used
scripts/upscale_art.sh $A/hk-{grip,floor,still}.png
```
