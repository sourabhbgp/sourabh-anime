# s4 / s6 (builder b3): notes  (DRAFT renders: no frame approved yet, new/sourabh/ was empty at 2026-11-15 00:02)

Map: `panel-map.d/b3.json`. Layers/script: `new/derived/b3_layers.py`. Art mtimes used: s4i-look 23:53, s4i-ots 23:56, s4i-pillow 23:43,
s6-photo 23:56, s6a-bed-sad 23:53, s6a-dark 23:55, s6a-switch 23:54, s6a-thumb 23:44. Re-measure if any changes.

## Measured places (old stage px -> frame px, two points each)
look [1.1815,-138.3,-575.2] (eyes-mid + phone) | ots [1.3539,62.5,-621.6] (her phone + his head) | pillow [0.7224,1066.8,-120.9] (box + gajra)
switch [1.2425,476.6,-283.8] (head top + feet) | bed-sad and dark [1.34,1118.7,-780.8] (eyes-mid + phone; same camera) | thumb [0.7387,206.7,22.6] (phone top+bottom)
Origins aimed at: look = her face (519,301); ots = frame centre (as posted); pillow = between box and gajra (1500,700);
switch = her chest at the door (1391,510); bed/d0/dk = her eyes (1376,516); thumb = thumb tip (612,555); fs shots = default phone column.

## Layers (from the new art, `new/derived/`)
- `s4i-ots-front`, `s6a-thumb-front`: new art with the blank phone screen flood-filled to transparent (+2 px grow); the thumb stays in front.
- `s4i-ots-box`, `s4i-look-box`: empty transparent layers (the new art has no separate box in those shots; nothing to cut).
- Screens `.scr` (otskb.o1, thkb.o1): the composition's inner matrix3d cannot be edited, so the wrapper placement fits the old
  hole bbox to the new hole bbox (ots [0.727,0.708,220.5,-141.6], thumb [0.774,0.7497,183.4,12.1]). The lock screen is oversized and only
  shows through the cut-out, so edges are exact; the content is a flat scale (no perspective), looks right in frames checked.
- s6-photo mapped to new/w/s6-photo.png (same aspect as old). No mouth sets in s4/s6 (no talking panels).

## Glows/tints
lglow on her phone (look place), sun moved to the new window (upper left), motes re-spread over the air above the table,
swlamp on the new lamp, beddark/bglow on her phone hand via the bed place, thglow on the hand.

## Checked (first frame of every shot at 1920x1080): subject in frame, no black edges, same cuts and timing (composition untouched).
## Not fixed / to watch
- `new/check/s4i-ots.txt` still says FAIL (old-boy traces) but the current s4i-ots.png (23:56) shows spiky hair and no stubble: stale verdict, recheck.
- Full-frame phone shots (s4 fs, s6 fs): painted hand and saree svg keep the centre-column placement, so a small saree/finger stub ends
  at the column edge over the blurred backdrop. Looks acceptable; a 16:9 hand redraw would be cleaner.
- Screen perspective is a flat scale, not a refit quad (see above). Compare with the posted section (`tools/compare_wide.py`) not run: timing unchanged by construction.
