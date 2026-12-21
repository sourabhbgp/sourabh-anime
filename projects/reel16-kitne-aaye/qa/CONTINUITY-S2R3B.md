# Continuity QA: scene 2 R3b stills (22), 2026-12-21
**Verdict: NOT READY. 6 A, 2 B.** The mornings and the E2 base are clean. The last 4 seconds (thumb down, then the plate) carry most of the faults.
All 22 stills opened (2x files, in pairs), with zooms on every hand, face and paste edge. The build layers were opened too, and the four dissolves were test-blended at 50 %. Stills only: nothing here judges motion.

## The three questions
- **New day each time, at phone size, muted? YES.** Evening 2 is the clearest (blue, rain, new side, striped shirt, umbrella). Evening 3 reads by the shawl, vest, full plate and dark window. M1 is plainly a morning. M2 is weaker: yellow sofa fills over half the frame and the daylight sits in the top right corner. The shadow bars still carry it.
- **E2 thumb reads as a thumb up? NO.** It reads as a fist at the chin, a boy thinking (A5). The in-between before it, `armC`, reads better.
- **E3 to P reads as the same hand on the same plate? NO.** The room goes dark, the hand is in another place and the plate jumps in size (A1, A4).

## Table (P = Papa, B = boy; "ok" = matches plan and refs)
| Still | Who, where | Plate | Hand | Papa: clothes, bag R, watch L | Boy: outfit, gold R eye, shawl | Bat | Light | Face | Eye-line |
|---|---|---|---|---|---|---|---|---|---|
| M1 | nobody | none, book closed | none | none | none | out of view | white day, bars: ok | none | none |
| E2b-base | P near left, B at table right | half, by his right hand: ok | B right fist on table, left on book: ok | striped, damp, umbrella in left, barefoot: ok | ok | flat | blue rain, lamp: ok | ok | **P looks over B's head (B8)**; B on book |
| E2b-papa-talk | same | ok | ok | ok | ok | flat | ok | mouth open, warm, no teeth | **B8** |
| E2b-armA | same | ok | right fist, 4 fingers: ok | ok | ok | flat | ok | ok | **B8** |
| E2b-armB | same | ok | right fist: ok | ok | ok | flat | ok | ok | **B8** |
| E2b-armC | same | ok | thumb + 4, clear of the neck; **grey block behind thumb (B7)** | ok | collar cut by the block | flat | ok | ok | **B8** |
| E2b-thumb | same | ok | thumb + 4, **skin on skin over the neck (A5)** | ok | ok | flat | ok | ok | **B8**; B on book |
| E2b-thumb-smile | same | ok | **A5** | ok | ok | flat | ok | closed smile, eyes open: ok | **P smiles over B's head (B8)** |
| E2b-blink | same | ok | **A5, thumb outline broken, yellow wedge (B7)** | ok | eyes shut (blink) | flat | ok | ok | **B8** |
| M2 | nobody | none, book closed | none | none | shawl folded: ok | flat | day, bars; warmer than M1 | none | none |
| E3b-base | P in arch, B close | full, left of book | right, thumb + 4: ok | vest, bag R, watch L; **no feet (A6)** | ok, shawl open | flat | warm arch, night: ok | ok | P past B's head; B down |
| E3b-papa-chin | same | full | ok | **A6** | ok | flat | ok | warm, not stern | P up and right, chin lift reads |
| E3b-papa-smile | same | full | ok | **A6** | ok | flat | ok | closed smile, eyes open | same |
| E3b-papa-turn | P at left edge, back to us | full | ok | bag R, watch L: ok; **black shoes (A6)** | ok | flat | ok | ok | P away |
| E3b-empty | B alone | full | ok | gone; **ghost of him left (A6)** | ok | flat | warm arch: ok | tired, reads | B down |
| E3b-down1 | B alone | full | **thumb and top fingers sliced (B7)** | gone | ok | flat | ok | ok | B down |
| E3b-down2 | B alone | full | palm down, 4 fingers, thumb hidden: possible | gone | ok | flat | ok | ok | B down |
| E3b-down3 | B alone | full | palm down, 4 fingers; **lands by the book (A4)** | gone | navy cuff at forearm (C) | flat | warm arch: ok | ok | B down |
| P-contact | B closer | full, same food | right, 4 fingers + thumb on the correct side: ok | none | navy cuff (C) | flat, dark | **arch light off (A1)** | ok | B down |
| P-slide-mid | same | full, **far rim cut flat (A2)** | **fingers cut off (A2)** | none | **shawl torn (A3)** | flat, dark | **A1**, orange disc (A2) | ok | B down |
| P-slide-end | same | **A2** | **no hand at all (A2)** | none | **shawl torn, face smears (A3)** | flat, dark | **A1**, disc | sad, reads | B on food: ok |
| P-breath | same | **A2** | **A2** | none | **tear is worse (A3)** | flat, dark | **A1**, disc | ok | ok |

