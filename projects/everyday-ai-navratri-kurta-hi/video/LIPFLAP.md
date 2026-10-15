# Lip flap (talking mouths), reel five

Four mouth drawings per talking panel (closed, slightly open, open, wide) swapped per frame from the beat's loudness
(`scripts/lipflap.py <beat.wav>`, 30 fps). Mouth files: `assets/img/s1/mouths/<panel>/mouth0..3.png` (RGBA, face-box
size, placed at the face box). Beat wavs: `media/voice/beats/` (01 cut from `media/voice/s1-voice.wav` at 5.613 s; 02-papa-dono copied from the v6 assembly).

**Mummy's panel (c3-mummyA) shows a hint of teeth when bare: ALWAYS draw a mouth layer over it, mouth0 (closed smile)
at opacity 1 from her first frame, also in any non-talking use.**

## Positions (cam space, panel laid out at its cover size inside the 1080x1920 `.cam`)

| Panel | Panel px | Panel img in cam | Face box (panel px, box.json) | Mouth left | top | size | Beat, t0 (scene s) |
|---|---|---|---|---|---|---|---|
| p2-mummy = c3-mummyA-hd | 1440x2549 | left -2.3, top 0, 1084.6x1920 (scale 0.7532) | 800,990 size 520 | 600.3 | 745.7 | 391.7 | 01-ekdum-fit, OP (2.727) |
| p3-beta = c3-betaA-hd (curtain fixed) | 1440x2592 | left 0, top -12, 1080x1944 (scale 0.75) | 490,560 size 380 | 367.5 | 408.0 | 285.0 | 02-papa-dono, OP + 5.613 (8.34) |

Markup and the `lipflap()` helper: see `compositions/s1-reveal.html` (BEGIN/END lipflap markers; mouths inside the same
`.cam` as the panel so the push moves both).

## States per beat (0 closed, 1 slightly open, 2 open, 3 wide)

- `01-ekdum-fit`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 3, 3, 2, 2, 0, 0, 0, 0, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 2, 2, 1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 3, 3, 3, 3, 3, 3, 2, 2, 1, 1, 3, 3, 3, 3, 0, 0, 2, 2, 3, 3, 3, 3, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]`
- `02-papa-dono` (v6.5, from `media/voice/v6/final/02-papa-dono.wav`): `[0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 0, 0, 0, 0, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 3, 3, 3, 3, 3, 3, 1, 1, 0, 0, 3, 3, 2, 2, 0, 0, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 2, 2, 3, 3, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 2, 2, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0]` (the old `02-kisko` line is retired)
