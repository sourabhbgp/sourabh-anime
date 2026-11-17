# S7-01 kitchen P1 > P2 > P3, video model (worker kvid, 2026-11-17)

- Model: AniSora V3.2 (Wan 2.2 i2v-A14B, 8 steps), first/last frame, 33 frames @16 fps, 960x960 from crop (150,500)-(1014,1364)
  of the 1080x1920 finals (both heads, arms, kadhai, counter top). Prompt spells the set + physics (kitchen/prep_kitchen.py).
- GPU: **H100 only**, 4 parallel containers (reach x2, bite x2; seeds 4096, 777), ~200-230 s each, wall 4 min.
  **Cost $1.11** (Modal). Mouth states: 10 Codex edits (faces/raw, 108 s, weekly Codex 46%).

## Verdict: reach s4096 + bite s4096 picked (exported)
- One RIGHT hand reach > pinch > tap > bite; potato stays in the right hand; ladle always in her right hand; her left
  hand flat on the counter, his left lowers onto the counter top. 777 reach dawdles (hand at his chest) and 777 bite
  tilts her head more.
- Faces: the plates' own (head-tracked paste, faces.py method), never the model's. Lip charts: "Dho liye!" on P1 him
  (v2 chart 9.375-10.21), "Chal hat!" on P2/P3 her (v2 option A chart 11.0-12.04 smile). P3 his open bite mouth = the laugh from 12.3.
- Timing: P1 holds 9.0-10.37; reach 10.375-10.917 (tap lands on 10.9); P2 hold; bite 11.04-11.71 (lips on 11.7); P3 to 12.6.

## Fixes round 2 (orchestrator 20:5x, compositing only, no new GPU)
1. **One room.** P2 is drawn about 8% closer than P1 (align.py: P2 s 0.92, t (52, 44) px; P3 s 0.995, t (0, 8)). P2/P3
   and the model drawings (camera lerped between their ends) are warped onto P1's camera; every frame is P1's own room
   outside a fixed action zone (people, stove, reach corridor). Above the window sill the zone is only the heads (hair +
   face matte, current and P1's), so the window, the towels and her shelf are P1's pixels in all 39 drawings.
2. **His face mid-reach / mid-bite.** Reach drawings 6-10 (10.625-10.875): the model turns his head away toward the kadhai,
   no plate face fits, so his WHOLE head (hair + face) is P2's at P2's place (a head-only cut on the action). Bite: his
   face stays P2's (P3's face carries the potato at his lips: it doubled the potato); drawings 6-8 with weak tracking
   take the place interpolated between the good neighbours.
3. **Mouth edges.** Codex mouth pixels only inside the plate's face (skin component, 3 px off the jaw line), tone
   matched on the edge: no jaw smear, no blurred window sill beside his face.

