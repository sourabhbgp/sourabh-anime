# QA round 3: E3-03b, b2, c, c2 (Darwaza v3), 2026-11-22

Re-check of the four zoom layers redrawn for my r2 FIXes, the same way: full size, crops at 2x, contrast-lifted crops
for seams, the nesting test (inner layer scaled into x 240 to 710, y 267 to 1102 and compared pixel by pixel outside
the 40 px feather band) and diffs against each base.

**Verdict: 1 PASS, 3 FIX.** The r2 faults are gone: no stray shawl strip, no seam at the box's left edge in b, slips
under the door, plain grey-blue walls and one window in c. Nesting still holds; the only differences are in the
painted-out strip and corner (inner mean difference 1.4 and 2.0). New problems: matte smears on b2's pushing arm, and
in c a visible rectangle on the ceiling plus a see-through ghost armrest at the box edge. c2 inherits c.

| Frame | Verdict | Reason | Exact fix for the drawer |
|---|---|---|---|
| E3-03b | PASS | The a2 sweater and shawl strip is painted out cleanly (sofa end, floor, her chair back, wall), with no seam at the box edge. Three white slips under the door. Everything else in the box is a2's pixels. Nit: a small mustard fleck is left on the table's back edge beside her chair (about x 240 to 300, y 1088 to 1100), the last of the removed strip. It reads as a crumb at most. | Optional, when b2 is rebuilt: paint the fleck out as table wood. |
| E3-03b2 | FIX | The pushing arm is the focus action of this layer, and b2 fills most of the frame while it plays. The arm paste left matte artifacts. (1) The forearm's outline is soft and haloed from the elbow to the wrist, unlike every other ink line in the picture. (2) A mustard-yellow smear sits just under the elbow (about x 240 to 290, y 1000 to 1060). (3) A patchy, blurred red area runs between the elbow and her body where her old lap arm was removed (about x 300 to 360, y 900 to 1000). (4) A hard diagonal cut shows at the top of the sleeve (about x 220 to 240, y 860 to 920). The push itself (hand on the rim, plate moved, drag line) is right. | Clean the arm region only (about x 150 to 380, y 850 to 1120). Give the forearm and sleeve a crisp ink outline matching her other arm, no halo. Paint the mustard smear out as her chair leg and floor. Repaint the area between the elbow and her body as her saree and the chair back, matching b. Join the sleeve top to the shoulder with no cut. Keep the hand, the bangles, the plate, the roti, the katori and the drag line exactly as now. Everything else stays b's pixels. |
| E3-03c | FIX | Nesting is exact and the outer room now follows S0-hall-gone-master (plain grey-blue walls with damp and peel, one window, sheet cobwebs, dust, dead plant at the far end). Two seams remain, and this is the reel's last picture, held alone through the bell. (1) A RECTANGLE on the ceiling: the box interior (b2's ceiling, slightly lighter and flatter) meets c's ceiling in a hard edge at the inner edge of the feather band, along x 280 to 670 at y 307 and down both sides. It is visible at normal contrast and plain once lifted. (2) A GHOST ARMREST at the box's left edge (about x 200 to 240, y 730 to 870): a half-transparent cane armrest and seat cushion with the floor stripes showing through it, cut off vertically. Nit: an orphan ceiling rose at about x 495 to 505, y 245 to 265 (the master's fan without its blades). | Rebuild on the FIXED E3-03b2 (box pixel-exact as now). Outside the box only: (1) regrade the outer ceiling and the feather band to the box ceiling's exact tone and texture, so the ceiling reads as one plane with no edge (widen the blend to about 120 px outside the box if needed; do not touch inside the box). (2) Make the ghost a solid object: the cane sofa's left armrest and cushion continuing from b2's sofa, fully opaque, standing on the floor, or else paint it out as floor and wall. No transparency. (3) Optional: give the ceiling rose a dusty fan with three blades and a web from the dead lamp to it (as in the master), or remove the rose. Keep the near chair with the sweater and the shawl, the table, her, the door end, the window and the sun bars as now. |
| E3-03c2 | FIX | Built on the current c, so it carries the ceiling rectangle and the ghost armrest. The pose passes: right arm out past the table edge, palm down toward his chair, head not turning, smiling mid-word. | Rebuild on the fixed E3-03c: paste only c2's arm and face region (the current diff area) onto it. |

## Notes

- The order of work is b2, then c (an outpaint of the fixed b2), then c2. b stays as approved, unless the optional
  fleck fix is taken; that changes only table wood outside a2's area, so b2 then repastes onto it.
- The E3-03 timing note still applies (b to b2 after layer a has blended out, about 4.6 to 5.4 s).
- Good, keep it: exact nesting, the clean strip removal in b, the slips under the door, c's room now matching the
  approved master.
