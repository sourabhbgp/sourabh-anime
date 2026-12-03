# Scene 5 frames: report (2026-12-02)

Page: `scene5.html` (reference left, ours right, no words). Pair sheets: `art/s5/pairs/S5-0x.jpg`, contact `art/s5/contact.jpg`.
Jobs: `art/s5/build_jobs.py` writes `jobs-copy-s5.json` (01a, 02a, 03a) and `jobs-copy-s5-b.json` (in-place edits into
`art/s5/edits/`). Registration: `art/s5/register.py`. Drift check: `art/s5/drift.py`. Codex: 7 calls, weekly limit 4.0%.
New reference frames extracted: c117.6, c119.0, c119.5, c121.5, c122.2, c123.8, c125.4, c125.6, c125.8, c126.4.

## Frames drawn (all 6)
- S5-01a (ref 1:58.3): low side close at counter height, near dark. Her LEFT hand holds the twin-bell clock on the counter,
  her RIGHT forearm (wrist mark plus burn marks up the forearm, as S0-maa-dawn v4) crosses the foreground and turns the
  red-banded knob; small blue flame at the top right. Left arm clean. Thumb sides checked (back of right hand, thumb on top).
- S5-01b: in-place edit of 01a, both arms gone, clock alone. Registered with an arm matte plus the whole knob (she turned
  it, so the knob's band angle changes); every other pixel is 01a's (diff 0 above y 690 and below y 1330).
- S5-02a (ref 2:00.3): her face low left, bent to the tawa, eyes closed (soft lids), calm, loose strands with grey, sindoor,
  bindi; blue flame under the tawa rim at the lower right lights her chin and nose. Dry.
- S5-03a (ref 2:02.8): tawa on the blue flame, handle to the back right, one pale aloo paratha with flour specks, wisp of
  steam, the twin-bell clock in the lower left foreground. No people.
- S5-03b (ref 2:05.6): in-place edit of 03a: her right hand (bangles, burn marks) from the left with the chimta, the
  paratha lifted upright mid-flip showing its golden spotted underside; tawa empty. Clock and stove are 03a's pixels.
- S5-03c (ref 2:06.1): in-place edit of 03a: golden with brown spots, crisp edges, faint ghee sheen, no butter, no hand.

## Redraws and why
- S5-02a: the first draw put a second alarm clock on the shelf (the clock is on the counter in 01 and 03). Removed by an
  in-place edit, pasted back only in the shelf box (original kept as `edits/S5-02a-withclock.png`).
- S5-01b registration: a skin matte missed the shadowed arms (ghost arms); replaced by a difference matte plus two small
  boxes over the last skin remnants. Checked at full size: no arm, bangle or skin trace left.

## Still weak (your call)
- Light: ours is darker and bluer than Scene 3 but more readable than the reference's near black; the hands in 01a and 03b
  are lit warmer than a blue-flame-only kitchen would give. A darker grade can go on in the animation step.
- S5-02a is a little wider than the reference (face about half the frame width, kitchen visible), like 05a/06a in Scene 3.
- The paratha's spots in 03b (underside, mid-air) and 03c (now on top) are not the same pattern; it passes in a 0.5 s blur.
- Flip tool is the chimta (plan's assumption); the reference slides a spatula under. A flat palta needs a new prop sheet.
