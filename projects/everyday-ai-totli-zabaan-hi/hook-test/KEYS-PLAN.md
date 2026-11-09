# Hook keys plan: keys, breakdowns, in-betweens, timing (2026-11-02)

Method and vocabulary: `docs/research/keyframes-method.md`. Cuts and seconds: `board/konte.json`. Art done so far:
`ART-MAP.md` (all keys passed). 30 fps; a chart line `K1 2, b1 3` means drawing K1 for 2 frames, then b1 for 3.
Every moving part is its own layer (cel) over the cut's fixed plate; camera moves run on ones over plate plus layers;
drawings run on twos, threes on slow beats. Thresholds: slow beats move under 2 to 3 % of frame width per drawing;
other moves under half the part's width per drawing.

Status words: HAVE = passed key or usable cell; NEW = to draw; REDO = existing cell rejected.

## Camera (no drawings)

| Cut | Move | Curve |
|---|---|---|
| S1-01 aerial, 45 f | descend + push, 3 parallax layers (sky, far roofs, near roofs at about 0.3 / 0.6 / 1.0 speed) | ease-in, already moving on frame 0 |
| S1-02 window, 39 f | push into the window, dive through (room plate nested in the window) | constant speed, velocity matched to S1-01 at the hand-off |
| S1-03 land, first 15 f | push decelerates and stops as her hand catches his | ease-out over 15 f; the only stop |
| S1-04b, 33 f | very slow push toward her hand, scale 1.00 to 1.04 | ease-in-out |
| S1-04, 05, 06, 07, 08, 09 | fixed | none, no shake |

Through the A2 window the people are small: hold the S1-03a drawing; the camera move carries it (limited-animation
practice: a held drawing under a moving camera). No walk cycle.

## S1-03 the catch (1.2 s = 36 f), wide

Layers: her hand (crop: rail around his hand), his upper body and head (crop: his torso to the top of his head).
- K1 HAVE S1-03a: he mid-step, hand hanging at rail height; her hand lifted a little.
- c1 NEW her hand slides 2 to 3 cm along the rail toward his (anticipation: her wrist dips first, very small).
- c2 NEW her fingertips touch his index and middle fingers.
- c3 NEW her fingers half curled; his body checks: shoulders a hair back (the pull reaches him).
- c4 NEW curl closed (the contact key in all but name); his backpack swings forward (follow-through of the stop).
- c5 NEW backpack settles back; his head starts to turn down-back (eyes lead, head follows: breakdown on the arc).
- c6 NEW head turn favouring the end (two thirds of the way).
- K2 HAVE S1-03: stopped, glancing back at the hands.
- Chart: `K1 6, c1 3, c2 2, c3 2, c4 2, c5 3, c6 3, K2 15` (twos at the contact, threes on the turn, slow in).
- Drawings: 2 HAVE + 6 NEW = 8. Sheet A (4x2): c1 to c6 plus 2 spares, keys uploaded as the ends.

## S1-04 thumb stroke and the anticipation of the pull (1.0 s = 30 f), insert

- T0 HAVE S1-04: her thumb on the back of his index finger, at the knuckle-side end.
- T1 NEW thumb halfway along his fingers (on the arc, slightly lifted).
- T2 NEW thumb at the far end of the stroke.
- Strokes twice as a cycle, reusing T0 to T2 (anime reuse of drawings in a repeat).
- A1 NEW his wrist dips down-left a little (anticipation of the flick; her hand follows a few mm).
- F1 NEW his wrist halfway up-right, her limp hand lifting after it (overlap: her hand 1 drawing late).
- Then 04b-1 (his wrist up-right) starts S1-04b.
- Chart: `T0 6, T1 2, T2 3, T1 2, T0 3, T1 2, T2 3, T1 2, T0 2, A1 3, F1 2` = 30.
- Drawings: 1 HAVE + 4 NEW = 5. Sheet B (4x2, insert crop): T1, T2, A1, F1 plus alternates (F2 and others).

## S1-04b the pull, slight slow motion (1.1 s = 33 f)

About 65 % speed: the pull is about 22 f (0.73 s) on twos easing to threes, then an 11 f (0.37 s) hold.
- K1 HAVE 04b-1: wrist flicked up-right, his two fingers still in her curl.
- g2, g3 HAVE (slide-out grid cells 2, 3): fingers slide out, hers stretched with them.
- K2 HAVE 04b-2: only fingertips touch (the moment; held longest of the pull).
- r1, r2 REDO: the grid jumps between cells 3 and 4 (her hand snaps from a stretched grip to a curled lift). Two new
  drawings between those cells. Sheet C (2x2, insert crop): r1, r2, p3b (below), one alternate; each cell's two
  neighbour drawings are uploaded and named in the prompt.
- g5, g6, g7 HAVE (grid cells 5 to 7): his hand leaves up-right; her open curl sinks toward the rail.
- K3 HAVE 04b-3: her curled hand on the rail, his hand gone. Her hand settles with no bounce (she is weak).
- Chart: `K1 2, g2 2, g3 2, K2 3, r1 2, r2 3, g5 2, g6 3, g7 3, K3 11` (pull 22 f, last steps on threes = slow in;
  K3 holds 11 f).