No teeth, tears, grin, crescent eyes or stern Papa anywhere. Papa never looks at the plate. The gold eye is on the boy's right in every still where his eyes are open.

## Faults, most noticeable first
**A1. All four P stills: the lights go out at the cut.**
- Seen: in E3 the arch glows warm orange. In P, on the same axis and the next frame, the arch, almirah and door are near-black blue. A patterned rug also appears on the floor at the left, where E3 has bare tiles.
- Why it matters: it reads as a lamp switched off just after Papa left. That breaks the plan's SAFETY line ("no lamp seen going off") and the join.
- Should be: the E3 room, a little nearer.
- Smallest fix: replace only the P background with the `E3-empty` room, enlarged and placed behind the boy. One background for all four stills.

**A2. P-slide-mid, slide-end, breath: the hand disappears into the plate.**
- Seen: the plate layer sits on top of the hand. In mid the fingers stop at a straight line. In end and breath the arm ends at the wrist with no hand, and this is held 1.65 s. The far rim is cut flat with its outline gone. An orange disc with a hard edge shows on the table where the plate used to be.
- Should be: four fingertips on the far rim, as in P-contact and `S2-lead-table-r3b`.
- Smallest fix: use the whole plate with its rim closed, put the P-contact hand ABOVE it and move the two together; extend the forearm behind. Blend the disc into the wood.
- Builder: `layers/P-table.png` has the contact hand and the disc baked in. Sliding the plate over it would leave a second hand.

**A3. P-slide-mid, slide-end, breath: torn shawl; slide-end, breath: smeared face.**
- Seen: at his right upper arm the shawl breaks in a horizontal step with a loose spike, and its folds stop at a vertical seam. In breath the step opens into doubled lines. In end and breath there are smudges by his left ear and temple, a nick in the right jaw line and dirty lids.
- Should be: one clean drape and the P-contact face with only the eyes changed.
- Smallest fix: redraw the shawl arm as one piece for slide-end and derive mid from it. Re-paste only the eyes with a tighter mask. Rebuild breath from the clean slide-end.

**A4. E3b-down3 to P-contact: not the same landing.**
- Seen: in down3 the loose fist lies to the right of the plate, almost at the book (centre about 39 across, 64 down; plate centre 23, 71). In P the open hand is directly behind the plate (about 33, 52). The plate goes from 25 % to 42 % of the width (1.7 times) while his head grows about 1.05 times.
- Should be: the hand coming down onto the far rim, plate growth close to the head's.
- Smallest fix: redraw the down3 hand only, open, palm down, fingertips arriving at the plate's far rim. Enlarge the plate by code in all E3 stills to about 30 %, and reduce it in P to the plan's 32 to 36 %.

**A5. E2b-thumb, thumb-smile, blink: a fist at the chin.**
- Seen: the thumb lies over his neck and collar, skin on skin, just under the jaw. At phone size there is no thumb outline. This is the answer of the whole shot, held 1.25 s.
- Should be: the thumb clear beside his head, as in `S2-lead-table-r3b` and the plan (50, 40).
- Smallest fix: drop this pose and hold the `armC` arm, cleaned (B7) and raised slightly so the whole thumb stands against the blue wall. Reuse the smile and blink on it.

