# G1 (night verandah row): S1-03, S1-04, S1-05, S1-14, S1-15, S1-16, S1-22

Masters TOP-N, P2-N, SIDE-N, unchanged. All seven rendered to `render/cuts/<cut>.mp4`: 1920x1080, 24 fps, silent, exact
lengths. NOT yet through the independent checker. Self-check: every frame of every render measured for frame-to-frame
steps (`prod/cuts/G1/rcheck.py`: no identical neighbours, the only big steps are the drawn swaps); swap frames and 1:1
crops looked at by eye (`prod/cuts/<cut>/check/`). I did not look at all 492 frames one by one at full size.

Shared code: `video/s1-prod/_g1/` (comp builder and template, after the S1-06 pilot), `prod/cuts/G1/g1lib.py`
(register, tone match, matte by low-frequency difference, 2x upscale), `top_common.py`, `bases.py`, `rcheck.py`.
Run asset scripts with `uv run -q --with numpy --with pillow --with scipy python <script>` from the project folder.

## Images (Codex): 31 made, 2 rejected. Quota 6.0% before, 8.0% after
| Image | Use |
|---|---|
| `G1/TOP-PL` | TOP-N + both hot plates. Only the two plate discs are pasted on the master |
| `G1/TOP-PRE` | His plate as she sets it, before the turn (S1-03 end state) |
| `G1/TOP-COLD` | Both plates cold (S1-16) |
| `G1/TOP-SEAT` | Amma seated, seen from above: the ONE base drawing for the TOP camera |
| `S1-05/w1, w2, w3` | Arms only, edits of TOP-SEAT (also used backwards in S1-16) |
| `S1-16/g3, g4, g5` | Grip, lift, bring to her: edits of the seated drawing with cold food |
| `S1-03/K1, a1, a2, c, K2, d1, d2, K3, e1, K4` | 10 poses. K4 drawn first; the other 9 are in-place edits on the right state with K4 attached for her look |
| `S1-04/K1, A, B, C, K2, L0, L1, L2` | Hands and the turning plate, in-place edits of P2-N |
| `S1-15/P2-COLD` | Cold food, only the thali ellipse is pasted |
| Rejected (in `old/`) | S1-03 K4 r1: the model enlarged her mat. S1-04 K2 r1: the lota was redrawn under her arm. Both fixed on the first retry by wording |

LOOK-A-face and the AMMA colour sheet were attached to every image with any part of her. S1-14 needed no image.

## Per cut
| Cut | Len | Camera | Method per moving part | Timings (frames) |
|---|---|---|---|---|
| S1-03 | 4.0 s, 96 f | Locked, 2 degree whole-picture turn (-1 to +1), base zoom 1.035 | KEY. 10 Amma drawings (with the plate in her hands) over TOP-N. A set plate is a fixed disc under her. Steam starts as each plate lands | K1 0, a1 8, a2 14, c 20 (plate 1 down, 0.83 s), K2 30, d1 42, d2 49, K3 55, e1 62, K4 69 (plate 2 down, 2.88 s), hold to 95 |
| S1-04 | 3.5 s, 84 f | Push 1.00 to 1.08, flat | KEY. Hands over P2-N. During the turn the whole thali comes from the drawing through one fixed ellipse; after it the food is the master's. 3 steam sprites, moth shadow, dust | K1 0, A 16, B 22, C 28, K2 34, L0 48, L1 52 (finger on the lota lip), L2 60, plate alone 64 to 83 (0.83 s) |
| S1-05 | 2.5 s, 60 f | Push 1.035 to 1.135 with the 2 degree turn | KEY. w1 0, w2 5, w3 10, seated base from 14 (1.9 s hold). Steam on both, moth shadow over his mat, breath | as left |
| S1-14 | 2.5 s, 60 f | Flat, pull 1.05 to 1.00 | The pilot's KEY-B drawing (head bowed, hands in lap), same matte and cheek paint-out as the pilot. Breath, one thin steam thread per plate, glow, dust. No moths | one hold |
| S1-15 | 2.5 s, 60 f | Creep 1.00 to 1.03, flat | CAM. Cold food melts in through one fixed ellipse, frames 19 to 43. Steam thread dies by 1.45 s | thin steam 0.8 s, dissolve 1.0 s, cold 0.7 s |
| S1-16 | 2.5 s, 60 f | Pull 1.10 to 1.00 | KEY. Seated base 0 to 23, then w3 24, w2 28, w1 32, g3 36 (grip), g4 44, g5 50. No steam | 7 drawings in 1.5 s |
| S1-22 | 2.0 s, 48 f | Push 1.00 to 1.05, flat | CAM. The S1-15 cold state as one picture, dust only | one hold |