- Drawings: 3 HAVE keys + 5 HAVE cells + 2 NEW = 10 (konte asked about 11).

## S1-05 palm turns, button taken (0.5 s = 15 f)

Palm-turn grid (cells p1 to p8) HAVE, pending alignment. Its own snap: p3 to p4 turns her hand from back-up to
palm-up in one step. Add one drawing p3b NEW (hand on its side, little finger down) on sheet C.
- Chart: `p2 2, p3 2, p3b 2, p4 2, p5 2, p6 2, K S1-05 3` = 15 (his hand enters in p5, pinches in p6).
- Check before use: the clip and handset in the cells must match S1-04's handset; if not, keep only the hand layers
  from the cells and the handset layer from the keys.
- Drawings: 1 HAVE key + 5 HAVE cells + 1 NEW = 7.

## S1-06 pressed into her palm (0.5 s = 15 f)

- K1 HAVE S1-05: handset pinched, lifted out of the clip.
- q1 NEW handset travels down toward her palm on a short arc, cord swinging behind it (follow-through).
- q2 NEW contact: handset touches her palm; her fingers give a little (overlap). The CLICK sound sits on this drawing.
- K2 HAVE S1-06: pressed flat, her fingers still open.
- q3 NEW cord swings back past rest; her fingertips settle a mm.
- Chart: `K1 2, q1 2, q2 2, K2 4, q3 2, K2 3` = 15.
- Drawings: 2 HAVE + 3 NEW = 5. Sheet D (2x2): q1, q2, q3 plus a spare.

## S1-07 Beta talks (3.0 s = 90 f)

- Body: S1-07 held (talking shots hold the body; ANN: low-motion talking scenes run on fours or more).
- Mouths HAVE: closed, slight, aa, o, placed by the audio with our lip-flap script; no mouth under 2 f.
- Blink: eyes-half and eyes-closed need NEW patches at the S1-07 head scale (the grid's blink cells are a different
  scale; try scaling them first, draw only if that fails). Chart: `half 2, closed 2, half 2`, once, in a pause.
- Exit to 07b on the last syllable: his head tilts to the phone, the flicking hand drops. h1 NEW (head a third down,
  hand starting to fall), h2 NEW (two thirds, hand passing the hip, favouring 07b). Chart: `h1 2, h2 3, 07b to end`.
- Drawings: 2 HAVE bodies + 4 HAVE mouths + 2 NEW eyes + 2 NEW transitions = 10. Sheet E (4x2): eyes-half,
  eyes-closed, h1, h2, plus 2 alternates of h1 and h2.

## S1-08 eyes drop, fingers close (1.0 s = 30 f)

Two layers with offset timing (overlapping action: eyes first, fingers 4 f later).
- Face: K HAVE 08a (looks up at him) held, e1 NEW (lids half down, irises lowering), e2 NEW (eyes almost down, head
  dips about 1 % of frame), K HAVE 08 face.
  Chart: `08a 8, e1 3, e2 3, 08 16`.
- Hand: 08a hand open with the handset, f1 NEW (fingers a third closed), f2 NEW (two thirds), 08 hand.
  Chart: `open 12, f1 3, f2 4, 08 11` (slow in, threes then fours: she is weak).
- Drawings: 2 HAVE + 4 NEW = 6.

## S1-09 half smile and a blink (2.1 s = 63 f)

- s1 NEW only her left mouth corner (picture-right) starts lifting; s2 NEW most of the way, cheek lifts a hair.
- Blink: half NEW (eyes half closed on the smile face), closed HAVE 09-blink.
- Chart: `08 9, s1 3, s2 4, 09 24, half 2, closed 3, half 2, 09 16` = 63. Nothing else moves: a held face is the beat.
- Drawings: 2 HAVE + 3 NEW = 5.
- Sheet F (4x2, Mummy face crop): e1, e2, s1, s2, half-blink, plus 3 alternates. Sheet G (2x2, her hand crop): f1, f2,
  2 alternates.

## Totals

| Cut | HAVE | NEW | On screen |
|---|---|---|---|
| S1-03 catch | 2 | 6 | 8 |
| S1-04 thumb + anticipation | 1 | 4 | 5 |
| S1-04b pull | 8 | 2 | 10 |
| S1-05 palm turn + take | 6 | 1 | 7 |
| S1-06 press | 2 | 3 | 5 |
| S1-07 Beta | 6 | 4 | 10 |
| S1-08 eyes + fingers | 2 | 4 | 6 |
| S1-09 smile + blink | 2 | 3 | 5 |
| **Hook** | **29** | **27** | **56** |

ChatGPT images: 7 sheets (A, B, E, F at 4x2; C, D, G at 2x2), plus about 2 to 3 redo sheets expected (about 30 %
of sheets have needed a redo so far). Camera cuts S1-01 and S1-02 use 0 drawings.

Order: C first (it unblocks the two grids we already have), then A, B, D in parallel tabs, then E, F, G. After
each sheet: align, assemble that cut, run the frame-difference QA in the method doc, strip-check hands at 2x, and
only then the next sheet.
