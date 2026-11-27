# Ep 02 refs: what each shows, what is still weak (art agent, 2026-11-27)

All drawn with `scripts/codex_image.py` (jobs in `jobs-refs-*.json`), weekly Codex limit at 19 % after the run.
C2 (expression sheets) is not drawn: it waits for Sourabh's yes on C1. No scene frame was drawn.

| Ref | Slot | Shows | Still weak |
|---|---|---|---|
| C1 boy, barber look | `frames/S0-boy-barber.png` (v2) | Seated ON the plank across the chair arms (cropped below the knees), cape hides all hands; front close at density A (map counts) and density B (about 1.5x, bolder); 3/4 turned picture-left (brown eye nearer, for CAM D/E); 3/4 turned picture-right (gold eye nearer). Sides cut short, spiky top, fringe strand between the eyes. Gold eye picture-left in every front view | Phone test below. v1 drew the clippings as X marks (read as scratches) and the plank across his lap; v2 fixed both. The seated view shows the whole chair base, not cut at the knees |
| C3 barber | `frames/S0-barber.png` (v2) | No face anywhere. Pale blue small-check half sleeve, comb in pocket, napkin on his LEFT shoulder; steel kada + red thread on the LEFT wrist only, no watch; right hand with scissors; right hand with the brush (matches P1); left hand gentle on a crown; left forearm level, elbow at picture-right: covered in clippings, one clean stripe with clippings falling, clean | v1 drew the clippings as body hair; v2 reads as loose cut hair on a lightly haired arm. On the crown hand the thumb is hidden (four fingers seen). Scissors and brush hands show bare forearms with no sleeve: fine for close shots |
| P1 brush | `frames/S0-brush.png` | Round fluffy white dome, short red handle, round red base, rim glow; side, 3/4 from above, held in a right hand (thumb on top), with a few black hairs in the tips | Nothing seen. The handle reads a little taller than "short" |
| P2 + P3 | `frames/S0-props.png` | Long plain steel scissors closed and open in a right hand; old maroon rexine chair with chrome arms, headrest, hydraulic base, footrest, worn plank across the arms, front and 3/4 | Footrest is drawn (the shots never show it) |
| PL-A master, brush in front | `frames/S0-shop-A.png` (v2) | Looking north: chair 1 with the plank at the centre, bench, faceless hairstyle chart, blank calendar, wall fan, switchboard, curtain, towels, chair 2 at right, open shop front with tree and scooter at left; brush big at bottom-left, base cut by the bottom edge, no counter line | Brush dome sits at about 64 to 82 % from the top (spec 52 to 70 %): the S03 crop or a nudge in the composite fixes it. The curtain is in a recess of the far wall (all views agree) |
| PL-A empty | `frames/S0-shop-A-empty.png` | The same view with the brush gone | Not pixel-identical to PL-A (the model redrew the room, slightly reframed; no OpenCV here to register it). The S07 frame must be made as an edit of the S03 frame, not from this ref |
| PL-B deep end | `frames/S0-shop-B.png` (v2) | From the brush's place looking north-east, slightly up: chair 1 3/4, chair 2, curtain, towels, bench, fan and tube light | v1 had the mirror and counter at the right edge (removed). The upward tilt is mild |
| PL-C barber side | `frames/S0-shop-C.png` (v2) | Looking north-west: bright shop front at left, chair 1 at about x 30 to 45 % facing picture-left, bench wall at right | v1 was the PL-A view again (chair 2, curtain, mirror in it); v2 is the true NW view |
| PL-D counter to street | `frames/S0-shop-D.png` (v2) | Low on the counter looking west: the brush rim-lit by the street straight behind it, spray bottle, tin, napkin; mirror sliver at the left reflecting the bench wall | v1 looked north into the room. The brush sits at about x 31 % (spec 42 %): crop or push fixes it |

No readable words in any image (calendar is a picture and a blank grid, the chart heads are faceless, radio and tins have no labels).

## C1 phone-size test (honest)

`reviews/C1-phone-test.png`: each front close shrunk so the face is 46 % of a 360 px wide 9:16 frame.
- Density A: the clippings are thin and few at that size; on the cheeks they read as scratch marks or smudges more
  than hair. Not settled.
- Density B: reads better as loose cut hair, mainly where strands stick out past the cheek outline and on the cape;
  the nose bridge still reads a little like a dirty smudge. Better of the two, but a stranger could still say "dirt".
- If neither passes for Sourabh, the next try is fewer but LONGER and thicker clippings (half to a full eye long) with
  more of them breaking the cheek and nose outline; that changes the hair map in `SHOTS.md`.

## Notes for the next drawer

- Two `codex_image.py --board` runs on the same board at once crash (they race on `studio/agents/codex_image.json`):
  run one job file at a time.
- `resume` + `edit_last` failed on a board job ("only 0 images available"); a fresh edit with the frame as ref 1 worked.
