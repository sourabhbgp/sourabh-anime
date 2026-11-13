# S1-35 (WHEEL: he does not stop). Start 2026-11-14 00:03, end 00:35 (32 min)

`render/cuts/S1-35.mp4`, project `video/s1-prod/s1-35/`, build `prod/cuts/S1-35/build35.py --render` (spec `spec.json`,
assets `assets/`). Gate `cutcheck.txt`.

## Images: 7 Codex (card 3, brief "about 6", +1 extra per the brief rule; `codex-images.jsonl`)
| # | File | Used |
|---|---|---|
| 1 | `bike-raw.png`: the sheet bicycle side on, no rider, empty wheels | yes: the one bicycle drawing |
| 2 | `legsA-raw.png`: 2x2 sheet, one step of side-view legs (contact, down, passing-behind, reach), heel marks from `legs-template.png` | yes: cells 1-4 |
| 3 | `legsB-raw.png`: the next step (far leg planted) | no: came back a near copy of A, so A runs for both steps |
| 4 | `a4fix-raw.png`: edit of A4 (planted foot forward) | no: moved the foot half the way, heavier ink (would boil) |
| 5 | `inb-raw.png`: in-between A3/A4 by edit | no: foot at 594 (asked 510), almost A4. Second fail -> switched method |
| 6 | `inb2-raw.png`: same in-between redrawn over a code guide (`guide35.py`: flat shapes at the target spots) | yes (I) |
| 7 | `pass-raw.png`: a true passing drawing, same guide method (`guide35p.py`) | yes (P). The extra image: without it the A3->I swap popped (swing foot jumped about 1000 render px in one frame) |

## Method per moving part
- **Bicycle**: ONE drawing, slides on ones, 44 master px/f (card), hub x 1930 -> -138. Rim light warm on the picture-left
  of both tyres, baked in code. Soft multiply contact shadow under the tyres.
- **Wheels**: S1-34's wheel layer (`S1-34/wheel-raw.png`) cut inside the rim, the WHOLE layer turned per frame by rolled
  distance / radius (5.93 deg/f counter-clockwise), front and rear, under the bicycle drawing (fork, stays, chain on top).
  Plate seen between the spokes f8 to f31.
- **Legs** (focus): GIF approach, whole visible figure per drawing (both legs, dhoti, chappals), 6 drawings a step:
  A1 A2 A3 P I A4, holds 4 3 3 3 4 3 f = 20 f a step (card), each hold sized to its drawing's foot travel. Each drawing is
  placed so the planted foot stays on ONE ground pixel across every swap (1:1 checked at every swap f28 to f46: heel within
  about 10 render px). The legs never move while a drawing is held (held-slide row PASS). Scale chosen so one step =
  20 f of bicycle travel; hips vs bicycle within +/-100 plate px at hold centres.
- Camera: the card pan (window 1520x855, (152, 86) -> (68, 86)), linear.

## Deviations from the card and brief (say if not wanted)
- **His drawings not reused for the legs**: S1-34's 8 drawings are three-quarter view (wheels drawn as 0.65 ovals) and
  their planted foot spacing is uneven (36 to 246 D px per drawing). Hidden at S1-34's size, at this size it shows as skate
  or a lunge. New side-view legs were drawn with S1-34's poses as reference. The S1-34 wheel layer IS reused.
- **Holds 3 to 4 f, not 3 f**: 3 f holds would walk him faster than where S1-34 ends; 20 f a step matches the card and
  S1-34's slowing step.
- **Legs are their own layer, the bicycle slides on ones**: the legs are pinned (planted foot still), the bicycle rolls.
  With "position on ones" for the legs, the planted foot would skate about 55 render px a frame at this size. The hips are
  above the frame, so no joint shows.
- **Small milk can in picture (top, f16 on)**: the card says no can, but on the sheet and in S1-34 the can hangs below
  the front wheel top, so at this framing it must show. Removing it would need the frame tubes behind it redrawn.
  Orchestrator's call.
- Card kit (tyre dust, mist) not added: the kit dust is fixed in place and would not follow the tyre.
- Sheet B unused, so in step 2 the near and far legs swap roles only by position (they are drawn alike). Not visible at speed.
- I did not load `reel-art` before the prompts (brief asked for it); prompts followed the S1-34 job wording.

## Gate (`cutcheck.txt`): 15 PASS, 3 FAIL. The picture wins on all three
- matte: only `legs:P` straight 114 (limit 100) = the flat chappal sole standing on flat ground (row 1847), drawn that way.
  The other 5 drawings pass after the off-frame top edge was given a wave cut (still above the frame top in every frame).
- centroid / scale (gross backstops on free swaps): f16 to f29 = the legs entering from the frame's right edge (visible
  area grows 1.5 to 4x); f40 0.126 and f46 0.164 = the swing leg moving forward at planned swaps, feet pinned (1:1 checked).

## Eye check (10 questions, self-check as drawer; the gate checker is the orchestrator's)
1 pass (same dhoti, shins, chappals in all 6; small fold shuffle). 2 pass (camera side, walking left, legs in front of the
frame and pedal, front wheel ahead and uncovered). 3 pass (plate empty and clean, lota front left, as painted). 4 n/a
(no door). 5 FAIL by the card: small can at the frame top (see above); otherwise nothing extra. 6 pass (one plate, card
pan). 7 pass (legs join under the dhoti; cut edge above the frame). 8 pass (feet on the lane, planted heels pinned, swing
foot lifted only in P, I). 9 pass (hard swaps, no ghost). 10 pass (plate outside the layers 0 px).

Open: the can (Q5); the legs are drawn a little heavy at this size (knee at about hub height); the A3->P swing is still
the biggest move (swing foot from behind to just ahead).
