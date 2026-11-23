# QA round 4: E3-03b2, c, c2 (Darwaza v3), 2026-11-22

Re-check of the three layers redrawn for my r3 FIXes. Same method: full size, crops at 2 to 3x, contrast-lifted views
for seams, the nesting test and diffs. Strict only on what the eye goes to.

**Verdict: 2 PASS, 1 FIX.** Nesting holds (b2 in c: inner mean difference 2.6, only the painted-out corner and the
narrower 16 px band differ).

| Frame | Verdict | Reason | Exact fix for the drawer |
|---|---|---|---|
| E3-03b2 | PASS | The pushing arm is clean: crisp outline, no halo, no mustard smear, the chair back drawn between arm and body, the sleeve joined to the shoulder, the fleck gone. Hand on the rim, plate pushed, drag line. No paste edge is visible, even in the contrast-lifted view. | - |
| E3-03c | PASS | The ceiling now reads as one plane: no rectangle, even when contrast is lifted (only a soft curved shade in the top-left corner, which reads as ceiling light). The sofa is solid to its left armrest, with no ghost. Room matches S0-hall-gone-master; the near chair with the sweater and shawl is as before. Nits, background only: the ceiling rose with no fan blades (x about 495 to 505, y 245 to 265); a small dark block under the table apron. | - |
| E3-03c2 | FIX | Her reach is the last action of the reel (under "Bajne do, beta. Tum khao.", held into the black), and the eye goes to it. The HAND is broken: only one finger (thumb or index) is solid, pointing down. The other fingers fade into the floor, half transparent with a pale smear round them (about x 100 to 230, y 840 to 980). At full size it reads as a pointing finger plus a ghost, not the planned palm-down hand toward him. The arm, the bangles and the smiling face mid-word pass. | In-place edit of the hand only (about x 90 to 240, y 830 to 990): a complete, fully opaque old right hand, palm DOWN, five fingers together and gently extended toward his chair at the lower left (as if he had started to get up), thumb on the near side, the same size and skin as her forearm, joined at the wrist below the bangles. No transparency, no smear: the floor behind it stays clean. Keep the arm, the bangles, her face and everything else pixel-identical. |

## Notes

- After the c2 hand fix the E3-03 chain is complete: a, a2, b (approved), b2, c, c2.
- Build notes from earlier rounds still stand: b to b2 plays after layer a has blended out (about 4.6 to 5.4 s); E3-02
  window at y 188 to 1860; normalise the 1670/1671 canvases.
