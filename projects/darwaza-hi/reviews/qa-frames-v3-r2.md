# QA round 2: the 15 frames re-drawn in round 7 (Darwaza v3), 2026-11-22

Re-check of the frames waiting in Studio, against my FIX instructions in `qa-frames-v3.md` and the same rules. Every
frame was opened at full size with crops. Edits were pixel-diffed against their base. The E3-03 layers were tested for
exact nesting (each inner layer scaled into the stated box, compared pixel by pixel outside the 40 px feather band).

**Verdict: 11 PASS, 4 FIX.** The four FIXes are the E3-03 zoom chain. Nesting is now pixel-exact, but the inner
layer's near-foreground sweater and shawl come along into the middle layer as a stray strip, with a hard seam beside
it. The outer layer also no longer matches the approved hall (S0-hall-gone-master).

| Frame | Verdict | Reason | Exact fix for the drawer |
|---|---|---|---|
| S3-A2a | PASS | Restaged on the H-01 camera at the S3-A1 dusk: lamp off, cool blue, she faces us with her head bowed (no face reading), the door far upper right with its pale strip, the same plate (half roti, dal) as S3-A1. Hands flat on the table edge, five fingers, bangles on her right wrist. Geography now matches S3-A1 and the fixed set. | - |
| S3-A2b | PASS | Key 2 on the locked plate (diff 2.1%, her body only): shoulders up and wide, elbows out, head lifted a little and not turned. | - |
| S3-A2c | PASS | Key 3 on the locked plate (diff 2.2%): shoulders sunk below key 1, hands gone from the table into her lap, the chair back now shows behind her. | - |
| S3-A3a | PASS | The lane is now dry: matte asphalt, no puddles or glints, the lamp pool soft. Her foot, the box, the leaf, the hinge side and the wall are unchanged. | - |
| S3-07j | PASS | The crack now covers most of the left lens: radiating bright hairlines from a lit impact point at the lower outer corner. It reads at full size and as a bright broken spot on a phone. Only the glasses changed. | - |
| E1-01a | PASS | Same plate as S3-07j. The only change is the eyes (x 346 to 467, y 1102 to 1186). The new cracked glasses are carried over identically. | - |
| E1-02a | PASS | Her chair is now shoved back from the table and turned, standing on the floor with its shadow. The hall beyond is night blue with only the lamp's spill. Table, plates, pots, phone and sweater are unchanged. | - |
| E1-02b | PASS | Fixed E1-02a plus the moved, turned phone and its glow (diff 0.4%, phone only). | - |
| E3-02a | PASS | Outpainted 12% at the bottom with no seam at row 1611. In the 9:16 window 200 px lower, the hands sit at about y 65 to 75 and the face at about y 20, clear of the bottom band. Cracked left lens, crooked frame, laugh with eyes open. | Build note: the last 10 rows (y 1862 to 1871) are a flat grey band (an outpaint border). Frame the window at y 188 to 1860, not 200 to 1872, or clone the last good knit rows over it. |
| E3-02b | PASS | Glasses (cracked left lens, crooked frame), eyes, wound and bruise now identical to a. Palms lifted about 10 cm, mouth closed in the smile. | Same build note. |
| E3-02c | PASS | a's glasses and eyes kept, the closed full smile with eyes open, palms pressed flat with the wool giving. | Same build note. |
| E3-03b | FIX | Nesting is exact (a2 in the box: 0.00 mean difference inside the band), but the true outpaint exposed two faults. (1) The near-foreground sweater and shawl from a2's left edge now sit in the box at about x 240 to 320, y 640 to 1102. They read as a second draped chair standing beside her above the table, while b has its own sweater and shawl at the bottom left: two shawls on screen. (2) A hard vertical SEAM at the box's left edge (x 240, y about 600 to 1102): the sofa, its cushion, the floor and the wall stop in a straight line. Also, the door end (upper right, large in this layer) has none of the "gone off" signs from S0-hall-gone-master: no slips under the door, no tipped parcel. | (1) Paint the a2 sweater-and-shawl strip OUT of b, x 240 to 330, y 620 to 1102, with what is behind it: the far end of the cane sofa with its throw, the floor, the edge of her chair back, the dim wall. The build already treats that sliver as a parallax foreground layer that slides out with a2, so b must not carry it. (2) Repaint a band about 60 px wide across x 210 to 280, y 580 to 1102 so the sofa, the floor and the wall run continuously across the box edge (this touches only the feather band and the removed strip; everything else in the box stays pixel-exact). (3) At the door: four small white paper slips under the door, and his parcel tipped at the foot of the wall left of the door, as in S0-hall-gone-master. Keep her, the table, the plates, the phone, the lamp and the bottom-left sweater and shawl unchanged. |
| E3-03b2 | FIX | Built on the faulty b (same strip, seam and bare door end). Her arm out to his plate and the pushed plate with its drag line pass. | Rebuild on the fixed E3-03b: paste only b2's arm, hand, plate and drag line region (the current diff area, about x 0 to 560, y 830 to 1400) onto it. |
| E3-03c | FIX | Nesting is exact (b2 in the box: 0.00), but (1) the box now carries b2's faults: the stray shawl strip beside her (about x 220 to 240) and no slips or parcel at the door. (2) The outer room does not match the approved S0-hall-gone-master, and this is the reel's last picture, held alone through the bell. The walls are warm patterned wallpaper (the master's are plain grey-blue paint, and the box inside c is plain blue, so the colour changes at the box edges). There is a second window on the right wall (the master has one). The hall reads as a long narrow corridor. The plant stalk, the stack and the parcel are gone. The cobweb in the top-left corner is drawn as a hairy rope. (3) It reads warm and cosy, not gone off. | Remake as a true outpaint of the FIXED E3-03b2 (scaled 0.4995, pixel-exact in x 240 to 710, y 267 to 1102 outside the feather band). Draw the outside to S0-hall-gone-master: plain grey-blue painted walls with damp stains and a peeled patch or two (no wallpaper pattern, the same colour as inside the box), ONE window on the right wall, with its curtain hanging off one hook and the low gold sun coming through it onto the floor and the table, the cane sofa with its throw and towel at the left, the picture frames, a thick grey dust film on the tiles and the table (fewer glossy reflections), cobwebs in the ceiling corners drawn as thin sheets of web, not rope. Keep the near chair with the sweater and the shawl round its shoulders at the bottom left as now. |
| E3-03c2 | FIX | Built on the faulty c. The pose passes: right arm out across the table, palm down toward the sweater, head not turning, smiling mid-word. | Rebuild on the new E3-03c: paste only c2's arm, hand and face region (the current diff area, about x 180 to 520, y 500 to 1000) onto it. |

## Notes

- The E3-03 timing change from round 1 still applies: b to b2 (the arm crossing a's box) must play after layer a has
  blended out (about 4.6 to 5.4 s).
- Canvas sizes in these chains are unchanged from round 1 (1670 vs 1671 in the S3-07 and E1 chain; S3-A3b and S3-B1 at
  941 vs 942 wide). Normalise before the build.
- Good, keep it: the restaged S3-A2 (it matches S3-A1 and keeps the door shut behind her), the dry lane, the S3-07j
  crack, E1-02's shoved chair, the E3-02 glasses fix, and the exact nesting method in E3-03 (only the content needs the
  fixes above).
