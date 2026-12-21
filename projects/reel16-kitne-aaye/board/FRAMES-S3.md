# Scene 3 frames (37 stills). Sheet: `board/preview/s3-sheet.png`
Slots: `S3-1a` to `h`, `S3-2a` to `y`, `S3-3a` to `d`. 1x stills: S3-1 `board/work-s3/out/`, S3-2 and S3-3 `board/work-s3/out-fix/`; layers `board/work-s3/layers/`, scripts `s32.py`, `faces.py`, `wide.py`, `final2.py`, `place3.py`.
**Checked:** room, desk, left hand and his locked head are the same pixels in every state of S3-2 (difference 0); all red gone by 2.20 (S3-1g); every hand seen at full size; faces read at 1/8 size; shawl always open, never round the neck; lamp light on throughout.
**Weak, please look:**
1. Heads are bigger than the plan's table: S3-2 his head with hair about 38 % of the width (plan 32), Papa's about 35 % (plan 19), so keep the push small; S3-3 his head with hair about 68 % (plan 44), the face alone about 40 %.
2. S3-2 has a plain empty desk under the book (bottom 22 %).
3. Papa's closed smile is small; it reads by the cheek line and the mouth corners (S3-2n, s).
4. Papa bends (5.00), then stands a little higher when the shawl is on (8.30) and leans again (9.60): three poses, one in-between only (S3-2o). Cut them on his moves, no dissolve.
5. Papa's curls look a little wind-blown, as on the approved sheet. The shawl in S3-2 is a bit pinker than in S3-3 (warm lamp against night light).
6. S3-1: the finger and the sliding hand are one drawing each, moved in code.
7. `S3-2t`, `S3-2u`: his lowered eyes read a little sulky if held: 9.50 to 9.85, never longer than 0.35 s.
**For the builder:** S3-2 stills are 1148 x 2039; its layers are 941 x 1672 and sit at (0,110) of that frame. All times are in `konte.json` and follow `cues-s3-r2.json` (locked sound).
- Papa comes in (3.30 to 3.55): `layers-fix/2-papa-in.png` slides from x -400 to 0 over `S3-2a`, `layers-fix/2-boy-front-read.png` on top (both 1148 x 2039, at 0,0), then cut to `S3-2c`. No walk. The old `2-papa-chair`, `2-boy-front-*` carry the old dark wall: do not use.
- Eyes and mouths on his locked head: `2-boy-closed, small, aa, oo, eyesdown, blink`; reading head: `2-boy-read-corner, corner-half, blink`. Papa: `2-papa-yawn1`, `layers-fix/2-papa-yawn2`, `2-papa-bend-smile, lift-talk, lift-smile, shawl-*, shut-*`.
- S3-1: hands `1-*.png`, wide plate `../refs/s3/layer-desk-plate106.png` for the drift, book states `../refs/s3/layer-open, half, shut, sheet`. S3-3: more mouths in `out-fix/3-lips-meet.png`, `3-part-small.png`.

## Fixed after the check (2026-12-21)
- **A2:** all 25 stills of S3-2 have one new wall: S3-3's blue, a soft lamp glow low on the left fading right. Faces, desk and book are the same pixels as before. His tee is darker than the wall now. Papa's fingers on the chair lost a thin navy sliver.
- **B7:** S3-3 sits 8 % lower, the shelf and wall of `S3-room` above; hair whole, eyes 35 % from the top.
- **B9:** S3-2z is out of `konte.json` (its file stays in `frames/`, unused); `S3-2w`, `x` ("loge") run to 11.00.
- **Still weak:** once Papa stands there he covers most of the glow, so it shows mainly in `S3-2a`, `b`. The shelf in S3-3 cuts the books at the top edge.
- Push in S3-3: at most about 4 %, centred on his face, or the hair nears the shelf. Take new crops of S3-2 only from `out-fix/`.
