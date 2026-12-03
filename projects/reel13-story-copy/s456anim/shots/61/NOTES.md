# 61 the boy crying, S6 close (30.5-42.57), Agent A
Built by `work-a/tools/s61.py build` (zones `work-a/tools/zones.py`, helpers `a61.py`, Codex jobs `jobs.py`); preview
`work-a/tools/preview.py` -> `work-a/chk/prev61.mp4` (+ `prev61-crop.mp4`, face at 100%), muxed with the APPROVED
Scene 6 set (s6l1-v3h, s6l2-v3b, s6l3-v3a) joined exactly as `voice/s456/s6v3/scripts/join.py` (first sound on scene
32.42 / 35.44 / 38.18): `work-a/s6v3-set.mp3`, starts at 30.5. `seq.json` entries carry `beat`, and `line` + `rel`
(offset from that line's onset) on every mouth change.

## Head locked
Every drawing = S6-01a outside the eye/brow zone (`UP`, the union of where the four plates differ), the mouth zone
(`MZ`) and, when lifted, the hand zone (asserted max diff 1 outside, 14 px feather margin). 01b, 01c, 01d enter only
inside `UP` (their lower faces and hands are the same drawing as 01a; the plates' low-level redraw noise outside the
eyes never shows). Gold eye = picture left in every drawing (checked). No red anywhere under the eyes (cheek colours
measured equal on all plates; every Codex prompt carries the no-red guard).

## What moves (scene clock; re-time = change `LINE` at the top of s61.py)
- 30.50-32.20 chew: chew1 / chew2 / closed in an irregular 3-4 frame order, mouth closed (lips only, one zone).
- 31.30 one dry blink (half, closed, half, open 31.53) under the chew.
- 32.27 swallow (lips press), 32.37 closed.
- Line 1 32.42: the eyes FILL dry -> wet from L1+0.14 to L1+1.64 (01a -> 01b eyes, blend baked into every drawing in
  5% steps, smoothstep), brows stay 01a.
- 34.54 (L2-0.90) inner brows lift to 01b (entry has `"fade": 0.1`).
- Line 2 35.44 on the wet 01b face; then lips press and tremble (press / press2, 36.52-36.84).
- 36.77 squeeze starts (b-half: lids half down, brows pulled), 36.83 01c shut with the first tear (held), 37.17 the face
  changes to 01d INSIDE the closed eyes (d-closed: 01d brows and tear line, lids shut), 37.57 01d open, crying.
- Line 3a 38.18 on 01d; the gap: wet blink 39.80 (half) 39.87 (closed) 40.03 (open), in-breath lips part 40.08,
  closed for "ph" 40.22; line 3b 40.30 (inside take v3a: L3b = L3a + 2.12).
- Hand lifts the bite (only once its two in-betweens exist): mid1 L3b+0.10, mid2 +0.40, end +0.70, held to the cut.
  Arm + hand + piece in one zone limited to the arm (never the tiffin); the piece stops just under his lips.

## Mouths (one set, crying boy, corners down; every state REPLACES the plate's double mouth line)
closed (sad, corners down), slight, aa, ee, o, press, press2 (trembling lower lip), chew1, chew2: Codex edits of the
01b face crop, registered at shift 0, pasted in one lower-face ellipse. Checked at 200% and at 1080 and 360 wide.

## Lip chart (offsets from each line's onset; approved takes v3h / v3b / v3a)
- **L1** onset 32.42: +0.00 slight (A (breath)) | +0.14 aa (Ab) | +0.37 closed (b) | +0.48 aa (ja) | +0.64 slight (l) | +0.70 aa (la) | +0.85 slight (h) | +0.91 o (hu) | +0.99 aa (a) | +1.06 slight (n) | +1.13 aa (na) | +1.20 slight (h) | +1.27 ee (hi) | +1.33 slight (l) | +1.40 aa (lag) | +1.45 slight (g) | +1.58 aa (ta) | +1.75 slight (ta tail (breath)) | +1.92 closed (closed)
- **L2** onset 35.44: +0.00 slight (Th (breath)) | +0.24 aa (Thank) | +0.38 slight (nk) | +0.46 o (you) | +0.58 closed (M) | +0.65 slight (u (cracks)) | +0.73 closed (mm) | +0.78 ee (my) | +0.98 slight (tail) | +1.08 press (lips press) | +1.16 press2 (tremble) | +1.24 press (tremble) | +1.32 press2 (tremble) | +1.40 press (squeeze) | +2.13 closed (crying, closed)
- **L3a** onset 38.18: -0.02 slight (A (breath)) | +0.08 aa (Aap) | +0.28 closed (p) | +0.42 o (ko) | +0.58 slight (d) | +0.64 ee (dikh) | +0.70 slight (kh) | +0.76 aa (ta) | +0.83 closed (bh) | +0.90 ee (bhi) | +1.04 slight (n) | +1.12 aa (na) | +1.24 ee (hi) | +1.38 slight (tail) | +1.45 closed (closed)
- **L3b** onset 40.30: -0.22 slight (in-breath, lips part) | -0.08 closed (ph) | +0.02 ee (phi) | +0.17 slight (r) | +0.22 closed (bh) | +0.29 ee (bhi) | +0.36 aa (aap) | +0.49 closed (p) | +0.60 ee (it) | +0.66 slight (t) | +0.80 ee (ni) | +0.96 slight (k) | +1.02 o (ko) | +1.13 ee (shish) | +1.27 slight (sh) | +1.41 aa (kar) | +1.53 slight (t) | +1.60 ee (ti) | +1.70 o (ho) | +1.86 slight (tail) | +1.94 closed (closed, to the cut)
Events one frame apart are moved together (other track) or one frame later (same track) so each drawing holds 2
frames or more (`push` / `snap` lines in the build log).

## Weak / open
- `e-d-half` landed after the hold: the open after the squeeze (37.47 half, 37.57 open) and the gap blink have their half drawings (checked at 2x and 360 wide; gold eye picture left, tear line kept).
- Wet eyes at 360 wide: 01b's plate rim was thin, so the wet endpoint of the fill uses `e-b-wet` (fuller water line on
  both lower lids, eye shapes unchanged; `--plate-wet` builds with the plate's rim). Reads as wet at 360, not strongly;
  01d's tear line reads clearly.
- The brows step from 01c (knitted) to 01d (lifted) inside the closed eyes (hidden by the shut lids).
- The dry closed-blink drawing keeps the plate's lid crease lines above the closed lids.
- Hand lift: three drawings 0.3 s apart (mid1, mid2, end), small steps; the fingers' grip changes a little at the end
  drawing (same three fingertips on the piece).
- Lip sync is charted on the approved takes' envelopes; in the breathy voice the "m" closures of "Mummy" do not show
  in the energy and are placed by syllable order.
