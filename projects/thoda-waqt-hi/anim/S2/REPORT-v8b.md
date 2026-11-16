# Scene 2 slideshow v8b: one outside view (2026-11-17)

v8 with one outside view through every window. Builder `build_slideshow_v8b.py`; the window layer is
`work/window/build_window.py`, which writes `plates/win/`. The board frames are not edited (other agents patch from
them). Same audio as v8.

- **Which windows.** The outside shows in S2-11a/b/c (side window), S2-12b and its crop S2-12a (behind him), S2-14a/b/c
  and S2-16a/b/c (front window). S2-10 and S2-13 show none.
- **The reference is S2-14a's view** (muted morning green, pale blue sky).
  - Measured: S2-14b/c already match it (mean difference 1). S2-11 and S2-12b were drawn close to it. S2-16 was the
    saturated outlier: leaf blue channel 45 against about 70.
- **S2-16a/b/c.** Everything seen through the window is replaced by S2-14a's view.
  - It is mapped through the grille, which was measured from bar positions: x14 = 41.4 + 0.945·x16,
    y14 = -15.0 + 0.940·y16. So 14a's bars fall under 16's own bars, which stay.
  - Where 14a has no view at the mapped point (behind its heads, above its top edge), the frame's own pixel is
    colour-graded to the reference instead: 8 to 12% of the window.
- **S2-11a/b/c, S2-12b and S2-12a.** Their own view is colour-graded to the reference: per channel mean and spread,
  leaves and sky separately. Only the angle differs by camera, and the content reads the same (the big tree left, sky
  and far trees right).
- **What stays the frame's own.** The bars and window frame (dark brown), the curtains (traced outlines), the people
  (anime-seg person matte, soft at the hair) and everything outside the window area. Edges are softened by 0.7 px.
- **Checks.**
  - Full-size edge crops: `work/window/edges16.png`. Bars stay crisp; only her finest hair strands carry a slightly
    greener edge from the old leaves.
  - Before and after: `front-check.jpg`, `side-check.jpg`. Every window shot: `work/check8b/windows.jpg`. The 14c to
    16a join: `work/check8b/j2292.jpg`, where the view no longer changes.
  - Against v8, only S2-16 changes visibly (mean 2.2); S2-11 is 0.06, S2-12 and every other shot 0.
  - No frozen stretch over 1 s and no black.
- **Note.** If the S2-16c patch (or any window frame) changes on the board, re-run `build_window.py`, then the
  builder.
