# Scene 4 frames: report (2026-12-02)

Page: `scene4.html` (reference left, ours right, approved lines; the sheets section is gone because the sheets are approved).
Pair sheets: `art/s4/pairs/S4-0x.jpg`, contact sheet `art/s4/contact.jpg`.
Jobs: `art/s4/build_jobs.py` writes `jobs-copy-s4.json` (base frames 01a, 02a, 04a), `-b` (01b, 02b first try, 03a, 04b),
`-c` (01c, 03b, 02b redo). Raw edits are in `art/s4/edits/*-raw.png`. Codex: 10 calls, weekly limit 2.0% before, 5.0% after.

## Frames drawn (all 9)
S4-01a, 01b, 01c, 02a, 02b, 03a, 03b, 04a, 04b in `board/frames/`.
- Base frames copy the reference with our approved set-ups as framing refs: 01a = S1-02a set-up (wide two-shot at the
  desks, both boys head to toe, as Scenes 1 and 2), 02a = S2-01a framing (top view on the gamchha, the third lid lift),
  04a = S1-03a framing (over the bully's blurred shoulder). Light from S0-class-sun / S0-class-top: gold sun, bar stripes, dry,
  green trees, no rain.
- Every other frame is an in-place edit of its shot's base, registered with `art/s4/register.py` (finds the best shift on
  the area around the box, then takes only the feathered box from the edit). Checked: 0 pixel difference outside each box
  (+50 px): 01b and 03a on 01a, 01c on 01b, 03b on 03a, 02b on 02a, 04b on 04a (eyes, brows, mouth only).
  So the room, desks and sun stripes stay identical across 01a to 03b.

## Redraws and why
- S4-02b: the first edit attached S1-01b as a lid-position ref and Codex redrew the whole frame (box moved, different food,
  different light), the same thing Scene 3 hit. Redone as a pure edit of S4-02a with the lid position in words; box and
  gamchha now hold their place.

## Food continuity fix (Sourabh, 2026-12-02)
03a/b showed cut paratha triangles; the perfect tiffin must be the same food in every frame. S4-03a food edited in place
(`jobs-copy-s4-food.json`, then `-food2.json`: the first try gave three rounded pieces), now two stacked folded golden half-moons
+ aloo as in 02b and 04. Only the dabba box changed (0 difference elsewhere); 03b rebuilt as the new 03a + its own bully box.
Pre-fix frames in `edits/S4-03a-pre-food.png`, `edits/S4-03b-pre-food.png`. Codex: 2 calls, limit 5.0%.

## Checked frame by frame (full size)
Who is in frame (the boy left at the window desk, the bully right with his red/yellow/blue box; 02 hands only; 04 the boy and
the blurred shoulder). Gold eye picture-left in every face frame. Eye-lines: boy down at the tiffin in 01a to 01c and 03,
on the food in 04; bully on the boy's tiffin in 01 and 03a, down at his own desk in 03b (sulking, not angry). Hands: both his
hands on the lid in 01a to 01c (near edge tilting up in 01c), right hand picks a piece in 03a/b, right hand holds a torn
piece with aloo in 04a/b. Food: golden with light-brown spots, no butter, no black. Lid flat LEFT of the tiffin when open
(03, 04). No boy smile except the very small one in 04b; eyes dry everywhere; no rain; no text or watermark.

## Still weak (your call)
- S4-02b shows only one hand (on the lifted lid at the top); 02a has two. The reference also loses the second hand.
- S4-01c: the lid tilt is small (a dark gap at the near edge); reads as "starting to lift" at full size, faint at phone size.
- S4-04a: his hand is a bit big for an 11-year-old (same as S1-03a).
- 01 and 03 keep the Scenes 1 and 2 wide two-shot rather than the reference's tighter chest-up two-shot (continuity with
  the approved scenes; the room stays visible).
