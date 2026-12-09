# r14n package `nearly`: the first minute's old ghosts (S1, S15, S6, S4, S5 of reviews/r14m/qa-visual.md)

Master `video/r14m/darwaza-r14m.mp4` (4231 frames). Frames below are r14m frames. Length change: 0 frames in every
range. Nothing outside these five ranges is touched. Audio: unchanged in all five (every voice, sound and score stays).

| r14m frames [a, b) | clip | frames | what changed | audio |
|---|---|---|---|---|
| [606, 655) | `nearly-cab-r14m-606-655.mkv` | 49 | **S1 cab wave.** ONE locked plate (S3-04g) for his head and body on every frame (before: four whole wave drawings carried part of his head, so head, eyes and mouth jumped at 7.5 Hz). The wave is arm-only layers from the approved w1/w2/w3 drawings, registered to the plate (hand, forearm, sleeve; the head excluded), an eased ping-pong on twos with the extremes held 3 (w1 w1 w1, A0 A0, w2 w2, w3 w3 w3, w2 w2, A0 A0). Mouth charted per frame on `sound/r14/stems-r14k-voice.wav` ("[laughs] Bilkul nahi! Jab tak..."): open (04f's whole lower face, mouth and jaw as one drawing) only on the soft laugh 608-611 and the open "a" of na / Ja / tak (624-625, 635-636, 640-641); closed on the B (612-613), the k (617), "l-n" (621-622), the pauses (630-632), the b of Jab (637), the k of tak (643) and from 648; new mid shape (CAB-mid) on i / u. Chart in `tools/render_nearly.py` (MOUTH_CAB). Leaf light, push and cut as built. | unchanged |
| [919, 927) | `nearly-air-r14m-919-927.mkv` | 8 | **S15 airport head.** The head lowers from looking up to front on twos as whole registered drawings (the body is identical in all of them, so nothing but the head moves): 02c to 918 (as built), i1 919-920, NEW in-between AIR-t (head and beanie halfway, Codex in-place on i1) 921-922, i2 923-924, 02b 925-926, then "Mummy!" from 927 as built. Before: i1/i2 were feathered over 02c (old head ghosting through) and i1 jumped straight to i2 (beanie size and shape). Snow and breath puff as built. | unchanged |
| [1095, 1110) | `nearly-flare-r14m-1095-1110.mkv` | 15 | **S6 age flare 48 > 55.** Light only: the flare's own warm white (255, 249, 238) is lifted to 88 % on the two swap frames 1101-1102, eased in from 1095 and out to 1109 (curve in `tools/render_flare.py`), on r14m's own frames. The 48 > 55 drawing swap now happens inside a near-white flash instead of at 50 % wash; no drawing touched, nothing crossfaded. | unchanged |
| [1507, 1512) | `nearly-m55-r14m-1507-1512.mkv` | 5 | **S4 Mummy 55 lowers the phone.** The 2-frame dissolve (phone at ear and phone in hand at once) is replaced by in-place arm drawings on her talking plate, on twos: A1 (just off the ear, NEW Codex in-place) 1507-08, A2 (below the jaw, NEW) 1509-10, A3 (= 04c's own arm) 1511; her own mouth chart (mouth54) keeps running under them, since her voice runs to 1511; 04c (eyes on the phone) from 1512 as built. | unchanged |
| [1945, 1966) | `nearly-trunk-r14m-1945-1966.mkv` | 21 | **S5 floor face > trunk.** The 0.7 s face-over-trunk dissolve becomes a dip through dark of the same length: the floor face (scene 7's push running on) sinks eased to 3.5 % over 1945-1954, 1955 is the darkest frame (the room, barely), the trunk LIFT rises eased from it 1956-1965 and is as built from 1966. Never two drawings on screen at once. Her eyes stay open (closing them into black could read as her dying). | unchanged |

## Encode
All clips: FFV1 level 3 in Matroska, stored bgr0 (lossless RGB; decode with `-pix_fmt rgb24`), 1080x1920, 30/1 fps,
progressive, frame count as listed (ffprobe and decode count checked). Every decoded frame is bit-identical to its
rendered PNG (0 of 98 differ). Encode once like the master (x264, yuv420p, the master's settings), as the s5 package.

## Step 0
`step0.md`: every shot reproduces from its sources at codec level after one fixed per-channel grade per shot (cab
1.9-2.2, airport 2.1-2.3, Mummy 55 1.8-2.4, trunk 1.5-3.2 raw), no structural difference. The rendered frames just
outside each range meet r14m at 1.9 to 2.4 (918, 927, 1506, 1512); the trunk joins 1944/1945 and 1965/1966 at 1.9 and
2.1. The cab clip begins and ends on real shot cuts.

## Art (all on approved plates; no new face or body pose)
`art/r14n-nearly/`: `in/` (crops), `raw/` (Codex outputs, `jobs-1.json`, `run1.log`), `layers/` (registered RGBA
layers + `layers.json`). New drawings: CAB-mid (his mid mouth), M55-A1 and M55-A2 (her arm in-betweens), AIR-t (head
in-between). Reused approved drawings as layers: S3-04f-w1/w2/w3 (arm only), S3-04f (lower face, the open mouth),
S5-04c (arm). NEEDS HIS YES: nothing (features, arms and one head in-between between two approved poses; orchestrator
full-size check: `before-after.png`).

## Proof and tools
`before-after.png`: per range, before (r14m) on top and after below, one frame before and after each range included;
then full-size crops of the cab mouths and hand, the airport heads and Mummy 55's hand and face.
Tools: `tools/prep_layers.py` (layers), `tools/render_nearly.py` (cab, airport, Mummy 55 in the r14l chain, `--plain`
for step 0), `tools/render_flare.py`, `tools/render_trunk.py` + `tools/grade_trunk.py`, `tools/build_clips.py`.
