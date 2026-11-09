# Scene 4 shot 14, the cry: camera move on CRY2-CANVAS (director, 2026-11-09)

Supersedes the camera part of `DIRECTOR-CRY-MOVE.md`. Film = S4 local + 28.4 s; build in S4 local times.

## Units

- Plate: `build/s4-light/prep/CRY2-CANVAS.png`, 1317x2341. The original CRY2-BASE sits at **offset (188, 334)**, same
  scale (template match, residual 0.027), so the margin is 0.20 of the original on every side. Every eye, mouth and tear
  paste keeps its original coordinates plus (188, 334).
- **Z** = zoom relative to the full canvas (Z 1.00 = whole canvas = widest). Z 1.40 = exactly the old CRY2 framing.
  Crop = 1317/Z by 2341/Z px, centred on **(cx, cy) in canvas px**. Legal centre at zoom Z: cx 658.5/Z to
  1317 - 658.5/Z, cy 1170.5/Z to 2341 - 1170.5/Z (all values below are inside these limits).
- Landmarks (canvas px): eyes (588, 1013) and (800, 938); mouth (775, 1200); tears on the cheeks y 1050 to 1200; lamp
  (1038, 825); dark door x 1075 to 1300, y 190 to 1175.

## Keyframes

| Film (S4) | Beat | Z | Centre (cx, cy) | Face, skin / with hair |
|---|---|---|---|---|
| 52.75 (24.35) | Start, 5 frames before the cut out of the dip, so the move is already running | 1.00 | (658.5, 1170.5) | 34% / 43% |
| 58.2 (29.8) | After "bai.. bai.." (passes through here, no stop) | 1.146 | (676, 1179) | 39% / 49% |
| 62.8 (34.4) | **Peak**, as "..ta" starts, tears running | 1.40 | (700, 1190) | 48% / 60% |
| 63.4 (35.0) | Held through "..ta"; tears end 63.0; lids half 63.4 | 1.40 | (700, 1190) | 48% / 60% |
| 65.3 (36.9) | Pull-back ends (10-frame dissolve to END-WIDE starts 65.0) | 1.15 | (670, 1180) | 39% / 49% |

Peak framing (Z 1.40 at (700, 1190)): crop x 230 to 1170, y 354 to 2026. Eyes about 37% from the top, mouth about
50%, both tear lines mid-frame, the lamp and the edge of the dark door behind her at right, fist and nightdress in the
bottom 20%. It is the framing he already approved, never tighter.

## Curves (exact)

- **Push, 52.75 to 62.8:** u = (t - 52.75) / 10.05; p = smoothstep(u^1.35), smoothstep(v) = v*v*(3 - 2v).
  Z = exp(ln 1.40 * p) (log space, so the speed looks even); cx = 658.5 + 41.5 p; cy = 1170.5 + 19.5 p.
  Soft start, steady build, fastest during "Be..." (about 5%/s), eases out onto "..ta". The 58.2 row is what this
  formula gives on its own; it is not an extra keyframe.
- **Hold, 62.8 to 63.4:** nothing moves. The only stop is the word.
- **Pull-back, 63.4 to 65.3:** u = (t - 63.4) / 1.9; p = smoothstep(u); Z = exp(ln 1.40 + (ln 1.15 - ln 1.40) p);
  centre lerps (700, 1190) to (670, 1180). It starts on the lids and runs through the dissolve. END-WIDE keeps its own
  pull-back (1.08 to 1.02), so the camera leaves the room in one motion.
- **Drift:** only the 42 px right and 20 px down the centre travels with the push (it settles her eyes at 37% from
  the top and keeps the lamp in frame). No sideways wander, no shake, no rotation.

Visibility: 1.40x in 10 s (about 3.4%/s on average) against 1.045x in 12 s in film-NEW2. Clearly moving on a phone,
still one smooth breath of a move.

## Face-size range

Skin 34% to 48% to 39% (with hair 43% to 60% to 49%). The shot opens inside the half-frame rule, showing the room
(window, lamp, jug, the dark door), and passes it only for the word and the tears.

## Checks for the builder

- First frame at full size: the seam where the outpaint meets the original (at x 188 and 1129, y 334 and 2006) must
  not show.
- The patch masks move with the offset; check a mouth frame and a tear frame at Z 1.00 and Z 1.40.
- The bottom 20% holds only the nightdress, fist and blanket at every Z (the coordinator measured this).

## Door insert: no

Leave it out. The push is now the "something happening", and a cut at 58.4 would reset the build just before the
word. One unbroken push from her breaking face to "Be...ta" is the emotional shape, and the wide start already shows the
dark door behind her. Keep the insert in reserve only if the 12 s still feel like one picture after he sees this.
