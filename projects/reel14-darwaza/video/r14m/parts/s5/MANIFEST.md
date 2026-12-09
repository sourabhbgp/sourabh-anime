# r14m package s5: scene 5 office (M6 + the office stills)

Master `video/r14/darwaza-r14l.mp4`. Length unchanged. Nothing outside the two office shots is touched.

| r14l frames [a, b) | clip | frames | what changed | audio |
|---|---|---|---|---|
| [1138, 1231) | `s5-wide-1138-1231.mkv` | 93 | Beta 30 desk wide: blink at 1158-1161 (half, closed x2, half); eyes glance right to the knock 1213-1222, back with a blink 1223-1226; mouse hand slid (W-mouse) from 1184; colleague knocks the glass with the raised fist on the two knock sounds (1210-1211, 1215-1216) and taps his watch 1219-1228 (finger up on twos); monitor light on his face and shirt changes softly 3 times (eased, 6 frames) | unchanged (knock sounds already at 1210 and 1215) |
| [1231, 1364) | `s5-close-1231-1364.mkv` | 133 | ONE locked plate (S5-03b) for the whole shot. M6: the 03b > 03i > 03c cross-dissolves are gone; the phone comes down as in-place arm drawings on twos: ear (plate) to 1345, A1 jaw 1346-47, A2 chest 1348-49, A3 low with the thumb on the screen 1350-63. Face features only: blink 1263-66; glance at the colleague 1282-1300 (before "meeting shuru..."), back with a blink 1301-03; lids drop 1347-48, tired eyes-down face from 1349. Lip sync re-charted per frame on `sound/r14/stems-r14k-voice.wav`: closed (plate) / mid (new F-mid) / open (03a mouth), 3 shapes, closed on m and pauses (chart in `tools/render_s5.py` CHART). Colleague: watch taps 1236-41, 1288-93, 1316-21; turns 1334-38 (K-turn, its own drawing, no ghost); walks off right 1339-63 (two step drawings on eights, sliding 2.2 px/frame over K-empty glass only where he stood). Monitor light changes 4 times | unchanged |

Encode: ffv1 level 3 in Matroska, stored bgr0 (lossless RGB; decode `-pix_fmt rgb24`), 1080x1920, 30/1 fps, progressive. Verified:
all 226 decoded frames are bit-identical to the rendered PNGs. Encode once like the master (shot_splice X264, yuv420p).

## Step 0 (baseline)
`tools/render_s5.py <out> 1138 1364 --plain` = the r14l chain (`video/r14/render_r14l.py`, chain frame = r14l + 479)
unchanged. Raw, it is a uniform ~3.6 levels BRIGHTER than r14l's office frames (mean abs 4.1, every frame, no
structural difference; the neighbouring Mummy shots reproduce at ~2, so the office frames in the master carry a grade
the chain no longer applies). A per-channel affine fit on the plain render (wide and close separately, `GRADE` in
render_s5.py) brings it to codec level: mean abs 1.88 over 1138-1363, worst frame 2.11, p99.9 <= 22.7 (edges)
(`step0.txt`). Every s5 frame gets the same grade, so the cuts at 1138 and 1364 match the master.

## Art (all Codex in-place edits of the locked plates, registered to them, only the changed pixels pasted)
`art/r14m-s5/raw/` + `layers/` (+ `jobs-1.json`, `jobs-2.json`): A1-cheek, A2-chest (redrawn once: the first crossed
the phone to the left of his chest), A3-low, F-blink, F-half, F-glance, F-mid, F-down, K-tap, K-turn, K-walk1,
K-walk2, K-empty, W-blink, W-half, W-glance, W-mouse, W-knock, W-tap. No new key frame, face or body pose: every
drawing is an arm, a feature or the background colleague on an approved plate (orchestrator's full-size check).

## Proof
`before-after.png` (every 6th frame before/after, then full-size crops of every changed hand, face, mouth, colleague),
`mouths.png` (every frame 1236-1351, full size). Tools: `tools/dump_plates.py`, `prep_layers.py`, `render_s5.py`, `check_s5.py`.