## Decisions I made (say if wrong)
- **No post parallax on P2** (S1-04, S1-15, S1-22). The post stands behind the plate on the same floor; the pilot note
  allows parallax only for a real foreground object. No bamboo or neem sprays: none are drawn and the scene has no wind.
- **Transitions are the assembly's.** The 12 f dissolves into S1-14 and S1-15 are not baked in.
- **S1-14 pulls 1.05 to 1.00**, not 1.10: the pilot note says slow, and 1.10 over 2.5 s is four times the pilot's speed.
- **Her whole figure is in the TOP frame** (the board showed only knees). The approved masters put her mat fully in
  frame, and SIDE-N seats her on it beside her plate.
- **Plate layout fixed in TOP:** hers at the left end of her mat (wall half), his below the lota. His food follows P2-N.

## Open issues
1. **S1-03 steps.** 10 drawings over 2.9 s of action, 6 to 12 frames each, not twos. Her size and kneeling spot differ a
   little between drawings; I placed each whole drawing layer 4 to 47 px so her feet hold one spot, but it will not be
   as steady as one base drawing. Saree print differs between drawings. This is the cut most likely to need more work.
2. **S1-03 staging.** She kneels on the bare cement in front of her mat (so her arms pass her own plate). K1 already
   has plate 1 near its place, so the first second is a short move down, not a carry.
3. **S1-04 hands barely move in the turn.** The food goes round in 3 in-betweens under still fingers. The lota does not
   shift; the fingertip only touches its lip. Forearms enter from the right edge as on the board, though by the floor
   plan she is behind the camera.
4. **S1-16** brings the plate to her knees, more than "a finger's width". S1-05 and S1-16: the flower print on her lap
   changes between the hand drawings (14 and 26 frames of motion).
5. **Master mismatches I did not touch:** SIDE-N draws his roti on the other side from P2-N; TOP plates have one folded
   roti, P2-N two; the TOP lota is large against the plates.
6. Top-view steam uses the side-view kit sprites (drifting toward the wall); his plate's steam passes over the lota.
7. S1-22 has only the push and dust for life (2 s).

# Fix round 1 (after `prod/cuts/check-G1.md`: S1-03, S1-04, S1-05, S1-16 failed)

This section replaces everything above for those four cuts. S1-14, S1-15, S1-22 passed and are untouched.
All four re-rendered at the same lengths (96, 84, 60, 60 frames). NOT yet re-checked by the independent checker.
Self-check: every frame measured for its step to the next (only the drawn swaps are big, no identical neighbours);
swap frames and 1:1 crops looked at by eye. Not every frame opened at full size.

