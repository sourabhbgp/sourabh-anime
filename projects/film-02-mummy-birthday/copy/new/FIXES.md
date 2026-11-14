# Film 02 copy: art fixes (art fixer)

| Frame | Problem | Fix | Status |
|---|---|---|---|
| s1a-wide | old boy (grey track pants, soft hair, earbud) | fresh session: lead sheet + frame with the boy blanked, lead drawn in; earbud painted out locally | DONE (v1 in rejected/) |
| s1a-twirl, s1b-ask, s1b-falter, s1b-odd | 'she looks picture-RIGHT' | NOT changed, pushback: in the current files (new Mummy face) BOTH irises already sit at the picture-LEFT corner of each eye, white on the right; no room to move them further left. Crops: new/fix/eyes-twirl-before.png, new/fix/eyes-ask-falter-odd-before.png. Checker PASSES twirl and ask. If he still reads 'right', it is the head angle, not the irises: say so and I redraw | NEEDS SOURABH |
| s7b-guilt2 | old boy: curly hair, grey track pants, slippers | fresh session: lead sheet + frame with him blanked, redrawn (spiky, black shorts, barefoot, head-in-hands) | DONE |
| s7a-game-b | curly old-boy hair, brown eyes | same blank-and-redraw method | DONE |
| s5r-ots-b | curly hair from behind, no mustard collar | same method (head and shoulders) | DONE |
| s4i-ots | wavy hair, stubble, earbud | same method | DONE |
| hk-still, s5k-spoon | blouse sage green (evening sheet = maroon blouse) | edit with evening sheet as ref, only the blouse region pasted back registered | DONE |
| s7a-freeze | old boy | v3 from the fixed s7a-game-b: spiky, wide eyes toward the desk (picture-right, as posted), headphones down | DONE |
| s1b-falter | same feeling as s1b-odd | brow+mouth edit on a face crop, pasted back head-locked: smile only just fading, corners slightly up, eyes still on him. Before/after new/fix/s1b-falter-expr-cmp.png | DONE |
| s1b-odd | not a step further | brow+eyes+mouth pasted: lips pressed, corners down, one brow up, gaze a touch lower. new/fix/s1b-odd-expr-cmp.png | DONE |
| s5k-call (+ s5k-hurt) | 'should turn to the doorway on picture-LEFT' | NOT changed, pushback: the POSTED frame (v9c/s5k-call) has her looking picture-RIGHT, up, smiling (new/fix/s5k-call-posted-face.png); the current frame matches it and the checker passes it. Two tries to turn her left (full redraw v3, head-crop edit) both came back facing right, in rejected/ | NEEDS SOURABH |
| s1b-two, s3h-hurt | lead was the old boy | fixed in Claude's Mummy batch; checker PASS | DONE (not mine) |

## Sourabh's rejects: state at 00:30
| Frame | Last fix | Sourabh | Checker |
|---|---|---|---|
| s5k-call + s5k-hurt | v9: same v8 composition (room, body, hands identical; the pair differs only inside a 100x140 px face box). 3 model face candidates each (refs: head crop, POSTED face as emotion target, cell 2 / cell 4, face D2), side by side with the posted crop: new/fix/kitchen-call-candidates.png, new/fix/kitchen-hurt-candidates.png. Picked call c1 (open bright eyes on the doorway, even warm smile; c3 leaned one-sided) and hurt c1 (eyes wide, brows up and together, mouth slightly open: stung). Face interior pasted back registered. Result vs posted: new/fix/kitchen-pair-v9-vs-posted.png | waiting | waiting |
| s3h-give | v5 (model edit, cell 1) | APPROVED 00:17 | (v6 PASS, but v6 not used) |
| s5r-door | v5 (cell 6) | APPROVED | FAIL 'half-lidded side glance': locked by his approval, not touched |
| s1a-twirl, s1b-ask | v5 (cells 1 / 2) | APPROVED | FAIL / FACE? side glance: locked, not touched |
| s3h-wave | Claude's batch | APPROVED | FAIL side glance: locked, not touched |
| s1b-falter, s1b-odd, s5k-spoon, s7a-freeze, s7b-guilt2 | as listed above | APPROVED | PASS |

Mistake logged: at 00:28 I replaced the approved s3h-give with a deterministic-paste v6; reverted at 00:31 to the exact approved v5 (v6 kept at new/fix/s3h-give-v6-unused.png). Deterministic paste tool: scratchpad cellpaste.py, configs new/fix/cp-*.json.

