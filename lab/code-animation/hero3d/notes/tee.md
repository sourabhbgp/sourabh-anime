# Tee redo: loose oversized ringer tee (2026-11-04)

File: `src/parts/body.js` only. Before shots `shots/tee0-*`, after shots `shots/tee1-*`.

## Order of authority
1. Sourabh's direct note, last: tee too short and fitted. 8 to 10 cm longer, wider and looser, no waist taper, sleeves open round the arm. This outranks the README hem line and every ratio before it.
2. Phase 2 set and master for shoulders and collar (`match` view); data-v2 39, 40, 41, 42, 48 to 56 for lower tee and sleeves.
3. Dropped mid-task (Sourabh: childish and thin): model sheet, `sheet-*`, `body-front`, `matchbody`, and every judge-u0 number taken from them. Nothing was narrowed toward them, and `matchbody` is not in the final shots.

## Ratios (`waist` and `waistside`, 1080x1920)
| Measure | Before | After |
|---|---|---|
| Hem height, world y at the centre | 0.861 | about 0.755 (10.6 cm longer than before, 9 cm longer than the short pass) |
| Tee length in frame, px | 936 | 1127 |
| Sleeve span, px | 877 | 977 |
| Hem width, px | 595 | 701 |
| Width just under the cuffs, px | 571 | 641 |
| Hem / under cuffs | 1.04 | 1.09 |
| Sleeve span / hem | 1.47 | 1.39 |
| Cuff width / arm, front | 1.44 | 2.19 |
| Cuff width / arm, side | 1.68 | 2.31 (ref 40: 1.9; wider on Sourabh's note) |
| Chest depth / hem depth | .97 | .78 (ref 40: .78), by growing the hem, chest depth unchanged |
| Cuff tilt, dy/dx | .18 | .31 |
| Cuff thickness, px | 35 | 43 |
| Drop-shoulder seam | none | C curve, about 3.5 cm in from the sleeve edge at the shoulder |
| Shoulder line in `match` | | within 1 px of before at 8 columns (scanned on the first pass; rings above y 1.262 not changed since) |
| Collar box in `match`, px changed | | 1 (final build) |

Sleeve end stays at world y about 1.14, as ref 40 (.478 of the old L). Against the new length that is .41, so /L numbers no longer compare.
Hem to hip was not scanned as a ratio; the hem now sits over the top third of the shorts.

## What changed
- `teeStations`: shoulder line unchanged up to x 0.222 (it matches the master), then runs on to x 0.254 and rounds into the sleeve. Below the arm the sides run down the inside of the hanging arm and widen: rx 0.192 at y 1.14, 0.212 at the hem. Depth grows from 0.24 at the chest to 0.29 at the hem. Rx cannot go wider at elbow height: the elbow's inner edge is at x 0.18.
- Hands and lower forearms now overlap the sides of the tee, in front of it, as in 42.
- `sleeveGeo`: straight wide tube leaning out from the arm (`CUFF_X`), cuff rx 0.073, rz 0.069.
- `tiltCuff`: extra tilt on sleeve end, cuff, mouth and ribs. All sizes come from the `CUFF_*` constants. Cuff band 2.6 cm. Ribs kept faint until Sourabh decides. Mouth floor raised, so the mustard inner wall shows.
- `teeShapes`: probes in height bands, front and back (`probeFor(side, band)`). New `seam` (four ink strokes, ends inside the silhouette) and `stitch` (ring above the hem). Sleeve edge ink on the back too. Folds long, tapered, not parallel, front and back.
- `TEE_CEL = -1.1`: tee always lit. The cel shadow made a blob on the back, and refs show a lit back. The one shadow tone is the painted folds.
- Collar untouched. "Bolder" applies to cuffs only.

## Skinning
- Tee skeleton gained `thighL`, `thighR` (bones 9, 10). The legs are now built before the tee in `buildBody`. Below y 1.0 the tee shifts up to 70% onto the thighs, by side, shared at the centre: this keeps the hem over the legs in walk.
- `teeWeights`: `arm` x 0.15 to 0.24, y 1.19 to 1.25; `tip` x 0.185 to 0.262; `top` fades out past x 0.215 to 0.25, so the end of the shoulder goes with the arm. That removed the `across` flap and the `armup` step.
- Lift bone travel 5 to 6.6 cm. clothBake needed no edit.

## Checked (final build unless marked)
- `waist&pose=armup`, `wave`, `across`: no tears, by eye. `a57` looked at on the short-tee build only.
- Leg poses `step`, `stepback`: hem over the legs. Walk frames 20, 50, 80: no poke. These are single frames, not the moving walk.
- anim, hands, mocap: frame 120 rendered and looked at. Only the known 404.
- Mocap scan p99, px: hem 0.01, chest 0.94, overhang 2.9 to 5.3, sleeve outer 9.5 to 11.5 (short-tee build: 9.2). No scan of the old mesh exists, so there is no true before. The forearm bone itself is 13 to 18, so sleeves mostly carry arm speed, but watch them in video.
- Hem jitter was not scanned on the walk clip, only on mocap, so the new thigh weights are untested for buzz in walk.
- `window.__clothHits` not checked; its formula was not touched.

## Self-score
7 of 10 for "reads as his loose oversized tee" at phone size. Silhouette, length, seam, sleeves and cuffs are right; folds are plainer than the refs.

## Still weak
1. `kneeup`, `sit`, `squat`: the thighs come out through the tee front. Those poses need the hem to ride on top of the thigh. Not fixed.
2. `a57` (short-tee build): small notch where the tee meets the sleeve top at mid angles.
3. Folds are hard, few and fixed; 42 has softer, more drape. The tee reads flat where no fold is painted.
4. Side view: the cuff shows its far inner wall and looks a bit like a ring.
5. Arms hang close, so there is no daylight between tee and arm. Air at the sides needs the arms further out (arms agent).

## Open for Sourabh
- Cuff ribs: README says ribbed, approved refs are plain.
- README hem line ("just covering the waistband") is now out of date.
- Every snap prints one 404. Not from the tee; not traced.
