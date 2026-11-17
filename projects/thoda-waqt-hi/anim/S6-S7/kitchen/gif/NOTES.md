# S7 kitchen, GIF approach (worker kgif, 2026-11-17)
Preview `../kitchen-gif-preview.mp4` (9.0-12.6, E1 mix, played twice); `sheet-12fps.png`.
Guide `guide-raw.png` (1 Codex 4x4 sheet from P1) -> `cells/G01..16`. Drawings `draw/D03..D16` = Codex in-place edits
of P1 posed from the cells (10 images; D13 dropped: its hand sat below D11's). Her "Chal hat!" mouths on P1's own face:
`mouths/mumP1-{ee,slight,laugh}` (3 images). Build `build_gif.py --frames`, render `render_preview.sh`.
Chart (24 fps): P1 216 (Dho liye mouths), D03 246, D04 248, D05 250 (hand in kadhai 10.42), D07 253, D08 257 (ladle up),
D09 261 (tap 10.875), D11 266, D14 273, D16 280 (potato at lips 11.67), hold to 302.
Composite: P1 pixels everywhere except a per-drawing TIGHT limb matte (`masks/`) found by difference inside the arm
zone, faces excluded (P1 heads, never moved; D14/D16 his lower face from the drawing for the potato). Inside the matte,
where P1 had an arm/ladle that is gone and the drawing shows plain room: `lock/clean.png` (registered, tone matched).
Check (`checks.json`): difference to P1 outside the limb mattes and the mouths = 0.0 on every drawing.
Open: D09's ladle bowl lands beside his hand near the wrist, not clearly on the back of the wrist; potato pixels under the
lifted ladle come from the drawing (inside the matte); hand position not pinned to the guide (no visible drift).