## Face source per drawing (no model face anywhere, checked at full size)
| drawing | t | what | his face | her face |
|---|---|---|---|---|
| kitchen-00.png | 9.000 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-01.png | 9.375 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-02.png | 9.458 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-03.png | 9.583 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-04.png | 9.625 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-05.png | 9.708 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-06.png | 9.833 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-07.png | 9.958 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-08.png | 10.125 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-09.png | 10.208 | P1 | P1 plate face + Codex mouth (Dho liye chart) | P1 plate face |
| kitchen-10.png | 10.417 | reach-1 | P1 features, head-tracked | P1 features, head-tracked |
| kitchen-11.png | 10.458 | reach-2 | P1 features, head-tracked | P1 features, head-tracked |
| kitchen-12.png | 10.542 | reach-3 | P1 features, head-tracked | P1 features, head-tracked |
| kitchen-13.png | 10.583 | reach-4 | P1 features, head-tracked | P1 features, head-tracked |
| kitchen-14.png | 10.625 | reach-5 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked (weak match: neighbour's place) |
| kitchen-15.png | 10.667 | reach-6 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked (weak match: neighbour's place) |
| kitchen-16.png | 10.708 | reach-7 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked (weak match: neighbour's place) |
| kitchen-17.png | 10.750 | reach-8 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked (weak match: neighbour's place) |
| kitchen-18.png | 10.833 | reach-9 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked |
| kitchen-19.png | 10.875 | reach-10 | P2 WHOLE head (hair+face) at P2's place | P2 features, head-tracked |
| kitchen-20.png | 10.917 | P2 | P2 plate face | P2 plate face + Codex mouth (Chal hat chart) |
| kitchen-21.png | 11.000 | P2 | P2 plate face | P2 plate face + Codex mouth (Chal hat chart) |
| kitchen-22.png | 11.083 | bite-1 | P2 features, head-tracked | P2 features + Chal hat mouth |
| kitchen-23.png | 11.125 | bite-1 | P2 features, head-tracked | P2 features + Chal hat mouth |
| kitchen-24.png | 11.167 | bite-2 | P2 features, head-tracked | P2 features + Chal hat mouth |
| kitchen-25.png | 11.208 | bite-3 | P2 features, head-tracked | P2 features + Chal hat mouth |
| kitchen-26.png | 11.292 | bite-4 | P2 features, head-tracked | P2 features + Chal hat mouth |
| kitchen-27.png | 11.333 | bite-5 | P2 features, head-tracked | P3 features + Chal hat mouth |
| kitchen-28.png | 11.375 | bite-5 | P2 features, head-tracked | P3 features + Chal hat mouth |
| kitchen-29.png | 11.417 | bite-6 | P2 features, place interpolated (head turns) | P3 features + Chal hat mouth (weak match: neighbour's place) |
| kitchen-30.png | 11.458 | bite-7 | P2 features, place interpolated (head turns) | P3 features + Chal hat mouth (weak match: neighbour's place) |
| kitchen-31.png | 11.542 | bite-8 | P2 features, place interpolated (head turns) | P3 features + Chal hat mouth (weak match: neighbour's place) |
| kitchen-32.png | 11.583 | bite-9 | P2 features, head-tracked | P3 features + Chal hat mouth |
| kitchen-33.png | 11.625 | bite-9 | P2 features, head-tracked | P3 features + Chal hat mouth |
| kitchen-34.png | 11.667 | bite-10 | P2 features, head-tracked | P3 features + Chal hat mouth |
| kitchen-35.png | 11.708 | P3 | P3 plate face (open bite = laugh) | P3 plate face + Codex mouth (Chal hat chart) |
| kitchen-36.png | 11.833 | P3 | P3 plate face (open bite = laugh) | P3 plate face + Codex mouth (Chal hat chart) |
| kitchen-37.png | 11.875 | P3 | P3 plate face (open bite = laugh) | P3 plate face + Codex mouth (Chal hat chart) |
| kitchen-38.png | 12.083 | P3 | P3 plate face (open bite = laugh) | P3 plate face + Codex mouth (Chal hat chart) |

## Still visible (small)
- Bite 11.04-11.45: her hair outline is the model's (a few loose strands move); her face is P2's.
- The right side of the compare has no builder flame/steam/bulb layers.

## Delivered
- `frames/` kitchen-00..38.png (round 2) (941x1672, builder size) + chart.json (window 9.0-12.6, one drawing per change).
- `hook.py`: new "kitchen" track: replaces every S7-01 plate (S7-01a/b, IB:reach*, IB:bite*, P1-P3) inside 9.0-12.6
  and switches the builder's faces off there. Use `hook.install(B, only=["kitchen"])` (+ "walk"). The builder's
  FLAME_BOX/STEAM for S7-01a are at old-plate positions: recheck against P1-P3.
- `compare-kitchen.mp4` (+ `-phone.mp4`) (round 2), `sheet-12fps.png` (9.2-12.6, the crop), `align.py`, `kcomp.py` (composite), `prep_kitchen.py`, `faces/` (crops, jobs, states), raw/ clips.
- Not rendered: the full scene or film. Nothing committed. P4-P6 untouched.

## aligned (worker kalign, 2026-11-17 21:1x): the Scene 3 handover method on registered plates
Sourabh rejected round 2 ("Frames are not aligned"). Rebuilt with anim/S3/handover-video's method, nothing from round 2 reused.
1. **Register** (`register.py` ORB + ECC affine, then `reg_h.py` ECC homography on the room, people/stove masked; `work/reg.json`):
   P2 was drawn ~1.5% narrower and ~7.5% shorter than P1 (non-uniform), P3 similar; room error 18.3 > 11.0 (P2),
   16.2 > 11.1 (P3). Saved `kitchen/frames/P2-reg.png`, `P3-reg.png` (edge wedge replicated, P1's lamp), flicker GIF
   `work/reg-flicker.gif`, diffs `work/reg-diff.png`. In the frames the ceiling band (above the heads) and the floor band
   (below the feet) are P1's own pixels in all 32 drawings (they differed only in texture: lamp glow, tiles); room above
   the heads / floor vs P1: 0.01 / 0.1 mean on every drawing.
2. **Clips** (`prep_align.py`, `run-aligned.json`): crop (170,640)-(890,1600) of the 1080 plates = his head (he leans
   forward in P2) down to his FEET (round 2's crop cut his thighs: that was the seam), arms, kadhai, ladle arm; 720x960,
   41 frames, H100 only. Run 1 (crop to the thighs, 3 seeds) still seamed at the knees: dropped. Run 2 (to the feet,
   seeds 1234/777). **Used: reach s1234, bite s777** (one right hand, potato pinched and kept, ladle always in her right
   hand, his left hand flat on the counter). Modal **$2.68** total (run 1 $1.58 + run 2 $1.09).
3. **Composite** (`kalign.py`, uses composite.Move): ONE fixed soft mask per move (where the clip moves + where the end
   plates differ, faded inside the crop); colour gain/offset on both ends + low-frequency residual (ends land on the
   plates: err 6.7/8.6 reach, 6.6/7.7 bite). Outside the mask the START plate's own pixels for the whole move; the end
   plate comes in at the hold. Her head + hair and her torso/saree (right of her shoulder line) are never the model's:
   only her ladle arm is. No face paste, no head tracking, no room swap. His face during the moves is the model's
   (his head moves with the lean; the model draws it, the ends land on the plates' faces).
4. **Timing** (on twos, 9 drawings per move): P1 hold 9.0-10.25 ("Dho liye!" mouths 9.375-10.21, as v2) > reach
   10.25-10.917 (tap lands 10.917, ladle sound 10.9) > P2 hold ("Chal hat!" mouths from 11.0) > bite 11.042-11.708
   (potato at his lips on 11.708, bite sound 11.7) > P3 hold to 12.6.
5. **Checks**: `work/kal-1234_777-sheet.png` is round 1; round 2 sheets: `work/kal2-zoom.png` (legs/cabinets, no seam),
   `work/kal2-mum.png` (her side, no ghost, fridge single edge), `work/kal2-hands.png` (hands at full size),
   `work/kal2-P1-P2.png` (same camera). Plate-to-plate changes that remain happen only at the hold cuts 10.917 and
   11.708 (her pose P1>P2>P3 as drawn, his leg pose).

Delivered: `frames/` kitchen-00..31.png (941x1672) + chart.json (window 9.0-12.6, same format, hook "kitchen" unchanged),
`compare-kitchen.mp4` (left v2 film, right aligned, v2 sound, 3 passes) + `-phone.mp4`. Right side has no builder
flame/steam/bulb layers; build67: recheck FLAME_BOX/STEAM for S7-01 against the registered plates (stove sits where P1's is).
