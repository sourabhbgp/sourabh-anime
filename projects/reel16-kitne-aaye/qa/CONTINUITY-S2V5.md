# Reel 16 scene 2 v5 "Teen shaamein": continuity QA of the 33 stills (2026-12-18)

Fresh checker, read only. Looked at every still at full size (2x crops for faces and hands), in pairs (each still beside the one before), each evening beside the same moment in the others, a phone-size strip, and a pixel diff of every still against the one before it (`diff.py` in the scratchpad: changed boxes listed per pair). Scene 1's last frame (`video/s1r7/hook-plus-s1-r7b.mp4`, 29.80 s) set beside `S2-E1-pick`.

**Verdict: NOT READY. 2 A, 5 B.** The room, the boy's body and head register to the pixel through both melts (line overlap of his head master vs E2-base 0.99), the bat, bag, watch and outfits hold in every still. The faults are all leftovers of the masked edits: a third hand, a shawl that drops out for one blink, ghost fingers, and an almirah that changes while Papa walks past it.

Left and right are taken from the master: the boy faces us, so his RIGHT is picture LEFT; Papa stands three-quarter to us, his RIGHT shoulder is picture left.

## Table (one row per still, film order)

Columns: **Who/where** | **Plate** | **Boy's right hand (moving hand)** | **Papa: clothes, bag R shoulder, watch L** | **Boy: tee, gold R eye, shawl** | **Mummy** | **Light** | **Face** | **Eye-line**. "ok" = as the plan says. Bat flat on the almirah, taped toe left, blue handle right, in all 33: ok.

| Still | Who/where | Plate | Boy's right hand | Papa | Boy | Mummy | Light | Face | Eye-line |
|---|---|---|---|---|---|---|---|---|---|
| E1-pick | boy at table, Papa in arch, Mummy right | clean; NO dal smear (smear appears only in E1-master, after the bite) | picks last piece from plate, 5 digits | sky blue, bag R, watch L: ok | navy tee, gold R eye: ok | plum, band one hand wide | E1 dusk | sad brows, closed mouth: ok | Papa on boy's back: ok |
| E1-bitemid | same | clean | piece to mouth; piece reads like a cheese wedge (holes) | ok | ok | same | E1 | ok | ok |
| E1-bite | same | clean | at mouth, 5 digits | ok | ok | same | E1 | ok | ok |
| E1-master | same | clean, smear + 2 grains | resting on table left of plate | ok | ok | same | E1 | ok | ok |
| E1-chew | same | clean | resting | ok | ok | same | E1 | jaw change tiny (3,056 px changed) | ok |
| E1-papa-talk | same | clean | resting | mouth open, ok | ok | same | E1 | Papa warm | ok |
| E1-turnhalf | boy turning | clean | **thumb up AND the resting hand still on the table: 3 hands** | ok | **near eye (his LEFT) drawn gold** | same | E1 | small closed smile | boy to Papa, Papa to thumb: ok |
| E1-turn | boy in profile to picture left | clean | **3 hands** (as above) | ok | **visible eye is his LEFT, drawn gold**; head turns to profile on square shoulders | same | E1 | small closed smile, no teeth: ok | ok |
| E1-badhiya | same | clean | **3 hands** | ok | **gold on his LEFT** | same | E1 | open mouth, pink tongue, no teeth; a bit bright | ok |
| E1-nod | same | clean | **3 hands** | **new head**: hair and grey patch differ, curl residue left of head, grey smear on chin/collar, crescent-shut eyes | gold on his LEFT | same | E1 | Papa warm, eyes shut | Papa on thumb: ok |
| E2-base | boy back to book | half eaten: torn roti, spoon in rice, dal: ok | resting | striped, rolled sleeves, bag R, watch L: ok | ok | teal, band 3 hands long: ok | E2 deep blue | ok | ok |
| E2-papa-talk | same | half | resting | mouth open: ok | ok | same | E2 | ok | ok |
| E2-armlow | arm starts | half | fist with thumb at elbow height, 5 digits; resting hand gone | ok | ok | same | E2 | ok | eyes on book: ok |
| E2-armmid1 | | half | fist at chest; **ghost fingers on table edge, black stroke on the rug** | ok | ok | same | E2 | ok | ok |
| E2-armmid2 | | half | near top; ghost fingers, rug stroke | ok | ok | same | E2 | ok | ok |
| E2-thumb | thumb up, head down | half | thumb up, palm side, beside (not over) Papa's leg; ghost fingers | ok | ok | same | E2 | lids low, iris visible, mouth flat: ok | ok |
| E2-nod | | half | thumb up | **same new nod head** as E1-nod, residue, shut eyes | ok | same | E2 | | ok |
| E2-blink | | half | thumb up | ok | ok | same | E2 | blink: ok | ok |
| E3-base | Mummy gone, sofa empty | full, neat, spoon beside, no steam: ok | thumb up, same drawing as E2-thumb (mean diff 2.8): ok; ghost fingers | slate sweater over striped shirt, bag R, watch L; **belt buckle gone, blue stripe smear at belt** | shawl over both shoulders, open in front: ok | out | E3 (only ~7 % under E2) | eyes on one spot: ok | ok |
| E3-papa-chin | | full | thumb up | chin up, brows up, mouth closed: ok; belt smear | ok | out | E3 | warm | Papa down-right to boy's back: ok |
| E3-papa-smile | | full | thumb up | pleased, lids low; belt smear | ok | out | E3 | warm, never stern | ok |
| E3-exit1 | Papa walking off left | full | thumb up | back view: watch on his L (picture left), bag strap R: ok; **almirah behind him redrawn: handle at its right edge, dark ghost bar** | ok | out | E3 | | Papa's head away: ok |
| E3-exit2 | Papa half behind the arch wall | full | thumb up | ok; **almirah handles about 25 px off the hold's** | ok | out | E3 | | ok |
| H-thumb-up | arch empty | full | thumb up; ghost fingers, rug stroke | gone | ok | out | E3 | ok | ok |
| H-down1 | | full | thumb coming down over the shawl, 5 digits | | ok | out | E3 | ok | ok |
| H-down2 | | full | fist at chest | | ok | out | E3 | ok | ok |
| H-down3 | | full | hand lands on the BOOK's left edge (plan: table beside plate) | | shawl redrapes with the arm: ok | out | E3 | ok | ok |
| H-down4 | | full | on book edge, 5 digits | | ok | out | E3 | ok | ok |
| H-blink | | full | on book edge | | **shawl missing at neck and shoulders: navy tee patch with soft blurred edges over it** | out | E3 | blink: ok | ok |
| H-eyes-plate | | full | on book edge | | ok | out | E3 | lids heavy, iris visible, eyes down-left to plate; reads sad at phone size, not sleepy: ok | eyes on plate: ok |
| H-push1 | | full | fingertips at the far rim | | ok | out | E3 | ok | ok |
| H-push2 | | full, moved toward us | fingertips on rim, palm down (not backs of fingers) | | ok | out | E3 | ok | ok |
| H-push3 | | full, about 2 % of height toward us | resting just past the rim | | ok | out | E3 | ok, mouth at rest | eyes on food: ok |

