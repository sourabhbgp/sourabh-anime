# Hook in-betweens: notes (2026-11-02)

Plan: `../../KEYS-PLAN.md`. Method: `docs/research/keyframes-method.md`. Account qyg7uh8ij (Plus), no cap message seen. Images this session: 13 (C, P, D (2 options), A, G, F, E, B, D2, D3, D4).

## Output contract

Each part is a folder `anim/<part>/`: `NN.png` full-frame 1024x1536 RGBA layers (only the moving part is opaque),
`timing.json` (plate, 9:16 crop, chart, drawings in order with frames at 30 fps, eases, repeats point at the same
file), `qa.json` (frame-difference check per step), `strip.png` (every drawing over its plate, for a look).
Composite = plate, then any `static_layers` listed for that drawing, then the drawing's layer. Keys are included
where the chart names them. In `diff`-mode parts, a drawing equal to the plate has an empty layer (that is correct:
the plate shows); its QA line reads 0 % outline and a huge centroid, which is an artefact of the empty layer.

Tools (all in `anim/tools/`, run with `.venv-parler/bin/python`, no cv2): `process_grid.py` (cut grid, Real-ESRGAN
x4 animevideov3, register each cell on the static background, rail band only for inserts), `refit.py` /
`moment_refit.py` (refit the drawn part between the keys, the method's "part scale or position drift"), `assemble.py
specs/<part>.json` (matte, layers, timing, QA, strip), `contact.py`, `press_d2.py`. Specs in `anim/specs/`.

## Old grids: rejected

`final/inbetween/grid-slideout-*` and `grid-palmturn-*` were cut, aligned and matted against the current keys: the hands
in them sat 11 % (slide-out) and 19 % (palm turn) of frame width off the re-pasted keys, and the palm grid has two
handsets in its last cells. Both were redrawn (sheets C and P). Also the old `key-*.png` crops predate round 3.

## Plates

- Inserts: `work/plateA.png` = `final/tmp/insert-plate-from-S1-04.png` (zero difference to every insert key outside the
  hands; INS-plate differs by 19 grey levels on the lamp, so it is not used). `work/plateB.png` = plateA with the
  handset taken out of the clip (empty clip from S1-06). `static/handset-in-clip.png` = the handset in its clip, a
  static layer shown in palm drawings 01-05 (before the pinch).
- Catch: S1-03a itself. Beta: S1-07. Mummy: S1-08a (eyes, fingers), S1-08 (smile), S1-09 (blink).

## Fix done on the keys: handset flip (review r2)

The handset in S1-08a/08/09/09-blink lay end for end against S1-06 (cord from the finger end). Sheet G (chat
https://chatgpt.com/c/6ae88feb-af7c-83ee-9ecf-086307c6201e): the hand crops (x 580-1024, y 880-1330) with the cord
greyed out (no mistake uploaded) plus an S1-06 crop as reference; ChatGPT filled one coiled cord from the wrist end of
the handset, down onto the blanket and out to the right. Pasted only inside the grey mask; the change is confined to
x 673-1023, y 1047-1270 in all four keys (09 and blink share the 08 hand box exactly). `-hd.png` redone. Originals in
`final/tmp/pre-cordfix/`. The same sheet gave the finger in-betweens f1, f2.

## Per part

| Part | Cut | Sheet / chat | Cells used | Refit (scale, offset) | Worst step (outline mean / p90 / centroid, % of width) | Verdict |
|---|---|---|---|---|---|---|
| catch-hands | S1-03 | A https://chatgpt.com/c/6ae88f89-c06c-83ee-93fc-b477a881b9d4 | 2-7 (c1-c6) | on his body, 0.94 to 0.97, ramped cell 1 to 8 | c6 -> K2: 2.0 / 4.4 / 1.4 | PASS |
| catch-head | S1-03 | A | 6, 7 (c5, c6) | same | c6 -> K2: 2.9 / 8.6 / 5.6 | DOUBT: the head turn's last step is wide |
| thumb | S1-04 | B https://chatgpt.com/c/6ae89532-a344-83ec-8f23-c613342779d5 | 2, 3, 5, 6 (T1, T2, A1, F1) | moment fit on both hands, 0.95-0.96 | T0 -> T1: 1.8 / 3.9 / 0.7 | PASS |
| pull | S1-04b | C https://chatgpt.com/c/6ae88d59-3cb8-83ee-800a-a1ba320222cb | 1-7 (g2, g3, r1, r2, g5, g6, g7) | moment fit on her hand: 0.91 (cell 3 = 04b-2), 0.88 (cell 8 = 04b-3) | g5 -> g6: 3.9 / 13.2 / 30.6 (his hand leaves frame: centroid jumps, the part is gone, not a snap) ; g3 -> K2: 4.6 / 9.5 / 0.8 | PASS with doubt |
| palm | S1-05 | P https://chatgpt.com/c/6ae88d88-262c-83e8-b838-0da43ba59c0d | 1, 2, 3, 4, 5, 7 | moment fit on her hand: 0.87 (cell 1 = 04b-3), 0.92 (cell 4 = 05) | p4 -> p5: 6.3 / 27.9 / 20.4 (his hand enters from outside: new part, not a jump) | PASS |
| press | S1-06 | D3 https://chatgpt.com/c/6ae89bdc-e85c-83ee-9a3b-035d13f681aa + D4 https://chatgpt.com/c/6ae8a049-9590-83ee-aa17-a0b720f9e285 (D, D2 rejected) | D4 cell 2, D3 cells 1-4 | registered on lamp, bottles, rail, her hand (D3 0.95; D4 1.00) | K1 -> m1: 7.7 / 22.7 / 12.7 (mostly his forearm silhouette; hand and handset move about 20 px) ; q1b -> q2: 5.8 / 23.6 / 4.5 | PASS with doubt |
| beta-blink | S1-07 | E https://chatgpt.com/c/6ae894df-5834-83e8-83b8-51fbb7cf381f | 2, 3 | 0.95 on the room, ramped | 0.1 / 0.2 / 0.2 | PASS |
| beta-exit | S1-07 | E | 4, 6 (h1, h2) | 0.95 to 0.93 | h2 -> 07b: 5.3 / 13.4 / 3.0 | PASS (fast exit on the last syllable) |
| mummy-eyes | S1-08 | F https://chatgpt.com/c/6ae894f1-8cb0-83ec-99b1-3b439291effc | 2, 3 (e1, e2) | 0.98 | e2 -> 08: 1.7 / 3.7 / 0.9 | PASS |
| mummy-fingers | S1-08 | G | 2, 3 (f1, f2) | 0.95 | 0.7 / 1.9 | PASS |
| mummy-smile | S1-09 | F | 5, 6 (s1, s2) | 0.98 | s2 -> 09: 1.2 / 2.8 / 0.8 | PASS |
| mummy-blink | S1-09 | F | 8 (half) + key 09-blink | 0.98 | 2.0 / 3.5 / 0.5 | PASS |

Thresholds (KEYS-PLAN): slow beats under 2-3 % of width per drawing; other moves under half the part's width.
Changed pixels outside the layers between consecutive composites: at most 12 grey levels (resampling), so the plates
hold still.

## Adjustments to the plan (and why)

- Catch: the backpack swing (c4, c5) is dropped and his head holds the S1-03a drawing for c1-c4. ChatGPT redrew his
  whole body in every cell with drift; pasting it would boil. Head moves only on c5, c6, K2 (eyes lead). Hands:
  layer alpha = skin of the cell or of the plate inside the hands box, so the plate's old hand is always covered.
- Pull: cell 8 (= K3) unused (K3 holds 11 f). Outside the sheet crop (y < 180, y > 1204) the key's arm is used, slid
  sideways to meet the drawn arm and cross-faded over 80 px; where the drawn arm is absent at that edge (his hand
  already above the crop), the key arm is not used.
- Palm: cell 6 rejected (two handsets: one pinched, one in the clip). Cell 8 (= key) unused.
- Thumb: cell 7 kept as an alternate F2 in `work/B` (not in the chart). Strokes reuse T0-T2 as the chart says.
- Beta exit: replaces the 3-4 frame dissolve the review asked for (h1, h2 drawn). Cell 5 and 8 alternates in `work/E`.
- Beta blink: eyes-only patch (y 500-585), so the lip-flap mouths keep running under it.

## Press: three tries

- D option 1: his fingers on the orange button (he rings the bell himself, review r1 fix 3). Rejected.
- D option 2: her forearm redrawn about 25 % thicker and his hand 12 % bigger; refit could not match both keys. Rejected.
- D2 (both keys uploaded, "copy her hand exactly"): ChatGPT zoomed in to a different crop; her hand still redrawn. Rejected.
- D3 (used): S1-05 crop with his hand, the handset and the cord greyed out, her hand kept, both keys as pose references.
  Her hand is now the plate (`work/plateD.png` = plateB + her hand from S1-05; it does not move in this cut). Cord above
  the rail is ChatGPT's (cells 3-4) or the key cord continued up to the handset (cells 1-2); below the rail the key's
  hanging cord (S1-05 for q1/q1b, S1-06 for q2/contact). His forearm above the drawn area (y < 199) is extruded toward
  where the key's arm leaves the frame. q3 (cord swinging past rest) dropped; K2 holds 5 f.
- K1 -> q1 was a wide step (13.6 % outline), so D4 drew its middle (same masked canvas; S1-05 and D3 cell 1 as the
  poses); D4 cell 2 is m1. Chart: K1 2, m1 2, q1 2, q1b 2, q2 2, contact 2 (CLICK), K2 3 = 15. plateD was rebuilt as
  S1-05 with only his hand, handset and cord replaced by plateB, so her hand is pixel-exact to the key.
- D4's own cord was not segmentable; the key's hanging cord is carried with the handset (button offset) in m1.
- Remaining doubt: his forearm above the drawn area is extruded (cells start at y ~190), and it changes angle a little
  between K1 and m1; watch at phone size.

## Doubts and open items

- catch-head c6 -> K2 (5.6 % centroid): the last step of the head turn is wide for a slow beat. Over 15 f of hold it
  reads as the head settling, but a c6b (between cell 7 and S1-03's head) would smooth it.
- pull: his fingertip fragment at the top edge in g7 (07.png) is a remnant of the cell drawing near the crop edge.
- Arms beyond the sheet crop are borrowed from the keys (pull, palm, thumb): a slight kink can show where they meet
  (80 px cross-fade). Check at phone size in the render.
- Tab group: twice my Chrome tab group disappeared (tabs moved out, not by me), so these ChatGPT tabs I opened could
  not be closed by me: 1929283635, 1929283636, 1929283637, 1929283667, 1929283675 (all "Create ... Grid/Frames" chats;
  every image in them is downloaded). Please close them. 1929283656 and 1929283688 were closed.
- Other checks: floating alpha specks removed (beta-exit 03, catch-hands 08, pull 06); composites equal their keys
  (S1-08a + eyes 04 + fingers 04 vs S1-08: 0.01 % px; S1-03a + hands 08 + head 03 vs S1-03: 0.17 %); the Beta blink
  patch (y 500-585) does not overlap the lip-flap mouths (y 599-651); mummy-fingers layer also carries the cord change
  between 08a and 08.
  Tab 1929283509 ("Create storyboard image") is Sourabh's and was never touched.
