# Hook final colour art: independent check r1 (2026-11-02)

Checker: fresh Opus, did not draw. Rubric: reel-art checks, reel-direction storyboard check 7, rough-board checks,
konte.json, expressions-s1.md, ART-MAP.md. Every frame opened at full size in order, then zoomed (faces, hands),
phone-size test (360 px wide), pixel diffs against each parent.

## Verdict: NOT READY FOR ANIMATION

Four things have to be fixed first: S1-07 breaks the room geography and the size rule, the S1-04b-2 key reads as
her reaching for him, the insert background changes from key to key, and in S1-06 his finger is on the bell.
Clothes PASS in every frame. No tears, no text, nothing private.

## Ranked fix list

Redraws (each costs ChatGPT images):

1. **S1-07 + S1-07b, position and size (BREAK).** In S1-06 his hand was on the rail beside her. In S1-07 he
   stands about 1.5 m from the bed, in open floor next to a plastic chair. The chair is not in S1-03a, and the
   bed shows only as a corner at lower left. Yet the back wall (table left, window, door right) is the same
   wall as in S1-03a, where the bed with its far rail runs across the whole frame in front of that wall. He
   also stands about 72% of the frame tall (hair y 395 to legs past y 1490), against the half-frame rule.
   Fix: redraw him standing just behind the far rail, mid-bed, with the soft rail and blanket across the lower
   third (this crops his legs and brings him to about 50%). No chair. The doorway should show the S1-03a
   corridor (the far door), not a TV room. A cheaper fallback is a soft foreground rail and blanket layer
   across the bottom 35%, but the floor and chair still put him too far away. The mouth set has to be redone
   off the new head.
2. **S1-04b-2 (FIX).** Her index finger is straight and points at his fingertips, so the frame reads as an
   active reach (the r5 break again, a "Creation of Adam" look). The key is also out of step with the
   in-between grid, where cells 3-4 keep her fingers in a loose curl. Fix: redraw her hand as in grid cell 3
   or 4 (all fingers loosely bent, falling toward the rail). The slide-out then runs curl, curl, curl.
3. **S1-06 (FIX).** His index and middle fingertips sit on the orange button, so he seems to ring the bell
   himself. That contradicts "bell bajao" (she is the one told to press it). Fix: his fingers press the white
   body of the handset, with the button clear, facing up in her palm.
4. **S1-08a / S1-08, stroke face (FIX).** At phone size the droop does not read. A smile line (nasolabial fold)
   is drawn on BOTH sides, and the picture-left (her right) mouth corner is barely lower than the other. Only
   S1-09 reads, and only because of the smile. Fix: one mouth-region edit, carried identically to 08a, 08 and
   09. Erase the picture-left smile line so that cheek is smooth and slack, drop the picture-left mouth corner
   clearly lower, and leave a small dark gap at that corner. Brows and eyes stay as they are; they PASS (both
   brows lifted, lids even, dry).
5. **S1-03, Beta's eyes (FIX).** His pupils point to picture-right, away from the hands. The spec says he
   glances back at the hands, which are at lower left. Fix: pupils down-left toward the grip. While in there,
   bring his face to the S1-07 design (anime lids and brows). Right now it has round dot eyes with no lids,
   which is a different style from S1-07.
6. **S1-08a / 08 / 09, the handset cord (FIX, small).** A smooth white loop comes out of the left end and a
   coiled cord out of the right end, which looks like two cords. In S1-06 a single coiled cord leaves the
   wrist end. Fix: one coiled cord from one end, running to the side rail.

Compositing only (no new images):

7. **Insert background boils (BREAK).** The hand paste boxes took in the background, so the bottles, books,
   table edge and rail differ from key to key. Mean pixel difference against S1-04 is 10-35 in the bottle and
   book area and 12-33 on the rail and bars, in 04b-1, 04b-2, 04b-3, 05 and 06. Fix: re-composite every key
   with a tight hand (and handset/cord) mask over S1-04's background. Never put the hand layers over
   INS-plate: the handset there sits a few px off and will jump.
8. **S1-08a / 08 / 09 safe zone (FIX).** The hand closing on the handset sits at y 1150-1290 (75-84%), so part
   of it is inside the bottom 20%. Fix: scale the frame to about 112% and anchor the crop low, so the hand ends
   at or above 78%. The empty wall at the top absorbs the crop.
9. **S1-03a / S1-03 crop window.** The 9:16 centre crop (x 80-944) cuts the back of Mummy's head and puts her
   face on the edge. Use x 30-894 instead: her face is clear and the phone (x up to 885) still fits.
10. **S1-07 to S1-07b swap pops.** His head tilts and the hair volume grows between the two drawings. Add 1-2
    in-betweens or a 4-frame dissolve. Also, in 07b the inner end of the picture-right brow is knitted up,
    which reads sorry or guilty. Relax it to level brows (careless).

Low (note now, batch if any redraw happens):
- Beta's forearm and hand in the inserts look veined and older than the smooth hand in S1-03. One smoothing
  pass across S1-04 to 06 and both grids.