**A6. E3b, Papa's layer: no feet, then shoes, then a ghost.**
- Seen: in base, chin and smile his trousers end in a flat cut on open floor with no feet. In turn he wears black shoes; he is barefoot in evenings 1 and 2 and in `S2-papa-days`. While he stands there the almirah has one handle at its far left; when he turns there are two in the middle. In empty and down1 to down3 a faint outline of him stays on the almirah and floor, with an orange smear by the door frame, during the "nobody is there" hold.
- Should be: barefoot, one fixed almirah, a clean empty room.
- Smallest fix: add bare feet to the standing body, and bare feet to turn. Cut the almirah pieces out of his layers. Repaint the patch in `E3-empty` and rebuild the later stills on it.

**B7. Three broken hand drawings in passing.**
- Seen: E3b-down1, the thumb and upper fingers are sliced off by a straight vertical edge (held about 0.27 s). E2b-blink, the thumb's outline is lost and a yellow wedge sits between thumb and finger. E2b-armC, a grey block sits between thumb and collar.
- Smallest fix: widen the down1 mask to the whole hand. Build the blink from thumb-smile, changing only the eyes. Paint the shirt and collar back in armC.

**B8. All E2 stills: Papa talks and smiles over the boy's head.**
- Seen: his head is level and his irises point right and slightly up, to the window. The boy's head is well below him.
- Why it matters: his smile answers a thumb he does not appear to see. Seeing the thumb but not the face is the point of the scene.
- Smallest fix: move the irises to the lower right and lower the lids a little, in base, talk and smile. The approved `S2-papa-rain` has the same upward look, so do not copy its eyes.

## C, leave
- Navy cuff at the forearm in down3 and all P stills, though the tee is short-sleeved with a mustard cuff. It is in the approved `S2-lead-table-r3b`; remove it if A3 and A4 are redrawn anyway.
- M1: the table stands off the rug, between sofa and rug. The approved `S2-morning`, E1 and E2 have it on the rug.
- M2: the soft table is a small orange stool near the wall, not the long brown table. The knitting lies on the other sofa arm than in M1. Both are in the approved ref.
- Window: bare white branches by day, full leaves in evening 2.
- Almirah: one handle in E1, E2 and M2; two in the E3 empty room and P.
- E2: some rain streaks fall on the wall strip between curtain rod and window frame. Trim `E2-glass-mask.png` there.
- E3 down1 to down2 is a big step (thumb up to flat hand). Judge it in motion.
- P-slide-mid, slide-end and breath: a small step in the table edge and rug at about a quarter across.

## Dissolves (50 % blends)
- **Scene 1 to E1:** already built and approved. Bat flat, Papa's checked home shirt becomes the blue office shirt. Not re-judged.
- **E1 to M1, M1 to E2:** no face on a face. In E1 to M1 the picture frame crosses Papa's face and a cushion crosses the boy's hair for a few frames. Acceptable.
- **E2 to M2, M2 to E3:** no face on a face. The arch, bat, door and picture sit nearly in the same place on both sides, so they double for a few frames. Check it in the first render; a slightly larger M2 offset cures it.

## The drawer's notes
| Note | Result |
|---|---|
| E2 thumb "beside the chin, as in the approved ref" | Position confirmed. **"As in the ref" rejected**: the ref's thumb is clear beside the head (A5) |
| Umbrella, window and Papa slightly off plan; hair only a little damp | Confirmed, harmless |
| E3 plate 25 % | Confirmed, part of A4 |
| Chin lift is a whole-head change | Confirmed. A 4 to 6 frame dissolve will show two heads; check it frame by frame |
| Shawl drape differs between thumb up and down | Confirmed, acceptable |
| P plate about 38 % wide | Measured about 42 % in P-contact |
| "Two small dents" in the rim under the fingertips | Confirmed in contact; in mid, end and breath the far rim itself is missing (A2) |
| konte: "hand drawn at the new rim" in P-slide-mid | **Rejected**: the fingers are cut off, and in slide-end the hand is gone (A2) |
| End eyes recoloured | Confirmed; left iris a shade lighter than in contact, not visible on a phone |
| Mornings lower and wider than plan | Confirmed, harmless |
| "Held true" list | Bat, bag, watch, gold eye, plate states, no text: confirmed. Missed: feet and shoes, almirah handles, arch light |

## Order of work
One P rebuild (A1, A2, A3) with the down3 hand and plate sizes (A4), then Papa's E3 layer (A6), then the E2 arm and eyes (A5, B7, B8). M1 and M2 can stay as they are. Re-check only the changed stills.