## What changed, per orchestrator decision
| Decision | What was done |
|---|---|
| (a) ONE base drawing, on her mat, at her seat | `G1/r2/TOP-KNEEL.png`: she kneels on her heels on the door half of her mat, bent forward, hands on her thighs. Cut to her outline and placed 36 px toward the door (whole figure) so her knees clear her plate. This body, saree and print are the same pixels in every frame of S1-03, S1-05 and S1-16 |
| (a) Only arms and plates change | 17 arm drawings (`G1/r2/<pose>.png`). Each is an in-place edit of an INPUT picture I composed (`in-<pose>.png`): the base body with the plates of that moment already pasted in at their spot. The model was asked for arms only; it kept body and plates |
| (a) Both plates one size | Plates are sprites cut once from TOP-PL / TOP-PRE / TOP-COLD (radius 104 px). A held plate is that sprite; a set plate is the fixed disc of the same drawing at the same size |
| (a) His plate never on bare cement | From frame 0 he is held at her left knee, over her mat, with a soft offset shadow, until both hands carry it over the mats to his place |
| (b) S1-05 and S1-16 open on the same base | Yes. S1-05: hands come back from his plate (w1, w2, w3), then the base. S1-16: base, then w3, h1, g3, g4, g5 |
| (c) Matte = figure outline only | Body: outline of the base drawing. Arms: a second pass per drawing where the model returns the arms alone on flat magenta (`chroma/`); used ONLY as the alpha, colours come from the drawing. Nothing of the mat is in any layer |
| (c) Shadows as multiply layers | Per drawing one shadow map (white = none), `mix-blend-mode: multiply` straight on the picture, under the figure. Low-frequency only, so the master's weave and rope edge show through |
| (d) S1-04 lower hand exit | The lower hand after the turn is ONE drawn layer (L0's lower hand) sliding out to the right edge over frames 48 to 60. L0, L1, L2 now give the upper hand only |

## Checker rows
| # | Fix |
|---|---|
| 1, 2 | One registered body: nothing but arms and plates moves. No size change, no print change |
| 3 | Plate sprites at one size; the set disc is the same drawing at the same size and lands where the last held frame put it (a2 holds it 8 px from its place) |
| 4, 6, 9, 13 | No mat pixels in any layer; shadows multiply over the master |
| 5 | His plate held at her knee over her mat, then carried over the mats |
| 7 | Lower hand slides out as one layer |
| 8 | S1-03 ends and S1-05 opens on the same kneeling body on her mat |
| 10, 14 | Arms come whole from the arms-only mask; no clipping edge |
| 11, 15 | Body is the base in every frame; only arm regions come from the pose drawings |
| 12 | Steam is short and upright over each plate and ends below the lota |

## Timings (frames), unchanged from round one unless said
- S1-03: K1 0, a1 8, a2 14, c 20 (her plate down), K2 30, d1 42, d2 49, K3 55, e1 62, K4 69 (his plate down), hold to 95.
- S1-04: K1 0, A 16, B 22, C 28, K2 34, upper hand L0 48, L1 52, L2 60, gone 64; lower hand slides out 48 to 60.
- S1-05: w1 0, w2 5, w3 10, base 14.
- S1-16: base 0, w3 24, h1 28, g3 34, g4 42 (plate lifted), g5 48.

## Images this round: 44 kept, quota 8.0% to 10.0%
1 base, 17 arm drawings, 26 arms-only masks (18 TOP, 8 S1-04). The laptop slept mid-batch: two calls hung, and the
re-run redrew 10 masks that already existed and threw them away (the tool does not skip existing outputs before
calling). No drawing needed a retry. Round-one drawings of S1-03, S1-05, S1-16 and their scripts are deleted.

## Things I tried that failed
- Colour-ratio matte (shadow keeps hue, figure does not): skin and the lit mat are nearly the same colour, and deep
  shadow on smooth cement read as figure. Replaced by the arms-only mask pass.
- Arms pasted on the base without their sleeves: on far reaches the pose's torso leans, so the arm ended in a flat cut
  short of the base sleeve. Fixed by carrying the pose's maroon sleeve with the arm.
- Leaning the steam sprite to clear the lota: read as a squiggle. Replaced by short upright steam.

## Open issues
1. **Her torso does not lean.** The body is one drawing, so on the long reach to his plate (e1, K4, S1-05 w1) only the
   arms stretch. The arms are long there and the lower sleeve edge is a little ragged at 1:1.
2. **S1-03 still steps:** 10 arm drawings, 6 to 12 frames each. Steady now, but not on twos.
3. **Her right arm crosses the lower edge of her own plate** while carrying his (d2, K3, e1, K4). It is above the plate, not touching.
4. **Plates crowd her knees in S1-03** (both held close in front of her at the start). Her plate is carried only a
   short way before it lands.
5. **The lap where her resting hands were** is filled from one drawing (K4) in every arm pose: constant, but slightly softer than the cloth around it.
6. **S1-16 lift is small** now (plate up and about 40 px toward her), closer to the plan's "finger's width".
7. **S1-04:** hands still hold almost still while the food turns (not flagged by the checker; no new drawings made).
   The lower hand's first frame after the turn (f48) is still a drawn jump of about 100 px from grip to open hand before it slides.
8. S1-05 and S1-16 now show her kneeling on her heels, while S1-14 (SIDE, approved pilot drawing) shows her cross-legged.

# Fix round 2 (after the re-check in `prod/cuts/check-G1.md`: R1, R2, R3)

S1-03, S1-04, S1-05, S1-16 re-rendered at the same lengths (96, 84, 60, 60 frames). NOT yet re-checked by the
independent checker. Self-check as before: every frame measured for its step to the next (only drawn swaps are big, no
identical neighbours); 20 frames of the three top shots and the S1-04 exit frames looked at, and every pose at 1:1.

| Row | Fix |
|---|---|
| R1 stretched arms (S1-03 e1, K4; S1-05 w1) | A SECOND base drawing, `G1/r3/TOP-LEAN.png`: an in-place edit of the kneeling base, the same woman and saree leaning forward from the hips, knees and feet where they were, head short of her own plate. e1, K4 and w1 are redrawn as arm edits of it (`G1/r3/e1, K4, w1.png`), arms at normal length. The body under those three is the lean drawing with its resting hands removed (`TOP-LEAN-noarms.png`, an in-place edit), cut with a whole-figure mask from the model. All other poses stay on the upright base |
| R2 upper hand vanishes (S1-04 f64) | The upper hand now leaves as ONE drawn layer (L2's hand) sliding out past the right edge over frames 58 to 65, as the lower hand does. Fingertip on the lota is now frames 52 to 57. The plate alone holds from frame 66 (0.75 s, was 0.83) |
| R3 hole in g4's sleeve (S1-16) | Cause found: the base's arm mask spilled onto her maroon sleeve, so the lap fill replaced a bit of sleeve with mat. The lap fill is now kept off the sleeve. Also widened the sleeve colour range (its darkest shade was missed) and filled gaps between sleeve and body in every pose |

## Timings changed
- S1-03: body swaps upright to lean at e1 (f62) and stays lean to the end. Other timings as in fix round 1.
- S1-04: L1 52 to 57, upper hand slides out 58 to 65, plate alone from 66.
- S1-05: w1 (f0 to f4) is on the lean body, then w2 on the upright base: she sits back as her hands come home.

## Images this round: 11 made, 1 rejected. Quota 10.0% to 11.0%
Lean base x2 (first one leaned so far her head covered her own plate: rejected, kept as `TOP-LEAN-r1-head-over-plate.png`),
3 arm drawings, 3 arm masks, 1 whole-figure mask, 1 hands-removed lean body, 1 lean arm mask (made, then not needed, deleted).

## Open issues
1. **Two body drawings now.** The lean body is a separate drawing of the same woman: the pallu border and lap flowers
   sit differently on it than on the upright base (it is a different pose). The swap happens once in S1-03 (f62) and
   once in S1-05 (f5), as a pose change.
2. **Lean sleeves:** on e1, K4 and w1 the two maroon sleeves reach out from under her chest as short cuffs; where the
   pose leaned a little past the lean base I bridged the join with the pose drawing's own pixels (a few px, at 1:1).
3. S1-03 still steps (10 arm drawings, 6 to 12 frames each). Her right arm still crosses the lower edge of her own plate while carrying his.
4. S1-04: hands nearly still while the food turns; the lower hand's f48 jump of about 100 px before its slide. Not flagged; unchanged.
5. S1-05 and S1-16 show her on her heels, S1-14 (SIDE) cross-legged. Unchanged.

# Fix round 3 (after "Re-check 2" in `prod/cuts/check-G1.md`: R4 extra sleeve, R5 cuff edges and smear)

Method switched for the three lean frames only, as the orchestrator decided: NO separate arm layer.
S1-03 and S1-05 re-rendered at the same lengths (96, 60 frames). S1-04 and S1-16 passed and are untouched.
NOT yet re-checked by the independent checker. Self-check: every frame measured for its step to the next (only drawn
swaps are big, no identical neighbours); the lean frames and their neighbours looked at 1:1 (S1-03 f61, 65, 84, 95; S1-05 f2, 7).

| Frames | Now |
|---|---|
| S1-03 K4 (f69 to f95) | ONE whole-figure drawing: `G1/r3/K4.png`, the in-place edit of the lean base made in round 2 (body, both arms, hands, drawn together). Pasted whole with ONE mask (`G1/r4/fig-K4.png`, the model's whole-figure cut-out) |
| S1-03 e1 (f62 to f68) | ONE whole-figure drawing, `G1/r4/e1.png`: an in-place edit of the K4 picture, forearms and hands only, holding his plate just short of its place. Own whole-figure mask. The plate is the same sprite, under her hands |
| S1-05 w1 (f0 to f4) | ONE whole-figure drawing, `G1/r4/w1.png`: an in-place edit of the K4 picture, hands just let go. Own whole-figure mask |

- R4 (three sleeves): gone. Each of the three is one drawing with two arms and two sleeves; nothing is joined.
- R5 (stair-step cuff, smear): gone with the arm layer and its sleeve bridging. The only matte is the figure outline.
- e1 and w1 are edits of K4 rather than of the bare lean base, so the three share one body and saree: inside the
  figure, right of the arms, they differ from K4 by a mean of 4 to 5 levels of 255.
- The lean frames no longer use `TOP-LEAN-noarms`, the arm masks or `r3/lean.py`: deleted.

Build order now: `G1/r2/assemble.py` (all upright poses), then `G1/r4/whole.py assemble` (overwrites e1, K4, w1).

## Images this round: 5, none rejected. Quota stays at 11.0%
3 whole-figure masks (K4, e1, w1) and 2 drawings (e1, w1).

## Open issues
1. Two bodies remain by design: the upright base and the lean figure. The body changes once in S1-03 (f62) and once
   in S1-05 (f5), in one frame, with no in-between (the checker's "seen, not counted").
2. The lean figure's pallu border and flowers sit differently from the upright base (a different pose, a different drawing).
3. S1-03 still steps (10 drawings, 6 to 12 frames each); her right arm crosses the lower edge of her own plate while
   carrying his. S1-04, S1-16 and the cross-legged S1-14 notes are unchanged.

# Fix round 4 (after "Re-check 3" in `prod/cuts/check-G1.md`: R6 lower foot half transparent)

No new image. S1-03 and S1-05 re-rendered at the same lengths (96, 60 frames). NOT yet re-checked by the independent checker.
Self-check: every frame measured for its step to the next (only drawn swaps are big, no identical neighbours); the feet
looked at 1:1 across both swaps (S1-03 f61, 62, 69, 95; S1-05 f0, 4, 5): both feet whole and opaque on every one.

- **Cause was in the pixels, not only the mask.** The K4 lean drawing itself has a ghosted lower foot: my round-2 input
  showed a half-transparent foot and the model drew what it saw; e1 and w1 inherited it as edits of K4. Filling the
  mask alone would still have shown mat through the foot.
- **Fix (`G1/r4/whole.py`, `feet()`):** her knees and feet do not move between the upright base and the lean pose, so
  on the three lean frames BOTH feet are taken from the base drawing (`TOP-KNEEL`): its own pixels and its own outline,
  in the feet box only (about 4,300 px at 1x). The whole-figure masks are filled there with the same outline.
- The feet are therefore the same pixels on the upright and the lean frames: nothing changes at the foot when the body swaps.

Open issues: unchanged from fix round 3.