- The clip changes shape: a hooked cap on S1-04 to 04b-3 becomes a screwed U-bracket on S1-05/06 and the
  palm-turn grid.
- The lower end of the cord slides along the blanket: x 810 (S1-04), 700 (S1-05), 430 (S1-06).
- In 04b-1 her whole forearm is lifted about 10 cm by his fingers, which looks like a firm grip; the spec says
  "too weak to hold". 3-4 cm would be truer.
- Props differ by angle: 4 bottles and 2 books (S1-03a), 3 bottles and 2 books (inserts, S1-08a), 2 bottles
  and 1 book (S1-07).
- Mummy's hair is loose on the pillow in S1-03a/03 but pulled back in 08a to 09. The blanket and pillow are
  pink-beige in S1-03a and the inserts but lavender in 08a to 09.
- A1's window shows the lamp and bed but no people; A2 shows both. If the descent runs as one continuous
  move, add two tiny figures to A1's window or hide the window in the push. The foreground neighbour roof in
  A1 repeats our house's tank and heater, which slightly blurs which house is ours.

## Per frame

| Frame | Verdict | Notes |
|---|---|---|
| A1 | PASS | House: 2 floors + roof, tank left, heater, lantern, palm left, two-pillar gate with lamps, scooter left of gate, lit window behind balcony rail. No text. Low: empty window, repeated roof kit on the neighbour. |
| A2 | PASS | Same house as A1 (roof kit, palm, jasmine L, bougainvillea R, pillar lamps, scooter, gate, door left and window right on the ground floor). Inside matches S1-03a: lamp and bottles left, curtained back window, door back right; she lifts her left hand, he walks right behind the far rail with the phone, smiling. Half-sleeve teal tee, jeans, backpack. |
| A2-empty-window | PASS | Pixel diff vs A2 confined to the window box (175,564)-(895,1031), zero outside: lines up for the dive. |
| S1-03a | PASS (crop) | Matches the board. Beta walks right, phone in LEFT (far) hand, right hand at the rail, half sleeve, backpack. Her left hand reaches, right arm on the blanket; brows up on both sides, eyes even, dry. Droop faint (see fix 4 wording). Crop x 30-894. |
| S1-03 | FIX (5) | Grip right: her hand around his index and middle fingers at the rail top, his other fingers free. Edit confined to the head and hand boxes. Beta's eyes look away from the hands; face in a different style. |
| INS-plate | PASS (do not use under hands) | |
| S1-04 | PASS | Her LEFT forearm from lower left in front of the rail, thumb over his two fingers, 3 fingers curled under. His RIGHT hand from upper right, back to us, thumb picture-right (correct for a hanging right hand walking right). Bare arm, no sleeve (0 teal px). Low: veined hand. |
| S1-04b-1 | PASS (comp 7) | Two fingers still in her curl. Low: lift height. |
| S1-04b-2 | FIX (2) | Straight index finger, reads as a reach. |
| S1-04b-3 | PASS (comp 7) | Curled hand resting on the rail; cloth strip at x>960 lies outside the crop. |
| S1-05 | PASS (comp 7) | Her left palm up, thumb toward her head (correct). He pinches the handset out; empty clip on the rail; cord hanging. |
| S1-06 | FIX (3) | Finger on the bell button. |
| S1-07 | FIX (1) | Geography, 72% tall, chair, door view. The face itself passes (level, lazy, loud, not angry); phone in LEFT, flick with the RIGHT hand, 5 fingers. |
| S1-07b | FIX (1, 10) | Same issues; knitted brow. |
| Mouths | PASS for the current S1-07 | 4 mouths, true closed state, strip aligned. Cell 5 ("ee", clenched) reads irritated: do not use. Must be redone if S1-07 is redrawn. |
| In-betweens | PASS | Slide-out grid keeps her curl (use as the 04b-2 reference). Palm-turn grid fine; paste the hand region only (cloth strip, clip shape). |
| S1-08a | FIX (4, 6, 8) | Matches the approved board (hand on the blanket); one lamp and table; side rail at her left; eyeline up-right toward him. Short floral sleeves. |
| S1-08 | FIX (4, 6, 8) | Eyes drop evenly, lips pressed; 4 fingers + thumb close on the handset. Edit confined to the head and hand boxes. |
| S1-09 | FIX (6, 8) | Apologetic, not a smirk: only her left corner (picture-right) lifts, brows up, eyes down, dry. Diff confined to the head. |
| S1-09-blink | PASS | Lids-only diff (268,643)-(455,707), brows unchanged. |

## Per transition

| Cut | Verdict |
|---|---|
| A1 to A2 | OK (same house; people appear in the window: low) |
| A2 to A2-empty | OK (aligned) |
| A2 to S1-03a | OK (he walks right outside and inside; same room layout) |
| S1-03a to S1-03 | OK |
| S1-03 to S1-04 | OK (his arm from upper right, hers from lower left, button right of the grip) |
| S1-04 to 04b-1 | BREAK, compositing (background boil, 7) |
| 04b-1 to 04b-2 | BREAK (hand opens into a reach, 2) |
| 04b-2 to 04b-3 | OK once 2 is fixed |
| 04b-3 to S1-05 | OK via the palm-turn grid (clip shape: low) |
| S1-05 to S1-06 | OK (cord anchor slides: low) |
| S1-06 to S1-07 | BREAK (he jumps 1.5 m from the rail to open floor, 1) |
| S1-07 to S1-07b | BREAK, minor (head and hair pop, 10) |
| S1-07b to S1-08a | OK with an assumption: her hand slid from the rail to the blanket during S1-07's 3 s, and the approved board shows it on the blanket |
| S1-08a to 08 to 09 to blink | OK (single cord once 6 is fixed) |

