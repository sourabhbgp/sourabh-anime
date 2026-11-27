# GIF test: bed pat, ours vs ChatGPT Images 2.6 GIF (2026-11-08)
Files: A-ours.mp4, B-raw.gif, B1-gif-whole.mp4, B2-hand-composite.mp4, compare.mp4, compare-hand.png.
- GIF works on the agents ChatGPT account, about 30 to 40 s per GIF, inside the plan.
- It ignored 9:16: try 1 267x358 (3:4, table cut), 16 frames at 120 ms, about 250 colours; try 2 439x439, 8 frames; try 3 hand-only crop 309x309, 16 frames.
- Whole GIF (B1): the room is redrawn every frame and jumps up to about 40 px; the hand hovers and slides 30 to 40 px instead of patting; fingers stay well formed. Not usable.
- Hand-only composite (B2: our plate + the GIF hand, upscaled 2x, retimed): room stays still, hand softer than the plate, mask edge near the cord needs tuning. Usable as a trick, but our two-drawing pat (A) is the better shot.
- Verdict: no pipeline change; revisit when the GIF output is larger and keeps the frame.

## Test C: GIF as motion reference, hand redrawn at our quality (2026-11-09)
Files: C-gifmotion.mp4, compare2.mp4 (A | B1 | C), compare2-hand.png (3 moments), C-frames/ (raw redraws, comp/, jobs.json), C-refs/ (GIF frames registered on the plate), C-mask.png, src/c_refs.py, c_comp.py, render_c.py, compare2.py.
- Motion source: no new GIF made. try1 (= B-raw, the B1 motion he liked) already has 16 frames at 120 ms.
- Frames used: GIF 7 to 16 = two pat cycles (up, up, mid, down, down) x2, 10 drawings, all used. Each GIF cycle is only 5 frames, so one cycle alone gives 5 drawings, not 8 to 12.
- Each GIF frame was registered onto K-12p1 and pasted over it (C-refs/rNN.png), so image 2 had the same framing as image 1.
- Redraw: 10 Codex edits, 94 s wall time for all 10 (6 at once), 0 retries, weekly Codex limit went 93% to 94%.
- Composite: one fixed feathered mask (hand, forearm, shadow and the floor just above the lifted hand). The button and lower cord are kept from the plate. Measured change outside the mask is 0 in every frame, so the room does not move at all.
- Timing: drawings are held, no crossfades, 0.12 to 0.14 s each (the GIF's own timing). Contacts on C-04/C-09 at 0.28, 0.88 and 1.58 s, then the 1.00 to 1.04 push as in A. Order C1-10, then C1-7.
- Checked at full size: no extra, broken or double fingers, and every lift reads as a real lift with its shadow separating.
- Drift between drawings: hand length and finger slenderness vary (C-03/C-08 shorter with curled fingers, C-04/05/09/10 longer and flatter), so the hand boils slightly. The blanket texture under the hand is redrawn in every frame inside the mask. Codex also moved the hand about 40 px right of the plate's hand, following the GIF.
- Verdict: C keeps B1's natural lift-and-pat with our line quality and a rock-still room. It is clearly better than B1, and it moves more naturally than A. The cost is a slight hand boil, from drawing-to-drawing variation, that A does not have. Cost per motion: about 10 Codex images (about 1% of the weekly limit, about 2 min), plus one GIF (about 40 s) and about 15 min of scripted register/composite work.
