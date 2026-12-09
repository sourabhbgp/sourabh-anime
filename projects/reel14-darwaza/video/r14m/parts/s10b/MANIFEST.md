# r14m package s10b: the 1:37 bell shot, redrawn from scratch: MANIFEST

Master `video/r14/darwaza-r14l.mp4` untouched. One replacement clip, half-open range [a, b) in r14l frames.
**This clip supersedes s10's `s10-r14m-2917-2962.mkv`** (Sourabh rejected that bell redraw). The integrator uses this one for [2917, 2962).

| r14l frames | time | clip | frames | what changed |
|---|---|---|---|---|
| [2917, 2962) | 1:37.23 to 1:38.73 | `s10b-r14m-2917-2962.mkv` | 45 (= b-a) | Whole frame drawn NEW (Codex, `art/raw/bellD.png`), not an edit of bell.png or the old plate. Camera on the landing at his right, about 60 degrees off the wall: the house wall recedes to the left, the door and frame further along it; the brass switch (square plate, four screws, round button) on the cream wall a hand's width RIGHT of the door frame, at his shoulder height. He faces the wall square (feet, hips, shoulders), right arm forward and a little up, elbow slightly bent, wrist straight, index finger pad flat on the button pointing into the wall, other fingers curled; left hand in his coat pocket (watch on the left wrist). Face in right profile: golden right eye, welling tear on the lower lid, brows up, big grin. Trolley at his right, in front of the low parapet (as in the 1:54.8 and 2:05.6 wides). Life: one blink 2938 half, 2939 to 2940 shut, 2941 half (same place as r14l's blink), eyes-only Codex drawings (`eyeHalf`, `eyeShut`) on the locked head through an eye ellipse; finger held on the button the whole shot; the chain's lamp breathing and moths (lamp layer at the new lamp, 630,334, which is within 5 px of the old one); the chain's push unchanged (measured scale at 2961: r14l 1.0263, s10b 1.0264). |

Encode: FFV1 level 3 in Matroska, 1080x1920, 30/1 fps, yuv420p, no colour tags (as r14l). Decoded clip vs the rendered PNGs: mean 2.04 (chroma subsampling only). The s10 step-0 level offset (-4.47, -3.16, -3.96 RGB) is applied as in s10, so the grade matches the neighbours.

Audio: unchanged (no audio edit).

Shot size note: the new frame is a little wider than r14l's (head about 1/7 of the frame height vs about 1/6), needed to show the wall in perspective with the door, switch and trolley.

## NEEDS HIS YES
`art/raw/bellD.png` (new key frame: new body pose and camera angle). All candidates on `bell-candidates.png`.
Small frames (my full-size check passed): `art/raw/eyeHalf.png`, `art/raw/eyeShut.png` (eyes only).

## Step 0
Re-rendered [2917, 2962) unchanged through the r14l chain (`build/render_b.py`, with s10's measured level offset): mean abs vs decoded r14l 2.38 (min 2.22, max 2.58), signed +0.16: codec level, reproduced.

## Rebuild
`build/render_b.py <outdir> 2917 2962 --fix` (needs `.venv-parler`), then
`ffmpeg -framerate 30 -start_number 2917 -i <outdir>/f%04d.png -frames:v 45 -c:v ffv1 -level 3 -pix_fmt yuv420p s10b-r14m-2917-2962.mkv`.
`build/bellfix.py` (plate override, blink, lamp), `chain.py`, `fmap.py`, `decode.sh`, `layout.py` (grey-box perspective ref),
`jobs_bell.py`, `jobs_bell2.py`, `jobs_blink.py` (Codex jobs), `sheets.py`. Codex inputs in `art/in`, outputs in `art/raw`.
