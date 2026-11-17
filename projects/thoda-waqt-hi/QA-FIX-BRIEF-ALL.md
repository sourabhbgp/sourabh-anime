# Brief: fix ALL remaining QA items in Scenes 1-5 (3 workers in parallel). Never call the advisor. Do not commit.
Sourabh (22:4x): "fix all the QA, whatever QA is reporting." Report: `anim/JOIN/QA-S1-S5.md` (every row: time, proof
path under `anim/JOIN/work/qa15/`, exact fix; its last section lists what is DONE already). Build each scene from its
LATEST final, keep the old file, write a new version:
  S1 v11 -> v12 (`anim/S1/`), S2 v13 -> v14 (`anim/S2/`), S3 v5d -> v5e (`anim/S3/`), S4 v4 -> v5 (`anim/S4/`),
  S5 v5 -> v6 (`anim/S5/`). The six B1-B6 cuts were spliced by worker qafix (`anim/JOIN/work/qafix/`, how it did it):
  keep them in your new version.
Your items (film times; map to the scene clock with `anim/JOIN/plan-s5-24.json` / JOINS.md):
- worker "qa1" = Scene 1: B7 (S1-07t hands flat on the thighs as in S1-08ga: a Codex in-place edit of the hands only),
  A2 (+3 dB ride on the girl's first line 0.35-2.4 in the S1 mix, re-limit), S1 (3.71-3.83 small head in the big face:
  hard cut or 2-frame blend), S2 (14.54-14.75 brow swap: hard swap), S3 (17.10-18.51 umbrella/skirt under the right UI:
  reframe ~150 px left), S4 (19.17-19.50 his feet blend into her skirt/boot), S5 (21.08-21.21 ghost fingers: hard swap
  at 21.30 or a half-closed drawing 3 frames), S6 (21.95 fist then loose hand: show the release), S7 (23.54 double head:
  hard cut), S8 (30.37-32.60 tear on his hand reads as an amber bead: repaint as clear water), N1 (30.75 one half-curled
  in-between), N2 (36.458 start S2's pull-out on the match cut: coordinate the S2 side with qa23 by file note), A5
  (optional -2 dB high shelf >8 kHz on the S1 rain bed).
- worker "qa23" = Scenes 2+3: S9 (45.0-47.5 eye under the right UI: start the zoom wider), S10 (52.96-53.33 big face over
  the two-shot: hard cut on the bed creak or 3 frames), S11 (58.21 her hands jump: one in-between), A3 ("nahi?" -2 dB),
  N3 (his face in S2 shots 6-7: inner brows up, wet lids: features only), N4 (re-encode with x264 scenecut=0), N2 (the
  S2 side), S12 (S3 hand pose on the window bar: edit S3-01b hand area), S13 (thali + near hand in the caption zone:
  re-crop), S14 (her arms/sari vanish in one frame: slide out over 6.04-6.55), S15 (plate clink on a still: 3-4 frame
  settle), S16 (phone glow in the bottom zone: end the push higher), S17 (S3-08 friend A: open laughing eyes, features
  only), B9 (quilt colour: repaint S3-11 and S3-10 top-left quilt grey-white, night grade on), S18 (fist tightens on the
  blanket sound: 2 in-betweens), N5 (see S3b/FINDINGS.md: the small smile, the tear, the double in 07c>08, the scooter
  in the caption band: fix what is clean to fix).
- worker "qa45" = Scenes 4+5: S19 (title readable >= 1.2 s, same scene length) + N6 (title ~15 px left), B10 (S5-01
  friend B's hand empty on his thigh: Codex edit), N7 (2-3 head-turn frames for him in S5-01/02; slight mouth on the
  dips of "kya chal raha hai"), N8 (S5 soft cuts 4-5 frames, no face over a different face).
Rules: eyes open; heads locked when only features change; hands at full size; audio unchanged except the named items
(null-test the rest); scene lengths unchanged; every Codex art change shown as before/after on
`anim/JOIN/qafix-all.html` (:8771) with the item id. RENDER LOCK: before any heavy render, wait while
`anim/RENDER.lock` exists, then create it, render, delete it (the 16 GB Mac; builder build67b also renders).
When your scene(s) are done: write `anim/JOIN/QAFIX-<worker>.md` (item by item: done / how / proof, or why not) and
report in 2 lines. The orchestrator rebuilds the S1-S5 join and re-runs QA after all three.