## Style

Mummy, the room and the inserts share one illustrated cel style and palette. S1-07/07b and the mouths are a
cleaner anime-cel Beta (thicker brows, bigger eyes). S1-03's Beta head is a third style (dot eyes). Bringing
S1-03's head to the S1-07 design (fix 5) closes most of the gap.

---

# r2: re-check after the round-3 fixes (2026-11-02)

Same method as r1: every frame at full size, in order; zooms of faces and hands; phone-size strip (360 px wide);
pixel diffs against S1-04 and against each parent.

## Verdict: READY FOR ANIMATION

All 7 r1 fixes landed and none broke anything. The animator must follow the four notes at the end.

## The r1 fixes

| # | Fix | r2 |
|---|---|---|
| 1 | S1-07 / 07b | PASS. He stands just behind the far rail at mid-bed, with the rail and blanket across the bottom 40%; the visible figure is about 40% of the frame. Window left, table and lamp at the bed-head end (as in S1-03a), open door right onto the S1-03a corridor with its far door. No chair, no TV. The EMPTY clip sits on the rail toward the right (as in S1-05/06; the handset is in her hand). Phone in LEFT hand, lazy palm-down flick with the RIGHT hand (4 fingers + thumb, relaxed). Careless face: level lazy brows, half lids, loud open mouth. Half-sleeve teal tee, jeans, backpack straps on both shoulders. Safe zone holds: only blanket in the bottom 20%. |
| 2 | S1-04b-2 | PASS. All her fingers loosely bent and falling, no straight finger; his fingertips just clear. Now runs curl, curl, curl with the slide-out grid. |
| 3 | Insert background | PASS. Mean difference against S1-04: lamp, bottles, bars and blanket 0.0-0.2 in every key. The residue on books and the right wall is only where her arm or his arm now lies. The grey cloth strip is gone from 04b-3. No ghosts. |
| 4 | S1-06 | PASS. His fingertips sit on the white body and the orange button is clear. One coiled cord from the wrist end; empty clip on the rail. |
| 5 | Stroke face | PASS at phone size. The picture-left (her right) mouth corner hangs clearly low and that cheek is smooth with no smile line, in 08a, 08, 09 and the blink. Both brows lifted, lids even, eyes dry. S1-09 reads as a sad, apologetic half smile, not a smirk. |
| 6 | S1-03 | PASS. Pupils glance down-left at the hands, brows level-raised, lids now drawn in the S1-07 design. Grip unchanged. |
| 7 | Safe zone and crops | PASS. In S1-08a to 09-blink the hand and handset end at about y 1195 (78%). The lamp shade is not cut at the top and the stretched blanket shows no seam. Each edit stays inside its own box: blink = lids only, 09 = head only. |

## Things the fixes could have broken

- **S1-06 to S1-07:** OK. He was at the rail pressing the handset into her palm; next he stands at the same rail,
  above her, the empty clip beside him, and the door is where he is heading. It reads as the next instant.
- **S1-07 to S1-07b:** OK only with a dissolve. The head tilts lower to the phone and the hair silhouette shifts
  slightly; a hard swap pops. The agent's plan is a 3-4 frame dissolve at the last syllable: required. In 07b
  the right hand comes to rest at the rail top (fine) and the brows read tired, not knitted (fine).
- **Mouths v2:** PASS. 4 mouths (aa, closed, slight, o) aligned on the new S1-07 face, true closed state, and the
  strip checks clean. They fit S1-07 only, not 07b (hence the dissolve).
- **S1-03 crop x 30-894:** keeps her face and his phone. Every other frame uses the centre crop x 80-944;
  nothing important falls outside it.

## Notes for the animator (no new art)

1. S1-07 to 07b: 3-4 frame dissolve, never a hard swap. Lip flap runs on S1-07 only.
2. Crop windows: S1-03a and S1-03 use x 30-894; every other frame uses x 80-944.
3. Insert hand layers always go over S1-04, never over INS-plate.
4. Slide-out in-betweens: use the grid cells. The 04b-2 key now matches cells 3-4.

## Remaining low items (accepted, not blocking)

- The handset flips end for end between S1-06 and S1-08a: the cord leaves the wrist end in S1-06 but the
  finger end in 08a. A different camera angle across a cut, so unlikely to be noticed.
- From r1, still open: Beta's veined forearm in the inserts; the clip changes shape (hooked cap, then screwed
  bracket); bottle and book counts differ per angle; Mummy's hair loose in S1-03a but tied back in 08a; blanket
  pink-beige in some frames and lavender in others; no figures in A1's window. None is a story or physics break.
