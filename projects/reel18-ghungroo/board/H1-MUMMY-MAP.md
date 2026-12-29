# Hook, shots B, D and E (Mummy): map (2026-12-29)
All files are `board/frames/<name>.png`, 941x1672. Inside a shot everything outside the changed patch is pixel-identical to its master (diff 0). No fresh checker has looked. Sourabh has judged nothing here.

## B, her face (master `H1-B0-master`: S1-03b with the door open, lit, blurred)
| Order | File | What | Suggested hold |
|---|---|---|---|
| 1 | `H1-B1` | shock | from 3.6 s to "Sharam nahi aati?" |
| 2 | `H1-B1-2a`, `H1-B1-2b` | shock to hurt | 3 frames each |
| 3 | `H1-B2` | hurt | through the silence, about 1.5 s |
| 4 | `H1-B2-3` | eyes dropping | 3 frames |
| 5 | `H1-B3-blink-half`, `-blink-shut`, `-blink-half` | one blink, hides the change | 2, 3, 2 frames |
| 6 | `H1-B3` | failing smile = CLOSED mouth | then speak, then about 1 s held |

Mouths, same face: `H1-B3-m-small` (uh, a), `H1-B3-m-round` (o), `H1-B3-m-wide` (ai, i, e). "Woh": round. "bas": small. "aise": wide. "hi": wide. "beta": wide, small. Closed on b, m, s and in pauses.

## D, the hem and the door (floor height, camera locked)
| Order | File | Hem | Door | Boys |
|---|---|---|---|---|
| 1 | `H1-D1` | above the bells | open | both in the corridor, his arm reaching back |
| 2 | `H1-D1-2a` | above | open | next step, arm down |
| 3 | `H1-D1-2b` | halfway | open | friend gone, Sourabh leaving |
| 4 | `H1-D1-2c` | halfway | between | none |
| 5 | `H1-D2` | halfway | half shut | none, empty lit gap |
| 6 | `H1-D2-3a` | covers the bells | almost shut | none |
| 7 | `H1-D3` | covers the bells | shut, line of light | none |

Hem and door can be timed apart. Parts in `board/layers/H1-D/`: `hem-0/half/cover` (full frames, door open), then `door-open/q1/half/q3/shut` on top, then `boys-1/2/3` (transparent), always cut with `opening-mask`. Boys only with `door-open`. To walk them out, slide them to picture-left inside the mask. With `boys-3`, do not stop where only the friend's leg shows at the frame.

## E, alone (master `H1-E1`)
| Order | File | What | Suggested hold |
|---|---|---|---|
| 1 | `H1-E1` | cord in her fingers, both ghungroo | about 0.8 s |
| 2 | `H1-E1-2a` | cord's end slipping out | 4 frames |
| 3 | `H1-E1-2b` | cord fallen, hand coming down | 4 |
| 4 | `H1-E1-2c`, `H1-E1-2d` | hands take the bells, close | 3 each |
| 5 | `H1-E2` | fists closed | hold, pull back to the face |
| 6 | `H1-E2-blink-half`, `-blink-shut`, `-blink-half` | one slow blink | 3, 4, 3 |
| 7 | `H1-E2-tear1`, `-tear2`, `-tear3` | one tear, after the blink | slow; move the drop between states |

Tight start: crop about 640 px wide around x 150 to 790, y 750 to 1500.

## Differs from the plan
- **D shows all of her, head bowed, eyes lowered.** The plan wanted only feet and forearms. Standing, her arms came out far too long; in the approved crouch they are natural, but then her body and head are in frame.
- **D1:** Sourabh's hand reaches towards the door but stops 8 px short, so nothing touches the leaf.
- **E has 4 hand in-betweens, not 3:** the last step was too big.
- Tears were drawn in code, not by ChatGPT (its drops were too faint to see, and one came back with another framing).

## Small known faults
- D: four rows of bells per ankle; the approved sheet has five.
- D: her shoulders sink a little as the hem goes down; the head stays still.
- Open door and closing doors: the corridor wall is slightly lighter in the closing ones.
- E: the coils show two to three rows of bells, fewer than on her ankles.

Raw drawings, scripts and masks: `media/h1-mummy/` (`runB.py`, `runD.py`, `runE.py` rebuild every frame). Prompts: `board/jobs-h1-mummy-*.json`.