## Checker
- s1a-wide: old boy (grey track pants, soft hair, earbud). Redraw lead: spiky hair, black shorts, no earbud.
- s1b-two: lead in grey track pants, old hair, earbud; hall has open kitchen and dining table (other frames: kitchen doorway). Redraw lead and hall.
- s3h-hurt: lead at window is old boy (grey track pants, slippers, soft hair). Redraw him in shorts, barefoot, spiky hair; keep Mummy.
- s4i-ots: lead has wavy messy hair, stubble, earbud (old boy). Redraw: spiky hair, clean jaw, no earbud.
- s5r-ots-b: curly old-boy hair from behind, no mustard collar. Redraw from lead back view (spiky, mustard collar).
- s7a-freeze, s7a-game-b: curly old-boy hair and eyes at the desk. Redraw head from lead sheet (spiky hair, yellow left eye).
- s7b-guilt2: old boy (curly hair, grey track pants, slippers). Redraw lead.
- s1a-twirl, s5k-call, s5r-door: Mummy has old round chibi face. Redraw face from mummy-face-D2.
- s1b-odd: FACE? eyes a bit large/round vs D2.
- Mummy faces now D2-like (PASS): s1b-ask, s1b-falter, s3h-give, s3h-wave, s3h-busy, s3h-hurt, s4i-look, s5k-hurt, s6a-bed-sad, s6a-dark.
- Still failing for the lead: s1b-two, s3h-hurt (grey pants), s4i-ots, s5r-ots-b, s7a-freeze, s7a-game-b, s7b-guilt2.
- UPDATE 23:54: s1b-two and s3h-hurt were redrawn and now PASS (lead in black shorts, spiky; Mummy D2 face).
- UPDATE 23:58: all 16 redrawn Mummy frames have the D2 face. FACE? only: s1b-falter and s1b-odd look nearly identical; falter skips the smile-fading step.
- UPDATE 00:00: s4i-ots, s5r-ots-b, s7a-game-b, s7b-guilt2 redrawn and PASS. Still FAIL: s7a-freeze (curly old-boy hair).
- UPDATE 00:03: s7a-freeze redrawn, PASS. Only FACE? left: s1b-falter, s1b-odd.
- Eyeline re-measure 00:06: s1a-twirl, s1b-ask, s1b-falter, s1b-odd: iris at LEFT of eye white in both eyes (looks picture-left). I could not reproduce picture-right; left as FACE? for Sourabh.
- 00:05 s7a-freeze: lead fixed; FACE? eyes not wide (reads stern), iris right.

## Builders
- b4 (b-s7, s8): nothing to redraw. s7a-freeze, s7b-guilt2 are REJECTED by Sourabh: b4 will re-run `new/derived/b4/build.py` when they change (monitor position must stay).
- s5k-spoon: FAIL hands (3 arms/hands read). Needs exactly two arms: one stirring, one hanging.
- 00:10 s5k-call: FAIL eyeline (iris right, should look back toward doorway on picture-left).
- 00:12 s5k-spoon now PASS (2 arms). s7b-guilt2 PASS. s5r-door PASS (iris right, toward him). Hands pass done on all other PASS frames: no other extra/ambiguous hand.
- 00:16 face rule: s3h-give (eyes squeezed shut), s1a-twirl and s1b-ask (coy smirk) FAIL. Other Mummy faces compared with expr-cells: eyes open, natural.
- 00:17 s7a-freeze redrawn (closer shot, wide eyes): PASS.

## Phone shots (phones agent, 2026-11-15; plan in `new/PHONE-SHOTS.md`)
Taken over, owners leave these to me: **s4** shot 1 `s4-fs` and the screen of shot 3 `s4-ots` (b3); **s6** shots `s6-fs` and
`s6-th` (b3); **b-s7** shot b `b-s7-b`, the Neha voice note (b4, already handed off). Plates `new/w/phone-*.png` (jobs-phone.json).
Wiring: `python3 new/derived/phones/patch.py <sid>` rewrites those shots in `video/wide/<sid>.html`. Run it AFTER
`to_wide.py <sid>` (and after b4's `patch.py` for b-s7), before rendering. Kb origins are set by patch.py in the shim config (no panel-map.d file). Also damped the s4 ots drift (black band at the bottom).

## Builders (b2)
- hk-floor vs hk-floor-empty: tile lines differ between the two files (dissolve at 9.3 s shows a small shift). Low priority.
- s5r-door: laptop screen half hidden by his head; quad estimated.
- Pending redraws I depend on: s5k-call, s5r-door (mouth sets + anchors), s5k-spoon (origin).
- 00:20 PASS: s1b-falter, s1b-odd, s3h-give (redrawn). FAIL: s5k-call (iris still right). Phone close-ups phone-s4, phone-s6, phone-s7 PASS. Still FAIL: s1a-twirl, s1b-ask (coy).
- 00:17 s1a-twirl, s1b-ask redrawn: PASS (iris left, natural smile). Only FAIL left: s5k-call (eyeline).
- 00:22 banned face (sideways glance + closed-lip smile): FAIL s5k-call, s3h-give, s5r-door, s3h-wave, s1a-twirl. PASS: s4i-look (looks down at phone), s5k-hurt (no smile).
- 00:23 same pattern also: s3h-busy FAIL; s1b-ask FACE? (head and eyes turn together, soft smile).
- 00:31 s5k-call redraw: FAIL again (iris right, head turned right).
- 00:36 s5k-call: FAIL 3rd time (iris right). Switch method: whole-frame redraw with mirrored expr-cell face ref.
- 00:41 s5k-call, s5k-hurt redrawn in a mirrored kitchen: faces/hands/eyeline OK, FACE? only for room continuity vs the other kitchen frames.
- 00:43 s5k-call, s5k-hurt: PASS (reverse angle ruled OK by Claude; flag a mirror only when the same camera side shows swapped furniture).
- 00:51 s5k-call PASS. s5k-hurt FAIL: redrawn face reads startled (wide eyes, open mouth); needs lowered gaze, closed mouth.

## Lip sync (Sonnet, 2026-11-15)
Changed only `panel-map.d/b4.json` (b-s7 overlays `fm`, `em` places) and rebuilt/rendered b-s7. No S3/S6 panels or mouth files touched. See `render/LIPSYNC-NOTES.md`.