## Faults, most noticeable on a phone first

### A (must fix)

**A1. Third hand through the whole answer of evening 1.** `S2-E1-turnhalf`, `S2-E1-turn`, `S2-E1-badhiya`, `S2-E1-nod` (on screen 3.05 to 5.05, about 2 s, the beat the viewer is told to watch). His right arm is up with the thumb, and his right hand is still resting on the table left of the plate (x 380 to 760, y 1700 to 2060), cut off at the wrist by his knee. Seen at phone size. **Should be:** table edge and rug bare there, as `E2-armlow` has it. **Smallest fix:** in those four stills, replace only that box with the hand-free table and rug (from `layers/plate-room-table-bare-e1.png` registered, or `E2-armlow`'s pixels regraded to evening 1), feathered; diff 0 elsewhere.

**A2. The shawl drops out for the blink.** `S2-H-blink` (13.70, in a silent held beat, where every change is seen). Over the shawl at his neck and both shoulders sits a navy tee patch with soft blurred edges (x about 860 to 1180, y 1500 to 1600): the evening 2 blink was pasted with too big a mask. **Should be:** the shawl as in `H-down4` and `H-eyes-plate`. **Smallest fix:** rebuild `H-blink` as `H-down4` plus only the eye and brow region of the blink (x 851 to 1187, y 1293 to 1480), nothing below the nose.

### B (should fix)

**B1. Ghost fingers and a stray stroke where the resting hand was removed.** Every still from `S2-E2-armmid1` to `S2-H-push3` except where the hand covers it (about 9 s, and the final push to 1.30 frames this corner, so it grows). Brown finger-shaped smears on the far table edge left of the plate (x 430 to 630, y 1960 to 2000) and a black diagonal stroke on the rug (x 540 to 625, y 1875 to 1920). **Should be:** clean wood edge and rug border. **Smallest fix:** the same clean patch as A1 (graded per evening), pasted under the arm layer in every still of E2, E3 and H.

**B2. Gold eye on the wrong side in the turn.** `S2-E1-turnhalf` (near eye is his LEFT, drawn gold; both eyes gold), `S2-E1-turn` and `S2-E1-badhiya` (profile to picture left shows his LEFT side, eye drawn gold). The fixed look: gold RIGHT eye only. **Smallest fix:** recolour only the visible iris to the master's brown (`E1-master` picture-right eye) in turn and badhiya; in turnhalf the near eye brown, the far one stays gold.

**B3. The almirah changes while Papa walks past it.** `S2-E3-exit1`: the almirah is redrawn with one handle at its right edge and a dark vertical ghost bar on its right side; `S2-E3-exit2`: handles about 25 px left of where `S2-H-thumb-up` has them; then the hold shows two centred handles. Three different almirahs in 0.65 s, right where the eye follows Papa. **Smallest fix:** composite both exit drawings over the hold's almirah (`layers/plate-room-arch-empty-e1.png`, graded to evening 3) with a tight Papa-only mask.

**B4. Evening 3 is not night.** Drawer's note confirmed by measure: mean RGB E2 138/96/71, E3 129/91/66 (wall 149 to 128), about 7 % darker; plan asks colour 15 % lower, corners darker and cooler. The melt into evening 3 then reads as the same evening. **Smallest fix:** one grade on all E3 and H stills (cooler, saturation down 15 %, corner vignette), the lamp pool on table and face kept; same grade on every one so the hold does not jump.

**B5. Papa's nod is a head swap.** `S2-E1-nod` and `S2-E2-nod` (4.45 and 7.90, a few frames each): a newly drawn head (more hair volume, grey patch moved, face shorter), the master's curl outline left behind beside it (x about 385 to 400, y 590 to 640), a grey smear on chin and collar, and crescent-shut eyes. In motion it pops. **Smallest fix:** make the nod from the master head itself moved down and tilted a few pixels (whole head layer), lids a little lower with iris showing; clean the residue.

### C (leave, or fix only if already in that still)
- E3 stills with Papa: the belt buckle is gone and blue shirt stripes smear through at the belt (small at phone size).
- `E1-badhiya`: open mouth with a pink tongue, a size brighter than "lips open only for the words"; no teeth. Matches the "one size too bright" voice.
- `E1-turn`: head goes to full profile on square shoulders (plan: head and shoulders). Within the profile limit.
- Push: about 2 % of height toward us, fingertips not the backs of the fingers; `H-push1` close to `H-eyes-plate` (drawer's note confirmed). `H-down3/4`: the hand lands on the book's edge, not the table beside the plate.
- The dal smear is absent in `E1-pick` and appears after the bite (the reverse of wiping the plate). Tiny.
- `E1-bitemid`: the roti piece reads like a cheese wedge (round holes). 0.2 s.
- Mummy: the saree lap fills the bottom right corner (drawer's note); one thick bangle per wrist, not a thin pair; the yarn loop on her finger reads as a ring (told to him).
- Turn stills: his left sleeve is redrawn a few px with a faint line (drawer's elbow residue): not seen at phone size.
- Join in: scene 1 ends on Papa in the checked shirt at the almirah (28 to 60 % across); scene 2 opens on Papa in sky blue at 5 to 36 %. Mid-melt there are two Papas and two almirahs for about 10 frames. That is the plan's chosen size-change melt; check it in motion, and shorten it or soften the scene 1 side if the double Papa reads.

## The drawer's report, item by item
- Off the percent table (Papa eyes 28, 20; plate 30, 65, 21 % wide): **confirmed** (measured 28, 20 and 30, 63).
- Evening 3 not dark enough: **confirmed** (B4, with numbers).
- Push small, palm down: **confirmed** (C).
- Arm in-betweens bunched near the top: **confirmed**, minor.
- Turn mostly the head, thumb side-on: **confirmed**, and **missed** the third hand (A1) and the wrong-side gold eye (B2).
- Chewing too small: **confirmed** (3,056 px change).
- Papa's nod crescent eyes: **confirmed**; **missed** that the nod is a new head with residue (B5).
- Small residue at elbow and lobby wall: elbow **confirmed**, not seen at phone size; lobby wall not seen in the crops.
- "Held true": bat, Papa's eye-line, no tears or teeth, thumb the same drawing through the second melt, no steam, text, clock, pen or loose paper: **confirmed**. "Shawl open in front in every still": **rejected** for `H-blink` (A2).
- **Missed entirely:** A1, A2, B1, B2, B3, the belt smear.

What is good, keep it: the boy's head and body registered to the pixel across both melts (no double face); Papa's bag, watch and stance identical in all three evenings; the three plate states read apart at phone size; the thumb carried unchanged through the second melt; Papa never faces the boy's face or plate; the hold's face reads sad, not sleepy.
